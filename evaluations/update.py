"""Update an isolated Git example between two reviewed local kits under $TMPDIR/sdlc-example-*."""

import argparse
import ast
import difflib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import unicodedata

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "evaluations"))
sys.path.insert(0, str(SOURCE / "integration"))
import existing  # noqa: E402
from preview import CORE, ENTRY, LOCK, candidate, digest, regular, require  # noqa: E402

MANIFEST = "adoption/manifest.json"
SUMS = "adoption/SHA256SUMS"
TEMPLATE = "adoption/AGENTS.md.example"
PAYLOAD = "core/engineering.md"
MEMBERS = {MANIFEST, TEMPLATE, PAYLOAD, "adoption/README.md", "adoption/preview.py"}


def version_key(text):
    """Compare release numbers, then prerelease identifiers. Ignore build metadata."""
    match = re.fullmatch(r"([0-9]+)\.([0-9]+)\.([0-9]+)"
                         r"(?:-([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*))?"
                         r"(?:\+[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*)?", text)
    require(match, "Invalid version")

    def number(value):
        require(value == "0" or not value.startswith("0"), "Noncanonical version number")
        return int(value)

    pre = match[4]
    identifiers = [(0, number(x)) if x.isdigit() else (1, x) for x in pre.split(".")] if pre else []
    return number(match[1]), number(match[2]), number(match[3]), pre is None, identifiers


def unique_fields(items):
    result = dict(items)
    require(len(result) == len(items), "Duplicate manifest field")
    return result


def read_kit(root, path, pin):
    """Read only fixed paths. Neither package code nor manifest paths drive execution."""
    kit = Path(path)
    require(kit.resolve(strict=True) == kit and not kit.is_relative_to(root)
            and not root.is_relative_to(kit), "Use a separate physical kit directory")
    for folder in (kit, kit / "adoption", kit / "core"):
        st = folder.lstat()
        require(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid(), "Invalid kit directory")
        names = {str(p.relative_to(kit)) for p in folder.iterdir()}
        expected = {p for p in MEMBERS | {SUMS, "core", "adoption"} if (kit / p).parent == folder}
        require(names == expected, "Unexpected kit inventory")

    sums = regular(kit / SUMS)
    require(digest(sums) == pin, "Wrong kit checksum list")
    files = {name: regular(kit / name) for name in MEMBERS}
    expected = "".join(f"{digest(files[k])}  {k}\n" for k in sorted(files))
    require(sums == expected.encode(), "Kit contents differ from the pinned list")

    record = json.loads(files[MANIFEST], object_pairs_hook=unique_fields)
    require(isinstance(record, dict) and set(record) ==
            {"source", "version", "revision", "files", "project_owned"}, "Unknown manifest schema")
    require(all(isinstance(record[k], str) for k in ("source", "version", "revision"))
            and re.fullmatch(r"[\w-][\w.-]*/[\w-][\w.-]*", record["source"]), "Invalid package identity")
    core, entry = files[PAYLOAD], files[TEMPLATE]
    for data in (core, entry):
        # The preview prints raw text to the operator's terminal.
        text = data.decode().replace("\r\n", "\n")
        require(text.strip() and text.endswith("\n") and all(
            c in "\n\t" or unicodedata.category(c) not in ("Cc", "Cf") for c in text
        ), "Invalid core or entry text")
    core_hash = digest(core)
    require(record["files"] == [dict(source=PAYLOAD, target=CORE, sha256=core_hash)]
            and record["project_owned"] == {ENTRY: digest(entry)}, "Unsupported payload or entry")
    require(record["revision"] == "sha256:" + core_hash
            or re.fullmatch("[0-9a-f]{40}", record["revision"]), "Invalid revision")
    lock = dict(source=record["source"], version=record["version"], revision=record["revision"],
                project_owned=record["project_owned"], manifest_sha256=digest(files[MANIFEST]),
                managed={CORE: core_hash})
    return core, entry, lock


