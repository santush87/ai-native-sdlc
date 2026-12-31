# SDLC-006 · Versioned update and recovery in stock-report

## Owner decision

**Closed in the tested scope.** The owner accepted the update and recovery rehearsal when starting [SDLC-007](../SDLC-007/spec.md). The pre-closure record had SHA-256 `628c75491fd4b8d5b5a3c95554782e5f1a4b1a91b80dc38cb3e815ed378fe707`. The isolated example was restored to A. [SDLC-002](../SDLC-002/plan.md) still awaits independent human review. Claude Code remains deferred.

## Two exact pins

L2. The [manual update design](../../phase-00/architecture.md) applies to this example only. A is the SDLC-005 installation at Git revision `c6d8b22c467b5641ebd1127adfc732da8d27559c`. With only one core revision available, B appends a local HTML comment. Its revision identifies the SHA-256 of its separate manifest and its lock retains the base commit. No rule, tag or release changed.

Before writing, I verified A against the pinned Git blob and prior receipt. I saved both manifests, payloads, locks, the protected inventory and both directions of the diff under `~/Library/Application Support/ai-native-sdlc/SDLC-006/`. The target lock cannot authorize different bytes. The [rehearsal](../../../evaluations/SDLC-006/rehearsal.py) accepts only these transitions and the empty-pair control.

## Recovery rule

Require exclusive access and a reviewed direction. Compare all names, types, ownership, modes and file hashes against the saved plan. Keep the example's `AGENTS.md`, local tests, queries, untracked work and Git files project-owned. Recheck before staging and replacing each file.

| Payload / lock for the selected direction | Permitted operation within a rehearsal |
| --- | --- |
| Old / old | Apply the reviewed payload. Validate the project and recheck the inventory before writing the lock last. |
| New / old | Block ordinary apply. Either restore only the payload, or explicitly resume with validation and finalize only the lock. |
| New / new | Repeating apply writes nothing. Returning to the prior version needs a separately reviewed reverse diff. |
| Other pair, additional path, link or drift | Stop and preserve the evidence. Never infer ownership from a matching lock alone. |

## Results

- The SDLC-005 preview rejected a mixed pair as a generic conflict even though all 15 application tests passed. The new reader recognized the same fixture as interrupted.
- **RED → GREEN.** A directory redirected during validation received a temporary write before the initial implementation rejected the link. Moving the preimage check ahead of staging fixed the failing test. All 11 [offline tests](../../../evaluations/SDLC-006/test_rehearsal.py) passed unchanged, including forged pins, project edits, occupied paths, validation failure and competing writers.
- **Actual example.** Twice the operator process exited deliberately with code 73 after replacing the payload and before staging the lock. Separate processes verified the saved plan. First, an ordinary retry was refused and rollback left the original lock untouched. Second, resume completed B and a repeat made no writes. Applying the reverse diff restored A.
- **Disposable initial install.** With an existing project entry and empty managed directory, two process exits at the same boundary tested restoring both absences and completing the install.
- **Self-review.** The example passed 15/15 cases and 38/38 archived checks at A, B and restored A. The final bytes and modes matched the baseline. All protected files retained their identities and modification times. Only the two managed paths and their directory changed during the rehearsal.

## Recheck

From the framework root on macOS, the first command uses temporary fixtures. The remaining checks require this machine's saved plan and example. Expect 11 passes, `before` in the A to B direction and 15 passes.

```sh
python3 -IB -m unittest discover -s evaluations/SDLC-006 -v
python3 -IB - <<'PY'
import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path("evaluations/SDLC-006").resolve()))
from rehearsal import Rehearsal

base = Path.home() / "Library/Application Support/ai-native-sdlc"
plan = (base / "SDLC-006/plan.json").read_bytes()
if hashlib.sha256(plan).hexdigest() != "46c5eb914f5dd84b86fc123df7ee2769b8d582a13a60443ea4464127bd193e9f":
    raise SystemExit("Unexpected plan")
root = base / "SDLC-005/stock-report"
state = Rehearsal(root, json.loads(plan)["preserve"]).state()
print(state)
if state != "before":
    raise SystemExit("Expected the restored SDLC-005 pair")
PY
(cd "$HOME/Library/Application Support/ai-native-sdlc/SDLC-005/stock-report" && python3 -IB run_tests.py)
```

Local `verification.json` SHA-256 is `98b481cec73bdcbf965832560c8e8ed5809443b0e94686f5ae420a81b193487f`. It records the operator outcomes, tool versions, test names and source identities. This covers cooperative locking and process loss between file changes. Unknown staging remnants require inspection. Power loss, arbitrary concurrent writers, policy migration and real consumer adoption remain unverified.
