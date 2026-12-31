# Use the local Codex preview · 0.1.0-preview.2

This preview lets one project use the [engineering core](../core/engineering.md) offline from a local copy. Codex still needs its usual model access for agent work. The core retains the inactive draft heading from the pilot. Only an explicit project decision makes the copy applicable.

This candidate adds a conflict rule. When a project or module instruction conflicts with a required check or approval, identify both rules, pause the affected action and ask the owner to decide. Continue safe independent work. Resolve known contradictions before adopting the preview.

Start with a small, trusted, single-owner Git checkout on macOS, Python 3.11+ and Git. Use a disposable example first. Keep the kit outside the target. The following steps assume exclusive access, an ordinary `.git/`, a single working directory and no existing agent setup. Stop on any error or unexpected change. **Preview is read-only. Applying the patch enables instructions across the checkout.**

| Target | Owner | Purpose |
| --- | --- | --- |
| `.sdlc/engineering.md` | Framework | Exact pinned copy of the core |
| `AGENTS.md` | Project | Short [entry](AGENTS.md.example) for Codex. Project checks, commands and task records stay local. |
| `.sdlc/lock.json` | Project | Written last. Records the [manifest](manifest.json), version, content revision and both file digests. |

The manifest and lock use `sha256:<core digest>` as the revision for this uncommitted candidate. The checksum list identifies the whole kit. Existing preview.1 projects keep their original commit-based revision and lock. Use the matching kit for verification and recovery.

## 1. Review without installing

From the target root, set `kit` to the absolute path containing `core/` and `adoption/`. The default below is the local preview folder. Compare the checksum list digest with the separately reviewed candidate record before running the helper. Inspect the kit and accept only the five listed files plus the checksum list.

```sh
kit="${kit:-$HOME/Library/Application Support/ai-native-sdlc/SDLC-016/0.1.0-preview.2}"
project="$(pwd -P)"
(cd "$kit" && shasum -a 256 adoption/SHA256SUMS && shasum -a 256 -c adoption/SHA256SUMS)
```

Record the project revision, index, working changes, relevant ignored files and baseline test results. Confirm the three files and directory are absent. Review applicable instructions, local hooks, approvals and recovery rights. Use a private scratch directory outside both trees.

```sh
review="$(mktemp -d "$TMPDIR/sdlc-review.XXXXXXXX")" &&
python3 -IB "$kit/adoption/preview.py" preview "$project" > "$review/install.diff" &&
git -C "$project" apply --check --whitespace=error "$review/install.diff" &&
shasum -a 256 "$review/install.diff" &&
cat "$review/install.diff"
```

The helper scans names and types, including ignored and untracked paths outside Git metadata. It refuses existing guidance, local agent configuration, a reserved path in the index, links, special files and ownership conflicts. Use a separate manual review for existing integrations. Never remove an existing entry to make the check pass.

## 2. Install only after project approval

Save the reviewed patch digest with the original inventory. Confirm the actual target and compare the digest before each write, including recovery. Keep other writers and agents out. The following command rechecks the preview and creates only the core and project entry. It leaves the index alone.

```sh
python3 -IB "$kit/adoption/preview.py" preview "$project" > "$review/recheck.diff" &&
cmp "$review/install.diff" "$review/recheck.diff" &&
(umask 022 && git -C "$project" apply --whitespace=error --exclude=.sdlc/lock.json "$review/install.diff") &&
python3 -IB "$kit/adoption/preview.py" pending "$project"
```

Record the created file and directory identities outside the checkout (on macOS, use `stat -f '%d:%i:%u:%Lp %N' .sdlc .sdlc/engineering.md AGENTS.md`, adding `.sdlc/lock.json` once created). Compare the actual diff with the plan. Rerun the same project checks. In a fresh Codex instruction diagnostic from the root and a relevant module, confirm exactly one project entry and its working local link. Resolve any conflict with global guidance before proceeding. A visible link alone cannot prove a model read the core.

Only after validation, recheck the patch digest, create the lock and check all three files. Preserve the reviewed patch, initial absences, creation identities and test results with the project decision. No commit is required by these commands.

```sh
python3 -IB "$kit/adoption/preview.py" pending "$project" &&
(umask 022 && git -C "$project" apply --whitespace=error --include=.sdlc/lock.json "$review/install.diff") &&
python3 -IB "$kit/adoption/preview.py" verify "$project"
```

## 3. Work and resume

Use the project's normal task request and acceptance criteria. For example, “Fix the empty report total using local fixtures. Keep the CSV columns and order unchanged. No commits.” For a longer task, give it an ID. Keep the decision, last check, remaining work and next permitted action in a single project record. In a fresh session, ask to continue that ID and check the agent's actions against the record and files. A task ID grants no extra permissions.

Run `verify` again at any time. It checks paths, ownership, file modes (0644, directory 0755) and exact bytes. It cannot certify project tests, approval or the provenance of a pre-existing file. Treat a deliberately edited entry as a new project decision.

## Stop, recover or update

Stop agents and recheck the original target, ownership, directory and file identities, modes and contents against your saved evidence. A matching lock alone cannot establish ownership. These are manual recovery steps for an authorized, exclusive session.

| Observed state | Next action |
| --- | --- |
| All absent | Do nothing. Remove an empty `.sdlc/` only if its creation and identity are verified. |
| Core and entry only, exact `pending` result | Repeat validation and finish the reviewed lock, or reverse only the two additions. |
| All three exact, `verify` passes | Keep the installation or reverse only the reviewed additions with approval. |
| Any other state | Preserve the files. Inspect partial writes, replacements or project edits individually. Stop on uncertain ownership. |

For a verified rollback, run `git -C "$project" apply --reverse --check "$review/install.diff"` then repeat without `--check`. For the two-file case add `--exclude=.sdlc/lock.json` to **both** commands. Compare the resulting inventory and discovery to the original and rerun project checks. Preserve unrelated work and task records. Never reset the checkout.

Keep the pin until a new version is reviewed. Do not mix versions, regenerate an existing lock or run the fresh installation over an older checkout. This preview has no in-place updater. For a replacement, save the old bytes, proposed files and both diff directions. Preserve the project entry, validate the managed change before replacing the lock and stop on any mixed state. A new kit alone changes nothing in the project.
