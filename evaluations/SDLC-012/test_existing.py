"""Black-box checks in disposable Git projects with project-owned instructions."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[2]
PROGRAM = SOURCE / "integration/existing.py"
ENTRY = "AGENTS.md"
MODULE = "queries/AGENTS.md"
CORE = ".sdlc/engineering.md"
LOCK = ".sdlc/lock.json"
ROOT = "# Warehouse rules\n\nKeep approvals local. Проверете отчета.\n".encode()
LOCAL = b"Keep SQL read-only and preserve the column order.\n"
PREFIX = (SOURCE / "adoption/AGENTS.md.example").read_bytes() + b"\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    result = {}
    for p in root.rglob("*"):
        st = p.lstat()
        data = os.readlink(p) if p.is_symlink() else p.read_bytes() if p.is_file() else None
        result[p.relative_to(root).as_posix()] = (st.st_ino, st.st_mtime_ns, st.st_mode, data)
    return result


class ExistingInstructions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="sdlc012-test-")
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base / "example project"
        self.root.mkdir()
        self.git("init", "--quiet", "--template=")
        self.entry = self.put(ENTRY, ROOT)
        self.module = self.put(MODULE, LOCAL)
        self.put("notes.txt", b"unrelated work\n")
        self.git("add", "--", ENTRY, "notes.txt")
        self.before = snapshot(self.root)

    def put(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        path.chmod(0o644)
        return path

    def git(self, *args, data=None):
        subprocess.run(["git", "--no-optional-locks", "-c", "core.whitespace=cr-at-eol", *args],
                       input=data, cwd=self.root, capture_output=True, check=True, umask=0o022)

    def check(self, phase, pin=None, *, reject=False, root=None, tool=PROGRAM):
        before = snapshot(self.base)
        args = [sys.executable, "-IB", str(tool), phase, str(root or self.root)]
        if pin is not None:
            args.extend(["--reviewed", pin])
        p = subprocess.run(args, cwd=self.base, capture_output=True)
        self.assertEqual(snapshot(self.base), before)
        if reject:
            self.assertNotEqual(p.returncode, 0)
            self.assertFalse(p.stdout)
            self.assertIn(b"Stop:", p.stderr)
        else:
            self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def inspect(self):
        report = json.loads(self.check("inspect"))
        self.assertEqual(report["entries"], {ENTRY: sha(self.entry.read_bytes()), MODULE: sha(LOCAL)})
        self.assertNotIn("Warehouse", str(report))
        self.assertRegex(report["fingerprint"], "^[a-f0-9]{64}$")
        return report["fingerprint"]

    def begin(self):
        pin = self.inspect()
        patch = self.check("preview", pin)
        self.assertEqual(patch, self.check("preview", pin))
        self.assertEqual(patch.count(b"diff --git "), 3)
        self.git("apply", "--check", "--whitespace=error", "-", data=patch)
        self.git("apply", "--whitespace=error", "--exclude=" + LOCK, "-", data=patch)
        self.check("pending", pin)
        return pin, patch

    def install(self):
        pin, patch = self.begin()
        self.git("apply", "--whitespace=error", "--include=" + LOCK, "-", data=patch)
        self.check("verify", pin)
        return pin, patch

    def test_existing_entry_keeps_the_fresh_preview_closed(self):
        self.check("preview", reject=True, tool=SOURCE / "adoption/preview.py")
        self.assertEqual(snapshot(self.root), self.before)

    def test_reviewed_round_trip(self):
        pin, patch = self.install()
        self.assertEqual(self.entry.read_bytes(), PREFIX + ROOT)
        self.assertEqual((self.root / CORE).read_bytes(), (SOURCE / "core/engineering.md").read_bytes())
        lock = json.loads((self.root / LOCK).read_bytes())
        self.assertEqual(lock["managed"], {CORE: sha((self.root / CORE).read_bytes())})
        self.assertEqual(lock["project_owned"], {ENTRY: sha(PREFIX + ROOT), MODULE: sha(LOCAL)})
        self.assertEqual(lock["manifest_sha256"], sha((SOURCE / "adoption/manifest.json").read_bytes()))
        self.assertEqual(lock["version"], "0.1.0-preview.2")
        self.assertEqual(lock["revision"], "sha256:" + lock["managed"][CORE])
        self.check("verify", pin)
        self.check("preview", pin, reject=True)
        self.check("pending", pin, reject=True)
        current = snapshot(self.root)
        for k, v in self.before.items():
            if k != ENTRY:
                self.assertEqual(current[k], v)
        self.git("apply", "--reverse", "--check", "-", data=patch)
        self.git("apply", "--reverse", "-", data=patch)
        self.assertEqual(self.inspect(), pin)
        self.assertEqual(self.entry.read_bytes(), ROOT)
        self.assertEqual(set(snapshot(self.root)), set(self.before))

    def test_no_module_and_no_terminal_newline(self):
        self.module.unlink()
        self.entry.write_bytes(b"Only local tests.")
        pin = json.loads(self.check("inspect"))["fingerprint"]
        patch = self.check("preview", pin)
        self.git("apply", "--exclude=" + LOCK, "-", data=patch)
        self.check("pending", pin)
        self.assertEqual(self.entry.read_bytes(), PREFIX + b"Only local tests.")
        self.git("apply", "--reverse", "--exclude=" + LOCK, "-", data=patch)
        self.assertEqual(self.entry.read_bytes(), b"Only local tests.")

    def test_crlf_is_preserved(self):
        original = ROOT.replace(b"\n", b"\r\n")
        self.entry.write_bytes(original)
        _, patch = self.install()
        self.assertEqual(self.entry.read_bytes(), PREFIX.replace(b"\n", b"\r\n") + original)
        self.git("apply", "--reverse", "-", data=patch)
        self.assertEqual(self.entry.read_bytes(), original)

    def test_interruption_preserves_later_work(self):
        pin, patch = self.begin()
        self.check("preview", pin, reject=True)
        self.check("verify", pin, reject=True)
        new = self.put("jobs/new.md", b"unrelated\n")
        self.check("pending", pin)
        self.git("apply", "--reverse", "--exclude=" + LOCK, "-", data=patch)
        self.assertEqual(self.entry.read_bytes(), ROOT)
        self.assertEqual(new.read_bytes(), b"unrelated\n")
        self.assertFalse((self.root / ".sdlc").exists())

    def test_missing_stale_or_cross_project_review(self):
        self.check("preview", reject=True)
        self.check("preview", "0" * 64, reject=True)
        pin = self.inspect()
        clone = self.base / "other"
        shutil.copytree(self.root, clone)
        self.check("preview", pin, root=clone, reject=True)
        for file in (self.entry, self.module):
            original = file.read_bytes()
            file.write_bytes(original + b"changed\n")
            self.check("preview", pin, reject=True)
            file.write_bytes(original)
        self.put("other/AGENTS.md", b"New constraints.\n")
        self.check("preview", pin, reject=True)

    def test_incompatible_entry_and_duplicate_reference(self):
        for body in (b"", b"\xff", b"bad\x00text", b"mixed\r\nlines\n", b"---\na: 1\n---\n",
                     PREFIX, b"Use .SDLC/engineering.md.", b"Apply $global-ai-sdlc first."):
            with self.subTest(body=body):
                self.entry.write_bytes(body)
                self.check("inspect", reject=True)
        self.entry.write_bytes(ROOT)
        self.module.write_bytes(PREFIX)
        self.check("inspect", reject=True)

    def test_shadowing_and_existing_configuration(self):
        for name in ("AGENTS.override.md", "sub/AGENTS.override.md", "sub/agents.MD",
                     ".sdlc/data", ".SDLC/lock.json", "CLAUDE.md", "sub/CLAUDE.local.md",
                     ".agents/skills/policy/SKILL.md", ".codex/config.toml", ".claude/rules/x.md"):
            with self.subTest(name=name):
                f = self.put(name, b"project policy\n")
                self.check("inspect", reject=True)
                f.unlink()
                while f.parent != self.root:
                    f.parent.rmdir()
                    f = f.parent

    def test_links_modes_and_missing_tracked_file(self):
        self.entry.chmod(0o755)
        self.check("inspect", reject=True)
        self.entry.chmod(0o644)
        os.link(self.entry, self.base / "other")
        self.check("inspect", reject=True)
        (self.base / "other").unlink()
        alias = self.base / "alias"
        alias.symlink_to(self.root)
        self.check("inspect", root=alias, reject=True)
        self.git("add", "--", MODULE)
        self.module.unlink()
        self.check("inspect", reject=True)
        self.module.symlink_to(self.entry)
        self.check("inspect", reject=True)

    def test_pending_and_installed_drift(self):
        pin, patch = self.begin()
        self.entry.write_bytes(self.entry.read_bytes() + b"new rules\n")
        self.check("pending", pin, reject=True)
        self.entry.write_bytes(PREFIX + ROOT)
        self.git("apply", "--include=" + LOCK, "-", data=patch)
        for name in (ENTRY, MODULE, CORE, LOCK):
            f = self.root / name
            original = f.read_bytes()
            f.write_bytes(original + b"\n")
            self.check("verify", pin, reject=True)
            f.write_bytes(original)
        self.put(".sdlc/extra", b"preserve\n")
        self.check("verify", pin, reject=True)

    def test_forged_receipt_does_not_replace_review(self):
        pin, _ = self.install()
        self.module.write_bytes(b"New instruction\n")
        f = self.root / LOCK
        lock = json.loads(f.read_bytes())
        lock["project_owned"][MODULE] = sha(self.module.read_bytes())
        f.write_text(json.dumps(lock, indent=2) + "\n")
        self.check("verify", pin, reject=True)

    def test_explicit_competing_references(self):
        for text in (b"Follow the $ai-sdlc lifecycle.\n",
                     b"Read .sdlc\\engineering.md first.\n"):
            with self.subTest(text=text):
                self.module.write_bytes(text)
                self.check("inspect", reject=True)

    def test_reject_terminal_controls_in_patch_context(self):
        self.entry.write_bytes(b"Local rules\x1b[2J\n")
        self.check("inspect", reject=True)

    def test_unicode_separators_round_trip(self):
        original = "Keep left\u2028and right.\n".encode()
        self.entry.write_bytes(original)
        _, patch = self.install()
        self.assertEqual(self.entry.read_bytes(), PREFIX + original)
        self.git("apply", "--reverse", "-", data=patch)
        self.assertEqual(self.entry.read_bytes(), original)

    def test_existing_untracked_guidance_in_ignored_module(self):
        self.put(".gitignore", b"queries/\n")
        pin = self.inspect()
        self.module.unlink()
        self.check("preview", pin, reject=True)

    def test_unrelated_index_and_working_changes_survive(self):
        self.put("notes.txt", b"local unstaged changes\n")
        previous = snapshot(self.root)
        _, patch = self.install()
        self.git("apply", "--reverse", "-", data=patch)
        after = snapshot(self.root)
        for k in ("notes.txt", ".git/index", MODULE):
            self.assertEqual(previous[k], after[k])

    def test_documented_reverse_under_private_umask(self):
        pin, patch = self.install()
        review = self.base / "review"
        review.mkdir()
        (review / "install.diff").write_bytes(patch)
        guide = (SOURCE / "integration/README.md").read_text()
        blocks = re.findall(r"```sh\n(.*?)```", guide, re.S)
        command, = [b for b in blocks if "apply --reverse --check" in b]
        env = dict(PATH=os.environ["PATH"], HOME=str(self.base), GIT_OPTIONAL_LOCKS="0",
                   project=str(self.root), review=str(review), pin=pin, tool=str(PROGRAM),
                   patch_sha=sha(patch))
        result = subprocess.run(["/bin/sh", "-ec", command], cwd=self.base, env=env,
                                capture_output=True, umask=0o077)
        self.assertEqual(self.entry.read_bytes(), ROOT)
        self.assertEqual(self.entry.stat().st_mode, self.before[ENTRY][2])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.inspect(), pin)

    def test_refuse_observed_root_truncation_before_preview(self):
        self.module.unlink()
        self.entry.write_bytes(("Ж" * 16300).encode())
        pin = json.loads(self.check("inspect"))["fingerprint"]
        self.check("preview", pin, reject=True)

    def test_per_module_budget_counts_ancestors_but_not_siblings(self):
        self.put("second/AGENTS.md", b"s" * 20000)
        self.module.write_bytes(b"m" * 20000)
        leaf = self.put("queries/deep/AGENTS.md", b"x" * (32768 - 20000 - len(PREFIX + ROOT)))
        pin = json.loads(self.check("inspect"))["fingerprint"]
        self.check("preview", pin)
        leaf.write_bytes(leaf.read_bytes() + b"x")
        pin = json.loads(self.check("inspect"))["fingerprint"]
        self.check("preview", pin, reject=True)
