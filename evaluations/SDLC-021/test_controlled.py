"""Controlled updater contract. Only disposable local Git fixtures and synthetic decisions."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[2]
TOOL = SOURCE / "integration/project_update.py"
EXAMPLE = SOURCE / "evaluations/update.py"
sys.path.insert(0, str(SOURCE / "evaluations/SDLC-020"))
from test_versions import CORE, ENTRY, LOCK, NEW, OLD, encode, expected, fixture, inventory, put  # noqa: E402


def git(root, *args):
    env = {"PATH": os.environ["PATH"], "HOME": str(root.parent), "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_CONFIG_GLOBAL": os.devnull, "GIT_OPTIONAL_LOCKS": "0"}
    return subprocess.check_output(["git", "-c", "core.hooksPath=/dev/null", "-c", "user.name=Fixture",
                                    "-c", "user.email=fixture@example.invalid", *args], cwd=root, env=env)


def decision(path, root, action, pin, ref):
    put(path, encode(dict(project=str(root), action=action, reviewed=pin, decision=ref)))
    path.chmod(0o600)
    return path


def initialize(root):
    root.mkdir(parents=True)
    git(root, "init", "--quiet", "--template=")


def commit_example(root):
    # The only commit is inside this test's newly initialized, remote-free repository.
    git(root, "add", "--", ".")
    git(root, "commit", "--quiet", "--no-gpg-sign", "-m", "Disposable test input")


class Controlled(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="controlled-test-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base / "workspace" / "cards"
        initialize(self.root)
        self.ops = self.base / "private"
        self.ops.mkdir(mode=0o700)
        self.check = self.ops / "check.py"
        self.start = fixture(self.base / "a", "1.0.0", OLD)
        self.end = fixture(self.base / "b", "1.1.0", NEW)
        put(self.root / "AGENTS.md", ENTRY + b"\nPreserve cards.\n")
        put(self.root / "ui/AGENTS.md", b"Keep labels.\n")
        put(self.root / CORE, OLD)
        (self.root / ".sdlc").chmod(0o755)
        put(self.root / LOCK, expected(self.base / "a", self.root))
        put(self.root / ".gitignore", b"scratch/\n")
        put(self.root / "cards.txt", b"red\nblue\n")
        commit_example(self.root)
        put(self.root / "notes", b"staged")
        git(self.root, "add", "--", "notes")
        put(self.root / "notes", b"unstaged")
        put(self.root / "task.md", b"untracked")
        put(self.root / "scratch/data", b"ignored")
        put(self.check, b"""import os
from pathlib import Path
ops = Path(os.environ["TMPDIR"])
assert Path("cards.txt").read_text().splitlines() == ["red", "blue"]
assert not (ops / "cards.txt").exists()
if (ops / "reject").exists() and Path(".sdlc/engineering.md").read_bytes() == b"# Fixture B\\n":
    raise SystemExit(7)
