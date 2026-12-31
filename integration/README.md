# Add the preview to a project with an existing AGENTS.md

This is a manual Codex integration for the [0.1.0-preview.2 candidate](../docs/tasks/SDLC-016/spec.md). Use the [fresh-project guide](../adoption/README.md) if there is no existing agent setup. The helper prints an inventory or a proposed patch. Only explicit Git operations change the target.

The project keeps its root and module instructions. The patch puts the [short entry](../adoption/AGENTS.md.example) and one blank line before the existing root text, copying its line endings. All original bytes follow unchanged. Only `.sdlc/engineering.md` is framework-managed. The lock records its digest and the final digest of each project-owned entry. No second lifecycle, skill, hook or global setting is installed.

Use the same helper and exact kit throughout review, installation and recovery. An earlier review fingerprint belongs to its original kit and checkout. Keep existing installations on their approved version. A fresh review cannot authorize an in-place update.

## 1. Decide compatibility

Start in the trusted framework checkout on macOS with Python 3.11+ and Git. Set `project` to the physical path of a separate, trusted Git root. Use a disposable example first. Keep other writers and agents out. **Stop on any error or mismatch.** Confirm the checksum list against the candidate record and inspect the helper before use.

```sh
tool="$PWD/integration/existing.py"
shasum -a 256 adoption/SHA256SUMS &&
shasum -a 256 -c adoption/SHA256SUMS &&
python3 -IB "$tool" inspect "$project"
```

Read every listed file and the [core](../core/engineering.md). Check the scope of each rule, test commands, authority, required reviews, task location and precedence of global and client settings. Check ignored paths, Git attributes, filters and local automation. Save the original instructions, modes, identities, index and working state, baseline checks and discovery results privately outside the project. Confirm that `.sdlc/` is absent and that the target permits recovery.

| Situation | Decision |
| --- | --- |
| Root project conventions and compatible module rules | Keep all of them. For example, the project chooses the command and the core requires a failing test before a fix. |
| An existing lifecycle, contradictory rules, uncertain precedence, missing coverage or truncation | Stop. Agree on a single lifecycle and resolve the specific conflict with the owner before preparing another preview. |
| Overrides, other agent configuration, links, an existing installation or ambiguous file state | Stop for a separate integration review. Never rename or remove instructions to pass the check. |

The supported layout has a regular root `AGENTS.md` and optional nested `AGENTS.md` files. Use an ordinary owner-controlled, link-free checkout, UTF-8 entries with LF or CRLF and mode 0644. The helper scans the index and working tree, including untracked and ignored paths. It refuses known conflicting names and explicit `ai-sdlc` or `.sdlc/` references. Front matter, control characters, empty entries and mixed line endings need manual review. **It cannot determine whether prose is compatible.**

The inventory reports proposed bytes per root-to-module path. Preview refuses a path over 32,768 bytes, the limit observed in the isolated Codex CLI 0.179.0 checks. Client settings may differ. Verify full delivery on the intended client even below this threshold. If a rule is cut off, stop before the lock. Preserve the rule and agree on a smaller entry with the project owner.

## 2. Review the exact patch

After reviewing the original inventory, set `pin` to that inspection's fingerprint. It binds the checkout path and identity, entry names and bytes, prefix and manifest. Retain it outside the checkout. The fingerprint identifies the input and confers no authority. The patch contains a few lines of local context and must stay private.

```sh
review="$(mktemp -d "${TMPDIR:?}/sdlc-review.XXXXXXXX")" &&
python3 -IB "$tool" preview "$project" --reviewed "$pin" > "$review/install.diff" &&
git -C "$project" -c core.whitespace=cr-at-eol apply --check --whitespace=error "$review/install.diff" &&
shasum -a 256 "$review/install.diff"
```

Inspect the patch locally. Expect the new core, the root prefix and a new lock. Check the original file tail remains intact and no module file changes. Obtain project-owner authorization covering these exact changes, validation and recovery. Set `patch_sha` to the approved digest from the separate record. Keep the patch and preimages for recovery.

## 3. Apply the two reviewed steps

Verify target identities and exclusive access again before each write. These commands apply only to this reviewed initial adoption.

```sh
python3 -IB "$tool" preview "$project" --reviewed "$pin" > "$review/recheck.diff" &&
cmp "$review/install.diff" "$review/recheck.diff" &&
test "$(shasum -a 256 < "$review/install.diff" | cut -d ' ' -f 1)" = "$patch_sha" &&
(umask 022 && git -C "$project" -c core.whitespace=cr-at-eol apply --whitespace=error --exclude=.sdlc/lock.json "$review/install.diff") &&
python3 -IB "$tool" pending "$project" --reviewed "$pin"
```

Record new file and directory identities. Compare all changes with the approved patch and the original inventory. Run the same project tests. From fresh Codex sessions at the root and every affected module, inspect instruction discovery locally. Require the complete original guidance in its original scope, one generic entry, the correct local core link and no shadowing or truncation. A link does not prove a model read. If any check fails, leave the lock absent and follow recovery.

```sh
python3 -IB "$tool" pending "$project" --reviewed "$pin" &&
test "$(shasum -a 256 < "$review/install.diff" | cut -d ' ' -f 1)" = "$patch_sha" &&
(umask 022 && git -C "$project" -c core.whitespace=cr-at-eol apply --whitespace=error --include=.sdlc/lock.json "$review/install.diff") &&
python3 -IB "$tool" verify "$project" --reviewed "$pin"
```

Recheck the project, record the lock identity and preserve the original pin. Use the last `verify` command for repeat checks on this checkout. A moved checkout, new instructions or changed local rules require review. Keep the project files. Do not regenerate a lock to silence drift.

## 4. Recover within the original grant

Stop writers. Match the root, original evidence, created paths, file identities, modes and patch digest before each action. Never derive deletion authority from a lock. Git can recreate the root file with a different inode. The subshell uses umask 022 to restore the reviewed 0644 mode without changing the parent shell. Verify the original bytes and mode.

- **Original state.** Check that `inspect` matches the original fingerprint. Leave the project alone.
- **Core and prefix only.** Require `pending` to pass with the saved pin. Either repeat validation and finish the lock or use the reversal below with `pending` in place of `verify` and `--exclude=.sdlc/lock.json` on both Git commands.
- **Complete installation.** Require `verify` with the saved pin before a separately authorized reversal.
- **Anything else.** Stop, preserve all files and inspect manually. This includes later user edits, an unexpected lock, partial writes and a leftover directory. Avoid reset, clean and wholesale restoration.

For a verified complete reversal run the following. Repeat the checks above before reversing a pending installation with the exclusion.

```sh
python3 -IB "$tool" verify "$project" --reviewed "$pin" &&
test "$(shasum -a 256 < "$review/install.diff" | cut -d ' ' -f 1)" = "$patch_sha" &&
git -C "$project" -c core.whitespace=cr-at-eol apply --reverse --check "$review/install.diff" &&
(umask 022 && git -C "$project" -c core.whitespace=cr-at-eol apply --reverse "$review/install.diff") &&
python3 -IB "$tool" inspect "$project"
```

Compare the fingerprint, remaining files and Git index with the saved state. Confirm the original discovery and test results. Preserve every unrelated change. This procedure assumes exclusive access and provides no atomicity across files.
