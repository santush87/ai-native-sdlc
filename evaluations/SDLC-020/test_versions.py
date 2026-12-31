"""Black-box version transitions using disposable data-only kits. No prior Git blob required."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "update.py"
CORE, LOCK = ".sdlc/engineering.md", ".sdlc/lock.json"
MANIFEST, SUMS = "adoption/manifest.json", "adoption/SHA256SUMS"
TEMPLATE, PAYLOAD = "adoption/AGENTS.md.example", "core/engineering.md"
ENTRY = b"Read the test core at .sdlc/engineering.md before starting.\n"
OLD, NEW = b"# Fixture A\n", b"# Fixture B\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(record):
    return (json.dumps(record, indent=2) + "\n").encode()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    path.chmod(0o644)


def seal(kit):
    names = sorted((MANIFEST, TEMPLATE, PAYLOAD, "adoption/README.md", "adoption/preview.py"))
    sums = "".join(f"{sha((kit / name).read_bytes())}  {name}\n" for name in names).encode()
    put(kit / SUMS, sums)
    return str(kit), sha(sums)


def fixture(kit, version, core, entry=ENTRY):
    manifest = dict(source="examples/framework", version=version, revision="sha256:" + sha(core),
                    files=[dict(source=PAYLOAD, target=CORE, sha256=sha(core))],
                    project_owned={"AGENTS.md": sha(entry)})
    put(kit / PAYLOAD, core)
    put(kit / TEMPLATE, entry)
    put(kit / MANIFEST, encode(manifest))
    put(kit / "adoption/README.md", b"Synthetic updater fixture only.\n")
    put(kit / "adoption/preview.py", b"raise SystemExit('Never execute package code')\n")
    return seal(kit)


def expected(kit, root):
    raw = (kit / MANIFEST).read_bytes()
    item = json.loads(raw)
    owned = {str(f.relative_to(root)): sha(f.read_bytes()) for f in sorted(root.rglob("AGENTS.md"))}
    return encode(dict(source=item["source"], version=item["version"], revision=item["revision"],
                       project_owned=owned, manifest_sha256=sha(raw),
                       managed={CORE: sha((kit / PAYLOAD).read_bytes())}))


def inventory(root):
    files = {}
    for p in (root, *root.rglob("*")):
        st = p.lstat()
        data = os.readlink(p) if p.is_symlink() else sha(p.read_bytes()) if p.is_file() else None
        files[str(p.relative_to(root))] = (st.st_mode, st.st_ino, st.st_mtime_ns, data)
    return files


class Versions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="sdlc-example-")
        self.addCleanup(temp.cleanup)
        self.parent = Path(temp.name).resolve()
        self.root = self.parent / "cards"
        self.root.mkdir()
        subprocess.run(["git", "init", "--quiet", "--template="], cwd=self.root, check=True)
        self.a, self.b = self.parent / "previous", self.parent / "next kit"
        self.start = fixture(self.a, "3.4.0-rc.9", OLD)
        self.end = fixture(self.b, "3.4.0-rc.10", NEW)
        put(self.root / "AGENTS.md", ENTRY)
        put(self.root / "cards.txt", b"red\nblue\n")
        put(self.root / CORE, OLD)
        (self.root / ".sdlc").chmod(0o755)
        put(self.root / LOCK, expected(self.a, self.root))
        self.check = self.parent / "check.py"
        put(self.check, b"""from pathlib import Path
assert Path("cards.txt").read_text().splitlines() == ["red", "blue"]
if Path("../reject").exists() and Path(".sdlc/engineering.md").read_bytes() == b"# Fixture B\\n":
    raise SystemExit(9)
