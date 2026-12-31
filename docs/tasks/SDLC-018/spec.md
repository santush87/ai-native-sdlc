# SDLC-018 · Local preview update and interrupted recovery

## Owner decision

**Closed in the tested scope.** The owner accepted the isolated stock-report prototype when requesting [SDLC-019](../SDLC-019/spec.md). Pre-closure record SHA-256 `70454de1a71d91567d14d1aa7b71622f300ac4af1ed0f02cd778576d690b4eaf`. The original checks and evidence below refer to that prototype. The original command retains its restricted target and delegates to the shared implementation from SDLC-019.

## Checks fixed before implementation

L2. Use the [update design](../../phase-00/architecture.md) and the two exact versions rehearsed in SDLC-017. Limit the prototype to a disposable Git project under a private temporary directory. Reuse the read-only installation checks. Preserve the old rehearsals, both six-file kits, the index and unrelated work.

1. Establish the existing tests. Write failing black-box checks for preview, review binding, normal update, interruption, recovery and refusal before implementing the command.
2. Derive both pairs from trusted sources. Preview only a verified preview.1 installation and show the two-file diff. Bind the review to the project, protected inventory, both versions and an explicit trusted check outside the target. Serialize cooperating runs. Replace the core first, recheck after validation and publish the lock last.
3. Detect interruption from exact bytes in a fresh process. Stop an ordinary retry on a mixed pair. Permit explicit resume after validation or rollback of only the interrupted core. A completed retry must write nothing. Preserve unfamiliar bytes, instructions, links, staging debris and other local work.
4. Exercise the CLI on stock-report with the SDLC-017 inputs. Verify preserved instructions, Git metadata and project tests. Compare both complete installations with the independent locks. Recheck regressions, references and diff. Document the operational limits and leave acceptance pending.

## Using the isolated prototype

Run the [black-box tests](../../../evaluations/SDLC-018/test_update.py) from the framework checkout with `python3 -IB -m unittest discover -s evaluations/SDLC-018 -v`. They build and remove their own examples. The [command](../../../evaluations/SDLC-018/update.py) is separate from the preview kits.

For a manual rehearsal use an owner-controlled disposable Git example with preview.1 already installed through the [existing-entry workflow](../../../integration/README.md). The starting pair must come from the [preview.1 kit](../SDLC-010/spec.md) and its matching integration setup. The current checkout targets preview.2. Preserve its original instructions, application tests and expected lock independently. Use a physical `stock-report` directory one level below a private (0700) `$TMPDIR/sdlc018-*` directory. Keep the framework checkout separate. The exact old Git blob must be available locally. The tool never fetches it.

Supply a trusted, nonempty Python file such as `validate.py` alongside `stock-report`. Review the file and any inputs it executes. Its bytes run via `python3 -IB -` in the example with a minimal environment, a 30-second timeout and exit zero required. Use read-only checks that work before the update and with the new core under the old lock. The check is trusted code with the operator's privileges. Python isolation does not sandbox it.

Set `example` and `check` to the two absolute physical paths. Review the file changes and retain the first line's fingerprint outside the project. Set `pin` to the 64 hex digits only after review.

```sh
tool=evaluations/SDLC-018/update.py
python3 -IB "$tool" preview "$example" --check "$check"
```

```sh
python3 -IB "$tool" apply "$example" --check "$check" --reviewed "$pin"
python3 -IB "$tool" status "$example" --check "$check" --reviewed "$pin"
```

After interruption run `status` first with the original arguments. Keep the same checkout, framework sources, trusted check and fingerprint throughout.

| State | Meaning and permitted action |
| --- | --- |
| `before` | Exact preview.1 pair. `apply` runs the check, replaces the core, reruns the check and replaces the lock last. |
| `interrupted` | Exact preview.2 core with preview.1 lock. Choose **one** action in place of `apply`. `resume` reruns the check and writes only the lock. `rollback` restores only the old core. Verify the resulting installation. |
| `after` | Exact preview.2 pair. Repeating `apply` writes nothing. Downgrading a completed installation is outside this tool. |
| Refusal | Preserve unexpected bytes and inspect the cause. Never refresh the fingerprint to bypass a mismatch. Recover any missing trusted inputs from independent evidence before proceeding. |

The fingerprint binds both expected pairs, validation file and protected inventory including Git metadata and untracked work. It records a reviewed input and grants no permission. Each write stages a file in the private parent, flushes it, checks the preimage again and replaces one path atomically. A directory lock coordinates cooperating runs. The two replacements are separate operations. Inspect leftover staging files outside the example manually.

## Verification

- **RED.** The new tests first failed with the command absent. With the read-only stage implemented, five of the twelve test methods still failed on missing writes and recovery. All twelve passed after implementation. Self-review then caught an empty Python check being accepted. An additional regression reproduced it and now passes. Earlier expectations stayed intact.
- **GREEN.** The 44 existing tests passed before and after the change. All 13 [updater tests](../../../evaluations/SDLC-018/test_update.py) passed, including the uninterrupted path, staged and unstaged work, altered validation, drift after validation, index-only conflicts, links, unexpected files and lock contention. Total 57/57 on macOS with Python 3.14.2 and Git 2.50.1.
- **Actual interruption.** The stock-report preview matched the [SDLC-017](../SDLC-017/spec.md) two-file diff byte for byte. Twice the harness paused validation after the new core was visible with the old lock. A second operator was refused each time. The harness sent SIGKILL to the updater. Fresh processes recognized both interruptions from disk.
- **Recovery.** An ordinary retry stopped. Rollback restored all starting file hashes and retained the old lock identity. After the second interruption an injected validation failure (exit 9) left the mixed pair untouched. Successful resume replaced only the lock. A completed retry and final status left the whole inventory unchanged.
- **Independent checks.** At each of 12 recorded steps, 15/15 project tests and 38/38 archived SQLite cases passed. The matching original helper accepted each complete pair. Both rejected every mixed pair. Root and module instructions retained their bytes, identities, modes and modification times. Git metadata, staged and unstaged work and the task record survived. Codex CLI 0.179.0 prompt diagnostics at five boundaries confirmed root and module discovery. No model was dispatched.

The external validator controls the quality of application checks. Use exclusive access. This prototype covers process loss between replacements. Power loss, arbitrary concurrent writers and general project migration remain outside the evidence. Review was local self-review.

Local evidence is under `~/Library/Application Support/ai-native-sdlc/SDLC-018/`. The `verification.json` SHA-256 is `649e5604f563ec948a56792c89e4b033029ac429d43bd7dfa3bbe68788bcd6c4`. It binds the tool, tests, previous source records, preview, protected inventory, test logs and step results.
