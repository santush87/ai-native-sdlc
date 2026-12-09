# Engineering workflow proposal

## Establish who may act

Classify the credible consequence of a wrong change. L1 is isolated and reversible, L2 changes a meaningful contract or crosses a boundary, and L3 can affect access, sensitive data, irreversible state, safety or shared authority. Complexity estimates help split work. Uncertainty calls for a bounded investigation. Neither grants write access. A ten-module mechanical rename may need a detailed plan and ordinary privileges. A one-line authorization change can be critical.

| Exposure | Grant and stop condition | Evidence and review |
| --- | --- | --- |
| L1 | The task request or a documented standing convention can authorize specified paths, actions and limits. Proceed inside that boundary. | A focused check and short report normally suffice. No compulsory task folder or independent reviewer. |
| L2 | Identify intent, criteria, exclusions, affected surfaces and allowed actions. The owner can approve this directly in a request or accept a proposed revision. Ask again only for a material change. | Record expectations, checks and review of the diff. Use independent review for significant uncertainty, cross-boundary changes or project policy. |
| L3 | Obtain an attributable grant for the identified scope, risk, operations, required checks and recovery. Critical execution and release require explicit authority covering the actual target. | Include negative cases, recovery evidence, residual risk and candidate-specific review. Use the exception rule below if an independent reviewer is unavailable. |

A reusable convention names the owner, covered task classes, allowed operations, directories, exclusions and how it expires or is revoked. Confirm it applies to the present candidate and environment. Human approval binds a scope and identifiable spec/plan revision; a hash identifies content only. An agent may inspect, choose implementation details, add tests and retry within the grant. It may raise risk. It cannot grant approval, reduce the risk classification to pass a gate or change the definition of success. Stop affected work when requirements, architecture, access, risk, intended oracle, recovery, cost or permitted destinations materially change. Resolve ambiguity that changes outcomes with the owner. Reordering steps or adding an equivalent diagnostic stays within the plan.

Independent review is mandatory when required by the approved spec, policy or external obligations. Otherwise at L3 the owner may explicitly accept an unavailable reviewer for an identified candidate, recording rationale, residual risk and compensating checks performed. Label self-review. An exception cannot waive mandatory security checks, failed required verification, necessary recovery evidence or legal and contractual obligations. A changed candidate needs a new disposition. A second agent can independently review the baseline, spec, raw evidence and diff without seeing the author's conclusions first. The owner decides material disagreements. An ordinary task can use one developer and one agent.

## Specify the oracle before changing behavior

Define what an observer should see, where, and why. Derive expected results from approved criteria, a domain reference, an independently worked example or an invariant. Record the source, selected inputs, expected outcome and applicable tolerances before implementing that behavior. If two plausible interpretations imply different outcomes, resolve the ambiguity before writing a test that silently picks one. For an L1 fix the test itself and its baseline run may be sufficient.

Select cases by asking what could cross a boundary or violate an invariant. For each affected surface choose a normal path, its most informative counterexample and any material recovery path. Record why a high-impact category was omitted. Do not copy a full checklist into every task.

| Signal in the change | Cases worth selecting |
| --- | --- |
| Value or representation | Ordinary, empty/missing or invalid input, exact limit and adjacent values. For money or rounding, use an independently calculated expected result and explicit precision. |
| Business rule, identity or time | Invariants over valid states, allowed and rejected transitions, unauthorized actor/resource, expiry equality, offset or daylight-saving transition if local time affects the rule. |
| Shared or durable state | Duplicate requests, concurrent ordering, transaction rollback, partial persistence, interruption and safe retry. Compare visible state before and after the operation. |
| External or evolving boundary | Dependency timeout/unavailability, recovery, old persisted data or client compatibility. Exercise the original regression and a nearby unaffected case. |

Example: a reservation valid until an exclusive deadline should work just before it and fail at equality. Add a timezone case only if local-time conversion participates. For large input spaces, derive properties from domain invariants. Use controlled fault injection when timing or dependency failure drives behavior. Keep the reference calculation independent of the production function.

## Test-first feedback loop

