# L3 activation proposal · framework repository only

**State:** prepared for decision. Activation has not been authorized or performed. Installing discovery files changes default guidance for future sessions, including sessions handling privileged work. The core stays byte-identical. An eventual approval must explicitly adopt this revision despite its historical “inactive draft” title. A title edit would create a different candidate.

**Scope and inputs.** Target one owner-identified framework checkout. Before execution, bind its path and preimage (commit/tree and dirty state) to the approval. Reviewed four-file candidate SHA-256 is `72ebf9f6e5046f07d689013c4168d3b33ee6cac5c8e2da5f50290ee1a353ea68`. Required core SHA-256 is `7db39cbd7dfdfe2f2ddb0b441a5e9afec965a20c8ca3963baabab3fc69e096ff`. Only the following two root files are proposed for creation. Each body is UTF-8 with one final LF.

**Codex · AGENTS.md · 92 bytes · SHA-256** `522b36db274d814ed15926aee0c90b70e0d088c32d35ae1fb1fd96b8021322f9`

```markdown
Read and apply the [engineering core](core/engineering.md) when working in this repository.
```

**Claude Code · CLAUDE.md · 21 bytes · SHA-256** `5b49e87cbbca9db090f3f64cf124bfc2fc5463cf26d0f8df1ed7b63a7a0c8f84`

```markdown
@core/engineering.md
```

**Acceptance criteria.** Required independent human review and owner adoption are recorded against these identities. The actual change contains exactly the two approved files. Paths resolve to the reviewed regular file inside the target checkout. Rehearsed recovery covers interruption after either write. Report each client separately as *static path verified*, *native loading verified for named client/version/surface*, or *unverified/blocked*. A reported entry alone does not establish that Codex opened the referenced core or that an agent followed it.

## Execution sequence, only after an L3 grant

1. **Preflight.** Verify the human review and explicit owner grant. Inspect target identity, dirty/untracked paths, symlinks, case collisions, ignored files and any applicable instruction files from root to the intended working directory. Check both intended names and relevant alternate entries even when ignored by Git. Record preimages and expected absences. Preserve unrelated work. If an entry already exists, the path escapes the checkout, or the preimage differs, stop. A merge, replacement or change in configuration needs its own review.
2. **Check precedence.** Codex combines project instructions from the project root toward the working directory. An override may shadow the entry in the same directory; nested guidance, size limits or client settings can affect the result. Inspect the intended start directory and relevant module scopes. Claude resolves a relative import at the importing file. Inspect competing project/local or managed instructions and settings that may disable project loading. Record only the effective path or restriction needed for the decision. Retain all user/global settings. [OpenAI discovery guide](https://developers.openai.com/codex/guides/agents-md/) · [Anthropic project instructions](https://code.claude.com/docs/en/memory)
3. **Apply and verify.** Serialize the two creates and use exclusive creation. Recheck the target before each write. Inspect lengths, digests and complete diff including untracked files. Resolve both paths and recompute the core digest. Run the README document check. If either entry is missing, shadowed or different, stop the rollout and record the affected client.
4. **Native verification.** In a separately authorized real-client check, record version, surface, working directory and loaded-source evidence from a fresh session. With Codex, seek evidence for both root instruction discovery and the subsequent core read. With Claude Code, inspect the actual loaded memory files and import in the real client (for example via its local context diagnostics). An available path or a model's unsupported assertion is insufficient. Report unavailable clients or incomplete evidence as unverified. Any model-backed check requires a separate grant. Claude Code availability is unnecessary for this proposal. [Claude Code loading diagnostics](https://code.claude.com/docs/en/memory)
5. **Recover and hand over.** If the second create, verification or native rollout fails, inventory what actually happened. Restore the recorded absence only for files created by this activation whose bytes still match. If either changed concurrently, preserve it and request an owner decision. Verify the prior tree/dirty state and core digest, and start a fresh session before relying on restored instruction discovery. Record rollback or residual uncertainty. The owner decides the disposition.

**Separate decisions.** This package is disposable. Following separate migration approval, reconcile any host-specific evaluation requirements against reviewed portable interfaces, retain the original sources and raw evidence for provenance, and designate one checkout as the sole writable framework source. The offline pilot derivatives are historical verification material. No replacement of live evaluation sources is implied. Repository creation/migration, Git commits, remote publication, release, consumer adoption and changes to global settings are outside this activation proposal.
