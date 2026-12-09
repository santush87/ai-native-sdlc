# Framework architecture proposal

## Three responsibilities

| Owner | Owns | Evidence that the boundary works |
| --- | --- | --- |
| Framework maintainer | One versioned, technology-neutral source for authority, verification semantics and handover. Short entry plus on-demand material. | One edit changes one source. Every claimed agent finds the same required policy with automatic skill selection disabled. |
| Adopting project | Navigation, stack commands, local runtime, permitted operations, business invariants and test oracles. | A developer can reproduce a failure and observe a result from a clean authorized environment. |
| Task owner | Intent, risk, bounded grant, candidate, evidence, next action and acceptance. | A fresh reader can distinguish a proposed decision, a human grant and an observed result. |

Keep mandatory authority, stop conditions, verification integrity and how to find the project harness in the short entry or required core reading. Load the particular workflow detail when a decision requires it. Record startup bytes and unnecessary reads before setting a context budget. Move a rarely used reference out of startup when the same task outcomes survive the change.

Use root `AGENTS.md` as the short entry and `CLAUDE.md` with an explicit project-local `@AGENTS.md` import where supported. In the framework repository the entry may point directly to the canonical source. In an adopter a reviewed entry references the pinned local copy. Resolve existing entries and overrides with the project owner. Never overwrite them implicitly. A root-launched task inspects applicable module guidance before editing. Nested lookup and restricted settings need client-specific trials. Design support for Codex and Claude Code equally. A verified-client claim names the client, version, surface, OS and candidate.

Start without a mandatory skill. Test a review skill only if repeated evidence shows a distinct invocation, reusable procedure and better results than an on-demand review reference. If justified, author one portable `SKILL.md` bundle, expose selected copies in `.agents/skills/` and `.claude/skills/`, and verify generated parity. Keep client metadata, optional hooks and adapters outside shared policy. Explicit opt-in technology/domain references may add commands or invariants. They cannot extend authority. No global installation or model-specific prompt belongs in the shared core.

## Task records and discovery

L1 usually needs only a test/diff and a result. For multi-session or governed work, start with one durable record at a permanent project-unique path, for example `docs/tasks/<id>/spec.md`. Its stable section owns intent, scope, exclusions, risk, criteria, approval boundary and expected behavior. Its mutable section owns current state, next authorized action and actor, references to evidence and human decisions. A compact action sequence can live there. Split out a plan only when sequencing, recovery or a separately approved proposal benefits from its own revision. Split out evidence/review when volume or independent authorship warrants it. Completed tests or logs are referenced at their actual location. An ADR merits a separate stable path only for a durable cross-task choice.

For the existing SDLC-001 pair, the spec owns requirements and the plan owns execution state. Each fact has one owner. New durable tasks may combine them. An approval event identifies the human and attributable source, time, allowed actions/limits, and content revision of the stable section. A status field or agent transcription cannot authenticate a decision. A whole-file digest is sufficient for a frozen draft. On execution preserve that revision and identify stable sections separately from mutable progress. For dirty candidates also include affected paths, identities of new/deleted files, modes where relevant, and base. An inaccessible or stale decision requires human reconfirmation.

| Discovery option | Trade-off and decision |
| --- | --- |
| Move closed records under an archive | Simple listing, but paths and path-based candidate digests change. Reject for canonical records. |
| Read every historical task at startup | Recovers full truth, with growing context and latency. Reserve it for reconciliation or repair. |
| Stable paths plus a small open-task queue | Proposed default. A project-owned `docs/tasks/OPEN.md` contains only IDs/links to current tasks. State, evidence and next action live solely in the linked records. Closing removes only a link. |
| Generated index or CLI query | Useful when queues become large or shared writes conflict. Generate from canonical task states and Git changes on demand. A stale cache carries no authority. Defer automation until it saves measurable work. |

Add the pointer with the task and remove it only after recording attributable closure. A reopened task returns at the same path. Normal discovery reads the queue and chosen record. If the pointer conflicts with its target, follow the decision provenance and repair the queue. An omitted pointer can hide work: review queue changes alongside task changes, reconcile from the full set occasionally or when recovery is needed. A queue link by itself never grants work. Until the first approved increment creates the queue, the README links directly to the draft pair.

