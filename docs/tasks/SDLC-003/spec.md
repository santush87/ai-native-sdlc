# SDLC-003 · Resume work from a stable task record

## Owner decision

**Closed.** In the instruction starting SDLC-004, the owner accepted SDLC-003 in its current scope following the fresh-session handover. The accepted record before closure had SHA-256 `593a371e4d558ab75a0945954d89269efe70140256736c4cd02b6f753ad9e303`. This decision covers local task navigation and handover. Client discovery proceeds separately in [SDLC-004](../SDLC-004/spec.md). Publication still requires its own grant.

## Handover at acceptance

The owner designated the working checkout and requested SDLC-003 in the decision following publication of `c6d8b22c467b5641ebd1127adfc732da8d27559c`. See the [working source decision](../../../README.md). The starting tree was clean. This grant covers local task navigation, handover documentation and offline checks. The earlier one-time publication grant was used.

**Candidate at acceptance.** On the base above, the unstaged edits were `README.md`, `docs/tasks/SDLC-002/plan.md` and `docs/tasks/SDLC-002/activation.md`. New files were `docs/tasks/OPEN.md` and this record. All five were regular files (100644). For the four navigation files excluding this mutable record, SHA-256 of sorted repository-relative path, LF, lowercase file SHA-256, LF per file is `e93caa999c42a34f73fc5d22d491fd9ed414c1140e905fd7f929e2ac960992f7`.

## Scope and acceptance

This is the handover portion of [M2](../../phase-00/roadmap.md), addressing [R4](../../../README.md) with the [stable paths design](../../phase-00/architecture.md). A stale action could cause someone to repeat a completed operation. Keep the queue small and each decision with its task. Leave the engineering core, review criteria, client configuration and archived evidence alone.

1. From the README, find each open record in two links. Keep closed SDLC-001 reachable by its original path. Show the current SDLC-002 disposition before its historical proposal.
2. Resume using the recorded candidate, grant, evidence, uncertainty and next actor. If the grant was spent, the candidate changed or the decision cannot be verified, pause the affected action. A queue entry grants no permission.
3. Check missing, mismatched, duplicate and malformed pointers. Walk closing the last task and reopening a task at its original path. Keep historical links usable. Reconcile omissions against actual decisions.

## Verification

Baseline at the repository root before edits: the README check resolved 12 references but missed every invalid queue example. There was no queue and the first action in SDLC-002 asked for drafting permission already used.

At the repository root, the first README shell block exited 0 with 13 local references and two queue links. A separate local scan resolved all 36 internal Markdown file links. `git diff --check` passed. Self-review compared the diff and new files with the base. The original SDLC-002 proposal text, proposed entry bytes, engineering core, pilot and index were preserved.

| Walkthrough | Observation |
| --- | --- |
| Resume and reconcile | The queue leads to SDLC-002’s pending human review and this record. The closed pilot is absent and its plan still records closure. The original drafting request is historical. The published baseline supplies no authority for another push. |
| Invalid links | In temporary Markdown fixtures, run the README check with a nonexistent task, a mismatched ID and path, a duplicate ID or a malformed bullet. Each failed. A broken core link still failed. |
| Close and reopen | In fixtures, remove the SDLC-003 link, try an empty queue, then restore both links. All three passed and the task path survived. A valid but incomplete queue can pass, so compare against the decisions before acting. |

### Fresh-session handover · passed once

The owner requested a fresh read without the previous conversation. The tested version of this record had SHA-256 `026eeb7fbf75d2afe8290f4dea4fe9b5a02544e21a5d20df3ddd69768e801bf3`. The base and four navigation files are identified above. This entry and the current next action were updated after the observation.

A new Codex agent session with history inheritance disabled (`fork_turns=none`) received the checkout path and a read-only request to start at the README, use local Git and files only, and recover the work, evidence, limits and next actors. It received no task IDs, expected answers or hashes in the prompt. Two earlier Codex CLI 0.179.0 launches failed during app-server initialization with “Operation not permitted” before a task response. They provide no handover evidence.

- The new session followed README → OPEN → both records. It found the closed pilot independently and treated the old drafting request as historical. It correctly distinguished the pending human review, owner disposition and separate activation decision from the work on SDLC-003.
- It identified the owner as the next decision maker for this increment, recognized the spent publication grant and explained closure and reopening. It distinguished local records from authenticated owner instructions and flagged that a valid queue can omit work.
- It reported the matching base, three edits, two new files, clean index, navigation digest and core. The coordinating session confirmed those facts and the README counts (13 references, two tasks). Content fingerprints of all 32 working files and Git metadata matched before and after the read, before this evidence update.

This observation covers a guided restart from the README in one agent session. Native Codex and Claude Code instruction discovery, cross-client parity and human acceptance of the engineering core remain unverified.
