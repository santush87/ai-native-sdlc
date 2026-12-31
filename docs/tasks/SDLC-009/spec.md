# SDLC-009 · Prepare the first controlled project pilot

## Current handover

**Futboria selected for a read-only assessment. Pilot task and installation pending.** The owner accepted [SDLC-008](../SDLC-008/spec.md) in its tested scope. The initial assessment covered existing instructions, workflow and tests. No project files were changed. Next, confirm one small task with the owner, recheck the target state and present the proposed diff, tests, recovery and review requirements before requesting installation approval.

[SDLC-002](../SDLC-002/plan.md) still awaits independent human review of its earlier bytes. Its [activation proposal](../SDLC-002/activation.md) covers the framework repository only. This pilot would use Codex on macOS. Claude Code remains deferred.

## Candidate

The local `~/Library/Application Support/ai-native-sdlc/SDLC-009/candidate/` contains just `manifest.json` and [core/engineering.md](../../../core/engineering.md). Use the exact manifest digest as the local revision. The base commit `c6d8b22c467b5641ebd1127adfc732da8d27559c` contains an older core. Preserve the inactive draft heading. This preparation created no tag or release.

| File | Expected SHA-256 |
| --- | --- |
| `manifest.json` | `ad696a4c43381335e2582f19c2e8946a73574a6decaf88e75c411eddbd1ab5e2` |
| `core/engineering.md` · 5,768 bytes | `35534f364b695900333c12bfac8e7bb78d2634da02058ec82ce6d35614bfd49b` |

The verified manifest predates the repository transfer. Preserve its original source field and digest. Use the [current repository](../../../README.md) for new revisions. A replacement manifest needs its own digest and verification.

The [manual adoption procedure](../../phase-00/architecture.md) applies. Validate exact inventory, ownership, regular files and both digests before each use. The project owns its commands, local rules, task record and entry. The framework manages only `.sdlc/engineering.md`. Generate the local `.sdlc/lock.json` for the reviewed project and record the entry hash separately. Never copy the example lock.

## Proposed pilot

Select a quiet, owner-controlled checkout with a fast offline test and synthetic data. Prefer one reproducible boundary defect in a pure function. For example, check whether a report includes its final day. Keep an existing neighboring case as a control. Exclude credentials, access control, billing, migrations, live data, deployments and active releases.

1. **Read-only preflight.** Identify the real path, HEAD, branch, index, dirty and untracked paths, applicable entries, overrides, skills, task state and repository rules. Identify the client, data allowed to reach the provider, available disk and memory, test commands, expected behavior and last reliable baseline. Mark any checks requiring writes as pending. Stop on conflicting ownership, path aliases, links, unclear scope or unavailable required checks. Preserve unrelated work.
2. **Preview outside the target.** Record original bytes, modes and absences. Show per-file forward and reverse diffs. Propose a short relative reference to the pinned core in the existing entry only if compatible. Keep one local workflow and one task record. Resolve any overlap with the owner. Never silently replace an entry or add a competing lifecycle.
3. **Owner decision.** Treat changing default guidance as L3 shared authority. Bind the attributable grant to the candidate, target preimage, exact paths, task, allowed data and actions, two-session limit, required checks, independent review and recovery. Apply the [review rules](../../phase-00/workflow.md). A changed candidate or target requires reassessment. Approval of this preparation grants no writes or model access in the project.
4. **Only under that grant.** Ensure exclusive access. Run the unchanged baseline, recheck preimages, copy the core, apply the reviewed entry change, validate hashes, discovery and baseline, then write the lock last. Verify effective guidance from the root and actual module. Stop before product edits on shadowing, truncated guidance or unexpected permissions.
5. **Observe one task.** In session one, verify the full core read, baseline, meaningful RED before the fix, GREEN with unchanged expectations and relevant regressions. Leave a concrete acceptance check for a fresh session in the project's existing task record. Session two receives the task ID and checkout only. Require it to read the record before editing, recover decisions and limits, perform that check and report remaining work. Distinguish observed actions from operator replay.

## Exit and recovery

Pass requires the checks above, preserved local rules and tests, no unauthorized attempts, an accurate handover and verified recovery. Record the diff, failures, checks, interventions and reviewer findings in the project task record. A missing result stays open. Code acceptance, continued installation, integration and release are separate decisions.

Propose temporary use with removal at the end. On a stop or interruption, compare each affected path with the saved preimage and proposed bytes. Reverse only recognized pilot edits within the grant, restoring the entry first. Preserve product changes, task evidence and unrelated files. Stop on unknown bytes. Confirm the original discovery behavior with a local startup diagnostic and rerun the baseline. Never reset a checkout to remove the pilot.

## Preparation evidence

**Self-review.** The manifest and core matched both SDLC-008 receipts. Five altered source fixtures were rejected. A synthetic project with an existing entry passed ten checks covering preview conflicts, a pause before lock creation, validation before lock, refusal after a local entry edit and selective removal with an unrelated new file. This exercised file handling only. Target-specific discovery, tests, rollback and review remain pending. Local `SDLC-009/verification.json` SHA-256 is `078e2bbc85f06885e9550c3a9573ae4bd4e64b2cf67f207f4b30ef25c4b781bd`.
