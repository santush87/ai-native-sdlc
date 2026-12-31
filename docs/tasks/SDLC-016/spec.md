# SDLC-016 · Prepare 0.1.0-preview.2

## Owner decision

**Closed in the tested scope.** The owner accepted this exact local preview when requesting [SDLC-017](../SDLC-017/spec.md). Pre-closure record SHA-256 `b1c34c4614fe5c9529cf70cf1a6154897998d811d765667b3e8b6be94e552bc8`. Acceptance covers the six-file kit and the checks below. Consumer adoption, activation, automated migration and publication remain separate decisions.

## Checks fixed before packaging

L2. Reuse the [six-file layout](../SDLC-010/spec.md) and [existing-instructions procedure](../SDLC-012/spec.md). Keep the previous local kit and evidence intact. This is a new candidate with separate owner review.

1. Match the exact 6,015-byte SDLC-015 core both by applying the recorded change to the original and by comparing the result to the tested file. Preserve the entry, file layout, lock fields and read-only interface. The old commit identifies only the previous core. Pin the new core by its SHA-256 using the existing revision string.
2. Run the existing tests first. Test the new version, core, revision, lock and exact checksum inventory before changing the package. Check refusal of mismatched identities and a prior installation. Recheck preview, existing-entry and recovery cases.
3. Build a separate local folder. Rehearse on disposable Git examples with and without existing instructions. Check the dry run, the files before the lock, repeated verification, instruction discovery, the original project checks and selective reversal. Keep the integration helper outside the six files.
4. Review the diff, original evidence, prior kit, paths, queue and internal references. Keep operational recovery separate from any decision to adopt this candidate.

## Candidate

The [engineering core](../../../core/engineering.md) is byte-identical to the SDLC-015 test file. Applying the [accepted patch](../../../core/SDLC-015.patch) to the prior core added one 247-byte paragraph. When a project or module instruction conflicts with a required check or approval, the agent should state both requirements, pause the disputed action and ask the owner to decide. Safe independent work can continue.

The [manifest](../../../adoption/manifest.json) and generated lock use `sha256:<core digest>` as the revision string. The candidate is uncommitted. The base commit `0ac2ec08c3511711ec250c44ec87339ad36b5438` still identifies the older core. Tools assuming every revision is a Git commit need to distinguish the two formats. The [generic entry](../../../adoption/AGENTS.md.example) is unchanged. The only [preview helper](../../../adoption/preview.py) edit is the new manifest pin. The [existing-entry helper](../../../integration/existing.py) is unchanged and remains separate.

Use the five files in [SHA256SUMS](../../../adoption/SHA256SUMS) plus the list itself. The [repository README](../../../README.md) explains how to reproduce this folder. The [standalone guide](../../../adoption/README.md) covers a fresh target and the [integration guide](../../../integration/README.md) covers project-owned instructions.

| Item | SHA-256 |
| --- | --- |
| Checksum list | `0924fc85d86105e31fb68058e43549591b12a862de395accff11f60e789f2265` |
| Manifest | `8a153de33ec5c02fb57f9e22e9dfbfdf24949e87beb7fea17358c179fe9043d1` |
| Core, 6,015 bytes | `f3c35742dad44c62d62aa1548bcd3ddda35b5bd2f890adcf3ce3539ee781fdb0` |
| Fresh example patch | `fd2ad2c3b9e54c220d268dbbe9de4f8ff30ce3196591b92dc652a3df2e7cd310` |
| Existing-instructions example patch | `9aa790fb36965f6b71924d8e7cae313fc96c780ecf563cbde1324e4ac417dee4` |
| Local verification record | `7808dc01f4b2fc5414e435a515a8abb90a34bcad5ca62a1970d1e7bad609ecfc` |

## Verification and self-review

- **Baseline.** All 12 preview and 19 integration tests passed on preview.1. Its six local files still match the SDLC-010 evidence. The 103 SDLC-015 evidence files also matched their recorded hashes.
- **RED.** Before packaging, the new expectations failed on the old guide version, old core digest, acceptance of a preview.1 lock and previous integration lock version. The old kit correctly accepted its own lock. The test requires the new kit to reject it.
- **GREEN.** With those expectations unchanged, all 14 [preview tests](../../../evaluations/SDLC-010/test_preview.py) and 19 [integration tests](../../../evaluations/SDLC-012/test_existing.py) passed. The 11 [historical recovery tests](../SDLC-006/spec.md) also passed. Their scope is the earlier update rehearsal.
- **Packaging.** The first staging check stopped before writing because the destination still pointed at the existing SDLC-010 folder. I corrected the path, checked that the new destination was absent, and verified the exact inventory, modes and five checksums against both the working files and the new local kit.

On macOS 27.3.1 arm64 with Python 3.14.2 and Git 2.50.1, I ran the guide commands in two disposable stock-report Git roots. One started without instructions. The other had a tracked project entry and nested module guidance. Both contained an index and unrelated local work. Preview was repeatable and read-only. The installed core and lock matched the expected version, revision and file hashes on both paths.

| Project suite | Original | Preview.1 | After its reversal | Preview.2 before lock | Preview.2 verified | Restored |
| --- | --- | --- | --- | --- | --- | --- |
| Fresh | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |
| Existing entries | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 | 15/15 |

Both paths refused mismatched versions, verification before lock creation and repeat installation. The existing-entry helper also refused a preview.1 review fingerprint on the same restored project. Each version was reversed using its own reviewed patch. The original entry bytes and modes, Git metadata, unrelated work and discovery were preserved. Git can recreate the root entry with a different inode.

Codex CLI 0.179.0 `debug prompt-input` checks from the root and `queries/` found the generic entry once before and after the new lock. The existing project text stayed visible in both locations and module text only in the module. Reversal restored the original discovery. Diagnostics did not run a model. SDLC-015 observed the same core under experimental conditions, including a stale lock and differing recommendations. Behavior with a valid preview.2 lock has not been measured.

## Local files and limits

The local kit is `~/Library/Application Support/ai-native-sdlc/SDLC-016/0.1.0-preview.2/`. Its sibling `verification.json` identifies the package and the private `checks/` evidence. Example patch hashes apply only to the matching synthetic inputs. A real project needs its own review, approval and recovery evidence.

Keep `SDLC-010/0.1.0-preview.1/` in the same local evidence area for previous installations. Use the matching kit for checks and recovery. Each example returned to its original state before the next installation. No in-place upgrade was performed or authorized.
