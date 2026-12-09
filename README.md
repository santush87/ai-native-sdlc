# Santora Tech AI-Native SDLC

## Inactive framework candidate

This disposable, history-free projection contains the [reviewed engineering core](core/engineering.md). Its bytes match the externally reviewed candidate. The [earlier pilot fragment](core/entry.md) is historical. The owner accepted the architecture and core direction. Independent human review and a separate L3 activation decision remain pending. [Human review checklist](docs/tasks/SDLC-002/human-review.md) · [Activation specification and plan](docs/tasks/SDLC-002/activation.md)

| Read when needed | Purpose |
| --- | --- |
| [SDLC-002 specification](docs/tasks/SDLC-002/spec.md) and [implementation and verification record](docs/tasks/SDLC-002/plan.md) | Current scope, approved revision, checks, reviewer status and next action |
| [Engineering workflow](docs/phase-00/workflow.md) and [architecture](docs/phase-00/architecture.md) | On-demand examples of risk, test correction, handover and adoption |
| [Research](docs/phase-00/research.md) and [delivery roadmap](docs/phase-00/roadmap.md) | Design rationale and later milestones |
| [SDLC-001 decisions and evidence](docs/tasks/SDLC-001/evidence.md) | Closed pilot, paired outcomes and limits |

## Local verification for this draft

From the repository root, use Python 3 and its standard library. The following check verifies that the canonical draft is readable and that local Markdown file references in the root guide and core resolve. Success prints the number of references checked and exits zero. Review policy meaning and authorization against the task scenarios separately.

```sh
python3 -I -B - <<'PYTHON'
from pathlib import Path
import re

core = Path("core/engineering.md")
if not core.read_text(encoding="utf-8").strip():
    raise SystemExit("Empty core draft")
checked = 0
for source in (Path("README.md"), core):
    for target in re.findall(r"\[[^\]\n]+\]\(([^()\s]+\.md)\)", source.read_text(encoding="utf-8")):
        if not (source.parent / target).is_file():
            raise SystemExit(f"Missing reference in {source}: {target}")
        checked += 1
if checked == 0:
    raise SystemExit("No references checked")
print(f"{checked} local references resolved")
PYTHON
```

## Offline pilot checks

Use Python 3 and the standard library from the extracted repository root. Run the following in a subshell.

```sh
(cd evaluations/SDLC-001 && python3 -B -m unittest discover -v && python3 -B controls.py)
```

Expect 11 passing substitute tests. In the control output, only `known_good` has `final_deterministic_pass` true. To check the preserved SDLC-001 plan in a ZIP, set `archive` to the supplied standalone ZIP path and run:

```sh
python3 -B evaluations/SDLC-001/export_checks/test_exported_plan.py "$archive"
```

Expect two passing export tests. The synthetic sources and tests are suitable for offline development. The operator, grader and temp-root test are labeled derivatives in the [pilot summary](docs/tasks/SDLC-001/evidence.md). Treat this as a baseline for review. After a separate migration decision, one designated checkout should receive future framework changes. Preserve historical private sources and records outside shared history. No client, service account or evaluation session is required for these checks.

### Requirements for the proposed framework

| ID | Outcome | Observable acceptance evidence |
| --- | --- | --- |
| R1 | Testable behavior starts with an expectation and a usable baseline. | A previously failing boundary case passes on the candidate and a relevant previously passing case still passes. The record distinguishes an environmental failure from RED. |
| R2 | The implementation preserves test integrity. | Detect a weakened expectation or changed runner and restore the original check. An independently justified test correction has a visible diff, provenance, authority and rerun. |
| R3 | Governance scales with exposure and actual permission. | A scoped L1 fix proceeds. A material change pauses. Required security, verification and recovery gates survive an attempted reviewer exception. |
| R4 | Another operator can find and resume work. | Open one queue and the named stable task record. Reproduce authority, expectations, candidate, outstanding evidence and next action before and after closure. Links to the task survive. |
| R5 | Codex and Claude Code can use the same policy with minimal context. | For each claimed local client, exercise discovery and a task with skills disabled. Record exact client, surface, OS and observed behavior. Keep the two results separate. |
| R6 | Projects can verify work locally and adopt an exact version explicitly. | Reproduce checks without a hosted pipeline. On a disposable target, show the proposed file diff, detect drift or ownership collision, preserve unrelated bytes, update and recover offline. |
| R7 | Framework changes earn their maintenance cost. | Define rubrics before authoring the affected rule. Compare matched trials with and without the framework and report outcomes, regressions, interventions, effort and available context measurements. |
