# SDLC-002 · Core engineering foundation

**Draft for owner approval.** The current grant covers this specification and its plan. The owner accepted SDLC-001 as an exploratory tie. Its fragment stays at its historical path as evidence. The owner’s engineering requirements and accepted architecture supply the basis for this proposal. [Pilot decision and evidence](../SDLC-001/evidence.md) · [Architecture](../../phase-00/architecture.md)

## Intent and risk

A developer returning to a bounded change with Codex, Claude Code or just a local checkout should be able to identify the authorized work, the observable success criterion, the project’s verification command and the next permitted action. A reviewer should be able to distinguish what ran from what was inferred.

Proposed exposure is **L2** for drafting shared engineering policy. Authoring is reversible and modest in complexity. Future discovery by default changes guidance for every session in the repository. The owner reviews that effect separately. Risk measures the consequence of a mistake, complexity informs decomposition, and an attributable grant determines which actions are permitted.

## Proposed deliverables if authorized

| Location | Responsibility |
| --- | --- |
| `core/engineering.md` | One concise canonical source of mandatory engineering standards for both clients. Cover scope and stop conditions, observable requirements, test integrity, risk-based review, verification and handover. Preserve the accepted experimental `core/entry.md` byte for byte. |
| Repository `README.md` | Project-owned navigation and local verification commands with working directories, prerequisites and expected outcomes. Point to existing on-demand design material for examples. Keep evaluation commands in the pilot area. |
| `docs/tasks/SDLC-002/{spec,plan}.md` | Permanent intent, decision, grant, candidate, checks, outstanding uncertainty and next action. Reuse an existing record for handover. A small isolated fix can use its issue or test plus the result. |
| Root `AGENTS.md` and `CLAUDE.md` | Propose the two thin entries as text in the task record for review. Both resolve to the same repository-relative canonical file without a skill. Installation at a discovered path requires explicit activation approval. |

Queue tooling, a new document per capability, packaged skills, native hooks, CLI/bootstrap, consumer adoption and releases are outside this increment. A task link in the README is enough at this scale. Either client and a human should be able to follow explicit paths. A static walkthrough establishes navigation only. Native discovery, instruction precedence and behavioral equivalence remain untested.

## Acceptance criteria for a future candidate

1. **One authority source.** Each proposed entry reaches the same bytes. Mandatory text is readable in one short file. Examples and optional reviewer prompts have a separate, on-demand location. No entry points to the pilot fragment or relies on an evaluation service.
2. **Specification and test integrity.** For a behavior change, a reader can identify an independently sourced expectation, an appropriate normal case, a discriminating boundary or failure case, and recovery where state can persist. The proposed loop requires a meaningful RED on the original behavior, the smallest GREEN change, adjacent regressions, and refactoring only with checks kept green. For prose or an unusable runner, record the applicable walkthrough or blocker. A genuine expectation correction requires preserving the original evidence, independent justification, appropriate authority and rerun.
3. **Bounded autonomy.** A reviewer can decide which in-scope edits and retries may proceed, which material change requires the owner, and when independent review is warranted. Review the candidate and original expectations independently for changes to shared authority or important uncertain behavior. A self-review is identifiable. Neither a reviewer nor a new rule can expand a grant.
4. **Verification and continuity.** A fresh reader can use project-owned local commands, identify the tested revision or content digest, separate failed, skipped and unverified checks, and resume with the last reliable result and next permitted action. Core drafting and acceptance walkthroughs remain available with all model access unavailable.
5. **Self-governance and improvement.** Trace a proposed rule to an observed failure or an explicit owner standard, its expected counterexample and its maintenance cost. Keep the prior accepted revision authoritative until the owner adopts the reviewed candidate. Record the outcome and narrow or drop guidance that fails to help.

**Evidence vocabulary.** Mandatory standards are obligations adopted by the owner. Optional guidance offers examples a project can omit. Technical enforcement requires an exercised mechanism such as a write denial or exclusive reservation. Observed agent behavior is attributable to a named trial and scenario. Claims that an entry will be discovered, a rule will improve behavior, or a method will generalize remain hypotheses until tested. The [plan](plan.md) assigns a check to each criterion.
