"""Black-box checks for the two pinned preview versions in a private Git example."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SOURCE = Path(__file__).resolve().parents[2]
TOOL = SOURCE / "evaluations/SDLC-018/update.py"
CORE, LOCK = ".sdlc/engineering.md", ".sdlc/lock.json"
ROOT, MODULE = "AGENTS.md", "queries/AGENTS.md"
REV = "0ac2ec08c3511711ec250c44ec87339ad36b5438"
OLD = subprocess.check_output(["git", "--no-lazy-fetch", "cat-file", "blob",
                               REV + ":core/engineering.md"], cwd=SOURCE)
NEW = (SOURCE / "core/engineering.md").read_bytes()
ENTRY = (SOURCE / "adoption/AGENTS.md.example").read_bytes()
CHECK = b"""from pathlib import Path
import sys
here = Path.cwd()
assert (here / "queries/AGENTS.md").read_bytes() == b"Read-only SQL.\\n"
assert (here / "AGENTS.md").read_bytes().endswith(b"Keep local.\\n")
if b"conflicts with a required check" in (here / ".sdlc/engineering.md").read_bytes():
    assert b"preview.1" in (here / ".sdlc/lock.json").read_bytes()
    marker = here.parent / "reject"
    if marker.is_file():
        sys.exit(9)
"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    result = {}
    for path in [root, *root.rglob("*")]:
        st = path.lstat()
        data = os.readlink(path) if path.is_symlink() else path.read_bytes() if path.is_file() else None
        result[str(path.relative_to(root))] = (st.st_mode, st.st_ino, st.st_mtime_ns, data)
    return result


