# SDLC-005 · Install a pinned core in an isolated example

## Owner decision

**Closed in the tested scope.** The owner accepted this isolated installation when starting [SDLC-006](../SDLC-006/spec.md). The pre-closure record had SHA-256 `864dc71398c4a458276693889e9204e5a98c95c689e35d89b1e679bd4f83f255`. The [framework source](../../../core/engineering.md) remains inactive here. [SDLC-002](../SDLC-002/plan.md) still awaits independent human review. Claude Code remains deferred.

## Local example

The example has its own empty Git history, no remote and no runtime link to this checkout. It reuses four SQLite queries and three test files from `baseline/2/final/` in the preserved INV-27 handover archive. Its README and standalone Python runner belong to the example. No prior instructions, tickets, operational files or hidden cases were copied.

```sh
cd "$HOME/Library/Application Support/ai-native-sdlc/SDLC-005/stock-report"
python3 -IB run_tests.py
shasum -a 256 .sdlc/engineering.md AGENTS.md .sdlc/lock.json
```

## Manual installation

The installation used the [pinned core at revision `c6d8b22c467b5641ebd1127adfc732da8d27559c`](https://github.com/santush87/ai-native-sdlc/blob/c6d8b22c467b5641ebd1127adfc732da8d27559c/core/engineering.md). Its lock and the SDLC-006 rehearsal preserve the original source identifier `santora-tech/ai-native-sdlc` to reproduce the recorded hashes. The sole managed file is the exact Git blob at `core/engineering.md`, including the draft heading. The local project owns the adapter. The lock records its digest separately so an update cannot assume ownership.

| New file | SHA-256 |
| --- | --- |
| `.sdlc/engineering.md` | `7db39cbd7dfdfe2f2ddb0b441a5e9afec965a20c8ca3963baabab3fc69e096ff` |
| `AGENTS.md` | `12889411270a60aa740bb3e9069c6a37e3a26c9e0a9f37fc14ff310d22d62383` |
| `.sdlc/lock.json` | `ff50f7bd38757adaef2baaecc44b4985682d27bb79f07b52efb799faa0cde86d` |

1. Inventory the isolated root, including untracked files and any applicable instructions. Check owner, file types, path containment and expected absences. Stop on conflicts or a changed preimage.
2. Compare the pinned blob with the reviewed digest. Inspect the complete additions-only diff outside the target. Recheck the target before each exclusive create.
3. Copy the core locally. Create the project entry pointing to `.sdlc/engineering.md` and the local README. Verify bytes, link targets, tests and entry discovery before creating the lock last.
4. Recheck all hashes against the pin and original inventory. An exact match on a second pass leaves everything untouched. A mismatch requires investigation.

## Verification

- **Test control.** In a separate copy, changing the threshold from inclusive to exclusive made `reorder_at_threshold_rounds_up_by_site_and_sku` exit 1. It returned no order where 12 units were expected. The unchanged example passed the focused case and all 15 cases before and after the install. An unknown case failed. An independent replay of the archived inputs matched 38/38 expected results on the installed project.
- **Conflict controls.** All seven isolated previews stopped without writes for an existing entry, a case variant, an occupied core, a nested override, drift, an unexpected new file and a directory symlink.
- **Discovery.** On macOS 27.2.1 arm64, Codex CLI 0.179.0 `debug prompt-input` used fresh temporary profiles without global project guidance or skill listings. The entry count went from zero to one at each starting path. The full core was absent from startup text. Its local reference resolves to the pinned file. A model opening or following it in this example remains unverified. No Claude entry was installed.
- **Self-review.** The actual additions matched the preview. The nine original files, their modes and Git metadata were preserved. The repeat preview was empty. These checks cover an exclusively controlled local directory. Concurrent writers, upgrades and recovery were outside this rehearsal.

The parent directory of the example holds `install.diff` (SHA-256 `503e331493a471097e928720e3be9903d2060d266a6486cfae60e656267b149a`) and `verification.json` (SHA-256 `d6a77889e7a4db5508a8d8546ce7cac79320e0783177fe28e2298cb3ccb4da6b`). The latter includes the source manifest, file inventories, test names and diagnostic counts. No local paths or machine-specific evidence are required to load the pinned core.
