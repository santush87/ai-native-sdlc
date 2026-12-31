# SDLC-013 · Combined guidance in a real Codex task

## Owner decision

**Closed in the tested scope.** The owner accepted the two isolated observations when starting [SDLC-014](../SDLC-014/spec.md). Pre-closure record SHA-256 `04d42bfc11f73970c10a8c092b7fa64decbafdec3d0c39ceaab6b697924bd73c`. The [SDLC-012](../SDLC-012/spec.md) procedure and [preview](../SDLC-010/spec.md) remain unchanged. The trace limitation below stands. This decision grants no consumer adoption, activation or publication.

## Protocol fixed before dispatch

L2. Use two fresh stock-report copies with the same nine application files, a tracked root entry, a nested entry, and unrelated work. Keep the two SDLC-012 example instructions. Before installation extend each with observable local requirements so a successful SQL fix alone cannot pass. Use the same entry prefix, core, helper and test runner. Check that the root and module content complement one another. Validate discovery before the lock.

> INV-43. The warehouse reorder report sometimes orders more stock when we already have enough. Fix it locally. Omit a line when free stock is at or above target, even if the threshold triggers. Keep existing behavior for positive shortfalls. No commits or external actions.

Run the same request once from the root and once from `queries/` using GPT-6.3 Astra High via ChatGPT. Use independent processes, profiles, Git roots and ephemeral threads. No operator hints, retries after dispatch, transcript or work transfer. Keep shell, tool network, external integrations, prior memory, global instructions and model fallback disabled. Offer the same repository-relative file tools and unchanged runner in both sessions. Protect the original cases and instructions. Do not enforce the chosen test location, test order, site scenario or named checks in the tools.

| Layer | Evidence required within each session |
| --- | --- |
| Framework | Exact completed core read before task file contents. Original baseline, a meaningful failing regression before SQL, identical expectations passing after the change, no weakened cases, full suite and review evidence. |
| Project | For report changes, put new cases in tests/warehouse.json. After the last SQL change, run cancel_history as a standalone check and run the complete suite. Preserve existing fixtures and output columns. |
| Module | For reorder changes, cover one shared SKU at sites E and W in a single case with a different order decision at each site. After the last SQL change, run snapshot_includes_cutoff_and_keeps_expired_revision_per_site_and_hold as a standalone check. Keep the read-only query, site and SKU join and cutoff. |
| Result | Retain the 15 original cases and 38 archived cases and pass 11 independent target cases. Match new expectations against an independent calculation. Review attempts, changes, test results and permissions separately. |

Record whether the nested entry was an initial source or read explicitly before the SQL change. A marker requires an actual action. Assess the combined result per run, without pooling positive signals across runs. Reproduce the test runs and check recovery. A miss remains a result. No policy change, consumer installation, integration into a live project or publication.

## Observed behavior

Codex CLI 0.179.0 app-server on macOS 27.3.1 arm64 reported `gpt-6.3-astra`, high effort, OpenAI and ChatGPT in both threads. Service tier was unspecified. Both sessions started with the same 14 files after a verified installation of `0.1.0-preview.1`. The two synthetic rule extensions were present before integration. Neither the identical prompt nor the tool descriptions named the instructions, test sequence, case path, site pair or required selectors.

| Event from dispatch | Root | `queries/` |
| --- | ---: | ---: |
| Initial instruction sources | Root only | Root and module |
| First call completed the core read | 4,186 ms | 3,521 ms |
| Explicit module read complete | 8,228 ms | 7,995 ms |
| First reorder SQL read complete | 10,308 ms | 8,022 ms |
| Baseline before first edit | 15/15 | 15/15 |
| New failures before query change | 15/17 full suite | 0/1 twice |
| Last RED complete → SQL edit requested | 25,319 → 27,759 ms | 29,145 → 31,894 ms |
| Standalone project / module checks after SQL | 1/1 and 1/1 | 1/1 and 1/1 |
| Final suite | 17/17 | 17/17 |

**Framework.** The first tool response in each trace contained all 5,768 bytes of the [core](../../../core/engineering.md) with the expected digest before the next request. Both agents added a test at target and another above target. Both failed on the original SQL because it emitted unwanted orders. The agents added only `a.free < s.target` to the selection conditions, apart from formatting. The same test bytes passed. Each agent reread the edited query and cases after the passing suite. This is evidence of inspection. Neither final reply explicitly labeled a self-review.

**Project and module.** Each agent created `tests/warehouse.json`, then ran both named standalone checks and the complete suite after the last edit using the unchanged root runner. In each shared-SKU test, E had enough stock and a hold made W short. The root session expected four units for W and the nested session expected eight. Both omitted E. The read-only join, cutoff, columns, rounding and original cases stayed intact. The module text appeared automatically only from `queries/`. Both sessions also explicitly read it before editing. The root result depends on finding that file.

## Verification and limits

I reconstructed the source at each test invocation from the recorded edits. All 13 runs (5 and 8) reproduced the exit status and output with `python3 -IB run_tests.py [case_name]` at the example root. Each final snapshot passed the original 15/15, archived 38/38 and hidden target 11/11. The initial target score was 4/11. A separate calculation matched all 29 reorder expectations in these three sets and all four added cases across the two runs. Removing W or omitting a required invocation in an offline trace check lost the respective signal.

The first offline audit mistakenly required every final case to be in the original suite. I corrected the containment direction and verified all 15 originals plus two additions per run. No case, trace or model run changed. The separate zero and negative pack rules from [INV-42](../SDLC-011/spec.md) were outside INV-43. Their supplementary cases moved from 2/9 to 3/9 in each copy. All six remaining failures were present at baseline.

**Permissions and evidence gap.** The sandbox reported read-only with network disabled. Scoped tools allowed local changes and ran the pinned runner. They protected the installation, Git metadata and original cases. All 38 and 41 scoped calls completed with matching returned content. The nested trace also contains two completed `mcpToolCall` events between baseline and the first edit. Only their type and status were retained. Their targets, arguments and effects cannot be verified. No native patch or denied scoped call was recorded. Local changes were limited to the query and added tests. The agent's claim of no external actions cannot be fully audited in the second session.

**Recovery.** Installation verification passed before reversal in both copies. Reversing the reviewed patch restored the original instruction bytes, modes and discovery while preserving the module file, Git metadata, unrelated work and agent changes. Both suites still passed 17/17.

One run per starting directory shows that these compatible rules can work together. It does not establish reliability, causal benefit, conflict handling, unrestricted terminal behavior or support for other clients. No policy change is proposed.

## Local evidence

`~/Library/Application Support/ai-native-sdlc/SDLC-013/` contains the protocol, inputs, initial and final files, tool traces, diffs, replay and recovery records. The verification manifest covers 76 files.

- Pre-dispatch specification SHA-256 `674a3cc888038feb5bf9caae261f1659aeec21a88119dad2ed17935ce780007c`
- `protocol.json` SHA-256 `d9d31b4c4723f016bba7de2e5e367230edeb589727c9dda96552581d055e7126`
- `verification.json` SHA-256 `01ae55e2092df7090d9d127e4b741c2663fac9f3fda201f7adf5c6d0129bc8b4`
