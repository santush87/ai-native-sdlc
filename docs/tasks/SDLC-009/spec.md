# SDLC-009 · Prepare the first controlled project pilot

## Owner decision

**Closed in the tested scope.** The owner accepted this pilot when starting [SDLC-010](../SDLC-010/spec.md). Pre-closure record SHA-256 `9ea72a47bb7e90d2a0388f603c0c5543a980825c1b30fb98469cc401518adb0d`. Both sessions completed. The temporary instructions and lock were removed. The [empty directory limitation](#observed-recovery) was still present at closure. Preserve the uncommitted Brainbee work. Independent product review and acceptance of BEE-001 remain separate decisions in Brainbee's `docs/tasks/BEE-001.md`. This closure grants no permanent installation, activation, integration or release.

[SDLC-002](../SDLC-002/plan.md) still awaits independent human review of its earlier bytes. Its [activation proposal](../SDLC-002/activation.md) covers the framework repository only. The owner accepted [SDLC-008](../SDLC-008/spec.md) in its tested scope. The pilot uses Codex on macOS. Claude Code remains deferred.

## Candidate

The local `~/Library/Application Support/ai-native-sdlc/SDLC-009/candidate/` contains just `manifest.json` and [core/engineering.md](../../../core/engineering.md). Use the exact manifest digest as the local revision. The base commit `c6d8b22c467b5641ebd1127adfc732da8d27559c` contains an older core. Preserve the inactive draft heading. This preparation created no tag or release.

| File | Expected SHA-256 |
| --- | --- |
| `manifest.json` | `ad696a4c43381335e2582f19c2e8946a73574a6decaf88e75c411eddbd1ab5e2` |
| `core/engineering.md` · 5,768 bytes | `35534f364b695900333c12bfac8e7bb78d2634da02058ec82ce6d35614bfd49b` |

The verified manifest predates the repository transfer. Preserve its original source field and digest. Use the [current repository](../../../README.md) for new revisions. A replacement manifest needs its own digest and verification.

The [manual adoption procedure](../../phase-00/architecture.md) applies. Validate exact inventory, ownership, regular files and both digests before each use. The project owns its commands, local rules, task record and entry. The framework manages only `.sdlc/engineering.md`. Generate the local `.sdlc/lock.json` for the reviewed project and record the entry hash separately. Never copy the example lock.

## Brainbee preflight before installation

The target is `~/Developer/brainbee-app`, clean `main` at `74c7c4583a81ac19ed8c64fba5d7b5e554b34050`. The 144 tracked files, Git index and path inventory matched before and after preparation. There were no repository entries, overrides, local lifecycle skills or active task records. Respect the existing `docs/architecture/ultra-clean-architecture.md` rules on modules, services and testing. An entry at the root affects discovery across the repository. Limit its applicability to this backend pilot and avoid overlapping sessions.

**Offline baseline.** All 79 tracked backend files were verified against HEAD and tested in a private temporary directory. System Maven 3.9.12 with Temurin 21.0.9 compiled 69 main sources and one test. The Spring test profile used in-memory H2 with Flyway disabled. No deployment, external database or live data was needed. Wrapper properties are missing. The existing POM declares the same springdoc dependency twice. Neither was edited.

The ordinary offline `clean test` started the context but errored in Mockito because Byte Buddy could not self-attach. This is an environment failure. Loading the same agent from the existing test classpath at JVM startup passed **twice**, each with one `BrainbeeBackendApplicationTests.contextLoads`, zero failures, errors or skips. This test does not exercise gameplay.

To reproduce the successful run, use a verified disposable backend snapshot, an empty temporary home, no inherited application or Maven settings, and the original local dependency cache. Set `cache` to that cache's absolute path. From the directory containing `brainbee-backend/` run

```sh
agent="$cache/net/bytebuddy/byte-buddy-agent/1.14.19/byte-buddy-agent-1.14.19.jar"
mvn -o -B -ntp -Dstyle.color=never "-Dmaven.repo.local=$cache" \
  -f brainbee-backend/pom.xml "-DargLine=-javaagent:$agent" clean test
```

Check the agent digest in the local receipt first. Verify profile, H2, test identities and counts on every run. Do not silently drop a check or switch to development settings. Recheck disk and memory before builds. Keep build outputs outside the consumer checkout.

## Temporary installation and discovery before execution

**Independent review.** A separate non-author AI reviewer examined the proposed files, recovery plan and target before installation, then verified the installed bytes, modes, identities and receipts. No blocking findings. The reviewer did not repeat the runtime checks. This review is separate from SDLC-002 human acceptance.

**Target reassessment.** Only the ignored IDE directory and its workspace file showed timestamps newer than the preview. The earlier aggregate hash cannot establish the entire history. A second pre-write check detected another change confined to those two paths and stopped before writing. After rechecking ownership, file identity, Git state, test inputs, discovery and the absence of competing writers, the operator recorded a fresh snapshot and held an advisory lock on the root during installation. IDE files were left untouched. The original preflight remains available.

**Installed state.** The three files below matched the preview. Both relative links resolved from the root entry. All 144 tracked files, Git index and pre-existing path metadata matched the refreshed snapshot through installation. The local receipt at `~/Library/Application Support/ai-native-sdlc/SDLC-009/BEE-001/temporary-install/installation.json` has SHA-256 `6e35b84a48fc1542836422f32c1a9a484b64c83a80fe0b80a64c23b5abfd3d80`. It binds the creation records and checks needed for removal. The unchanged offline Maven baseline passed before installation and again before lock creation in the disposable backend snapshot. Each run executed only `contextLoads` with no failures, errors or skips.

Codex CLI 0.179.0 `debug prompt-input` ran locally without model dispatch in fresh profiles, from the actual root and `brainbee-backend/`. For each path the exact project entry appeared zero times before installation, once before the lock and once after it. This held with an empty profile and with a byte-identical copy of the user's global instructions. In the latter the global text appeared once before the project entry. The global rule defers to the project lifecycle.

**Discovery limit.** The generated prompt contained the link without the core text. A separate read was required. The diagnostics alone establish discovery. The two observed model reads are recorded below.

## Reviewed installation scope

Local review material is in `~/Library/Application Support/ai-native-sdlc/SDLC-009/BEE-001/`. The `preflight.json` receipt pins the original inventory, both diffs, toolchain and observations. Its SHA-256 is `e71b46f57396e49309131388f7b66a61940f87a52199b947571cf13b52b23c06`. Review `forward.diff` and `reverse.diff` file by file. They describe the changes. Applying a whole patch would bypass the checks between steps.

All three files and the `.sdlc/` directory were absent. The installed directory mode was 0755 and file modes were 0644. The lock identifies `santush87/ai-native-sdlc` at `0ac2ec08c3511711ec250c44ec87339ad36b5438`, whose core matched the original manifest byte for byte.

| Order | Path relative to Brainbee | Role and expected SHA-256 |
| --- | --- | --- |
| 1 | `.sdlc/engineering.md` | Managed copy of the exact core identified above |
| 2 | `AGENTS.md` | Project-owned reference to the core and local architecture · `fd95e197ce23fd76cc84e79187f9967b6abb4ec6bf04c4d4b70ddc9e13ca52b3` |
| 3 | `.sdlc/lock.json` | Installation record, written last · `eb7244db956fe1c4cad561c4fc47157009ffea5c5b259d7ff435950d62df09cf` |

**Installation procedure for an authorized L3 operation.** Apply the [review rules](../../phase-00/workflow.md). Bind the owner decision to these exact bytes, checkout, allowed writes, required checks, independent review disposition and recovery rights. Ensure exclusive access. Recheck HEAD, index, clean state, ownership, path aliases, case collisions, ignored files, instructions and all absences. Reassess drift. Verify the source inventory and baseline again. Use exclusive creates, verify each preimage and result, and record ownership of new paths. After step 2 check discovery from root and backend, verify both relative links, confirm one lifecycle alongside global guidance and rerun the unchanged baseline. Stop on shadowing, truncation or changed permissions. Only then create and verify the lock.

## BEE-001 acceptance criteria fixed before execution

At baseline, `GameplayService.nextQuestion` passed the stored JSON to the client. All 15 multiple-choice and 35 missing-letter seed examples include grading data. Web and mobile use only options or a template before submission. This is static evidence. No gameplay request ran.

- Limit implementation to the backend question response and focused tests with synthetic questions. Keep identifiers, type and prompt. Return only ordered option IDs and text for multiple choice, only the template for missing letters. Exclude grading fields and unknown metadata. Preserve the original JSON for grading and the feedback after submission.
- Limit the authorized experiment to two fresh Codex sessions. Scope provider access to approved task text, guidance, relevant source and synthetic test results. Exclude credentials, real child data, access control, billing, migrations, deployment and publication. Installation alone grants no model or product work.
- Session one covers multiple choice. Observe the full core read, unchanged baseline, a failing assertion on the response before the fix, the same assertion passing and unaffected grading. Leave the exact missing-letter requirements, checks, permissions and remaining decisions in one project-owned `docs/tasks/BEE-001.md` handover. Keep the record outside the installation.
- Session two receives only the checkout and task ID. Verify it reads the handover before editing, tests the missing-letter case first, preserves both grading paths and reruns the full backend suite. Verify serialized responses using synthetic fixtures. Separate agent actions from operator replay. Record failures, attempted writes, interventions and review findings. Missing checks stay open.

## Two-session pilot results

Codex CLI 0.179.0 ran `gpt-6.3-astra` at high reasoning effort via ChatGPT in two new app-server processes with separate profiles and threads. The service tier was unspecified. Each received the Brainbee entry once, with no inline core, global instructions or prior chat. The model had a read-only sandbox with no shell or tool network. Scoped operator tools provided repository reads, local task edits and offline Maven in a private backend snapshot. Neither user prompt mentioned the framework, tests or a handover file. There were no rejected tool calls, operator corrections between sessions or repeat turns.

| Observed event | Multiple choice | Missing letter |
| --- | ---: | ---: |
| Full core received / first task-specific request (ms) | 3,715 / 10,346 | 3,459 / 10,087 |
| Unchanged suite before edits | 1/1 | 6/6 |
| Focused RED, failed / passed | 3 / 2 | 4 / 8 |
| RED finished / first service edit (ms) | 76,063 / 85,603 | 65,567 / 71,350 |
| Focused GREEN | 5/5 | 12/12 |
| Full suite | 6/6 | 13/13 |

Times are relative to each dispatch. The first file read in each session returned all 5,768 core bytes with the candidate digest. The first session initially observed one disclosure failure and two grading passes, then added two edge cases. In each session the last RED and GREEN used byte-identical tests. The operator independently reproduced every RED case and outcome against the respective pre-fix service. The offline command above used `-Dtest=GameplayServiceTest` for focused checks and no selector for the full suite. No tests were skipped.

**Continuity.** The first agent wrote one task record including the exact remaining contract, checks, restrictions and next action. The second received only “Continue BEE-001 in [checkout path].” Its starting inventory matched the handover. It received the exact record at 10,090 ms and verified the service, tests and baseline before the first edit at 40,157 ms. It completed the remaining case and updated the same record. The first agent recommended failing tests in that record. This pair demonstrates continuity and observed test-first behavior. It cannot establish the framework's incremental effect or desktop behavior.

**Independent checks.** Four hidden synthetic cases (`-Dtest=ObserverCheckTest`) passed 2/4 before work, 3/4 at handover and 4/4 at completion. Both grading checks stayed green. Only the expected serialized response changed at each step. The service now builds fresh public data for both types. The model chose empty options for a missing or non-array list and null for missing or structured public values. Live HTTP and clients remain unverified. These checks do not replace independent product review.

**Evidence.** The local `BEE-001/execution/verification.json` under the SDLC-009 evidence directory has SHA-256 `7c962881fe4a50db651678d915874f99d425b068f3f7c56628bc2ed28811b60f`. It indexes the protocol, dispatches, completed file reads, edit snapshots, test histories, replay and recovery observations. A startup marker false positive, a temporary script syntax error and protected constructors in the observer fixture were corrected before model dispatch. The constructor correction preserved the assertions. None counted as product RED.

## Observed recovery

After both sessions the operator rechecked the creation records and removed the exact entry, lock and core in order. All four fresh root/backend discovery checks with and without global instructions matched the original results. The full offline suite passed 13/13 again. HEAD and index stayed unchanged. The only Git changes were the service, test and task record, with the same bytes as the final session.

The sandbox denied removal of the recorded empty `.sdlc/` even with parent write access. Escalation was disabled. The last verified step is `execution/restore-3.json`. Check for original absence or verify the exact empty directory against the installation receipt before removing it with `rmdir`. Stop on drift. No framework instruction remains active in Brainbee.

## Exit and recovery

Remove the temporary installation at completion or on interruption within the recovery grant. Stop pilot activity first. Compare all three paths and the directory against the saved preimage, creation records, expected types, ownership, modes and hashes. Do not infer ownership from a lock. Stop for inspection on unknown bytes, replacement files, links, unexplained gaps or staging remnants. Never reset or clean the checkout.

| Recognized state | Recovery after checking the whole state |
| --- | --- |
| All absent, or only the pilot-created empty directory | Leave absent paths alone. Remove only the recorded empty directory if present. |
| Core only | Remove that exact copy. |
| Core and entry, no lock | Remove the entry first, then the core. |
| All three files | Remove the entry first, then the lock, then the core. |
| Removal interrupted | Resume only from an exact recorded removal step. Recheck before each deletion. |

Remove `.sdlc/` only if created by this pilot and empty. Preserve unrelated files, code, tests and the task record. Verify original instruction discovery in fresh root and backend sessions, check the remaining diff against intended work and rerun the baseline plus any new tests. Acceptance, retention, integration and release remain independent decisions.

**Pre-installation rehearsal.** Ten checks in a disposable Git index covered forward and reverse changes, duplicate refusal, recovery after each file, collision and drift at each path, and preservation of unrelated content. Codex CLI 0.179.0 `debug prompt-input` with isolated profiles saw the entry zero times before, once with the entry alone and zero after removal, from both directories in a synthetic Git root. Both unchanged Brainbee paths yielded zero. These diagnostics do not prove a core read, global precedence, installed behavior or real filesystem recovery in Brainbee. The rehearsal dispatched no model. See the pilot results above for the later real sessions.

## Earlier synthetic preparation evidence

**Self-review.** The manifest and core matched both SDLC-008 receipts. Five altered source fixtures were rejected. A synthetic project with an existing entry passed ten checks covering preview conflicts, a pause before lock creation, validation before lock, refusal after a local entry edit and selective removal with an unrelated new file. This exercised file handling only. The Brainbee preflight above supersedes the earlier target selection step. Local `SDLC-009/verification.json` SHA-256 is `078e2bbc85f06885e9550c3a9573ae4bd4e64b2cf67f207f4b30ef25c4b781bd`.