""")

    def cli(self, action, pin=None, *, reject=False, changes=(), options=None):
        args = [sys.executable, "-IB", str(TOOL), action, str(self.root), "--check", str(self.check)]
        args += options if options is not None else ["--from-kit", *self.start, "--to-kit", *self.end]
        if pin:
            args += ["--reviewed", pin]
        before = inventory(self.root)
        result = subprocess.run(args, cwd=self.parent, capture_output=True, timeout=15)
        after = inventory(self.root)
        self.assertEqual(before.keys(), after.keys())
        different = {k for k in before if before[k] != after[k]}
        if changes:
            different.discard(".sdlc")
        self.assertEqual(different, set(changes))
        if reject:
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn(b"Stop:", result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.decode().strip()

    def preview(self, paths=(CORE, LOCK)):
        lines = self.cli("preview").splitlines()
        self.assertEqual([x for x in lines if x.startswith("+++ ")], ["+++ b/" + k for k in paths])
        self.assertRegex(lines[0], "^review: [0-9a-f]{64}$")
        return lines[0].split()[1]

    def test_numeric_prerelease_stable_and_lock_only_chain(self):
        for directory, version, data in [("next kit", "3.4.0-rc.10", NEW),
                                         ("stable", "3.4.0", NEW), ("later", "3.4.1", b"# Fixture C\n")]:
            kit = self.parent / directory
            self.end = fixture(kit, version, data)
            changes = (LOCK,) if (self.root / CORE).read_bytes() == data else (CORE, LOCK)
            pin = self.preview(changes)
            self.assertEqual(self.cli("apply", pin, changes=changes), "after")
            self.assertEqual((self.root / LOCK).read_bytes(), expected(kit, self.root))
            self.assertEqual((self.root / CORE).read_bytes(), data)
            self.assertEqual(self.cli("apply", pin), "after")
            self.start = self.end

    def test_failed_check_rollback_and_resume_use_original_pair(self):
        pin = self.preview()
        reject = self.parent / "reject"
        reject.touch()
        self.cli("apply", pin, reject=True, changes=(CORE,))
        self.assertEqual(self.cli("status", pin), "interrupted")
        self.cli("apply", pin, reject=True)
        self.cli("resume", pin, reject=True)
        self.cli("rollback", pin, changes=(CORE,))
        self.assertEqual((self.root / CORE).read_bytes(), OLD)
        self.cli("apply", pin, reject=True, changes=(CORE,))
        reject.unlink()
        self.cli("resume", pin, changes=(LOCK,))
        self.assertEqual((self.root / LOCK).read_bytes(), expected(self.b, self.root))

    def test_neither_package_can_be_substituted_after_review(self):
        pin = self.preview()
        old_start, old_end = self.start, self.end
        shutil.copytree(self.a, self.parent / "copy")
        self.start = (str(self.parent / "copy"), old_start[1])
        self.cli("apply", pin, reject=True)
        self.start = old_start
        put(self.b / "adoption/README.md", b"different even though the core matches\n")
        self.end = seal(self.b)
        self.cli("apply", pin, reject=True)
        self.end = old_end
        self.cli("preview", reject=True)

    def test_refuse_missing_old_bytes_during_recovery(self):
        pin = self.preview()
        (self.parent / "reject").touch()
        self.cli("apply", pin, reject=True, changes=(CORE,))
        (self.a / PAYLOAD).unlink()
        for action in ("resume", "rollback"):
            self.cli(action, pin, reject=True)

    def test_package_change_during_validation_blocks_finalization(self):
        put(self.check, self.check.read_bytes() + b"""
if Path(".sdlc/engineering.md").read_bytes() == b"# Fixture B\\n":
    Path("../next kit/adoption/README.md").write_bytes(b"edited")
""")
        pin = self.preview()
        self.cli("apply", pin, reject=True, changes=(CORE,))
        self.assertEqual((self.root / LOCK).read_bytes(), expected(self.a, self.root))

    def test_unknown_or_nonforward_transitions(self):
        for value in ("3.4.0-rc.9", "3.4.0-rc.8", "3.3.9", "3.4.0-rc.09", "latest"):
            with self.subTest(value=value):
                self.end = fixture(self.b, value, NEW)
                self.cli("preview", reject=True)
        self.end = fixture(self.b, "3.4.0", NEW, b"Changed entry\n")
        self.cli("preview", reject=True)

    def test_reject_incompatible_or_inconsistent_manifests_even_when_pinned(self):
        for field, value in (("source", "different/project"), ("revision", "sha256:" + sha(OLD)),
                             ("files", [dict(source=PAYLOAD, target="AGENTS.md", sha256=sha(NEW))]),
                             ("files", []), ("project_owned", {}), ("unexpected", True)):
            with self.subTest(field=field):
                fixture(self.b, "3.4.0", NEW)
                record = json.loads((self.b / MANIFEST).read_bytes())
                record[field] = value
                put(self.b / MANIFEST, encode(record))
                self.end = seal(self.b)
                self.cli("preview", reject=True)

    def test_reject_control_characters_before_printing_a_diff(self):
        self.end = fixture(self.b, "3.4.0", b"# Title\n\x1b[2JHidden change\n")
        self.cli("preview", reject=True)

    def test_reject_ambiguous_manifest_and_incomplete_checksum_list(self):
        data = (self.b / MANIFEST).read_bytes()
        put(self.b / MANIFEST, data.replace(b"{", b'{"version":"9.9.9",', 1))
        self.end = seal(self.b)
        self.cli("preview", reject=True)
        fixture(self.b, "3.4.0", NEW)
        partial = (self.b / SUMS).read_bytes().split(b"\n", 1)[1]
        put(self.b / SUMS, partial)
        self.end = str(self.b), sha(partial)
        self.cli("preview", reject=True)

    def test_require_complete_external_pair_and_exact_inventory(self):
        self.cli("preview", reject=True, options=["--from-kit", *self.start])
        self.cli("preview", reject=True, options=["--to-kit", *self.end])
        self.cli("preview", reject=True, options=["--from-kit", self.start[0], "0" * 64,
                                                  "--to-kit", *self.end])
        local = self.root / "local"
        shutil.copytree(self.b, local)
        self.cli("preview", reject=True, options=["--from-kit", *self.start, "--to-kit",
                                                 str(local), self.end[1]])
        extra = self.b / "extra"
        extra.touch()
        self.cli("preview", reject=True)
        extra.unlink()
        copy = self.parent / "external"
        (self.b / PAYLOAD).rename(copy)
        (self.b / PAYLOAD).symlink_to(copy)
        self.cli("preview", reject=True)
