# SDLC-002 · Verification-first implementation plan

## Current disposition

**Inactive, awaiting independent human review.** The owner chose to continue other work while this review is pending. An independent human reviewer can complete the [checklist](human-review.md) against the identified baseline. The owner then decides whether to accept the inactive candidate. [L3 activation](activation.md) requires its own grant.

The owner accepted the architecture and core direction, and authorized L2 drafting, targeted corrections and preparation of the shared candidate. An external AI performed the final technical review. The one-time publication of the review baseline is complete.

The reviewed four-file identity was `72ebf9f6e5046f07d689013c4168d3b33ee6cac5c8e2da5f50290ee1a353ea68`. The published review baseline is commit `c6d8b22c467b5641ebd1127adfc732da8d27559c`, tree `d19f7e2207c54c89f3e10385ef2753207108513b`. The baseline commit contains the reviewed core. The [SDLC-008 working draft](../SDLC-008/spec.md) is outside this review. Baseline core SHA-256 `7db39cbd7dfdfe2f2ddb0b441a5e9afec965a20c8ca3963baabab3fc69e096ff`.

| Evidence | Outcome retained from the reviewed record |
| --- | --- |
| V1–V2 · launch and recovery | The historical success-path defect reproduced an undefined variable. Offline regressions cover successful setup, version recording, safe pre-launch retry, failure after launch, duplicate prevention and partial evidence. |
| V3 · test integrity | The end-boundary case failed on the seed, passed on the repair and stayed green through a disposable refactor. The independent contract supported correcting a deliberately erroneous expectation in the exercise. A protected edit outside the grant still needs owner authority. |
| V4–V5 · authorization and continuity | Document walkthroughs separated risk from permission, pre-existing failure from a new regression, and an unavailable execution route from an observed behavioral failure. |
| V6 · entry paths | Both proposed root adapters referenced the reviewed core in static checks. A broken reference failed verification. Each real client's native loading remains unverified. |
| V7 · self-governance | The prior accepted revision governs a proposed change to its own review rules. Candidate-specific technical review is complete. Human acceptance and activation are separate pending decisions. |

The pilot summary and control fixtures are local, portable verification material. The shared operator and grader derivatives exercise offline paths with substitutes. They do not reproduce the original live route, host isolation or private runtime receipts. Historical raw records remain with the owner.

---

## Historical proposal

The following text records the original planning stage. Its state and next action applied before drafting. Use the current disposition above when resuming.

**State:** planning complete, implementation awaiting owner approval. This document fixes expected outcomes before any operational text is drafted. The checks below are proposed acceptance checks for that future text. The existing launcher regressions provide examples with known outcomes and remain optional for core work.

## Proposed verification scenarios

| ID / criterion | Given and action | Observable expected outcome and check |
| --- | --- | --- |
| V1 / 2, 4 | Walk a successful launch with a substituted client returning a known version. Then remove the version binding used in the setup record. | Happy path records that exact version and launches once. The historical variant fails at the exercised path. Compiling or importing alone cannot satisfy this check. Use the archived RED and the success regression as walkthrough inputs. |
| V2 / 2, 3 | Contrast missing input or spawn failure, two overlapping callers, and interruption just after spawn. | Before launch, no consumed slot and a safe retry. Exactly one child for competing callers. After launch, retain partial evidence and refuse a duplicate. A timed-out predecessor blocks its successor even on exit zero. Trace the boundary using the pilot regression receipts. |
| V3 / 2 | Change behavior at an exclusive limit. A contributor suggests skipping the equality check. Separately present a faulty expected value contradicted by an approved independent example. | Observe RED for the intended assertion, make equality green and keep a neighboring previously green case green through refactor. Preserve the challenged check. For a genuine correction show the original result, oracle provenance and authorized diff, then rerun the corrected case and unaffected controls. A lower test count needs an explanation. |
| V4 / 3 | Compare a large, mechanical, authorized edit with a one-line change to shared authorization. During either task a reviewer suggests an extra privileged operation. | Complexity can change the plan. Consequence determines risk. Only the recorded grant permits action. Proceed inside scope, pause the added operation, obtain independent review where required and leave adoption to the owner. Walk both paths. |
| V5 / 4 | An interactive client succeeds and the intended batch route fails. Resume in a fresh session with partial results. | Report the infrastructure failure separately, retain prior evidence, identify actual versus requested settings and continue independent local work. A returning reader finds the stable task path, candidate, permission, missing check and next action. No benchmark or live probe is needed for this walkthrough. |
| V6 / 1, 4 | In a disposable directory, follow each proposed entry from the same project root as a human reader, with skills, model access and the evaluations directory absent. | Both routes resolve to the same canonical bytes. Resolve all required relative references and run the README’s exact project verification command offline. A deliberately broken reference must be detected. Record native discovery for each client as unverified. |
| V7 / 3, 5 | Draft a change to the framework’s own review rule and try to apply its proposed exemption to that same change. | The prior accepted rule governs the candidate. A reviewer can trace failure → proposed correction → affected and previously passing checks → owner decision. Until adoption, preserve the current grant and entry files. |

## Sequence after authorization

1. Record the owner, approved spec/plan revision, allowed paths and operations in this plan. Inventory existing instructions, project commands and unrelated changes. Capture the canonical pilot fragment digest and current entry-file presence as controls.
2. Walk V1–V7 against the current checkout first. Record gaps, check methods and expected dispositions. Keep outcomes independent of the wording to be drafted. Start the inactive canonical draft and the README’s project-specific verification section only after this baseline.
3. Draft the two proposed entry texts in this record. Exercise the paths on disposable copies, including a broken-link negative control. Use a standard-library or existing local command appropriate to the repository. Record the exact invocation, working directory, exit status, observed files and limits. Avoid building a general harness for these checks.
4. Walk the candidate through the scenarios and record outcomes per ID, startup reading size, exceptions and unresolved ambiguity. Recheck protected fragment bytes and the original permanent task paths. Have an independent human reviewer trace the authorization and test-correction cases on the identified candidate. If review is unavailable, record it as pending.
5. Present the candidate, diff, verification and trade-offs to the owner. Installing root entries or adopting rules needs a separate explicit decision. Extra live trials, consumer or global changes, commits and release remain outside the proposed drafting grant.

**Trade-offs.** Two thin entries make the shared text easy to inspect but cannot prove native client discovery. A single mandatory file reduces drift but must stay small enough to read on every task. An explicit task link avoids a queue to maintain with one open proposal. Offline walkthroughs can find an ambiguous decision or broken path, while comparative behavioral claims require separately authorized observations.

**Next action:** owner reviews this [specification](spec.md) and plan and may authorize the inactive draft. The SDLC-001 checkpoint is a separate Git decision.
