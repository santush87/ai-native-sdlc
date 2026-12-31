# SDLC-010 · First local Codex preview

## Owner decision

**Closed in the tested scope.** The owner accepted the local preview when requesting [SDLC-011](../SDLC-011/spec.md). Pre-closure record SHA-256 `6d82171b622bee6055659571ac0f19ef04747d352d4027204eaa3551679949d0`. Acceptance covers the exact six-file candidate below, manual adoption on a disposable example and the observed checks. Consumer installation, activation, integration and publication each remain separate. [SDLC-002](../SDLC-002/plan.md) remains open for its earlier human review.

## Scope and checks fixed before packaging

L2 preparation for manual adoption on macOS. Target a small, single-owner Git checkout without competing instructions. The pilot required project-specific paths and a private receipt. A new adopter should need only the local candidate, project checks, Python and Git. Follow the [adoption design](../../phase-00/architecture.md).

1. Ship a local preview using one source for the core, an inert example entry and a manifest pinned to the current source. Identify the exact artifact separately. Exclude historical material, client configuration and task state.
2. On a disposable target show the exact additions before a write. Validate the managed core and project-owned entry before the lock, then the complete installation. A repeated check must leave the target untouched.
3. Refuse source drift, existing or shadowing guidance, name collisions, redirected paths, partial state, forged locks and local edits. Demonstrate a stopped install and selective recovery that preserves unrelated work. Do not automate updates or deletion.
4. Rehearse the documented commands on fresh example files. Compare test outcomes and instruction discovery from the root and a nested path before, during and after adoption. Distinguish discovery from a model following the instructions. Check repository references, the queue and existing recovery regressions.

## Candidate

`0.1.0-preview.1` is a local identifier for this package. The [manifest](../../../adoption/manifest.json) names `santush87/ai-native-sdlc` and the **core source** commit `0ac2ec08c3511711ec250c44ec87339ad36b5438`. The [core](../../../core/engineering.md) is byte-identical to the Brainbee pilot, including the inactive heading. The project entry is a new generic example. No framework root entry was created.

Use the five files in [SHA256SUMS](../../../adoption/SHA256SUMS) plus the list itself. Verify its digest separately. The [README](../../../README.md) explains how to reproduce this folder. The local copy is under `~/Library/Application Support/ai-native-sdlc/SDLC-010/0.1.0-preview.1/`.

| Item | SHA-256 |
| --- | --- |
| Checksum list | `3cc7413ec8fc6483a6009f78e85e1ff64e7bab60ec84399446c4e6aa1fa14da3` |
| Manifest | `57f05ebd6779c67a08048ee6dcb6cd52bbc0bec772633e4dc53b57ed80ef5a62` |
| Three-file additions patch | `bbd75d507febefdc77ce643e61bf7698ac979cedf3d22c6db3e6b2865a77d5d5` |
| Local evidence alongside the kit, `verification.json` | `1c3131b8f263edd97770bc7bd0b5b9d08482eab8db871f8a998fc305e19984d4` |

## Verification and self-review

The [read-only helper](../../../adoption/preview.py) emits an additions-only patch on a fresh target. Git applies reviewed changes separately. The project owns the entry and lock. The helper has no install, removal or update operation.

- The original checkout passed 11 recovery tests and 16 README/core references with two queue entries. The first new test stopped on the missing preview utility. After an initial nine passes, additional tests exposed two false approvals. An executable entry passed verification and the source checkout qualified as an adopter. Both now fail closed. All 12 [preview tests](../../../evaluations/SDLC-010/test_preview.py) passed, including a partial installation, drift, links, an indexed but missing entry, a forged lock and preservation of new work during reversal.
- The [offline checks](../../../README.md) passed for 20 README/core references, two open tasks, 11 recovery tests, 11 launcher substitutes and three deterministic controls. Only the known-good control qualified. No agent or model-backed evaluation ran.
- On macOS 27.3.1 with Python 3.14.2 and Git 2.50.1, the documented shell blocks ran from an isolated Git root containing the nine original stock-report application files verified against the [SDLC-006](../SDLC-006/spec.md) inventory. No prior entry, history or lock was copied. The preview left the inventory untouched. A separate process refused a second preview and a complete-install check before lock creation. The reviewed lock was applied after validation. Repeated verification made no changes.

| Stage | Same SQLite cases | Entry occurrences from root / queries |
| --- | ---: | ---: |
| Baseline | 15/15 | 0 / 0 |
| Entry and core, lock absent | 15/15 | 1 / 1 |
| Final lock present | 15/15 | 1 / 1 |
| Reviewed reverse applied | 15/15 | 0 / 0 |

Codex CLI 0.179.0 `debug prompt-input` used fresh profiles without global instructions. No inline core appeared. Reversal restored the initial inventory, including file identities, modes, modification times, contents and Git metadata. The previous isolated example and Brainbee were untouched.

**Limits.** This evidence covers a trusted, link-free, exclusively controlled example and instruction discovery. The two model sessions in SDLC-009 used a different, project-specific entry. This preview has no new behavioral trial, independent product review, Claude Code verification, existing-entry merge or automated upgrade. A sandbox can still prevent cleanup. Confirm recovery rights on each actual target before adoption.
