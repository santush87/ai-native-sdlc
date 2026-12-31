# SDLC-012 · Integrate with project-owned agent instructions

## Owner decision

**Closed in the tested scope.** The owner accepted the integration helper and its isolated rehearsal when starting [SDLC-013](../SDLC-013/spec.md). Pre-closure record SHA-256 `99df8b4cf09aa7b99954954408b53e8bf92c12f632c65639fb90f40a9e756ea6`. The [SDLC-011](../SDLC-011/spec.md) result and [six-file preview](../SDLC-010/spec.md) remain unchanged. Live integrations, activation and publication require separate decisions.

## Checks fixed before implementation

L2 design and rehearsal. Keep the [manual adoption boundary](../../phase-00/architecture.md). A live integration can change shared authority and needs a target-specific decision. This task grants none.

1. Keep the fresh-project refusal. Inventory a project-owned root `AGENTS.md` and any nested entries without writing or exposing their contents. Require the exact reviewed state before proposing an additive change. Review semantic conflicts separately.
2. Keep the original root bytes, module instructions, project checks, unrelated files and index. Use the accepted core and one short reference. Keep local guidance project-owned and finalize the lock only after validation.
3. Exercise stale review, an occupied installation, path aliases, redirects, replaced entries, shadowing, lifecycle conflicts, changed permissions, interrupted installation, repeat checks and selective reversal. Refuse uncertain states. Do not silently merge or delete.
4. Rehearse on isolated stock-report files. Compare actual root and module instruction discovery and application tests before, during and after integration. Distinguish client discovery from model behavior. Recheck the accepted package, task queue and prior recovery controls.

## Design and verification

The [read-only helper](../../../integration/existing.py) reuses the accepted core, prefix and manifest. It inventories original entries and requires the fingerprint of the reviewed checkout before generating a three-file patch. The fingerprint cannot grant approval. A human must reconcile the actual lifecycle, permissions, test commands and module rules. Only the core is managed. The new project-owned lock records the resulting root and nested hashes. Use the same helper for pending and final verification.

**Test-first evidence.** The original helper correctly refused the existing entry. The new round-trip test first stopped on the missing companion. Later controls reproduced missed skill and path references, accepted terminal control characters and a Git patch error for a Unicode separator. Corrections preserved the checks. The [19 integration tests](../../../evaluations/SDLC-012/test_existing.py) passed, along with all 12 preview and 11 recovery checks. The README check resolved 23 references and two open tasks.

**Mode recovery.** The first documented reversal under umask 077 restored the original bytes with mode 0600. A focused test reproduced the expected 0644 mismatch. Only the first disposable file needed manual mode repair. The corrected reversal scopes umask 022 to Git. A repeated setup accidentally reused the earlier temporary Git root. It stopped before integration. Fresh runs checked the exact top level. The final round trip needed no repair.

**Truncation.** In an isolated Codex CLI 0.179.0 profile, a 32,600-byte original entry was visible in full. With the new prefix the 32,894-byte file passed the byte check but lost its last instruction in the generated prompt. The operator withheld the lock, reversed the pending patch and recovered the original discovery. Separate root and nested tests retained 32,768 bytes and lost text at 32,769. The root and nested regression tests failed before the new path-size check. The final preview rejected the same long example without a patch or write. Client settings and global context still require direct checks.

## Final rehearsal

On macOS 27.3.1 the documented commands ran in a fresh disposable stock-report Git project with all nine original application files, a tracked root entry, a project-owned module entry, and staged and unstaged work. The patch preserved every original root byte and added one 294-byte prefix including the blank line. The module entry stayed byte-identical. An incorrect patch digest prevented lock creation. The reviewed lock was created after validation. Repeat verification wrote nothing.

| State | SQLite suite | Generic entry from root / queries | Original root from root / queries | Module text from root / queries |
| --- | ---: | ---: | ---: | ---: |
| Original | 15/15 | 0 / 0 | 1 / 1 | 0 / 1 |
| Before lock | 15/15 | 1 / 1 | 1 / 1 | 0 / 1 |
| Installed | 15/15 | 1 / 1 | 1 / 1 | 0 / 1 |
| Reversed | 15/15 | 0 / 0 | 1 / 1 | 0 / 1 |

All 16 `debug prompt-input` checks matched, using both empty profiles and private profiles with an exact copy of global guidance. Global text appeared once when present, before the project rules. No inline core was observed. After reversal the original bytes, modes, instruction discovery, Git index and unrelated file identities matched. Git recreated the root entry with a new inode and timestamp.

**Self-review and limits.** This covers compatible project-owned Codex instructions in an exclusive, link-free example. An existing lifecycle, overrides, other agent configuration, client-specific limits and later project edits require separate review. This run observed prompt contents. No model was dispatched to test behavior under combined instructions. The earlier real-model check used the generic entry alone. Claude Code remains deferred.

The [repository README](../../../README.md) lists the offline commands. Local evidence under `~/Library/Application Support/ai-native-sdlc/SDLC-012/` includes the synthetic patch and the pre-lock, installed and restored inventories. The pre-implementation record had SHA-256 `a2b28b88ca53017120cb427ab681b85cfc02080fe9f83acb028cd59a7e5a965c`.

| Evidence | SHA-256 |
| --- | --- |
| Helper | `839789e205b152e9d7636251d29a8d00e2e79274839186b9039fcb908ffaaae4` |
| Synthetic patch | `49bb7948ede747a5cd4da77ac1b6a88a65f133967e9281c087d5b9b6a0037aba` |
| Local verification.json | `e26880e06c912e0f0ec4eef3d3b2e432c82e7609cad6b3675a6eea37f48c3150` |