def versions(root, entries, kits):
    """Derive both exact locks independently of the installed lock."""
    if kits:
        before, after = (read_kit(root, *kit) for kit in kits)
    else:
        from legacy_preview import original_pair
        before, after = original_pair()

    old_core, entry, old = before
    new_core, new_entry, new = after
    require(old["source"] == new["source"] and entry == new_entry, "Source or entry migration required")
    require(version_key(old["version"]) < version_key(new["version"]), "Expected a newer version")
    require(old_core == new_core or old["revision"] != new["revision"], "Conflicting revision")
    if entries[ENTRY] == entry:
        require(len(entries) == 1, "The fresh preview supports only the template entry")
    else:
        prefix = entry + b"\n"
        if b"\r\n" in entries[ENTRY]:
            prefix = prefix.replace(b"\n", b"\r\n")
        require(entries[ENTRY].startswith(prefix), "Expected an integrated root entry")
        for name, data in entries.items():
            existing.check_text(name, data[len(prefix):] if name == ENTRY else data)
    owned = {name: digest(entries[name]) for name in sorted(entries)}

    def pair(core, lock):
        lock["project_owned"] = owned
        return {CORE: core, LOCK: (json.dumps(lock, indent=2) + "\n").encode()}

    return pair(old_core, old), pair(new_core, new)


def protected(root):
    """Bind the review to this checkout, including the index and untracked work."""
    result = {}
    pending = [root]
    while pending:
        path = pending.pop()
        name = str(path.relative_to(root))
        info = path.lstat()
        require(info.st_uid == os.getuid(), "Unexpected owner")
        if stat.S_ISDIR(info.st_mode):
            pending.extend(path.iterdir())
            value = None
        else:
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and path.resolve() == path,
                    "Unexpected link or special file")
            with path.open("rb") as stream:
                value = hashlib.file_digest(stream, "sha256").hexdigest()
        if name not in (CORE, LOCK):
            # Replacing a managed file changes only its parent directory's mtime.
            result[name] = [info.st_dev, info.st_ino, info.st_mode,
                            None if name == ".sdlc" else info.st_mtime_ns, value]
    return result


def inspect(root, check, reviewed, kits, control=None):
    context = control.context() if control else None
    entries, actual = existing.inventory(root, "verify")
    before, after = versions(root, entries, kits)
    check_bytes = regular(check)
    require(ast.parse(check_bytes).body, "Empty validation file")
    scope = [str(root), protected(root), str(check), digest(check_bytes),
             *[[digest(p[CORE]), digest(p[LOCK])] for p in (before, after)]]
    if kits:
        scope.append(kits)
    if control:
        scope.append(context)
    pin = digest(json.dumps(scope, sort_keys=True).encode())
    if reviewed is not None:
        require(reviewed == pin, "Review mismatch. Preserve the checkout and inspect changes.")
    if actual == before:
        state = "before"
    elif actual == after:
        state = "after"
    elif actual == {CORE: after[CORE], LOCK: before[LOCK]}:
        state = "interrupted"
    else:
        raise ValueError("Unrecognized core or lock")
    return state, pin, before, after, check_bytes


def validate(root, script, work):
    # Execute only the reviewed external bytes. Never discover commands in the target.
    result = subprocess.run([sys.executable, "-IB", "-"], cwd=root, input=script,
                            env={"PATH": os.defpath, "TMPDIR": str(work)},
                            stdout=sys.stderr, timeout=30)
    require(result.returncode == 0, f"Validation failed ({result.returncode}). Check status.")