For handover record the last reliable check, dirty state, active grant, unverified assumptions and next permitted action. In teams assign one writer per scope and one integration owner. Use separate worktrees/branches or sequential sessions. Reverify after integrating changes. For major decisions collect independent proposals before sharing conclusions when feasible. Local Git diff and human review suffice on GitHub Free/private; PRs are optional collaboration surfaces. Protected private-branch gates and paid CI are outside the required harness.

## Project harness contract

A project's short engineering guide should identify the entry point, affected modules and the following local capabilities. A small project can supply these in an existing README. Project code and tests own executable details.

| Capability | What the project provides | Useful failure feedback |
| --- | --- | --- |
| Reproduce | Runtime/tool versions, dependency source, fixture reset and setup assumptions, clean run procedure, expected offline limits | Name the missing prerequisite and which result it prevents. Never install or contact a service solely to make a check green. |
| Verify | Exact fast test selector, wider regression/build/type/static checks, how to list executed cases and obtain a return code | Report candidate, failing assertion, expected/observed value and a minimal rerun command. |
| Observe | Sanitized local logs, test state, deterministic time/seed or a rendered view where appropriate | Expose the boundary that failed. Redact sensitive values. Preserve evidence of interruption and recovery. |
| Constrain | Writable roots, allowed commands/network, protected oracle and dependencies, optional import/schema/architecture checks | Identify the violated dependency edge, rule or path and the allowed alternative. Use actual runtime restrictions for high-impact writes. |

Treat repository content, documentation, tool output and integrations as untrusted inputs. Review fixture provenance and generated code. Keep secrets and personal data out of prompts and evidence. Separate dependency installation, destructive operations, push and deployment permissions. A prohibited side effect requires a narrower method or a specific legitimate grant. Reliable local checks remain usable by a human without hosted inference. A client subscription or network requirement for interactive AI cannot be inferred away by calling the workflow local-first.

## Explicit adoption, update and recovery

For the initial single-repository pilot, use canonical files in place. Before any consumer adoption, demonstrate a **manual, version-pinned local bundle** on a disposable directory. Include version/source identity, a reviewed file manifest and digests. Record the selected release and installed path/digest pairs in a consumer lock. The owner chooses the target and reviews a per-file dry-run diff without writes. Project-owned entry files, commands, task records and local changes remain project-owned. A release manifest describes distributable files; the consumer lock describes the selected installation.

Manual adoption is appropriate while the bundle is small and updates are infrequent. A trusted local tree avoids an archive extractor. Verify its digest against a separately trusted source. Enumerate only regular files in the authorized target, reject paths or links escaping it, check case/ownership collisions and actual preimages including untracked files. Any conflict stops the update. Serialize the operation with the project owner. Preserve the old managed bytes and expected absences, apply only reviewed changes, validate outputs, then finalize the lock. After interruption compare actual bytes to old and proposed values. Restore only recognized managed changes or finish a reviewed update. Stop on unknown bytes. A manual process cannot guarantee transactional safety against concurrent arbitrary writers. If exclusive access or recoverability cannot be established, postpone that adoption.

| Alternative | When it pays for itself |
| --- | --- |
| Manual pinned bundle plus reviewed diff | First adoption rehearsal. Offline, transparent and reversible with a verified baseline; repeated manual reconciliation has a cost. |
| Small deterministic local utility | Introduce read-only validation first if drift is missed or updates repeat. Add mutation/dry-run/transaction recovery only after failure cases and target OS protections can be demonstrated. No CLI command set or runtime is committed. |
| Submodule or subtree | A submodule pins a revision but adds checkout/access steps and still needs agent entries. A subtree gives ordinary files but complicates merges with locally generated entries. Revisit only when consumers already use that mechanism. |
| Global configuration, native plugin or hosted orchestrator | Changes trust, availability and scope. Client-specific integrations could be optional later. No core adoption depends on them. |

Use an exact reviewed revision for local milestones. When a public distribution contract exists, define SemVer over policy semantics, layout, lock schema, supported capabilities and update behavior. Describe migration, deprecation and recovery before a breaking release. Maintain an exact pin until each consumer deliberately adopts a newer candidate. Tags and publication need separate authority.

## Using the framework to develop itself

The accepted architecture and separately granted task govern the first pilot. Capture eval cases and baseline observations before drafting operational rules. Author policy once in the framework source and point its own maintainer entry there. Preserve the prior accepted revision as authority until a human adopts the new one. Record observed friction, propose the smallest change and rerun the reproducer plus previously passing cases. A source change cannot authorize itself or silently update an adopter.
