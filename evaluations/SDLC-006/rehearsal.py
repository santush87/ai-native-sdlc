"""SDLC-006 macOS rehearsal. Only the two reviewed stock-report pins, no CLI."""

import fcntl
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile


class Conflict(RuntimeError):
    """Preserve the current files for inspection."""


CORE = ".sdlc/engineering.md"
LOCK = ".sdlc/lock.json"
ENTRY = "12889411270a60aa740bb3e9069c6a37e3a26c9e0a9f37fc14ff310d22d62383"
REVISION = "c6d8b22c467b5641ebd1127adfc732da8d27559c"
SOURCE = "santora-tech/ai-native-sdlc"
EMPTY = (None, None)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(record):
    return (json.dumps(record, indent=2) + "\n").encode()


def pins():
    # The lock in the target cannot authorize either version.
    repo = Path(__file__).resolve().parents[2]
    expected = "7db39cbd7dfdfe2f2ddb0b441a5e9afec965a20c8ca3963baabab3fc69e096ff"
    core = (repo / "core/engineering.md").read_bytes()
    if digest(core) != expected:
        # Keep this historical rehearsal pinned when the working draft advances.
        try:
            core = subprocess.check_output(
                ["git", "--no-optional-locks", "--no-lazy-fetch", "cat-file", "blob",
                 f"{REVISION}:core/engineering.md"], cwd=repo,
            )
        except (OSError, subprocess.CalledProcessError) as exc:
            raise Conflict("SDLC-005 source pin unavailable locally") from exc
    if digest(core) != expected:
        raise Conflict("SDLC-005 source pin changed")
    old = dict(source=SOURCE, revision=REVISION, managed={CORE: digest(core)},
               project_owned={"AGENTS.md": ENTRY})
    variant = core + b"\n<!-- SDLC-006 local update rehearsal. No policy change. -->\n"
    manifest = dict(source=SOURCE, base_revision=REVISION, purpose="SDLC-006 local rehearsal only",
                    files=[dict(source="core/engineering.md", target=CORE, sha256=digest(variant))])
    new = dict(old, revision="sha256:" + digest(encode(manifest)), managed={CORE: digest(variant)},
               base_revision=REVISION, rehearsal="SDLC-006")
    return (core, encode(old)), (variant, encode(new))


A, B = pins()


def inventory(root):
    """Exact names, modes and hashes, including untracked files. Reject links."""
    if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid():
        raise Conflict("Unexpected root")
    result = {}
    pending = [root]
    while pending:
        for path in pending.pop().iterdir():
            info = path.lstat()
            if info.st_uid != os.getuid():
                raise Conflict("Unexpected owner")
            if stat.S_ISDIR(info.st_mode):
                pending.append(path)
                value = "dir"
            elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                value = digest(path.read_bytes())
            else:
                raise Conflict("Link or special file")
            result[str(path.relative_to(root))] = [stat.S_IMODE(info.st_mode), value]
    return result


class Rehearsal:
    def __init__(self, root, protected, old=A, new=B):
        # The operator supplies a separately saved, reviewed inventory, never a
        # fresh snapshot taken during recovery. EMPTY is for a disposable fixture.
        if (old, new) not in ((A, B), (B, A), (EMPTY, A)):
            raise Conflict("Unknown transition")
        if (protected.get("AGENTS.md", [None, None])[1] != ENTRY
                or protected.get(".sdlc", [None, None])[1] != "dir"
                or any(name.startswith(".sdlc/") for name in protected)):
            raise Conflict("Invalid project baseline")
        self.root = root
        self.protected = {k: list(v) for k, v in protected.items()}
        self.old, self.new = old, new

    def state(self, staged=None):
        actual = inventory(self.root)
        if staged:
            name, expected = staged
            if actual.pop(name, None) != [0o644, digest(expected)]:
                raise Conflict("Staged bytes changed")
        pair = (actual.pop(CORE, None), actual.pop(LOCK, None))
        if actual != self.protected:
            raise Conflict("Project inventory changed")
        for label, files in (("before", self.old), ("interrupted", (self.new[0], self.old[1])),
                             ("after", self.new)):
            if pair == tuple([0o644, digest(data)] if data is not None else None for data in files):
                return label
        raise Conflict("Unrecognized payload or lock")

    def _write(self, name, data, expected):
        path = self.root / name
        # Validation can change the directory. Recheck before even staging a file.
        if self.state() != expected:
            raise Conflict("Preimage changed")
        if data is None:
            # Only the payload of an explicitly reviewed empty -> A install.
            path.unlink()
            return
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            staged = Path(out.name)
            identity = os.fstat(out.fileno())
            try:
                out.write(data)
                out.flush()
                os.fchmod(out.fileno(), 0o644)
                os.fsync(out.fileno())
                if self.state((str(staged.relative_to(self.root)), data)) != expected:
                    raise Conflict("Preimage changed")
                if self.old == EMPTY:
                    os.link(staged, path)
                else:
                    os.replace(staged, path)
            finally:
                if staged.exists() and os.path.samestat(identity, staged.lstat()):
                    staged.unlink()

    def run(self, action, validate):
        fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise Conflict("Another rehearsal is active") from exc
            current = self.state()
            if action == "apply" and current == "after":
                return
            if action == "rollback" and current == "interrupted":
                self._write(CORE, self.old[0], current)
                if self.state() != "before":
                    raise Conflict("Restoration incomplete")
                return
            if action == "apply" and current == "before":
                self._write(CORE, self.new[0], current)
            elif action != "resume" or current != "interrupted":
                raise Conflict("Action does not match the reviewed transition")
            if self.state() != "interrupted" or validate() is not True:
                raise Conflict("Validation failed, lock unchanged")
            self._write(LOCK, self.new[1], "interrupted")
            if self.state() != "after":
                raise Conflict("Final verification failed")
        finally:
            os.close(fd)
