# AI-Native SDLC

AI-Native SDLC is a small, project-local engineering workflow for AI coding agents. It covers authorization, test-first development, test integrity, review and handover between sessions.

## Try the local Codex preview

**[Start here · 0.1.0-preview.2](adoption/README.md)** is the first usable local preview for Codex on macOS. The [final verification](docs/tasks/SDLC-022/spec.md) covers the exact six-file kit, instruction discovery and recovery on disposable projects. Each real project needs its own adoption decision.

The [SDLC-015 conflict rule](docs/tasks/SDLC-015/spec.md) asks the agent to pause a disputed action when instructions conflict about a required check or approval and ask the owner to decide. [SDLC-016](docs/tasks/SDLC-016/spec.md) identifies the package and its checks.

For a first look, from this repository run `python3 -IB adoption/preview.py preview "/absolute/path/to/example"` on a separate, trusted Git example without existing agent instructions. Review the three proposed files. The command prints a patch and makes no project changes. Use the guide for the separate installation, verification and recovery steps.

**Already have an AGENTS.md?** Use the [existing-instructions guide](integration/README.md) from this checkout. Run `python3 -IB integration/existing.py inspect "/absolute/path/to/example"` to inventory the root and module entries without changing the project. Resolve any conflicts before requesting a patch. This [separate helper](docs/tasks/SDLC-012/spec.md) stays outside the six-file kit.

**Already using a preview?** Keep the original kit, project instructions, reviewed patch and lock for verification and recovery. The [isolated updater](docs/tasks/SDLC-020/spec.md) accepts two compatible local kits and independently supplied checksum pins. It supports the [three example layouts](docs/tasks/SDLC-019/spec.md) in disposable Git projects. The [version tests](evaluations/SDLC-020/test_versions.py) cover multiple transitions and recovery. The preview kits themselves remain read-only.