1. **Baseline.** Identify the base revision, relevant dirty files, test command, runner configuration, fixtures and environment. Run relevant existing checks where feasible. Record known failures and select previously passing checks that protect nearby behavior. Diagnose an unusable environment or report the gap.
2. **RED.** Add or select a test that exposes the intended behavioral difference. Run it on the unchanged implementation and inspect the failure reason. Capture the expected/actual observation, command and candidate identity. A broken runner, unavailable dependency, bad fixture or unrelated error is an infrastructure or test problem. For a new interface, an expected missing contract can serve as RED only when the harness is independently known to work and that exact absence is the specified gap.
3. **GREEN.** Identify the expectations and runner inputs by Git revision or a local manifest/digest that includes untracked files. Implement the smallest general behavior that satisfies the spec. Run the same check and the selected pass-to-pass checks. Exercise an unseen input or invariant where examples are easy to hardcode.
4. **REFACTOR.** Simplify under the same expectations. Rerun affected checks and review implementation, verification inputs and production configuration together. Record fail-to-pass, pass-to-pass and remaining gaps against the final candidate. A later change reopens affected evidence.

If a proposed test passes on the baseline, investigate whether the behavior already exists or the test misses the defect. Avoid creating a false RED. When reproduction is genuinely unavailable, record attempts, choose the strongest alternative oracle and disclose the residual gap. Required evidence remains a gate until satisfied or legitimately revised.

| Work without a useful executable RED | Verification-first alternative |
| --- | --- |
| Behavior-preserving refactor | Establish characterization/invariant and contract checks before editing. Compare pass-to-pass behavior on representative inputs. |
| Documentation or research | Define questions, source quality, concrete examples, link/consistency checks and known uncertainties before drafting. |
| Visual or interaction design | Agree observable states, reference, device/viewport and accessibility criteria. Compare rendered evidence and obtain human judgment where needed. |
| Configuration, dependency, migration or release | Define build or contract baseline, compatibility, rehearsal and recovery expectations. Use an isolated environment and explicit release authority. |

## Protect the meaning of a pass

Before GREEN identify assertion code, expected data and snapshots, fixtures/mocks, selected suites, discovery filters, runner settings and CI entry points. Compare these and the executed case inventory with the baseline. A green exit after zero tests or substitution of the dependency under test is a verification failure. Inspect skipped/deleted tests, weaker assertions, updated goldens, exclusions, coverage losses on the changed paths and hardcoded production branches. Coverage helps locate gaps. A universal percentage does not establish correctness.

| Mechanism | What it establishes | Boundary |
| --- | --- | --- |
| Written scope and review | Identifies protected expectations, authorized edits and who decides exceptions | Behavioral guidance alone cannot block a write. |
| Baseline plus diff | Git tree/diff or a separately retained digest inventory exposes changes to tracked and untracked verification inputs | A baseline editable by the same actor can be rewritten. An unreviewed digest or unchanged test can still encode a wrong expectation. |
| Independent execution | Run protected expectations from a trusted copy on the candidate, including undisclosed variants when justified. Inspect the executed case list and raw result | Helps detect overfitting, fabricated reports and runner changes. A flawed grader can still mis-score a correct solution. |
| Runtime isolation | Where warranted, an operator gives the implementation process read-only access to the oracle and writable access only to authorized code. Verify that every available write route respects the restriction | Narrow native pre-tool hooks can reject covered calls. Their coverage varies by client and entry point. A hook or a local Git convention alone does not isolate a filesystem. |

**Correct a test deliberately.** Preserve the old expectation, failure and proposed diff. Determine whether the spec changed, the prior expectation was wrong, or the fixture was invalid. Justify the correction using evidence independent of the new code. A changed requirement or relaxed success criterion requires an attributable owner decision before use. A fixture repair that preserves an already authorized expectation can proceed within scope, with evidence of the original defect and the same behavior check rerun. If equivalence is uncertain or the change weakens a gate, stop and request a decision. Show old and new results where feasible and rebaseline explicitly. Adding a new in-scope case is permitted without a new approval when existing expectations and coverage remain intact.

## Verify, accept and learn

Evidence records criterion, base/candidate, command or manual procedure, environment, expected/observed result and scope. Report passed, failed, deliberately skipped and unavailable checks separately from unverified assumptions. Agent prose or agreement cannot substitute for execution. Report a dirty baseline, failed attempt or ambiguous result alongside the successful rerun.

The owner accepts an identified candidate against its evidence and remaining risk. Release readiness also needs the release identity, compatibility, recovery and release authority. A candidate change triggers targeted reverification. Bring escaped defects, misleading passes and repeated friction back as scoped tasks with a reproducing case. The [delivery plan](roadmap.md) defines how to evaluate a proposed rule change.
