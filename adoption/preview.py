"""Read-only checks for the local Codex preview. Output a patch only on a fresh target."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import unicodedata


KIT = Path(__file__).resolve().parents[1]
PIN = "8a153de33ec5c02fb57f9e22e9dfbfdf24949e87beb7fea17358c179fe9043d1"
ENTRY = "AGENTS.md"
CORE = ".sdlc/engineering.md"
LOCK = ".sdlc/lock.json"
RESERVED = {"agents.md", "agents.override.md", "claude.md", "claude.local.md",
            ".sdlc", ".codex", ".agents", ".claude", ".git"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def regular(path):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and info.st_uid == os.getuid() and path.resolve() == path,
            f"Expected an owned, unlinked regular file at {path}")
    return path.read_bytes()


def candidate():
    raw = regular(KIT / "adoption/manifest.json")
    require(digest(raw) == PIN, "Unexpected manifest")
    manifest = json.loads(raw)
    item, = manifest.pop("files")
    core = regular(KIT / item["source"])
    entry = regular(KIT / "adoption/AGENTS.md.example")
    require(digest(core) == item["sha256"], "Core differs from the preview")
    require(digest(entry) == manifest["project_owned"][ENTRY], "Entry example changed")
    lock = dict(manifest, manifest_sha256=PIN, managed={CORE: digest(core)})
    return {CORE: core, ENTRY: entry, LOCK: (json.dumps(lock, indent=2) + "\n").encode()}


def reserved(name):
    return unicodedata.normalize("NFC", name.casefold()) in RESERVED


def check_target(root, phase, files):
    require(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid(),
            "Use the physical, owner-controlled checkout path")
    require(not root.is_relative_to(KIT) and not KIT.is_relative_to(root),
            "Keep the framework checkout separate from the adopting project")
    git = root / ".git"
    require(not git.is_symlink() and git.is_dir() and git.stat().st_uid == os.getuid(),
            "Use an ordinary Git root with its own .git directory")
    require(not any(k in os.environ for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")),
            "Use the checkout's own Git environment")

    expected = set() if phase == "preview" else {".sdlc", CORE, ENTRY}
    if phase == "verify":
        expected.add(LOCK)

    # A missing worktree file can still belong to the project in the index.
    tracked = subprocess.check_output(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "--git-dir=.git",
         "ls-files", "-z"],
        cwd=root,
    )
    for name in os.fsdecode(tracked).split("\0"):
        if any(reserved(part) for part in name.split("/")):
            require(phase == "verify" and name in files, f"Reserved path in index: {name!r}")

    seen = set()
    todo = [root]
    while todo:
        for path in todo.pop().iterdir():
            if path == git:
                continue
            name = path.relative_to(root).as_posix()
            require(name != "adoption/manifest.json", "Check for a framework source checkout")
            info = path.lstat()
            directory = stat.S_ISDIR(info.st_mode)
            require(info.st_uid == os.getuid() and (directory or stat.S_ISREG(info.st_mode)),
                    f"Inspect link, special file or ownership at {name!r}")
            if reserved(path.name) or path.parent == root / ".sdlc":
                require(name in expected, f"Conflicting path: {name!r}")
                require(directory == (name == ".sdlc"), f"Wrong type: {name!r}")
                mode = 0o755 if directory else 0o644
                require(stat.S_IMODE(info.st_mode) == mode, f"Unexpected mode: {name!r}")
                if not directory:
                    require(regular(path) == files[name], f"Changed file: {name!r}")
                seen.add(name)
            if directory:
                todo.append(path)
    require(seen == expected, f"Missing: {sorted(expected - seen)}")


def additions(files):
    for name, data in files.items():
        lines = data.decode("utf-8").splitlines(keepends=True)
        yield (f"diff --git a/{name} b/{name}\nnew file mode 100644\n"
               f"--- /dev/null\n+++ b/{name}\n@@ -0,0 +1,{len(lines)} @@\n")
        yield from ("+" + line for line in lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("preview", "pending", "verify"))
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    try:
        files = candidate()
        check_target(args.checkout.absolute(), args.phase, files)
        if args.phase == "preview":
            sys.stdout.buffer.write("".join(additions(files)).encode())
        else:
            print(f"{args.phase}: expected paths and bytes verified")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Stop: {error}")


if __name__ == "__main__":
    main()
