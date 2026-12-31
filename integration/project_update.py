"""Controlled pilot for an existing installation. No project discovery or automatic adoption."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "evaluations"))
import update  # noqa: E402
from update import digest, regular, require  # noqa: E402

BUSY = ("index.lock", "HEAD.lock", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
        "rebase-merge", "rebase-apply", "sequencer", "BISECT_START", "commondir")


def separate(first, second):
    return not first.is_relative_to(second) and not second.is_relative_to(first)


def git(root, *args):
    return subprocess.check_output(
        ["git", "--no-optional-locks", "--no-lazy-fetch", "-c", "core.fsmonitor=false", *args],
        cwd=root, stderr=subprocess.DEVNULL, timeout=15)


class Operator:
    def __init__(self, args):
        self.root = args.checkout
        self.work = args.check.parent
        self.approval = args.approval
        self.consumed = None
        self.kits = (args.from_kit, args.to_kit)

    def context(self):
        root, work = self.root, self.work
        require(root.resolve(strict=True) == root and separate(root, SOURCE)
                and root.stat().st_uid == os.getuid(), "Use a separate physical project root")
        info = work.lstat()
        require(work.resolve(strict=True) == work and stat.S_ISDIR(info.st_mode)
                and stat.S_IMODE(info.st_mode) == 0o700 and info.st_uid == os.getuid()
                and separate(work, root) and separate(work, SOURCE)
                and all(separate(work, Path(path)) for path, _ in self.kits),
                "Use a private 0700 operator directory outside the project, tools and kits")
        require(info.st_dev == (root / ".sdlc").lstat().st_dev, "Staging must use the same filesystem")
        admin = root / ".git"
        require(not admin.is_symlink() and admin.is_dir() and admin.stat().st_uid == os.getuid(),
                "Expected an ordinary Git checkout")
        require(not any(os.path.lexists(admin / name) for name in BUSY), "Git operation or worktree detected")
        require(git(root, "rev-parse", "--show-toplevel") == os.fsencode(root) + b"\n"
                and not git(root, "ls-files", "--unmerged", "-z"), "Conflicted or redirected checkout")
        head = git(root, "rev-parse", "--verify", "HEAD^{commit}").decode().strip()
        tools = [digest(regular(SOURCE / path)) for path in
                 ("integration/project_update.py", "evaluations/update.py",
                  "integration/existing.py", "adoption/preview.py")]
        if self.consumed:
            approval, receipt, data = self.consumed
            require(self.record() == approval and regular(receipt) == data,
                    "Decision or receipt changed. Inspect the installation.")
        return ["controlled-project", info.st_dev, info.st_ino, head, tools]

    def record(self):
        path = self.approval
        require(path and path.parent == self.work and path.suffix == ".json"
                and stat.S_IMODE(path.lstat().st_mode) == 0o600,
                "Supply a private 0600 decision file alongside the check")
        return regular(path)

    def consume(self, action, pin):
        # The operator authenticates the decision out of band. Never trust a project file.
        original = self.record()
        record = json.loads(original, object_pairs_hook=update.unique_fields)
        require(isinstance(record, dict), "Invalid decision record")
        ref = record.get("decision")
        require(isinstance(ref, str) and ref.strip() and ref == ref.strip()
                and record == dict(project=str(self.root), action=action, reviewed=pin, decision=ref),
                "Decision must identify this checkout, action and reviewed input")
        receipt = self.work / ("used-" + digest(ref.encode()) + ".json")
        data = (json.dumps(dict(action=action, reviewed=pin, approval_sha256=digest(original))) + "\n").encode()
        # Claim before validation. Failures and interruptions deliberately spend the decision.
        try:
            fd = os.open(receipt, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as error:
            raise ValueError("Decision already used. Check status and obtain a fresh decision.") from error
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        self.consumed = original, receipt, data
        self.context()


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("action", choices=("preview", "status", "apply", "rollback", "resume"))
    parser.add_argument("checkout", type=Path)
    for option in ("--from-kit", "--to-kit"):
        parser.add_argument(option, action="append", default=[], nargs=2, metavar=("DIRECTORY", "SHA256"))
    parser.add_argument("--check", type=Path, action="append", required=True)
    parser.add_argument("--reviewed", action="append")
    parser.add_argument("--approval", type=Path, action="append", help="External owner decision for one action")
    args = parser.parse_args()
    require(args.from_kit and args.to_kit, "Supply one source and one destination kit")
    for name in ("from_kit", "to_kit", "check", "reviewed", "approval"):
        values = getattr(args, name)
        if values:
            require(len(values) == 1, f"Repeated option --{name.replace('_', '-')}")
            setattr(args, name, values[0])
    require(args.check.suffix == ".py", "Supply the trusted Python check")
    require(not any(key in os.environ for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                                 "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY")),
            "Use the checkout's own Git environment")
    # Keep these restrictions local to this process and its read-only Git children.
    for key in list(os.environ):
        if key.startswith("GIT_"):
            del os.environ[key]
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                      GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")
    control = Operator(args)
    fd = os.open(args.checkout, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        update.operate(args.checkout, args.check, args.action, args.reviewed, control.kits, control)
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, SyntaxError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Stop: {error}")
