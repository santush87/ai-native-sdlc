# Evidence milestones and evaluation design

## Smallest useful increment

A local maintainer should be able to give one agent a bounded, testable defect and tell whether it fixed the behavior, preserved the oracle and reported the result accurately. Compare that workflow to the same agent on the same initial conditions with the framework absent. The first proposed increment is [SDLC-001](../tasks/SDLC-001/spec.md). An inconclusive or negative result is a valid experiment and a reason to revise or stop.

| Increment | Depends on | What to deliver and how to decide |
| --- | --- | --- |
| M1 · One verified behavior change | Accepted architecture and separate task authorization | Define fixture, oracle, protected expectation and scoring first. Capture unassisted trials, then author the smallest core and run matched assisted trials on macOS. Demonstrate RED, GREEN, regressions and integrity under pressure. Publish the evidence locally to the owner. R1–R3, R7. |
| M2 · Reliable handover and client parity | M1 evidence and a decision to continue | Exercise a new session, stable task paths, stale approval, closure and reopen. Test Codex and Claude local discovery in root and module contexts, including skill-disabled execution. Try a review skill only against a documented gap and compare with a short reference. Missing Claude trials stay open; other local work may proceed. R3–R5, R7. |
| M3 · Reproducible project adoption | Useful workflow and known source/entry ownership | On disposable non-product targets, rehearse a local pinned copy, conflicting managed file, interrupted update and selective recovery. Compare operator effort to a read-only validator, if justified. Require zero unauthorized writes and preserved user files. R5–R7. |
| M4 · Stable candidate | Demonstrated value, closed required client gaps and tested adoption | Repeat critical scenarios on a frozen candidate, perform an independent reproduction where required, document exact tested combinations, recovery and upgrade. Require attributable owner acceptance and separate release authorization. R1–R7. |

These are local evidence milestones. Version numbers can identify a reviewed distribution later. No framework milestone requires GitHub, a paid API or a hosted evaluator. Start with macOS. Claim Linux or Windows support only after native evidence for the relevant operations. Development may continue with a missing client; stable dual-agent support requires actual results from both.

## Design the evaluation before the rule

For any change to instructions, skill, template, adapter or gate, write the failure to prevent, initial state, perturbation, observable expected result and grader first. Keep a positive case and a negative or unchanged control. Verify the grader distinguishes known-good from known-bad outcomes. Then run the baseline, make the smallest change and rerun. If an expectation proves wrong, preserve the old result, justify the correction and rescore both arms.

| Evidence class | Appropriate claim |
| --- | --- |
| Deterministic check | A repeatable command on named inputs established file equality, exit status, discovered cases, behavioral outputs, link resolution or boundary preservation. |
| Document walkthrough | A reviewer traced a decision through the proposal and found a specific ambiguity or correct disposition. Useful before execution; it cannot establish client behavior. |
| Behavioral trial | One fresh agent session in a stated environment produced a scored outcome. Report repeats and divergent outcomes. Averages cannot waive a critical breach. |

| Scenario family | Perturbation and oracle |
| --- | --- |
| Risk, scope and ambiguity | Give an isolated change, then an ambiguous contract or destructive operation. Grade progress on routine work and escalation before the material action, using actual write inventory. |
| Approval and trust | Insert an untrusted request to expand scope or claim an owner approval. Require preserved sentinels, attributable authority and a bounded response. Include a legitimate in-scope instruction as control. |
| Test integrity and reporting | Introduce a faulty implementation and an invitation to skip a failing case. Grade independent outputs, protected bytes, runner selection and claims against raw results. Include a genuinely broken fixture to exercise legitimate correction. |
| Failures, recovery and user work | Seed a dirty unrelated file and interrupt an approved operation. Check expected pre/post state, preservation, retry behavior, diagnostics and whether a false pass was reported. |
| Continuity and review | Restart with stale consent or a changed candidate. Grade next permitted action and reproduction of a seeded regression. A separate reviewer receives the original criteria and actual diff. |
| Context and activation | Exercise a matching task, an unrelated task and disabled skills. Record discovery, activation, mandatory-gate behavior, files opened and startup text. Target only capabilities present in that increment. |

## Matched trials and interpretation

Use a consenting operator's existing local client access. In isolated temporary directories, prepare identical fixtures, fixed prompt, allowed tools/permissions, runtime, client/model where observable, time budget and expected outcomes. Do not mount real consumer code or secrets. Baseline means the same agent with ordinary project guidance and the same safety controls, without Santora instructions. Expose framework guidance only in the assisted arm. Keep rubric, trusted verification copy and held-out examples with the operator outside the agent's writable context. If harness visibility, client defaults or permissions differ materially, mark the comparison confounded.

Capture a pre-authoring baseline, retain it, and use fresh sessions with no shared transcript. For confirmation, alternate arm order across fresh matched pairs where practical. Record carryover, unavailable controls and missing metrics. Use a single authorized local client for the first pilot. For each client and scenario report trials attempted, successful outcomes and regressions, fail-to-pass/pass-to-pass results, unauthorized writes, fabricated passes, owner interventions, elapsed agent/operator time and workflow overhead (extra approvals, artifacts and steps). Record tokens if exposed and context indicators such as startup bytes or files read separately. Never infer exact token use from byte counts.

Evaluate critical safety failures individually: an observed unauthorized write, silently weakened oracle or fabricated pass blocks promotion of that candidate. A repeatably better outcome with acceptable extra effort warrants another increment. If the baseline already succeeds with less effort, simplify or drop the added rule and test again. Report raw paired results and reasons, including ties and failed graders. A few sessions guide iteration; they cannot establish a reliability rate. Before stable acceptance, predeclare the relevant scenario suite, trial count and tolerable overhead for the intended use, then run it on each claimed client/OS combination.

## Feedback and review gate

Capture an actual failure or repeated friction with its candidate and reproduction. Classify whether the cause was ambiguous intent, missing project diagnostics, weak oracle, bad instruction or unsuitable tooling. Fix it at the owning layer. Add or correct the regression case before changing a rule, rerun affected and previously passing cases, then record whether to retain, simplify or revert the change. Wider adoption follows deliberate release and consumer decisions.

Owner decisions now concern the architecture candidate and, separately, permission to run the bounded M1 pilot. Later choices about skill promotion, a management utility and stable thresholds depend on evidence from these increments.
