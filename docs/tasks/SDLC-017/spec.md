# SDLC-017 · Controlled preview.1 to preview.2 update

## Owner decision

**Closed in the tested scope.** The owner accepted the isolated rehearsal when requesting [SDLC-018](../SDLC-018/spec.md). Pre-closure record SHA-256 `a87df957d11bbf6450ee403f3c0c49e00df5fe12d95ca382b54f79c7fc3b5645`. Acceptance covers the observed transition and recovery only.

## Checks fixed before the update

L2. Exercise an in-place transition from [0.1.0-preview.1](../SDLC-010/spec.md) to [0.1.0-preview.2](../SDLC-016/spec.md) under exclusive access. Follow the [update design](../../phase-00/architecture.md) and [earlier recovery rehearsal](../SDLC-006/spec.md). Keep the original root and module rules from SDLC-016, a tracked entry, staged and unstaged work and a separate task record.

1. Verify both inventories against their independent records. Obtain both project-specific previews from the same unmodified input. Install only preview.1. Verify the starting installation and record its full inventory outside the project. Review forward and reverse diffs affecting only `.sdlc/engineering.md` and `.sdlc/lock.json`.
2. Replace the core first. Require the exact intermediate pair, preserved project files, original tests and instruction discovery before writing the lock. A passing suite alone cannot establish the version. Use the matching helper to verify each complete pair.
3. Terminate a process after core replacement and before changing the lock. From fresh processes refuse an ordinary retry, then roll back only the core. Repeat the interruption and exercise failed validation and explicit resume. Verify that finalizing changes only the lock and that a completed retry writes nothing.
4. Check refusal of changed instructions, unrecognized pairs and unexpected files. Preserve unknown work. Exercise reverse recovery and a clean update. Check instruction bytes, identities, modes, modification times, Git metadata and unrelated files at each boundary. Inspect prompt discovery from both root and module without calling a model.
5. Keep evidence outside the checkout. Verify the original tests and archived regressions, package identities, working diff and task queue. Distinguish a controlled two-file rehearsal from a general installer or power-loss guarantee.

## What changed in the example

Both original six-file kits matched their recorded hashes. The [existing-entry helper](../../../integration/existing.py) produced separate review fingerprints on the same untouched Git example. Both proposed installation patches matched the SDLC-016 examples byte for byte. Only preview.1 was installed from scratch. This merged its entry once above the existing root rules. The starting inventory for the update was taken **after** verifying that installation.

The forward and reverse diffs covered two paths. The core gained the [conflict paragraph](../../../core/SDLC-015.patch). The lock changed version, revision, manifest digest and managed core digest. Its project-owned entries stayed identical. The entry template was already current. No entry was removed, regenerated or patched during the update.

## Recovery observed

A task-specific local process checked the external plan, both pinned versions, the expected checkout and its protected inventory before each write. It applied one reviewed path at a time under exclusive access. The existing helpers remained read-only. Each numbered step ran in a separate process.

| Steps | Action | Observed result |
| --- | --- | --- |
| 1–3 | Exit immediately after core replacement, inspect, retry | Exit 73 left core 2 with lock 1. Both version checks rejected the pair. Ordinary retry stopped without a write. |
| 4 | Explicit rollback | Only the old core was restored. The original lock retained its identity. All file hashes matched the starting installation. |
| 5–6 | Interrupt again and inject a failing additional check | A second exit 73 left the same mixed pair. An extra check returning 9 blocked finalization without changing either file. |
| 7–8 | Explicit resume and retry | Revalidated the intermediate state, wrote only lock 2 and verified preview.2. A repeated update changed nothing. |
| 9 | Reverse the completed update | Restored the old core, validated it, then restored lock 1. Preview.1 verified again. |
| 10–11 | Update without interruption and inspect again | Core first, lock last. The final inventory matched the resumed installation by file content. Preview.2 verified in a fresh process. |

**Recovery decision.** Application tests passed even with mismatched versions. Compare both managed files with independently saved bytes and check the rest of the project before deciding. With the reviewed forward plan, core 2 plus lock 1 permits either explicit core rollback or revalidation followed by lock completion. A failed check leaves recovery pending. Core 1 plus lock 2 occurred only inside the reviewed reverse operation. Stop for inspection on any unexplained combination, changed instruction or leftover file. Never infer success from the lock alone.

## Verification and limits

- All 15 project tests and 38 archived SQLite cases passed at each of 15 validation points across 11 processes. The matching helper accepted each complete pair. Both helpers rejected each mixed pair.
- The root and module `AGENTS.md` retained their bytes, file identities, modes and modification times. The staged entry, staged and unstaged work in `work.txt`, untracked `INV-43.md`, Git metadata and application files stayed intact.
- Codex CLI 0.179.0 `debug prompt-input` found the entry and root rules exactly once at both locations and the module rules once under `queries/` only. This measured discovery. No model was asked to read or apply the core.
- Ten separate guard checks refused root or module edits, an extra file, staging debris, a missing lock, unknown core or lock bytes, the opposite mixed pair, a symlink and changed permissions. Each fixture was unchanged by the check.
- Before and after the rehearsal, 11 recovery, 14 preview and 19 existing-entry regression tests passed.

Local evidence is under `~/Library/Application Support/ai-native-sdlc/SDLC-017/`. The `verification.json` SHA-256 is `b18532cf62f916cabbfa6e497d8bb9f17ab34f994c328105dd3e08579899a766`. It indexes the original protocol, preflight, plan, exact diffs and locks, step inventories, diagnostics, control results, test logs and task-specific scripts retained as text.

The second review fingerprint came from the original unmodified fixture. The current helper cannot obtain it directly from an installed project. The procedure depends on those preimages, exclusive access and these exact packages. It covers process exit between file changes. Mid-write damage, power loss and concurrent writers remain untested. No general updater, consumer change, activation or publication is included.
