"""Offline checks for the two stock-report pins. All writes stay in temporary fixtures."""

import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest

from rehearsal import A, B, EMPTY, Conflict, Rehearsal, inventory


ENTRY = (b"Read and apply the [engineering core](.sdlc/engineering.md) before working "
         b"in this example. See [README.md](README.md) for local checks.\n")


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="sdlc006-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.entry = self.root / "AGENTS.md"
        self.entry.write_bytes(ENTRY)
        self.note = self.root / "local.txt"
        self.note.write_text("untracked\n")
        self.folder = self.root / ".sdlc"
        self.folder.mkdir()
        self.core = self.folder / "engineering.md"
        self.lock = self.folder / "lock.json"
        self.protected = inventory(self.root)
        self.job = Rehearsal(self.root, self.protected)
        self.put(A)

    def put(self, pair):
        for path, data in zip((self.core, self.lock), pair):
            path.write_bytes(data)
            path.chmod(0o644)

    def view(self):
        return {p.relative_to(self.root): (p.lstat().st_ino, p.lstat().st_mtime_ns,
                                          p.read_bytes() if p.is_file() else None)
                for p in self.root.rglob("*")}

    def reject(self, action="apply"):
        before = self.view()
        with self.assertRaises(Conflict):
            self.job.run(action, lambda: True)
        self.assertEqual(self.view(), before)

    def test_pins_match_reviewed_digests(self):
        for pair, expected in (
            (A, "ff50f7bd38757adaef2baaecc44b4985682d27bb79f07b52efb799faa0cde86d"),
            (B, "f76459a2ccddc77a21f7a1f816421a1f57ccc1172409bb9f2f2eafb0dd5f9903"),
        ):
            core, lock = pair
            self.assertEqual(hashlib.sha256(lock).hexdigest(), expected)
            self.assertEqual(json.loads(lock)["managed"],
                             {".sdlc/engineering.md": hashlib.sha256(core).hexdigest()})

    def test_apply_check_before_lock_repeat_and_reverse(self):
        before = self.view()
        self.assertEqual(self.job.state(), "before")
        self.assertEqual(self.view(), before)
        seen = []

        def check():
            seen.append((self.core.read_bytes(), self.lock.read_bytes()))
            return True

        self.job.run("apply", check)
        self.assertEqual(seen, [(B[0], A[1])])
        self.assertEqual((self.core.read_bytes(), self.lock.read_bytes()), B)
        after = self.view()
        self.job.run("apply", self.fail)
        self.assertEqual(self.view(), after)
        self.reject("rollback")
        Rehearsal(self.root, self.protected, B, A).run("apply", lambda: True)
        self.assertEqual((self.core.read_bytes(), self.lock.read_bytes()), A)
        for name in ("local.txt", "AGENTS.md"):
            self.assertEqual(self.view()[Path(name)], before[Path(name)])

    def test_interrupted_requires_explicit_choice(self):
        self.core.write_bytes(B[0])
        self.assertEqual(self.job.state(), "interrupted")
        self.reject()
        self.job.run("resume", lambda: True)
        self.assertEqual((self.core.read_bytes(), self.lock.read_bytes()), B)

    def test_failed_validation_rollback_only_payload(self):
        stamp = self.lock.stat()
        with self.assertRaises(Conflict):
            self.job.run("apply", lambda: False)
        self.assertEqual(self.job.state(), "interrupted")
        self.job.run("rollback", self.fail)
        self.assertEqual((self.core.read_bytes(), self.lock.read_bytes()), A)
        self.assertEqual(self.lock.stat().st_ino, stamp.st_ino)
        self.assertEqual(self.lock.stat().st_mtime_ns, stamp.st_mtime_ns)

    def test_install_restore_absence_or_finish(self):
        self.core.unlink()
        self.lock.unlink()
        job = Rehearsal(self.root, self.protected, EMPTY, A)
        for choice in ("rollback", "resume"):
            with self.assertRaises(InterruptedError):
                job.run("apply", lambda: self.interrupt())
            self.assertEqual(self.core.read_bytes(), A[0])
            self.assertFalse(self.lock.exists())
            job.run(choice, lambda: True)
            if choice == "rollback":
                self.assertEqual(inventory(self.root), self.protected)
            else:
                self.assertEqual((self.core.read_bytes(), self.lock.read_bytes()), A)

    @staticmethod
    def interrupt():
        raise InterruptedError

    def test_unknown_pair_and_inconsistent_lock(self):
        forged = json.loads(A[1])
        forged["managed"][".sdlc/engineering.md"] = hashlib.sha256(b"edited").hexdigest()
        for pair in ((b"edited", A[1]), (A[0], b"{"), (A[0], B[1]),
                     (b"edited", json.dumps(forged).encode())):
            self.put(pair)
            for action in ("apply", "resume", "rollback"):
                self.reject(action)
        self.lock.unlink()
        self.reject()

    def test_drift_during_validation_blocks_commit_and_rollback(self):
        def changed():
            self.core.write_bytes(b"keep me")
            return True

        with self.assertRaises(Conflict):
            self.job.run("apply", changed)
        self.assertEqual(self.core.read_bytes(), b"keep me")
        self.assertEqual(self.lock.read_bytes(), A[1])
        self.reject("rollback")
        self.reject("resume")

    def test_protected_files_and_unexpected_paths(self):
        self.entry.write_bytes(b"local change")
        self.reject()
        self.entry.write_bytes(ENTRY)
        for name in ("AGENTS.override.md", ".sdlc/extra", ".sdlc/.leftover"):
            p = self.root / name
            p.touch()
            self.reject()
            p.unlink()
        self.core.rename(self.folder / "Engineering.md")
        self.reject()

    def test_links_and_modes(self):
        self.core.chmod(0o600)
        self.reject()
        self.core.unlink()
        self.core.symlink_to(self.note)
        self.reject()
        self.core.unlink()
        os.link(self.note, self.core)
        self.reject()
        self.core.unlink()
        self.put(A)
        moved = self.root / "original"
        self.folder.rename(moved)
        self.folder.symlink_to(moved, target_is_directory=True)
        self.reject()

    def test_exclusive_writer(self):
        def check():
            self.reject("resume")
            return True

        self.job.run("apply", check)
        self.assertEqual(self.job.state(), "after")

    def test_validation_redirect_cannot_stage_outside_managed_directory(self):
        other = self.root / "other"
        moved = self.root / "original"

        def redirect():
            self.folder.rename(moved)
            other.mkdir()
            os.utime(other, ns=(1_000_000_000, 1_000_000_000))
            self.folder.symlink_to(other, target_is_directory=True)
            return True

        with self.assertRaises(Conflict):
            self.job.run("apply", redirect)
        self.assertEqual(other.stat().st_mtime_ns, 1_000_000_000)
        self.assertEqual(list(other.iterdir()), [])
        self.assertEqual((moved / "lock.json").read_bytes(), A[1])
