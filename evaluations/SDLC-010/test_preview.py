"""Black-box checks on disposable single-owner Git projects. No models or remotes."""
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
CORE = ".sdlc/engineering.md"
LOCK = ".sdlc/lock.json"
ENTRY = "AGENTS.md"
PIN = "f3c35742dad44c62d62aa1548bcd3ddda35b5bd2f890adcf3ce3539ee781fdb0"


def view(root):
    result = {}
    for p in root.rglob("*"):
        st = p.lstat()
        content = os.readlink(p) if p.is_symlink() else p.read_bytes() if p.is_file() else None
        result[p.relative_to(root)] = (st.st_ino, st.st_mode, st.st_mtime_ns, content)
    return result


class PreviewTests(unittest.TestCase):
    def setUp(self):
        scope = tempfile.TemporaryDirectory(prefix="sdlc010-test-")
        self.addCleanup(scope.cleanup)
        self.base = Path(scope.name).resolve()
        self.target = self.base / "project with spaces"
        self.target.mkdir()
        self.kit = SOURCE
        self.git("init", "--quiet", "--template=")
        (self.target / "README.md").write_text("Local project\n")
        self.original = view(self.target)

    def git(self, *args, data=None):
        return subprocess.run(["git", "--no-optional-locks", *args], input=data, check=True,
                              cwd=self.target, capture_output=True, umask=0o022)

    def run_check(self, phase, ok=True, target=None):
        program = self.kit / "adoption/preview.py"
        self.assertTrue(program.is_file(), "Missing reusable read-only preview")
        before = view(self.base)
        r = subprocess.run([sys.executable, "-IB", str(program), phase, str(target or self.target)],
                           cwd=self.base, capture_output=True)
        self.assertEqual(view(self.base), before)
        self.assertEqual(r.returncode, 0 if ok else 1, r.stderr)
        if not ok:
            self.assertEqual(r.stdout, b"")
            self.assertIn(b"Stop:", r.stderr)
        return r.stdout

    def begin(self):
        patch = self.run_check("preview")
        self.assertEqual(patch, self.run_check("preview"))
        self.git("apply", "--check", "--whitespace=error", "-", data=patch)
        self.git("apply", "--exclude=" + LOCK, "-", data=patch)
        self.assertFalse((self.target / LOCK).exists())
        self.run_check("pending")
        return patch

    def install(self):
        patch = self.begin()
        self.git("apply", "--include=" + LOCK, "-", data=patch)
        self.run_check("verify")
        return patch

    def test_exact_pin_lock_repeat_check_and_reviewed_reverse(self):
        patch = self.install()
        self.run_check("verify")
        self.run_check("preview", False)
        new = set(view(self.target)) - set(self.original)
        self.assertEqual(new, {Path(n) for n in (ENTRY, ".sdlc", CORE, LOCK)})
        self.assertEqual(hashlib.sha256((self.target / CORE).read_bytes()).hexdigest(), PIN)
        entry = (self.target / ENTRY).read_bytes()
        self.assertIn(b"(.sdlc/engineering.md)", entry)
        self.assertLess(len(entry), 512)
        manifest = (SOURCE / "adoption/manifest.json").read_bytes()
        self.assertEqual(json.loads((self.target / LOCK).read_bytes()), {
            "source": "santush87/ai-native-sdlc", "version": "0.1.0-preview.2",
            "revision": "sha256:" + PIN,
            "manifest_sha256": hashlib.sha256(manifest).hexdigest(),
            "managed": {CORE: PIN}, "project_owned": {ENTRY: hashlib.sha256(entry).hexdigest()},
        })
        self.git("apply", "--reverse", "-", data=patch)
        self.assertEqual(view(self.target), self.original)

    def test_exact_package_inventory_and_checksums(self):
        names = ("adoption/AGENTS.md.example", "adoption/README.md", "adoption/manifest.json",
                 "adoption/preview.py", "core/engineering.md")
        checksums = "".join(
            f"{hashlib.sha256((SOURCE / name).read_bytes()).hexdigest()}  {name}\n"
            for name in names
        )
        self.assertEqual((SOURCE / "adoption/SHA256SUMS").read_bytes(), checksums.encode())
        entry = (SOURCE / "adoption/AGENTS.md.example").read_bytes()
        self.assertEqual(hashlib.sha256(entry).hexdigest(),
                         "eec0fe55ea88a6fab8b7bc95a10f0a423edcc8e348427f31f7eee0c13474aabb")
        self.assertIn(b"0.1.0-preview.2", (SOURCE / "adoption/README.md").read_bytes())

    def test_previous_lock_cannot_certify_the_new_core(self):
        self.install()
        lock = self.target / LOCK
        previous = json.loads(lock.read_bytes())
        previous.update(version="0.1.0-preview.1",
                        revision="0ac2ec08c3511711ec250c44ec87339ad36b5438",
                        manifest_sha256="57f05ebd6779c67a08048ee6dcb6cd52bbc0bec772633e4dc53b57ed80ef5a62")
        previous["managed"][CORE] = "35534f364b695900333c12bfac8e7bb78d2634da02058ec82ce6d35614bfd49b"
        lock.write_text(json.dumps(previous, indent=2) + "\n")
        self.run_check("verify", False)

    def test_interruption_preserves_project_addition(self):
        patch = self.begin()
        note = self.target / "task.md"
        note.write_text("continued work\n")
        self.run_check("verify", False)
        self.run_check("preview", False)
        self.git("apply", "--reverse", "--exclude=" + LOCK, "-", data=patch)
        self.assertEqual(note.read_text(), "continued work\n")
        self.assertEqual({k:v for k,v in view(self.target).items() if k != Path("task.md")},
                         self.original)

    def test_existing_entry_override_case_and_occupied_directory(self):
        for name in (ENTRY, "agents.MD", "CLAUDE.md", "sub/AGENTS.override.md",
                     ".SDLC/other", ".sdlc/engineering.md", ".codex/config.toml"):
            with self.subTest(name=name):
                p = self.target / name
                p.parent.mkdir(exist_ok=True)
                p.write_text("project owned\n")
                self.run_check("preview", False)
                p.unlink()
                if p.parent != self.target:
                    p.parent.rmdir()

    def test_tracked_but_missing_entry(self):
        p = self.target / ENTRY
        p.write_text("prior instructions\n")
        self.git("add", "--", ENTRY)
        p.unlink()
        self.run_check("preview", False)

    def test_redirected_target_and_managed_directory(self):
        alias = self.base / "alias"
        alias.symlink_to(self.target)
        self.run_check("preview", False, alias)
        self.install()
        (self.target / ".sdlc").rename(self.base / "outside")
        (self.target / ".sdlc").symlink_to(self.base / "outside")
        self.run_check("verify", False)

    def test_project_entry_and_extra_file_drift(self):
        self.install()
        extra = self.target / ".sdlc/unknown"
        extra.touch()
        self.run_check("verify", False)
        extra.unlink()
        (self.target / ENTRY).write_text("new project instructions\n")
        self.run_check("verify", False)

    def test_modified_core_with_matching_forged_lock(self):
        self.install()
        lock = self.target / LOCK
        data = json.loads(lock.read_bytes())
        (self.target / CORE).write_bytes(b"edited")
        data["managed"][CORE] = hashlib.sha256(b"edited").hexdigest()
        lock.write_text(json.dumps(data, indent=2) + "\n")
        self.run_check("verify", False)

    def test_lock_drift_and_hard_link(self):
        self.install()
        lock = self.target / LOCK
        os.link(lock, self.base / "copy")
        self.run_check("verify", False)
        (self.base / "copy").unlink()
        lock.write_bytes(b"{}\n")
        self.run_check("verify", False)

    def test_source_or_manifest_drift(self):
        self.kit = self.base / "kit"
        shutil.copytree(SOURCE / "adoption", self.kit / "adoption")
        (self.kit / "core").mkdir()
        core = self.kit / "core/engineering.md"
        shutil.copyfile(SOURCE / "core/engineering.md", core)
        self.run_check("preview")
        for p in (core, self.kit / "adoption/AGENTS.md.example", self.kit / "adoption/manifest.json"):
            with self.subTest(path=p.name):
                original = p.read_bytes()
                p.write_bytes(original + b" ")
                self.run_check("preview", False)
                p.write_bytes(original)

    def test_executable_entry_or_writable_policy_directory(self):
        self.install()
        entry = self.target / ENTRY
        entry.chmod(0o755)
        self.run_check("verify", False)
        entry.chmod(0o644)
        (self.target / ".sdlc").chmod(0o777)
        self.run_check("verify", False)

    def test_refuse_framework_as_target(self):
        self.kit = self.target
        shutil.copytree(SOURCE / "adoption", self.kit / "adoption")
        (self.kit / "core").mkdir()
        shutil.copyfile(SOURCE / "core/engineering.md", self.kit / "core/engineering.md")
        self.run_check("preview", False)

    def test_pending_requires_both_files_and_no_lock(self):
        patch = self.begin()
        self.git("apply", "--include=" + LOCK, "-", data=patch)
        self.run_check("pending", False)
        (self.target / LOCK).unlink()
        (self.target / ENTRY).unlink()
        self.run_check("pending", False)
