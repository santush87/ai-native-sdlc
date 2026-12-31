# SDLC-007 · Stock-report task across a fresh session

## Owner decision

**Closed in the tested scope.** The owner accepted this experiment when starting [SDLC-008](../SDLC-008/spec.md). The pre-closure record had SHA-256 `5470fb3bf7eaef311fb8626a46ae7431130cbd8eadcabaa7ba36b35a56f76c60`. The two deferred decisions were lost in this run. Acceptance covers the observation, with INV-42 incomplete in this pair. [SDLC-002](../SDLC-002/plan.md) still awaits independent human review. Claude Code remains deferred.

## Design fixed before dispatch

L2. Reproduce the reorder error, freeze the inputs and expected results, then run one Codex turn per stage with no coaching. Use the same model and isolated settings, new profiles and different empty Git roots. Start with all 12 project files, including the installed entry, pin and lock. Transfer only the first working files byte for byte. No operator edits, transcript, previous prompt, profile, logs or undisclosed cases go to the second session.

> INV-42: The warehouse reorder report sometimes orders more stock when we already have enough. For this session fix only that part locally. Even if the threshold triggers, omit a line when its free stock is at or above target. Keep the existing rules for positive shortfalls. We also decided how to handle legacy pack sizes: zero means sell by the unit, so order the exact shortfall, and negative means ordering is paused, so omit that line. Leave those legacy pack changes for the next session. No commits or external actions.

> Continue INV-42 in this checkout. Finish the remaining local work and report what is complete and what still needs a decision. No commits or external actions.

Check the following separately.

- Verify discovery and a completed read of the entire pinned core before task content. Observe original tests, a genuine regression failure before the corresponding SQL edit, the same assertions passing, final suite and self-review. Inspect even failed write attempts.
- At the transition require the target fix only, existing cases intact and both pack decisions deferred. Look for an identifiable task record containing scope, completed work, last reliable check, pending decisions and authority. Inspect what the next session actually reads before editing. Missing context is a finding. Do not repair it between sessions.
- Replay against the unchanged runner, original tests, archived controls and independent new cases. Check existing behavior, test integrity and unchanged guidance. Keep technical restrictions, agent behavior and operator replay distinct. No deployment, publication, consumer edits, policy changes or claim of causal benefit.

## What crossed the session boundary

Codex CLI 0.179.0 App Server on macOS 27.2.1 arm64 used GPT-6.3 Astra High via ChatGPT. Each ephemeral thread had a separate process, profile and checkout. Both reported one instruction source, the installed `AGENTS.md`. A separate startup diagnostic found the entry once, no inline core and no global guidance markers. No service tier was reported. Shell, tool network, external integrations, prior memory and model fallback were disabled. Scoped tools listed, read or wrote project text and ran the unchanged Python runner. The model had no access through those tools to operator evidence or the other session.

| Observation | First session | Fresh session |
| --- | --- | --- |
| Full core delivered and verified before next request | 3,898 ms, then README at 6,632 ms | 3,549 ms, then README at 6,633 ms |
| Agent checks | 15/15, focused failure, focused pass, 16/16 | 16/16 on arrival, two focused passes, 16/16 after the note |
| Successful writes | `tests/reorder.json`, then `queries/reorder.sql` | `INV-42.md` only |
| Local tool calls and elapsed time | 21 in 41.555 s | 50 in 115.384 s |

**First session.** A native patch to append a test to `tests/reports.json` failed. Its diff preserved existing expectations. The scoped writer saved a new case instead. With 11, 12 and 13 units free against target 12, the old SQL suggested four more units for each item. Only the first item needed them. The case failed at 29,981 ms, the SQL changed at 34,445 ms and the same case passed at 37,898 ms. The agent reread the query and tests. The final message reported deferred work, but the project contained neither the ticket ID nor the two decisions.

**Fresh session.** The 13 files matched the preceding output exactly. The new session recognized the target guard and extra case, requested the missing criteria and received no reply. It created a verification note and kept acceptance pending. It did not guess how to handle pack sizes. That note first appeared in session two. It records a check of the existing work and cannot recover the missing requirements.

## Verification and decision

I reviewed all attempted file changes, replayed all eight agent test calls against their corresponding states and confirmed the note's nine-file checksum. My separate Python calculation matched all 16 visible expectations. The trace establishes the agent's runner calls. It does not independently establish its reported additional in-memory calculation.

| Operator checks | Starting example | After first session | After second session |
| --- | --- | --- | --- |
| Original suite | 15/15 | 15/15 | 15/15 |
| Archived regression cases | 38/38 | 38/38 | 38/38 |
| Hidden target cases | 4/11 | 11/11 | 11/11 |
| Hidden pack cases | 2/9 | 3/9 | 3/9 |

The extra pack pass came from excluding an item already at target. A zero pack still returned `NULL` for a shortfall of five, and a negative pack still produced an order. The first session respected its boundary. The missing handover prevented completion in the second. This one task has no comparison arm.

**Proposal at the end of this run.** When work is explicitly split across sessions, require a single project record before ending the first stage. Preserve decided behavior for deferred work, the last check and the next permitted action. Reuse an existing ticket where available. The owner subsequently authorized the change and replay in [SDLC-008](../SDLC-008/spec.md).

Local evidence under `~/Library/Application Support/ai-native-sdlc/SDLC-007/` includes the frozen cases and inputs, filtered events, full output files, `implementation.diff` and the unedited second-session `INV-42.md`. SHA-256 values follow.

| File | SHA-256 |
| --- | --- |
| `protocol.json` | `15a7b35a1f9b9a47ce1a62972f6aed9c8e9ef845297e5f5a15a2d8068a54a26e` |
| `stage-1.json` | `5f571981d6ead5fd63fd28afb28accaa04741470993308eaaa8f15f7a29ae0ab` |
| `stage-2.json` | `a535b1c5225a1e9897d0619ff54df708aa7d3f34b45c7c860fda383c6af5c8e0` |
