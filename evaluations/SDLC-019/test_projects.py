"""Black-box checks for preview updates in unrelated, disposable Git projects."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[2]
TOOL = SOURCE / "evaluations/update.py"
ENTRY = "AGENTS.md"
CORE = ".sdlc/engineering.md"
LOCK = ".sdlc/lock.json"
TEMPLATE = (SOURCE / "adoption/AGENTS.md.example").read_bytes()
REVISION = "0ac2ec08c3511711ec250c44ec87339ad36b5438"
OLD = subprocess.check_output(["git", "--no-lazy-fetch", "cat-file", "blob",
                               REVISION + ":core/engineering.md"], cwd=SOURCE)
NEW = (SOURCE / "core/engineering.md").read_bytes()

# Original project files and an operator-supplied check for each application.
EXAMPLES = {
    "unit-converter": (
        {"src/length.py": b"def metres(mm):\n    return mm / 1000\n"},
        b"""import runpy
metres = runpy.run_path("src/length.py")["metres"]
assert [metres(n) for n in (-250, 0, 3250)] == [-0.25, 0, 3.25]
"""),
    "UI labels": (
        {ENTRY: b"# UI copy\r\n\r\nKeep both translations in sync.",
         "locales/en.json": b'{"ok":"OK","cancel":"Cancel"}\n',
         "locales/bg.json": '{"ok":"OK","cancel":"Отказ"}\n'.encode()},
        b"""import json
from pathlib import Path
en, bg = [json.loads(Path("locales", lang + ".json").read_bytes()) for lang in ("en", "bg")]
assert en.keys() == bg.keys() == {"ok", "cancel"}
assert en["cancel"] != bg["cancel"] and all(bg.values())
"""),
    "ticket-desk": (
        {ENTRY: b"Preserve ticket identifiers.\n",
         "api/AGENTS.md": b"Keep queries read-only.\n",
         "api/sql/AGENTS.md": b"Order by id. Do not select private fields.\n",
         "web/AGENTS.md": b"Preserve the visible labels.\n",
         "api/sql/open.sql": b"SELECT id FROM tickets WHERE closed = 0 ORDER BY id;\n",
         "web/labels.txt": b"Open tickets\n"},
        b"""from pathlib import Path
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("create table tickets(id, closed)")
db.executemany("insert into tickets values(?,?)", [(9,0),(2,1),(3,0)])
db.execute("pragma query_only=on")
assert db.execute(Path("api/sql/open.sql").read_text()).fetchall() == [(3,), (9,)]
assert Path("web/labels.txt").read_text().strip() == "Open tickets"
"""),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    result = {}
    for p in [root, *root.rglob("*")]:
        st = p.lstat()
        content = os.readlink(p) if p.is_symlink() else p.read_bytes() if p.is_file() else None
        result[str(p.relative_to(root))] = (st.st_mode, st.st_ino, st.st_mtime_ns, content)
    return result


def create_project(parent, name):
    root = parent / name
    root.mkdir()
    files, check = EXAMPLES[name]
    for path, data in {**files, "notes.txt": b"staged\n", "task.md": b"Pending\n"}.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(0o644)
    for args in (["init", "--quiet", "--template="], ["add", "--", *files, "notes.txt"]):
        subprocess.run(["git", "--no-optional-locks", *args], cwd=root, check=True, umask=0o022)
    (root / "notes.txt").write_bytes(b"unstaged\n")
    return root, check


def lock(root, version):
    owned = {str(f.relative_to(root)): digest(f.read_bytes()) for f in sorted(root.rglob(ENTRY))}
    record = dict(source="santush87/ai-native-sdlc", version=f"0.1.0-preview.{version}",
                  revision=REVISION if version == 1 else "sha256:" + digest(NEW),
                  project_owned=owned,
                  manifest_sha256=("57f05ebd6779c67a08048ee6dcb6cd52bbc0bec772633e4dc53b57ed80ef5a62"
                                   if version == 1 else digest((SOURCE / "adoption/manifest.json").read_bytes())),
                  managed={CORE: digest(OLD if version == 1 else NEW)})
    return (json.dumps(record, indent=2) + "\n").encode()


class Projects(unittest.TestCase):
    def example(self, name):
        temp = tempfile.TemporaryDirectory(prefix="sdlc-example-")
        self.addCleanup(temp.cleanup)
        self.parent = Path(temp.name).resolve()
        self.root, script = create_project(self.parent, name)
        self.check = self.parent / "validate.py"
        self.check.write_bytes(script + b"""
from pathlib import Path
if Path("../reject").exists() and b"conflicts with a required check" in Path(".sdlc/engineering.md").read_bytes():
    raise SystemExit(9)
