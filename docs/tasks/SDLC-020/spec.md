# SDLC-020 · Version-independent updates in isolated examples

## Owner decision

**Closed in the tested scope.** The owner accepted the isolated version transitions and recovery checks when requesting [SDLC-021](../SDLC-021/spec.md). Pre-closure record SHA-256 `a85401abb86aeb387eccccd50a02db20bea3c23e6eacafb282e462e2a1ad48e5`. Acceptance does not grant access to any consumer project.

## Checks fixed before implementation

L2. Keep the [update and recovery design](../../phase-00/architecture.md) and [isolated project boundary](../SDLC-019/spec.md). Only the operator selects the source and destination. Treat both packages as data.

1. Establish the baseline. Write failing CLI tests before changing the implementation. Preserve the two existing command contracts and regression tests.
2. Accept two distinct, complete local kits with separately supplied SHA-256 pins for their checksum lists. Verify the inventory, manifest, content, revision, common source, compatible entry and forward direction. Reject partial inputs, unknown layouts, tampering, links and project-local kits. Never derive trusted old bytes from the target.
3. Bind both kits to the reviewed checkout and validation file. Recheck before writing. Exercise multiple version pairs, numeric prerelease order, a lock-only change and the original pair. Verify no-op, blocked retry, failed validation, explicit rollback and resume. Preserve project and Git state.
4. Use the three disposable example layouts from SDLC-019. Interrupt real processes and verify both outcomes. Separate synthetic fixtures from the two actual preview packages. Recheck tests, source identities, references and diff. Leave the decision with the owner.

## Operator procedure

Use macOS, Python 3.11+ and Git. The [example constraints](../SDLC-019/spec.md#running-the-checks) still apply. Use a disposable Git checkout directly under a private (0700) `$TMPDIR/sdlc-example-*` directory. Keep other writers out. Supply a trusted sibling Python check that can run with the old installation and with a new core under the old lock. It runs with the operator's privileges. Review its dependencies too.

Keep both six-file kits outside the example. Obtain the expected SHA-256 of each `adoption/SHA256SUMS` from independent trusted records, for instance [preview.1](../SDLC-010/spec.md) and [preview.2](../SDLC-016/spec.md). A digest read solely from the candidate directory cannot establish trust. Set `from_kit`, `to_kit`, `example` and `check` to physical absolute paths. Set `from_sha` and `to_sha` to the two trusted digests.

```sh
tool=evaluations/update.py
python3 -IB "$tool" preview "$example" --check "$check" \
  --from-kit "$from_kit" "$from_sha" --to-kit "$to_kit" "$to_sha"
```

Review the diff, original installation and application checks. Store the fingerprint from the first line outside the project. Set `pin` to those 64 hex digits. With approval for the specific example, use the same paths and digests throughout.

```sh
python3 -IB "$tool" apply "$example" --check "$check" --reviewed "$pin" \
  --from-kit "$from_kit" "$from_sha" --to-kit "$to_kit" "$to_sha"
```

After a stop replace `apply` with `status` first. Use the [recovery states](../SDLC-018/spec.md#using-the-isolated-prototype). Only `interrupted` permits `rollback` (restore the core) or `resume` (validate and finish the lock). Keep both packages available even for rollback. On drift, preserve the project and recover the original trusted inputs before proceeding. When the core is identical, the sole lock replacement moves directly from `before` to `after`. Repeating a completed update writes nothing.

## Compatibility boundary

- Both kits must use the existing paths, sorted checksum format and manifest schema. Only the single managed core is supported. The source and entry template must match across kits. The updater derives both expected locks from verified package data and project-owned entries. It never executes the selected kits' helper code.
- Use increasing `major.minor.patch` versions with optional prerelease and build identifiers. Numeric identifiers compare numerically. Build metadata alone cannot advance the version. A content revision must match the core SHA-256. A full Git ID is retained as a pinned label. Explicit mode does not fetch or prove its Git ancestry.
- The [compatibility adapter](../../../evaluations/legacy_preview.py) preserves the original two commands and their original review fingerprints when neither kit flag is supplied. It still needs the old Git blob. Explicit mode binds both package paths and trusted digests to the fingerprint. Supplying only one kit is refused.

## Verification

Run the [new tests](../../../evaluations/SDLC-020/test_versions.py) with `python3 -IB -m unittest discover -s evaluations/SDLC-020 -v`. The two earlier project suites remain unchanged.

| Transition in each of the three projects | Observed outcome |
| --- | --- |
| Original preview.1 → preview.2 | Identical diff to SDLC-019. Matching independent helpers verified each complete installation. |
| preview.2 → synthetic.9 | Updated the core and lock using a new target kit. |
| synthetic.9 → synthetic.10 | Two forced process exits per project. Rollback restored the old core. Failed validation prevented lock completion. Resume wrote only the new lock. |
| synthetic.10 → synthetic.11 | Identical core. Only the lock changed, with the original core file identity retained. |

All versions in the table have base `0.1.0`. The three synthetic kits are disposable test data. They add only fixture markers to the core or vary the manifest. No new framework version was issued.

The Python converter, bilingual JSON labels and SQLite ticket example passed their application checks after each recorded invocation. Six competing attempts were blocked during the six forced exits. Every project retained its instructions, index, staged and unstaged work and untracked files. Each completed retry changed nothing.

The initial eight test methods failed against the old CLI. Self-review then reproduced terminal control characters appearing in a preview. Additional checks cover that rejection, duplicate fields and incomplete checksum lists. All 63 prior and 10 new tests passed. The same 10 tests also passed with only the trusted updater and its two read-only helper modules, without framework Git history, the current core, a package manifest in the tool tree or the compatibility adapter.

This was local self-review with cooperative access. Power loss, uncooperative concurrent writers, unsupported layout migrations, real projects and model behavior remain outside the check.

Local evidence is under `~/Library/Application Support/ai-native-sdlc/SDLC-020/`. The `verification.json` SHA-256 is `30c0538f4cdeaf10b57c71315f9a8aa2be1dae5254fe273fd7be20fa1a285b55`. It identifies the source files, kit contents, test logs, previews and the inventories from 63 recorded actions.
