"""Read-only companion to the pinned preview for reviewed project-owned entries."""

import argparse
import difflib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import unicodedata

# Reuse the accepted candidate, lock fields and path rules without changing its CLI.
SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "adoption"))
import preview as kit  # noqa: E402


def indexed_paths(root, phase):
    command = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
               "--git-dir=.git", "ls-files", "--stage", "-z"]
    indexed = set()
    for line in subprocess.check_output(command, cwd=root).split(b"\0"):
        if not line:
            continue
        metadata, raw_name = line.split(b"\t", 1)
        name = os.fsdecode(raw_name)
        parts = name.split("/")
        if not any(map(kit.reserved, parts)):
            continue
        mode, _, stage = metadata.split()
        entry = parts[-1] == kit.ENTRY and not any(map(kit.reserved, parts[:-1]))
        installed = phase == "verify" and name in (kit.CORE, kit.LOCK)
        kit.require((entry or installed) and mode == b"100644" and stage == b"0",
                    f"Review conflicting index entry: {name!r}")
        indexed.add(name)
    return indexed


def inventory(root, phase):
    kit.require(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid(),
                "Use the physical, owner-controlled checkout path")
    kit.require(not root.is_relative_to(SOURCE) and not SOURCE.is_relative_to(root),
                "Use a separate project")
    git = root / ".git"
    kit.require(not git.is_symlink() and git.is_dir() and git.stat().st_uid == os.getuid(),
                "Use an ordinary Git root with its own .git directory")
    kit.require(not any(k in os.environ for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")),
                "Use the checkout's own Git environment")
    indexed = indexed_paths(root, phase)
    expected = {kit.CORE} if phase in ("pending", "verify") else set()
    if phase == "verify":
        expected.add(kit.LOCK)
    entries, installed = {}, {}
    todo = [root]
    while todo:
        for path in todo.pop().iterdir():
            if path == git:
                continue
            name = path.relative_to(root).as_posix()
            st = path.lstat()
            directory = stat.S_ISDIR(st.st_mode)
            kit.require(st.st_uid == os.getuid() and (directory or stat.S_ISREG(st.st_mode)),
                        f"Inspect link, special file or ownership: {name!r}")
            kit.require(name != "adoption/manifest.json", "Check for a framework checkout")
            if name == ".sdlc" and expected:
                kit.require(directory and stat.S_IMODE(st.st_mode) == 0o755, "Unexpected .sdlc")
            elif kit.reserved(path.name) or path.parent == root / ".sdlc":
                is_entry = path.name == kit.ENTRY and path.parent != root / ".sdlc"
                kit.require(is_entry or name in expected, f"Separate review required: {name!r}")
                kit.require(not directory and stat.S_IMODE(st.st_mode) == 0o644,
                            f"Expected a regular 0644 file: {name!r}")
                target = entries if is_entry else installed
                target[name] = kit.regular(path)
            if directory:
                todo.append(path)
    kit.require(kit.ENTRY in entries, "Missing root AGENTS.md")
    kit.require(installed.keys() == expected, "Incomplete or unexpected installation")
    kit.require(indexed <= entries.keys() | installed.keys(), "Missing indexed instructions")
    return entries, installed


def check_text(name, data):
    text = data.decode("utf-8")
    control = any(unicodedata.category(c) in ("Cc", "Cf") and c not in "\r\n\t" for c in text)
    kit.require(text.strip() and not control and not text.startswith("---"),
                f"Review empty entry, control characters or front matter: {name!r}")
    rest = text.replace("\r\n", "")
    kit.require("\r" not in rest and not ("\r\n" in text and "\n" in rest),
                f"Mixed or unsupported line endings: {name!r}")
    # These are collision signals. Only the project owner can resolve policy conflicts.
    folded = text.casefold().replace("\\", "/")
    kit.require(not any(t in folded for t in (".sdlc/", "ai-sdlc")),
                f"Review an existing lifecycle reference: {name!r}")


def entry_diff(before, after):
    def lines(data):
        # Git uses physical lines. A UTF-8 line separator is part of the text.
        return [line.decode() for line in data.splitlines(keepends=True)]

    yield "diff --git a/AGENTS.md b/AGENTS.md\n"
    for line in difflib.unified_diff(lines(before), lines(after), "a/AGENTS.md", "b/AGENTS.md"):
        yield line if line.endswith("\n") else line + "\n\\ No newline at end of file\n"


def proposed_sizes(entries, prefix):
    # Codex loads the entries along one path. Sibling modules are independent.
    return {
        name: len(prefix) + sum(len(entries.get((p / kit.ENTRY).as_posix(), b""))
                                for p in Path(name).parents)
        for name in sorted(entries)
    }


def run(root, phase, reviewed):
    files = kit.candidate()
    entries, installed = inventory(root, phase)
    original = entries[kit.ENTRY]
    prefix = files[kit.ENTRY] + b"\n"
    if b"\r\n" in original:
        prefix = prefix.replace(b"\n", b"\r\n")
    if installed:
        kit.require(original.startswith(prefix), "Missing or changed entry prefix")
        original = original[len(prefix):]
        entries[kit.ENTRY] = original

    for name, data in entries.items():
        check_text(name, data)
    hashes = {name: kit.digest(data) for name, data in sorted(entries.items())}
    st = root.stat()
    scope = [str(root), st.st_dev, st.st_ino, kit.PIN, kit.digest(prefix), hashes]
    pin = kit.digest(json.dumps(scope, sort_keys=True).encode())
    sizes = proposed_sizes(entries, prefix)
    if phase == "inspect":
        print(json.dumps({"entries": hashes, "proposed_bytes": sizes, "fingerprint": pin}, indent=2))
        return
    kit.require(reviewed == pin, "Missing or stale review. Inspect the original project first.")

    merged = prefix + original
    lock = json.loads(files[kit.LOCK])
    lock["project_owned"] = {**hashes, kit.ENTRY: kit.digest(merged)}
    files[kit.LOCK] = (json.dumps(lock, indent=2) + "\n").encode()
    if phase == "preview":
        # Observed in the isolated 0.179.0 profile. Still check actual client discovery.
        for name, size in sizes.items():
            kit.require(size <= 32768, f"Possible truncation at {name!r}: {size} bytes exceeds 32768")
        patch = [*kit.additions({kit.CORE: files[kit.CORE]}), *entry_diff(original, merged),
                 *kit.additions({kit.LOCK: files[kit.LOCK]})]
        sys.stdout.buffer.write("".join(patch).encode())
    else:
        for name, data in installed.items():
            kit.require(data == files[name], f"Changed file: {name!r}")
        print(f"{phase}: reviewed entries and installation match")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("inspect", "preview", "pending", "verify"))
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--reviewed", help="Fingerprint of the separately reviewed original state")
    args = parser.parse_args()
    try:
        run(args.checkout.absolute(), args.phase, args.reviewed)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Stop: {error}")
