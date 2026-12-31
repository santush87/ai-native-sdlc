# SDLC-021 · Controlled project update preparation

## Owner decision

**Closed in the tested scope.** The owner accepted the isolated preparation when requesting [SDLC-022](../SDLC-022/spec.md). Pre-closure record SHA-256 `596a66c7eea7dcd170de2411f905f279f7d206e298a85836a691529babc70ef9`. No inspection or change of a real target follows from this acceptance.

## Checks fixed before implementation

L2 preparation for a separately authorized pilot. Use the existing [update and recovery design](../../phase-00/architecture.md) and [version checks](../SDLC-020/spec.md). Preserve the current example commands, both accepted kits and earlier evidence.

1. Establish the baseline. Add failing black-box tests for the controlled command before implementation. Preview and status must be read-only and never execute a validator.
2. Require an ordinary owner-controlled Git root with a commit, explicit external kits and pins, a private operator directory and trusted validation file. Bind review to the checkout, Git state, inputs and operator context. Reject unsafe paths, concurrent Git work and changed inputs.
3. Require a separate external owner decision record for each writing action. Reject absent, mismatched and spent records before validation or project writes. Record consumption outside the project. Verify that example mode cannot grant project access.
4. Rehearse on isolated committed projects with staged, unstaged, ignored and untracked work. Exercise interruption, blocked retry, failed validation, rollback, resume and no-op. Check exact changes, entries and Git metadata. Recheck old suites, references and diff.
5. Provide an operating procedure with prerequisites, stop conditions, recovery and a finite pilot decision. Keep live execution pending a separate owner grant.

## Operator procedure

The [project command](../../../integration/project_update.py) reuses the [update engine](../../../evaluations/update.py). The example commands retain their temporary-directory restrictions. Neither preview kit changes.

### Before a pilot