class Update(unittest.TestCase):
    def setUp(self):
        self.example()

    def example(self):
        temp = tempfile.TemporaryDirectory(prefix="sdlc018-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base / "stock-report"
        self.root.mkdir()
        self.git("init", "--quiet", "--template=")
        self.check = self.base / "validate.py"
        self.check.write_bytes(CHECK)
        self.put(ROOT, b"Keep local.\n")
        self.put(MODULE, b"Read-only SQL.\n")
        self.put("work.txt", b"staged")
        self.git("add", "--", ROOT, "work.txt")
        self.put("work.txt", b"unstaged")
        self.put("INV-43.md", b"pending")
        self.put(ROOT, ENTRY + b"\nKeep local.\n")
        self.put(CORE, OLD)
        (self.root / ".sdlc").chmod(0o755)
        self.put(LOCK, self.lock(1))
        self.before = snapshot(self.root)

    def put(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        p.chmod(0o644)
        return p

    def git(self, *args):
        subprocess.run(["git", "--no-optional-locks", *args], cwd=self.root, check=True,
                       capture_output=True, umask=0o022)

    def lock(self, n):
        item = dict(source="santush87/ai-native-sdlc", version=f"0.1.0-preview.{n}",
                    revision=REV if n == 1 else "sha256:" + digest(NEW),
                    project_owned={k: digest((self.root / k).read_bytes()) for k in (ROOT, MODULE)},
                    manifest_sha256=("57f05ebd6779c67a08048ee6dcb6cd52bbc0bec772633e4dc53b57ed80ef5a62"
                                     if n == 1 else digest((SOURCE / "adoption/manifest.json").read_bytes())),
                    managed={CORE: digest(OLD if n == 1 else NEW)})
        return (json.dumps(item, indent=2) + "\n").encode()

    def cli(self, action, pin=None, *, reject=False, root=None, check=None, unchanged=True):
        before = snapshot(self.base)
        cmd = [sys.executable, "-IB", str(TOOL), action, str(root or self.root),
               "--check", str(check or self.check)]
        if pin is not None:
            cmd.extend(["--reviewed", pin])
        r = subprocess.run(cmd, capture_output=True, cwd=self.base, timeout=15)
        if unchanged:
            self.assertEqual(snapshot(self.base), before)
        if reject:
            self.assertNotEqual(r.returncode, 0)
            self.assertIn(b"Stop:", r.stderr)
            self.assertFalse(r.stdout)
        else:
            self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.decode()

    def preview(self):
        text = self.cli("preview")
        self.assertEqual([s for s in text.splitlines() if s.startswith("+++ ")],
                         ["+++ b/" + CORE, "+++ b/" + LOCK])
        pin = text.splitlines()[0].removeprefix("review: ")
        self.assertRegex(pin, "^[0-9a-f]{64}$")
        return pin

    def protected(self):
        after = snapshot(self.root)
        self.assertEqual(set(after), set(self.before))
        for key in after.keys() - {".sdlc", CORE, LOCK}:
            self.assertEqual(after[key], self.before[key], key)
        for key in (CORE, LOCK):
            self.assertEqual(after[key][0], self.before[key][0])
        self.assertEqual(after[".sdlc"][:2], self.before[".sdlc"][:2])

    def interrupted(self):
        pin = self.preview()
        (self.base / "reject").touch()
        self.cli("apply", pin, reject=True, unchanged=False)
        self.assertEqual((self.root / CORE).read_bytes(), NEW)
        self.assertEqual(snapshot(self.root)[LOCK], self.before[LOCK])
        self.assertIn("interrupted", self.cli("status", pin))
        self.protected()
        return pin

    def test_preview_apply_and_noop(self):
        pin = self.preview()
        self.assertEqual(pin, self.preview())
        self.assertIn("before", self.cli("status", pin))
        self.cli("resume", pin, reject=True)
        self.cli("rollback", pin, reject=True)
        self.cli("apply", pin, unchanged=False)
        self.assertEqual((self.root / CORE).read_bytes(), NEW)
        self.assertEqual((self.root / LOCK).read_bytes(), self.lock(2))
        self.assertIn("after", self.cli("status", pin))
        self.cli("apply", pin)
        self.cli("rollback", pin, reject=True)
        self.cli("resume", pin, reject=True)
        self.cli("preview", reject=True)
        self.protected()

    def test_refuse_blind_retry_and_resume_only_after_checks(self):
        pin = self.interrupted()
        mixed = snapshot(self.root)
        self.cli("preview", reject=True)
        self.cli("apply", pin, reject=True)
        self.cli("resume", pin, reject=True)
        (self.base / "reject").unlink()
        self.cli("resume", pin, unchanged=False)
        self.assertEqual(snapshot(self.root)[CORE], mixed[CORE])
        self.assertEqual((self.root / LOCK).read_bytes(), self.lock(2))
        self.protected()

    def test_rollback_restores_core_only(self):
        pin = self.interrupted()
        self.cli("rollback", pin, unchanged=False)
        self.assertEqual((self.root / CORE).read_bytes(), OLD)
        self.assertEqual(snapshot(self.root)[LOCK], self.before[LOCK])
        self.assertIn("before", self.cli("status", pin))
        self.protected()

    def test_require_the_original_external_review(self):
        pin = self.preview()
        for bad in (None, "0" * 64):
            self.cli("apply", bad, reject=True)
        self.cli("preview", check=self.root / "work.txt", reject=True)
        self.check.write_bytes(b"raise SystemExit(0)\n")
        self.cli("apply", pin, reject=True)
        self.check.write_bytes(CHECK)
        self.put("work.txt", b"changed")
        self.cli("apply", pin, reject=True)

    def test_refuse_a_different_checkout_and_alias(self):
        pin = self.preview()
        alias = self.base / "alias"
        alias.symlink_to(self.root)
        self.cli("preview", root=alias, reject=True)
        moved = self.root.rename(self.base / "old")
        shutil.copytree(moved, self.root)
        self.cli("apply", pin, reject=True)
        self.base.chmod(0o755)
        self.cli("preview", reject=True)

    def test_interrupted_project_drift_is_preserved(self):
        for path in (ROOT, MODULE, "INV-43.md", CORE, LOCK, ".sdlc/leftover", "new.txt"):
            with self.subTest(path=path):
                self.example()
                pin = self.interrupted()
                self.put(path, b"unknown")
                for action in ("resume", "rollback"):
                    self.cli(action, pin, reject=True)

    def test_empty_check_is_not_validation(self):
        self.check.write_bytes(b"  \n")
        self.cli("preview", reject=True)

    def test_failed_initial_check_prevents_core_replacement(self):
        self.check.write_bytes(b"raise SystemExit(7)\n")
        pin = self.preview()
        self.cli("apply", pin, reject=True)

    def test_refuse_non_example_and_index_only_conflict(self):
        self.cli("preview", root=self.root.rename(self.base / "consumer"), reject=True)
        (self.base / "consumer").rename(self.root)
        conflict = self.put("AGENTS.override.md", b"conflict")
        self.git("add", "--", conflict.name)
        conflict.unlink()
        self.cli("preview", reject=True)

    def test_reject_inconsistent_pins_and_extra_managed_files(self):
        self.put(LOCK, self.lock(2))
        self.cli("preview", reject=True)
        self.put(LOCK, self.lock(1))
        self.put(MODULE, b"unreviewed\n")
        self.cli("preview", reject=True)
        self.put(MODULE, b"Read-only SQL.\n")
        self.put(".sdlc/staged", b"conflict")
        self.cli("preview", reject=True)

    def test_link_mode_and_missing_file(self):
        pin = self.preview()
        core = self.root / CORE
        core.chmod(0o600)
        self.cli("apply", pin, reject=True)
        core.chmod(0o644)
        sibling = self.base / "core"
        os.link(core, sibling)
        self.cli("apply", pin, reject=True)
        core.unlink()
        self.cli("apply", pin, reject=True)
        core.symlink_to(sibling)
        self.cli("apply", pin, reject=True)

    def test_contending_operator_stops(self):
        pin = self.preview()
        fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.cli("apply", pin, reject=True)
        finally:
            os.close(fd)

    def test_recheck_after_validation_before_lock(self):
        self.check.write_bytes(CHECK + b"""
if b"conflicts with a required check" in (here / ".sdlc/engineering.md").read_bytes():
    (here / "INV-43.md").write_bytes(b"external edit")
""")
        pin = self.preview()
        self.cli("apply", pin, reject=True, unchanged=False)
        self.assertEqual((self.root / "INV-43.md").read_bytes(), b"external edit")
        self.assertEqual((self.root / CORE).read_bytes(), NEW)
        self.assertEqual(snapshot(self.root)[LOCK], self.before[LOCK])
        self.cli("rollback", pin, reject=True)