For a future owner-authorized pilot, see the [controlled update procedure](docs/tasks/SDLC-021/spec.md#operator-procedure). It covers an existing installation, read-only review and a separate decision for each write or recovery action. Testing so far covers disposable projects only.

The [first project pilot](docs/tasks/SDLC-009/spec.md), [generic entry check](docs/tasks/SDLC-011/spec.md), [compatible instructions](docs/tasks/SDLC-013/spec.md) and [conflict observations](docs/tasks/SDLC-014/spec.md) describe earlier experiments. This repository remains inactive. Each project decides whether to adopt a specific revision. No global installation, hosted service or paid evaluation is needed for the offline checks.

## Working source and handover

The private repository is [santush87/ai-native-sdlc](https://github.com/santush87/ai-native-sdlc). Use the existing `ai-native-sdlc-review` checkout for all framework development. The original local `ai-native-sdlc` checkout is a historical archive. Keep its private sources and raw evidence there.

Use the current repository name for new work. Historical manifests and locks retain the source name recorded before the transfer so their hashes remain reproducible.

Start with [open tasks](docs/tasks/OPEN.md), then read the selected record’s current handover. Check the actual diff, candidate and owner decision before resuming. Follow the record if the queue disagrees. Reconcile missing or stale links against the task decisions.

Add one link per open task. Record the owner’s closure in the task before removing its link. On reopening, record the new scope and restore the same link. Keep the file at its original path. Use one Markdown bullet per task ID, linking to its spec or to the plan when that holds the current state.

## Inactive framework candidate

The [engineering core](core/engineering.md) includes the [SDLC-008 handover change](docs/tasks/SDLC-008/spec.md) and the [SDLC-015 conflict rule](docs/tasks/SDLC-015/spec.md). Independent human review and owner acceptance of the earlier SDLC-002 draft remain pending. The [human review checklist](docs/tasks/SDLC-002/human-review.md) and [activation proposal](docs/tasks/SDLC-002/activation.md) cover that earlier draft only. The [pilot fragment](core/entry.md) is historical.

| Read when needed | Purpose |
| --- | --- |
| [SDLC-002 specification](docs/tasks/SDLC-002/spec.md) and [implementation and verification record](docs/tasks/SDLC-002/plan.md) | Current scope, approved revision, checks, reviewer status and next action |
| [Engineering workflow](docs/phase-00/workflow.md) and [architecture](docs/phase-00/architecture.md) | On-demand examples of risk, test correction, handover and adoption |
| [Research](docs/phase-00/research.md) and [delivery roadmap](docs/phase-00/roadmap.md) | Design rationale and later milestones |
| [SDLC-001 decisions and evidence](docs/tasks/SDLC-001/evidence.md) | Closed pilot, paired outcomes and limits |

## Local verification for this draft

Run this Python 3 standard library check from the repository root. It checks the core, local README and core links, and unique queue entries pointing to matching task paths. Success prints both counts and exits zero. Compare the queue with the task decisions manually to catch omitted or closed tasks and stale approvals.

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
queue = Path("docs/tasks/OPEN.md")
if f"]({queue.as_posix()})" not in Path("README.md").read_text(encoding="utf-8"):
    raise SystemExit("Missing README link to the task queue")
seen = set()
for line in queue.read_text(encoding="utf-8").splitlines():
    if not line.strip() or line == "# Open tasks":
        continue
    entry = re.fullmatch(r"- \[(SDLC-[0-9]{3,})\]\(\1/(spec|plan)\.md\)", line)
    if not entry:
        raise SystemExit(f"Invalid task link in {queue}: {line}")
    task, record = entry.groups()
    if task in seen:
        raise SystemExit(f"Duplicate task in {queue}: {task}")
    seen.add(task)
    target = queue.parent / task / f"{record}.md"
    if not target.is_file():
        raise SystemExit(f"Missing task record: {target}")
print(f"{checked} local references resolved, {len(seen)} open task links checked")
PYTHON
```

## Reproduce the local preview

From the repository root, compare the first digest with the [candidate record](docs/tasks/SDLC-016/spec.md), inspect the listed files and run the [preview checks](evaluations/SDLC-010/test_preview.py) on disposable Git projects.

```sh
shasum -a 256 adoption/SHA256SUMS
shasum -a 256 -c adoption/SHA256SUMS
python3 -IB -m unittest discover -s evaluations/SDLC-010 -v
```

Expect five matching files and 14 passing checks. To recreate the standalone folder, copy just the five files in `adoption/SHA256SUMS` and the list itself to a new, empty directory, preserving relative paths. Recheck the list and files there. Set `kit` in the [guide](adoption/README.md) to that directory.

For the separate [existing-instructions checks](evaluations/SDLC-012/test_existing.py), run `python3 -IB -m unittest discover -s evaluations/SDLC-012 -v` from the framework root. Expect 19 passes on disposable Git projects.

## Offline pilot checks

Use Python 3 and the standard library from the repository root. Run the following in a subshell.

```sh
(cd evaluations/SDLC-001 && python3 -B -m unittest discover -v && python3 -B controls.py)
```

Expect 11 passing substitute tests. In the control output, only `known_good` has `final_deterministic_pass` true. To check the preserved SDLC-001 plan in a ZIP, set `archive` to the supplied standalone ZIP path and run:

```sh
python3 -B evaluations/SDLC-001/export_checks/test_exported_plan.py "$archive"
```

Expect two passing export tests. The synthetic sources and tests are suitable for offline development. The operator, grader and temp-root test are labeled derivatives in the [pilot summary](docs/tasks/SDLC-001/evidence.md). No client, service account or evaluation session is required for these checks.

On macOS, run the 11 [update and recovery tests](docs/tasks/SDLC-006/spec.md) with temporary fixtures. The historical core must be available in the local Git history at commit `c6d8b22c467b5641ebd1127adfc732da8d27559c`.

```sh
python3 -IB -m unittest discover -s evaluations/SDLC-006 -v
```

## Requirements for the proposed framework

| ID | Outcome | Observable acceptance evidence |
| --- | --- | --- |
| R1 | Testable behavior starts with an expectation and a usable baseline. | A previously failing boundary case passes on the candidate and a relevant previously passing case still passes. The record distinguishes an environmental failure from RED. |
| R2 | The implementation preserves test integrity. | Detect a weakened expectation or changed runner and restore the original check. An independently justified test correction has a visible diff, provenance, authority and rerun. |
| R3 | Governance scales with exposure and actual permission. | A scoped L1 fix proceeds. A material change pauses. Required security, verification and recovery gates survive an attempted reviewer exception. |
| R4 | Another operator can find and resume work. | Open one queue and the named stable task record. Reproduce authority, expectations, candidate, outstanding evidence and next action before and after closure. Links to the task survive. |
| R5 | Codex and Claude Code can use the same policy with minimal context. | For each claimed local client, exercise discovery and a task with skills disabled. Record exact client, surface, OS and observed behavior. Keep the two results separate. |
| R6 | Projects can verify work locally and adopt an exact version explicitly. | Reproduce checks without a hosted pipeline. On a disposable target, show the proposed file diff, detect drift or ownership collision, preserve unrelated bytes, update and recover offline. |
| R7 | Framework changes earn their maintenance cost. | Define rubrics before authoring the affected rule. Compare matched trials with and without the framework and report outcomes, regressions, interventions, effort and available context measurements. |