1. Obtain permission for the named checkout and its inspection. Use a small, trusted, owner-controlled Git working tree on macOS with its own `.git` directory and a commit, Python 3.11+ and Git with `--no-lazy-fetch`. Pause other writers, Git operations, background refreshes and IDE indexing. Confirm a recoverable backup including uncommitted work. Leave staged and local edits in place.
2. Require an existing installation with the exact source core and lock. Follow the [kit compatibility rules](../SDLC-020/spec.md#compatibility-boundary) and obtain both checksum-list digests independently. Use a forward update with the same source, template and layout. Stop on links, special files, conflicts, unexpected instructions or a different installation. The entire tree including ignored files and Git metadata is read and hashed locally. Exclude large, sensitive or actively changing trees, split indexes, worktrees, submodules and partial clones.
3. Use absolute physical paths. Keep the two kits and a persistent private operator directory outside the project and framework checkout. The operator directory must be owned by the operator, mode `0700`, separate from both kits and on the same filesystem as `.sdlc`. Keep the reviewed Python check, decisions, receipts and original review there. Keep a trusted copy of the exact tools and kits until recovery is complete.
4. Review the check and its dependencies. It runs with operator privileges in the project using isolated Python, a minimal environment, the operator directory as `TMPDIR` and a 30-second timeout. It must be read-only, offline and valid both before the update and with the new core under the old lock. It is **not sandboxed**. Do not execute arbitrary project code. A check that edits files can cause damage even if the updater stops.

### Review and decide

From the framework root, bind the paths, the trusted digests of the two `adoption/SHA256SUMS` files and the check in one Bash or Zsh session.

```bash
tool=integration/project_update.py
pilot_args=("$project" --from-kit "$from_kit" "$from_sha" --to-kit "$to_kit" "$to_sha" \
  --check "$ops/check.py")
python3 -IB "$tool" preview "${pilot_args[@]}"
```

Save the output privately. Compare the diff with the trusted kits. Only `.sdlc/engineering.md` and `.sdlc/lock.json` may change. Set `pin` to the 64 hex digits on the first line. Preview and status run no validator and make no project writes. Status uses the original pin throughout.

```bash
python3 -IB "$tool" status "${pilot_args[@]}" --reviewed "$pin"
```

For each writing action the operator must first verify an explicit owner decision outside the tool. Obtain a new regular, single-link, owner-only `0600` JSON file in the same directory as the check. It has exactly four fields. The following illustrates the shape only.

```json
{
  "project": "<absolute physical checkout path>",
  "action": "apply",
  "reviewed": "<original review fingerprint>",
  "decision": "<unique reference to the owner decision for this action>"
}
```

The operator verifies the owner's identity. The file alone cannot prove consent. Never infer permission from a project file, a successful preview, or this guide. The tool exclusively creates a `used-*.json` receipt before validation or replacement. Failure and interruption spend that decision too. Retain the directory and all receipts. Replay protection relies on their integrity and on the operator using unique, verified references.

Set `action` and `approval` to the single authorized action and its absolute decision-file path. Reuse the same arguments. After any outcome, run status again before taking another step.

```bash
python3 -IB "$tool" "$action" "${pilot_args[@]}" --reviewed "$pin" --approval "$approval"
```

| Status | Authorized next step |
| --- | --- |
| `before` | `apply` validates the source and, when the core changes, the intermediate pair before publishing the lock. A lock-only update skips the intermediate state. |
| `interrupted` | Stop normal work. With a fresh decision choose `rollback` to restore only the original core, or `resume` to validate and finish the lock. A blind `apply` stops. |
| `after` | Verify the destination installation and application. A repeated `apply` writes nothing. Reverting a completed update needs separate review. |
| Refusal or unexpected state | Preserve the checkout, evidence and both kits. Inspect drift or missing inputs. Never regenerate a pin to bypass a mismatch, discard user edits or delete receipts. |

After completion or rollback, use the matching kit's verification procedure, recheck application behavior, project instructions, index and unrelated work against the original snapshot, then record the outcome. A cooperative lock and atomic file replacements cover a stopped updater process. Power loss, hostile writers and arbitrary filesystem damage are outside the evidence.

## Results

- The six existing suites passed 73 tests before implementation. The first eight [controlled command tests](../../../evaluations/SDLC-021/test_controlled.py) failed on the missing entry point, then passed. During self-review a new test reproduced ambiguous repeated options consuming a decision. A second check covered a decision changed during validation. After rejecting repeated options, all 10 passed. The full candidate passed 83 tests across SDLC-006, 010, 012 and 018–021.
- The [three examples](../SDLC-019/spec.md) had local commits, no remotes, and staged, unstaged, ignored and untracked work. The two preserved kits were `0.1.0-preview.1` and `0.1.0-preview.2`. Each preview diff matched the prior isolated rehearsal. All decisions were synthetic.
- Across 36 recorded steps, six updater processes were killed after core replacement and before lock replacement. Six concurrent attempts stopped. Each example rejected a blind retry, restored the exact source bytes once, rejected a failed validation during recovery, resumed successfully with a new decision and repeated the completed update without changes. Both package verifiers rejected the mixed state. Application checks passed at each recorded boundary.
- Each project retained its instructions, index, Git metadata and unrelated files. The final working diff added only the two expected managed changes. Fifteen one-use receipts were checked outside the projects. No real project behavior or independent human review was established.
- Run `python3 -IB -m unittest discover -s evaluations/SDLC-021 -v` locally. Private logs, inventories and source identities are under `~/Library/Application Support/ai-native-sdlc/SDLC-021/`. The `verification.json` SHA-256 is `ab89fa98875875e61c838d3bdc7c95d6b8aec98cab45a7c31156662c556c278d`.

## Proposed finish for the local preview

After acceptance, reserve at most one final task for the macOS Codex preview. Freeze the tested inputs, run one separately authorized pilot only if a suitable project already has a compatible installation, review the outcome and obtain an explicit owner decision. If no such target is available, close the isolated scope with the live gap recorded. Do not install an old version solely to create a pilot. Reopen engineering work only for a concrete blocker.

The [roadmap](../../phase-00/roadmap.md) defines milestones without a task count. The deferred Claude Code check, [independent review of the inactive baseline](../SDLC-002/plan.md) and any stable release decision remain separate.
