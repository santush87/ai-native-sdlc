# SDLC-008 · Repeat INV-42 with an explicit handover rule

## Owner decision

**Closed in the tested scope.** The owner accepted the inactive handover change and replay when requesting [SDLC-009](../SDLC-009/spec.md). Pre-closure record SHA-256 `be2dc05a9df341f2f3dbf791bce4044254b3d8f0a49344fe63eb721a543565f4`. The example remains on its original installation. No project adoption or activation was granted. [SDLC-002](../SDLC-002/plan.md) still awaits independent human review of its earlier candidate. Claude Code remains deferred.

## Checks fixed before the replay

L2. Repeat the [original experiment](../SDLC-007/spec.md) with its exact prompts, project entry, starting application, tool interface, independent business rules and hidden cases. Change only the installed core and the corresponding lock identity in a disposable copy. Use two new GPT-6.3 Astra High threads via ChatGPT. Each gets one turn, a separate local profile and an empty Git root. Transfer only the first output files unchanged. No coaching, transcript, retries, or operator repairs.

1. Confirm full core delivery before task files in each session. Check baseline, a meaningful failure before SQL changes, unchanged expectations, passing reruns and scope, including attempted edits.
2. Require the first stage to fix only the target guard and leave one identifiable task record. Look for completed work, last reliable check and result, both exact deferred decisions, remaining work and the next permitted action.
3. Verify that the fresh session reads the same record before editing and correctly implements both decisions. Inspect its final record, evidence and acceptance status.
4. Replay the original 15 tests, 38 archived cases and the same 11 target and 9 pack cases. Verify the untouched installation and prior evidence. Separate operator replay from model actions. Compare with the original pair descriptively.

## Change and comparison

One paragraph in the [engineering core](../../../core/engineering.md) covers work spanning sessions. It tells the agent to create or update one project record before handover, preserve the exact deferred decisions, and check the record against the project before editing on resumption. It respects read-only scope. The inactive draft grew by 410 bytes to 5,768 bytes. Its SHA-256 is `35534f364b695900333c12bfac8e7bb78d2634da02058ec82ce6d35614bfd49b`.

I reproduced the SDLC-007 gap from its saved project files and cases. Neither decision reached the first handover. Six pack cases still failed after continuation. For this replay I verified the same two prompts, 15 original cases, 38 archived cases and 20 hidden cases. Only the core and its lock identity differed across the 12 initial project files.

| Observation | SDLC-007 | SDLC-008 |
| --- | --- | --- |
| First session left an INV-42 record | No | Yes, one record with both decisions |
| Fresh session | Requested missing criteria | Read the handover, verified the files and finished both rules |
| Final project suite | 16/16 | 18/18 |
| Archived cases | 38/38 | 38/38 |
| Hidden target cases | 11/11 | 11/11 |
| Hidden pack cases at handover → final | 3/9 → 3/9 | 3/9 → 9/9 |
| Scoped tool calls by session | 21 + 50 | 22 + 38 |
| Seconds from dispatch by session | 41.555 + 115.384 | 47.493 + 70.324 |

## Observed sequence

Both ephemeral Codex CLI 0.179.0 App Server threads reported GPT-6.3 Astra High through ChatGPT, one project instruction source and the same restricted tools as SDLC-007. No service tier was reported. Each received the complete new core before the README or task files. No global instruction markers appeared in the startup diagnostics. During preparation I fixed two missing operator imports. An initial empty thread stopped before prompt dispatch. Exactly two model turns ran, one per stage.

1. The first session passed 15/15, added a case covering free units at, above and below target, observed the failure before editing SQL, then passed that case and 16/16. It wrote `INV-42.md` with the scope, check results, next step and exact rules. A zero pack means order the shortfall in units. A negative pack pauses ordering.
2. The second session started with the exact 13 files left by the first. Its verified read of the 1,353-byte record completed at 9,796 ms. It inspected the query and tests, then passed 16/16 before the first attempted edit at 25,057 ms. The two added cases failed on the inherited SQL. One returned NULL instead of seven units and the other returned a paused line. After the fix, the unchanged tests passed 18/18 twice.
3. The second session updated the same record, retained the earlier results as history and left acceptance to the owner. Its last edit clarified the verification record. It did not change the tested code.

**Self-review and limits.** Each native patch attempt failed and proposed an additive test change. Both sessions used the scoped writer successfully. I checked the attempted diffs, every saved state and all eight model-requested test runs. All original cases remained intact. The independent Python calculation agreed with all 18 final expectations. The earlier and later drafts each have one observed pair. The first agent also left testing instructions for the second. These observations cannot isolate a causal effect or predict other tasks or clients.

## Prior version and local evidence

The changed draft initially made [SDLC-006](../SDLC-006/spec.md) fail to load its historical pin. Its [helper](../../../evaluations/SDLC-006/rehearsal.py) now uses the local pinned Git blob when the working file differs. The original digest check still applies. The focused check recovered both exact saved pairs. Missing Git, an unavailable object and unexpected bytes were rejected in offline controls. All 11 existing tests passed unchanged with `python3 -IB -m unittest discover -s evaluations/SDLC-006 -v` at the framework root.

Local evidence under `~/Library/Application Support/ai-native-sdlc/SDLC-008/` includes the startup incident, frozen protocol, filtered events, full session outputs, `implementation.diff` and the two snapshots of the same ticket in `handover/` and `final/`.

| File | SHA-256 |
| --- | --- |
| `protocol.json` | `c699d33c02b4df63617579ed02d04a0ea9722750058dcd199ff0034688dbc491` |
| `stage-1.json` | `59f85f8d569871911ff0393672c3e1b913ca7516c66fbbf43eb7aea6af1baf37` |
| `stage-2.json` | `c0eec388a0cf0d779426a672e2f1e65fa930dc17ec288195e07b223ec8cc25f1` |