""")

    def approval(self, pin, action="apply", ref="synthetic-1"):
        return decision(self.ops / (ref + ".json"), self.root, action, pin, ref)

    def cli(self, action, pin=None, grant=None, *, reject=False, changes=(), consume=False,
            tool=TOOL, check=None, kits=True, target=None, extra=()):
        cmd = [sys.executable, "-IB", str(tool), action, str(target or self.root), *extra,
               "--check", str(check or self.check)]
        if kits:
            cmd.extend(["--from-kit", *self.start, "--to-kit", *self.end])
        if pin:
            cmd.extend(["--reviewed", pin])
        if grant:
            cmd.extend(["--approval", str(grant)])
        before = inventory(self.base)
        result = subprocess.run(cmd, cwd=self.base, capture_output=True, timeout=20)
        after = inventory(self.base)
        created = after.keys() - before.keys()
        if consume:
            self.assertEqual(len(created), 1)
            receipt = self.base / next(iter(created))
            self.assertEqual(receipt.parent, self.ops)
            self.assertEqual(receipt.stat().st_mode & 0o777, 0o600)
            self.assertEqual(json.loads(receipt.read_bytes())["action"], action)
        else:
            self.assertFalse(created)
        self.assertFalse(before.keys() - after.keys())
        different = {k for k in before if before[k] != after[k]}
        if consume:
            different.discard("private")
        if changes:
            different.discard("workspace/cards/.sdlc")
        self.assertEqual(different, {"workspace/cards/" + k for k in changes}, result.stderr)
        if reject:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Stop:", result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.decode().strip()

    def preview(self):
        rows = self.cli("preview").splitlines()
        self.assertRegex(rows[0], "^review: [0-9a-f]{64}$")
        self.assertEqual([x for x in rows if x.startswith("+++ ")], ["+++ b/" + CORE, "+++ b/" + LOCK])
        return rows[0].split()[1]

    def test_read_only_and_no_grant_never_run_validator(self):
        put(self.check, b'from pathlib import Path\nPath("ran").touch()\n')
        pin = self.preview()
        self.assertEqual(self.cli("status", pin), "before")
        self.cli("apply", pin, reject=True)
        self.cli("apply", pin, self.approval(pin, "resume"), reject=True)
        self.cli("preview", tool=EXAMPLE, reject=True)
        self.cli("preview", kits=False, reject=True)

    def test_apply_and_retry_preserve_project(self):
        pin = self.preview()
        grant = self.approval(pin)
        self.cli("apply", pin, grant, changes=(CORE, LOCK), consume=True)
        self.assertEqual((self.root / CORE).read_bytes(), NEW)
        self.assertEqual((self.root / LOCK).read_bytes(), expected(self.base / "b", self.root))
        self.assertEqual(self.cli("status", pin), "after")
        self.assertEqual(self.cli("apply", pin, grant), "after")
        self.cli("rollback", pin, grant, reject=True)

    def test_mismatched_and_unsafe_records(self):
        pin = self.preview()
        grant = self.approval(pin)
        original = json.loads(grant.read_bytes())
        for bad in (dict(project=str(self.base)), dict(reviewed="0" * 64), dict(decision=" "),
                    dict(action="rollback"), dict(extra=True)):
            grant.write_bytes(encode({**original, **bad}))
            self.cli("apply", pin, grant, reject=True)
        grant.write_bytes(encode(original))
        grant.chmod(0o644)
        self.cli("apply", pin, grant, reject=True)
        grant.chmod(0o600)
        alias = self.ops / "alias.json"
        alias.symlink_to(grant)
        self.cli("apply", pin, alias, reject=True)
        other = self.base / "outside.json"
        shutil.copy(grant, other)
        self.cli("apply", pin, other, reject=True)

    def test_rollback_cannot_replay_approval(self):
        pin = self.preview()
        grant = self.approval(pin)
        (self.ops / "reject").touch()
        self.cli("apply", pin, grant, changes=(CORE,), consume=True, reject=True)
        self.assertEqual(self.cli("status", pin), "interrupted")
        self.cli("rollback", pin, grant, reject=True)
        self.cli("rollback", pin, self.approval(pin, "rollback", "synthetic-2"),
                 changes=(CORE,), consume=True)
        self.assertEqual((self.root / CORE).read_bytes(), OLD)
        copy = self.ops / "copy.json"
        shutil.copy(grant, copy)
        self.cli("apply", pin, grant, reject=True)
        self.cli("apply", pin, copy, reject=True)

    def test_resume_needs_a_fresh_decision_after_failure(self):
        pin = self.preview()
        (self.ops / "reject").touch()
        self.cli("apply", pin, self.approval(pin), changes=(CORE,), consume=True, reject=True)
        self.cli("resume", pin, reject=True)
        retry = self.approval(pin, "resume", "synthetic-2")
        self.cli("resume", pin, retry, consume=True, reject=True)
        (self.ops / "reject").unlink()
        self.cli("resume", pin, retry, reject=True)
        self.cli("resume", pin, self.approval(pin, "resume", "synthetic-3"), changes=(LOCK,), consume=True)
        self.assertEqual(self.cli("status", pin), "after")

    def test_preflight_refuses_unsafe_locations_and_busy_git(self):
        self.ops.chmod(0o755)
        self.cli("preview", reject=True)
        self.ops.chmod(0o700)
        alias = self.base / "alias"
        alias.symlink_to(self.root)
        self.cli("preview", target=alias, reject=True)
        local = self.root / "private/check.py"
        put(local, self.check.read_bytes())
        local.parent.chmod(0o700)
        self.cli("preview", check=local, reject=True)
        for marker in ("index.lock", "MERGE_HEAD", "rebase-merge"):
            path = self.root / ".git" / marker
            path.touch()
            self.cli("preview", reject=True)
            path.unlink()

    def test_drift_after_review_preserves_inputs_and_decision(self):
        pin = self.preview()
        grant = self.approval(pin)
        put(self.root / "scratch/data", b"changed")
        self.cli("apply", pin, grant, reject=True)

    def test_validation_cannot_commit_a_changed_project(self):
        put(self.check, b'from pathlib import Path\nraise SystemExit(5)\n')
        pin = self.preview()
        grant = self.approval(pin)
        self.cli("apply", pin, grant, consume=True, reject=True)
        self.assertEqual(self.cli("status", pin), "before")
        self.cli("apply", pin, grant, reject=True)

    def test_conflicting_controls_do_not_silently_select_the_last_value(self):
        pin = self.preview()
        grant = self.approval(pin)
        for option, value in (("--approval", self.ops / "missing.json"),
                              ("--reviewed", "0" * 64), ("--check", self.ops / "other.py")):
            self.cli("apply", pin, grant, reject=True, extra=(option, value))

    def test_decision_changed_during_validation_stops_before_replacement(self):
        put(self.check, b"""import os
from pathlib import Path
(Path(os.environ["TMPDIR"]) / "synthetic-1.json").write_text("{}")
""")
        pin = self.preview()
        grant = self.approval(pin)
        before = inventory(self.root)
        result = subprocess.run([sys.executable, "-IB", TOOL, "apply", self.root, "--check", self.check,
                                 "--from-kit", *self.start, "--to-kit", *self.end,
                                 "--reviewed", pin, "--approval", grant],
                                cwd=self.base, capture_output=True, timeout=20)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"Decision or receipt changed", result.stderr)
        self.assertEqual(inventory(self.root), before)
        self.assertEqual(grant.read_bytes(), b"{}")
        self.cli("apply", pin, self.approval(pin), reject=True)