""")
        entry = self.root / ENTRY
        if entry.exists():
            original = entry.read_bytes()
            prefix = TEMPLATE + b"\n"
            if b"\r\n" in original:
                prefix = prefix.replace(b"\n", b"\r\n")
            entry.write_bytes(prefix + original)
        else:
            entry.write_bytes(TEMPLATE)
        entry.chmod(0o644)
        (self.root / ".sdlc").mkdir()
        (self.root / ".sdlc").chmod(0o755)
        for k, data in ((CORE, OLD), (LOCK, lock(self.root, 1))):
            (self.root / k).write_bytes(data)
            (self.root / k).chmod(0o644)
        self.initial = snapshot(self.root)

    def cli(self, action, pin=None, *, reject=False, changes=(), root=None, tool=None):
        cmd = [sys.executable, "-IB", str(tool or TOOL), action, str(root or self.root),
               "--check", str(self.check)]
        if pin is not None:
            cmd.extend(["--reviewed", pin])
        before = snapshot(self.parent)
        result = subprocess.run(cmd, cwd=self.parent, capture_output=True, timeout=15)
        after = snapshot(self.parent)
        self.assertEqual(before.keys(), after.keys())
        allowed = {str((self.root / k).relative_to(self.parent)) for k in changes}
        if changes:
            allowed |= {".", self.root.name + "/.sdlc"}
        for k in before.keys() - allowed:
            self.assertEqual(before[k], after[k], k)
        if reject:
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn(b"Stop:", result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.decode().strip()

    def preview(self):
        lines = self.cli("preview").splitlines()
        self.assertEqual([x for x in lines if x.startswith("+++ ")], ["+++ b/" + CORE, "+++ b/" + LOCK])
        self.assertRegex(lines[0], "^review: [0-9a-f]{64}$")
        return lines[0].split()[1]

    def verify(self, version):
        self.assertEqual((self.root / CORE).read_bytes(), OLD if version == 1 else NEW)
        self.assertEqual((self.root / LOCK).read_bytes(), lock(self.root, version))
        actual = snapshot(self.root)
        self.assertEqual(self.initial.keys(), actual.keys())
        for key in actual.keys() - {".sdlc", CORE, LOCK}:
            self.assertEqual(actual[key], self.initial[key], key)

    def test_apply_all_layouts(self):
        for name in EXAMPLES:
            with self.subTest(name=name):
                self.example(name)
                pin = self.preview()
                self.assertEqual(self.cli("apply", pin, changes=(CORE, LOCK)), "after")
                self.verify(2)
                self.assertEqual(self.cli("apply", pin), "after")

    def test_recover_all_layouts(self):
        for name in EXAMPLES:
            with self.subTest(name=name):
                self.example(name)
                pin = self.preview()
                flag = self.parent / "reject"
                flag.touch()
                for decision in ("rollback", "resume"):
                    self.cli("apply", pin, reject=True, changes=(CORE,))
                    self.assertEqual(self.cli("status", pin), "interrupted")
                    self.cli("apply", pin, reject=True)
                    self.cli("resume", pin, reject=True)
                    if decision == "rollback":
                        self.assertEqual(self.cli(decision, pin, changes=(CORE,)), "before")
                        self.verify(1)
                    else:
                        flag.unlink()
                        self.assertEqual(self.cli(decision, pin, changes=(LOCK,)), "after")
                        self.verify(2)

    def test_no_review_transfer_between_identical_projects(self):
        self.example("unit-converter")
        first = self.preview()
        self.example("unit-converter")
        self.assertNotEqual(first, self.preview())
        self.cli("apply", first, reject=True)

    def test_protect_deep_entry_and_validator(self):
        self.example("ticket-desk")
        pin = self.preview()
        (self.parent / "reject").touch()
        self.cli("apply", pin, reject=True, changes=(CORE,))
        original = self.check.read_bytes()
        self.check.write_bytes(b"raise SystemExit(0)\n")
        self.cli("resume", pin, reject=True)
        self.check.write_bytes(original)
        (self.root / "api/sql/AGENTS.md").write_bytes(b"new local rules\n")
        self.cli("rollback", pin, reject=True)
        self.cli("resume", pin, reject=True)

    def test_plain_entry_does_not_authorize_unrecognized_modules(self):
        self.example("unit-converter")
        (self.root / "src/AGENTS.md").write_bytes(b"local rules\n")
        (self.root / "src/AGENTS.md").chmod(0o644)
        (self.root / LOCK).write_bytes(lock(self.root, 1))
        self.cli("preview", reject=True)

    def test_temporary_scope_and_legacy_boundary(self):
        self.example("UI labels")
        self.preview()
        self.cli("preview", tool=SOURCE / "evaluations/SDLC-018/update.py", reject=True)
        alias = self.parent / "alias"
        alias.symlink_to(self.root)
        self.cli("preview", root=alias, reject=True)
        self.parent.chmod(0o755)
        self.cli("preview", reject=True)
        self.parent.chmod(0o700)
        nested = self.parent / "other"
        nested.mkdir()
        self.root = self.root.rename(nested / self.root.name)
        self.cli("preview", reject=True)
