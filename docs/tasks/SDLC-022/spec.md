# SDLC-022 · First usable local Codex preview for macOS

## Owner decision

**Accepted and closed for local Codex use on macOS.** The owner accepted SDLC-022 and authorized one commit and push of the reviewed changes through this task to the private personal repository [santush87/ai-native-sdlc](https://github.com/santush87/ai-native-sdlc). The pre-acceptance record has SHA-256 `3074dc85aa401222c37bf33c3303a11bbd96937e3a02d36fae773a3e82a3face`.

The first usable version is [0.1.0-preview.2](../../../adoption/README.md). The accepted six-file package is unchanged. The [existing-instructions guide](../../../integration/README.md) and [controlled updater](../SDLC-021/spec.md#operator-procedure) are separate, optional tools. This finishes the preview work. No follow-up implementation is scheduled.

## Scope and completion checks

The owner accepted [SDLC-021](../SDLC-021/spec.md) in its tested scope and requested final verification and closure of the local preview. The tested boundary is a trusted, small Git checkout on macOS. No live target was authorized. Keep all rehearsals disposable. Preserve the previous evidence, kit bytes and version.

1. Match the standalone [0.1.0-preview.2 kit](../SDLC-016/spec.md), core, previous kit and separately reviewed tools to their recorded identities. Keep the installation guides and existing tests unchanged.
2. Run the offline regression suites and deterministic controls. Repeat fresh installation, existing-instruction integration, discovery at root and module, controlled update and recovery on disposable checkouts. Verify application behavior, lock contents, unrelated work, Git metadata and reversal.
3. Reconcile what was observed in previous model sessions with what the installed CLI exposes locally. Keep diagnostic results distinct from model behavior.
4. Check documentation, queue, evidence and final diff. Close only the local preview scope if checks pass. No consumer adoption, global changes, human approval, stable release, commit, tag or publication follows from this request.

## Verified configuration

macOS 27.3.1 arm64, Codex CLI 0.179.0, Python 3.14.2 and Git 2.50.1. The [package record](../SDLC-016/spec.md#candidate) identifies all inputs. The kit is available locally at `~/Library/Application Support/ai-native-sdlc/SDLC-016/0.1.0-preview.2/`. Follow the [reproduction steps](../../../README.md#reproduce-the-local-preview) to reconstruct it from matching working files. Verification used the working files on top of `0ac2ec08c3511711ec250c44ec87339ad36b5438`.

| Verified input | SHA-256 |
| --- | --- |
| [Kit checksum list](../../../adoption/SHA256SUMS) | `0924fc85d86105e31fb68058e43549591b12a862de395accff11f60e789f2265` |
| [Engineering core](../../../core/engineering.md) | `f3c35742dad44c62d62aa1548bcd3ddda35b5bd2f890adcf3ce3539ee781fdb0` |
| [Controlled project command](../../../integration/project_update.py) | `3939ee4ef5ccb506a4d8d0a76fedc76933724bd5cebf9aaa53aecf02adabd71e` |
| [Shared update engine](../../../evaluations/update.py) | `e832b6e63887c7bcca3290c4ccb4f73170c5f51e4a185bddb21cc54393a28526` |

## Final checks

- Both local kits matched their recorded inventories. Reconstructing the six files from the working source reproduced preview.2 exactly. All 17 SDLC-016 checks and 79 SDLC-021 evidence files matched their recorded hashes.
- All 83 tests for adoption, integration, updates and recovery passed. The [offline pilot checks](../../../README.md#offline-pilot-checks) added 11 launcher tests using substitutes and two export tests using a temporary archive of the preserved plan. All 96 passed. Only `known_good` passed the three deterministic controls, as expected.
- Two disposable, committed Git projects had staged, unstaged and untracked work. The fresh example used the reconstructed kit. The second used existing root and nested entries. Each installation was checked before and after the lock, refused the wrong version and was reversed. Original file contents, modes, index, Git metadata and unrelated work were preserved.
- In the second example a separate preview.1 installation was updated to preview.2. Across 12 operator steps the tool rejected a missing decision, detected interruption after a deliberately failed check, blocked blind retries, rolled back, rejected a spent decision and resumed a second interrupted attempt with a fresh decision. Repeating the completed update wrote nothing. The destination verified and the reviewed reversal restored the example. All decisions were synthetic.
- The example application checks passed at 12 checkpoints. At each, `codex debug prompt-input` ran from the root and a module with temporary user and Codex homes. All 24 diagnostics matched. The framework entry appeared exactly once when installed. The project guidance remained visible, nested rules appeared only in their scope and reversal restored original discovery. The CLI warned that temporary Codex homes cannot create helper aliases. The diagnostics succeeded without them.

## Evidence boundary

The diagnostics show which instructions Codex receives. No new model session ran. The 239 indexed files from [handover](../SDLC-011/spec.md), [compatible instructions](../SDLC-013/spec.md) and [conflicting instructions](../SDLC-015/spec.md) matched their checksums. The first two experiments used the earlier core. Both conflict sessions read the current core and asked before the disputed edit, with a stale lock by design. Model behavior with a valid preview.2 lock remains unmeasured.

This is a local preview with self-review. No consumer project was selected, inspected or changed for this task. Real adoption and updates require project-specific permission, trusted checks, independent verification of decisions and recovery rights. Claude Code remains deferred. The [SDLC-002 human review](../SDLC-002/plan.md) concerns the earlier inactive baseline. The owner accepted this local preview only. Independent review of the earlier baseline, framework activation and a stable release remain separate decisions.

Private evidence is under `~/Library/Application Support/ai-native-sdlc/SDLC-022/`. The `verification.json` SHA-256 is `831e591a7e465c68090fb11a548f86473bea4a4cdb5d19a705fb150a50a1de54`.