def replace(root, name, data, verify, work):
    # Stage outside the checkout. No in-place truncation or deletion of target files.
    with tempfile.NamedTemporaryFile(dir=work, prefix=".stage-", delete=False) as out:
        path = Path(out.name)
        identity = os.fstat(out.fileno())
        try:
            out.write(data)
            out.flush()
            os.fchmod(out.fileno(), 0o644)
            os.fsync(out.fileno())
            verify()
            require(os.path.samestat(identity, path.lstat()) and regular(path) == data,
                    "Staged file changed")
            os.replace(path, root / name)
        finally:
            if path.exists() and os.path.samestat(identity, path.lstat()):
                path.unlink()


def operate(root, check, action, reviewed, kits, control=None):
    state, pin, before, after, script = inspect(root, check, reviewed, kits, control)
    work = check.parent
    if action == "preview":
        require(state == "before", "Preview requires the exact source installation")
        print("review:", pin)
        for name in (CORE, LOCK):
            sys.stdout.writelines(difflib.unified_diff(
                before[name].decode().splitlines(True), after[name].decode().splitlines(True),
                "a/" + name, "b/" + name))
        return
    require(reviewed, "Supply the original --reviewed fingerprint")
    if action == "status" or (action == "apply" and state == "after"):
        print(state)
        return

    if control:
        require((action == "apply" and state == "before") or
                (action in ("rollback", "resume") and state == "interrupted"),
                "Action does not match the installation state")
        control.consume(action, pin)

    def verify(expected):
        current = inspect(root, check, pin, kits, control)[0]
        require(current == expected, f"Expected {expected}, found {current}. Check status.")

    if action == "rollback":
        require(state == "interrupted", "Rollback requires an interrupted update")
        replace(root, CORE, before[CORE], lambda: verify("interrupted"), work)
        verify("before")
        print("before")
        return

    if action == "apply":
        require(state == "before", "Interrupted update. Choose resume or rollback.")
        validate(root, script, work)
        if before[CORE] != after[CORE]:
            replace(root, CORE, after[CORE], lambda: verify("before"), work)
            state = "interrupted"
    else:
        require(action == "resume" and state == "interrupted", "Resume requires an interrupted update")

    # With an unchanged core the source pair stays valid until the single lock write.
    if state == "interrupted":
        verify(state)
        validate(root, script, work)
    replace(root, LOCK, after[LOCK], lambda: verify(state), work)
    verify("after")
    print("after")


def example(root):
    require(root.parent.name.startswith("sdlc-example-"), "Expected a private $TMPDIR/sdlc-example-* parent")


def main(check_example, description):
    parser = argparse.ArgumentParser(description=description, allow_abbrev=False)
    parser.add_argument("action", choices=("preview", "status", "apply", "resume", "rollback"))
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--check", type=Path, required=True, help="Trusted external Python validation file")
    parser.add_argument("--reviewed", help="Fingerprint retained from preview")
    if check_example is example:
        for option in ("--from-kit", "--to-kit"):
            parser.add_argument(option, nargs=2, action="append", default=[],
                                metavar=("DIRECTORY", "SHA256"), help="Physical kit and trusted SHA256SUMS digest")
    args = parser.parse_args()
    kits = None
    if check_example is example and (args.from_kit or args.to_kit):
        require(len(args.from_kit) == len(args.to_kit) == 1, "Supply one source and one destination kit")
        kits = (args.from_kit[0], args.to_kit[0])
    root, check = args.checkout, args.check
    parent = root.parent
    temp = os.environ.get("TMPDIR")
    require(temp and root.resolve(strict=True) == root
            and parent.parent == Path(temp).resolve(strict=True)
            and parent.stat().st_uid == os.getuid() and stat.S_IMODE(parent.stat().st_mode) == 0o700,
            "Use a physical example under a private directory directly in $TMPDIR")
    require(check.parent == parent and check.suffix == ".py", "Use a sibling Python check file")
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        check_example(root)
        operate(root, check, args.action, args.reviewed, kits)
    finally:
        os.close(fd)


def cli(check_example=example, description=__doc__):
    try:
        main(check_example, description)
    except (ValueError, SyntaxError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Stop: {error}")


if __name__ == "__main__":
    cli()
