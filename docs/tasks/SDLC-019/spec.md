# SDLC-019 · Project-independent updates in isolated examples

## Owner decision

**Closed in the tested scope.** The owner accepted the three isolated examples and their observed recovery paths when requesting [SDLC-020](../SDLC-020/spec.md). Pre-closure record SHA-256 `ca3827426bf2d815f27ec14aedf0e75c20632dc11d139488eb322fbe37ae0ff6`. The original checks and evidence below refer to that version pair.

## Checks fixed before implementation

L2. Keep the [two pinned versions](../SDLC-017/spec.md) and [update protections](../../phase-00/architecture.md). Generalize the project layout only.

1. Establish the baseline. Write failing checks against the current command. Preserve its restricted entry point and tests. Share a single implementation.
2. Use owner-controlled, private temporary Git examples. Cover the exact [fresh entry](../../../adoption/README.md), [existing root rules](../../../integration/README.md) with CRLF and nested and sibling module rules. Use different project names, file layouts and meaningful external checks.
3. Preview the two managed files, bind the validator and inventory to each checkout and reject mismatches. Verify clean apply, no-op, interruption, blocked retry, failed validation, explicit resume and core-only rollback. Preserve instructions, Git metadata and staged, unstaged and untracked work.
4. Exercise both original kit identities on each example. Interrupt real updater processes between replacements. Verify the resulting installations with the matching read-only tools. Recheck regressions, links, task queue and the working diff. Record evidence and limits for owner review.

## Running the checks

From the framework root on macOS, run the [new tests](../../../evaluations/SDLC-019/test_projects.py) and the [compatibility tests](../../../evaluations/SDLC-018/test_update.py). They create and remove their own examples. Keep the two pinned sources available locally, including the original Git blob at `0ac2ec08c3511711ec250c44ec87339ad36b5438:core/engineering.md`.

```sh
python3 -IB -m unittest discover -s evaluations/SDLC-019 -v
python3 -IB -m unittest discover -s evaluations/SDLC-018 -v
```

For a separate rehearsal use an owner-controlled, physical Git checkout with its own `.git` directory. Put it directly inside a private (0700) `$TMPDIR/sdlc-example-*` directory. Its name is independent of its layout. Supply an explicitly reviewed Python validator alongside the checkout. It runs with the operator's privileges and must be safe both before the update and with the new core under the old lock. Keep other writers out.

Set `example` and `check` to absolute physical paths. Inspect the example, both kit identities and the validator before preview. Review the proposed core and lock changes. Retain the 64 hex digits from the first line as `pin` outside the project. A fingerprint identifies the input and grants no permission.

```sh
tool=evaluations/update.py
python3 -IB "$tool" preview "$example" --check "$check"
```

With a reviewed fingerprint and the original inputs, use the [recovery states](../SDLC-018/spec.md#using-the-isolated-prototype).

```sh
python3 -IB "$tool" apply "$example" --check "$check" --reviewed "$pin"
python3 -IB "$tool" status "$example" --check "$check" --reviewed "$pin"
```

After interruption run `status` first. Only `interrupted` permits replacing the action with `rollback` (restore the core) or `resume` (recheck and write the lock). Inspect any mismatch before further action. The [original command](../../../evaluations/SDLC-018/update.py) still requires its original location, project name and integrated instructions.

## Results

| Isolated example | Installation and independent application check | Recovery |
| --- | --- | --- |
| `unit-converter` | Exact template as the only entry. Python length conversion with three inputs. | Rollback and resume passed |
| `UI labels` | Existing CRLF root rules without a final newline. English and Bulgarian JSON labels. | Rollback and resume passed |
| `ticket-desk` | Root, API, nested SQL and sibling web rules. In-memory SQLite filtering and ordering plus a UI label. | Rollback and resume passed |

- **Test first.** Five of six new methods failed against the restricted SDLC-018 command. Changing only the target scope left the template-only installation failing. The shared implementation now distinguishes that exact template from a merged root. It rejects additional module entries with an unmodified template, even if a local lock claims them.
- **Regressions.** 57 tests passed before the change. All 63 passed afterwards, including 13 unchanged SDLC-018 tests and six new methods. The tests cover uninterrupted updates, interrupted runs, mismatched review fingerprints, validation drift, changed nested instructions, isolation and completed retries.
- **Package rehearsal.** Both six-file kits matched their independent records. Each example started with an installation from the original preview.1 patch. The updater diff matched the expected two-file transition. Each project passed its own application check after all 12 recorded steps. The matching read-only helper accepted each complete pair. Both helpers rejected mixed pairs.
- **Process loss.** Twice per project, the harness paused the validator with the new core and old lock, confirmed a competing updater was blocked and killed only the updater process. Fresh invocations detected both interruptions. A blind retry stopped. Rollback restored the original core with the lock untouched. On the second path a deliberately failed validation blocked completion. Resume then wrote only the lock. A completed retry changed nothing.
- **Preservation.** All six instruction files retained their bytes, file identities, modes and modification times. Git metadata, staged and unstaged work, untracked files and application inputs matched the starting installation throughout.

Local self-review covers macOS, these exact packages and cooperative access. Changing the directory name does not authorize an update. Real projects, downgrades after completion, power loss, arbitrary concurrent writes and model behavior remain outside this check. Neither preview kit changed.

Local evidence is under `~/Library/Application Support/ai-native-sdlc/SDLC-019/`. The `verification.json` SHA-256 is `6143d419417a4b669ce2fbe08a3e3045dea7c821be430856a0eff03c3d726a43`. The record identifies the source files, kit contents, original SDLC-018 script, test logs and per-project previews and inventories.
