# Stage 4 review: 021-007-epic-branch-hygiene

**Verdict: no BLOCKING findings, 5 OPTIONAL.** This is a review, not an approval.

- **Object:** commit `a7d619c9` (parent `bcef0902`) against the approved spec, sha256 `36b93962…4ca34`, recomputed and matching.
- **Round:** result family, round 1 of 2. No finding requires another correction. If the orchestrator orders a corrective batch for the optionals, that opens round 2, the last one allowed.

The text meets the contract: a new epic gets its own branch, its features integrate there, and every authorized push follows one owned rule. The most useful improvement is O1, a case where the first-publication base cannot be determined.

## Findings

### O1. The first-publication base may not exist on the remote
**Consider** · `Verdict: OPTIONAL` · `Bucket: m` · `skills/cdad-cycle/references/stage-5-merge.md:151`, with `:126`

- **Evidence:** the base for a new destination is "the updated remote tip of the corresponding integration base". For an epic feature, that base is the epic branch, which may exist only locally.
- **Consequence:** the first push of that feature branch has no defined base. An agent could fall back to the local tip and upload unpublished commits, which is what G1 meant to prevent.
- **Why it does not block:** the single-commit, new-delta-only rule (`:148`, `:153`) already forbids that result. A PR into the epic branch also needs that branch published first.
- **Suggested move:** add one clause: "if the integration base is not on the remote, publish it first or confirm the base with the user".

### O2. The push option does not point to the hygiene step
**Consider** · `Verdict: OPTIONAL` · `Bucket: m` · `stage-5-merge.md:142` and `:146`

- **Evidence:** "Push + PR" is executed in Step 3, but the rule that must come first is Step 4. The option does not mention it.
- **Consequence:** an agent working in order could push before reading the rule.
- **Why it does not block:** the Step 4 heading says "before every authorized push", and the whole section is loaded together.
- **Suggested move:** add "(apply Step 4 first)" to option 2. The four choices stay the same.

### O3. The closure note says more than a reference
**Consider** · `Verdict: OPTIONAL` · `Bucket: m` · `skills/cdad-epic/references/epic-closure.md:100`

- **Evidence:** the spec asked only for a reference that does not authorize a push. The text also says "Publishing the merged result is not part of closure".
- **Consequence:** a project that integrates its epic through a PR may read this as conflicting with the "Epic merged" gate.
- **Why it does not block:** line 98 still defers to the project's flow, and the sentence grants no authority.
- **Suggested move:** keep "Closure does not authorize a push" and the pointer, and drop the first clause.

### O4. Two sentences in the epic start are awkward
**Nit** · `Verdict: OPTIONAL` · `Bucket: h` · `skills/cdad-epic/references/epic-discovery.md:27,31`

- "The coordinator has its own epic branch created" can read as the coordinator's branch. Suggested: "the coordinator has the epic's own branch created".
- "Next to this definition, note the per-push hygiene rule" repeats the spec's placement instruction. Suggested: "The per-push hygiene rule is owned by…".

### O5. "Current destination" only makes sense against the old text
**Nit** · `Verdict: OPTIONAL` · `Bucket: h` · `stage-5-merge.md:94,95,126`

- A new reader cannot tell what "current" refers to. Line 95 explains it in parentheses, but lines 94 and 126 do not.
- **Suggested move:** say "the project's integration base" throughout.

## Answers to the objective

| Point | Result |
|---|---|
| (a) Epic start | Met. The branch is created after confirmation and before features, without assuming `main`. An unknown base goes to §5.6. Queries and resumption create nothing. |
| (b) Integration destination | Met in §5.5 and §5.6, including PRs, epics without a branch (G2) and standalone features. I found no instruction in `skills/` or `sources/` that sends every epic feature to `main`. |
| (c) Push hygiene | Met, with every required element present. The §5.6 diff only adds lines, so the menu and safeguards are unchanged. See O1 and O2. |
| (d) Epic closure | Met, with no push authority. See O3. |
| (e) README | Met. One section with three working links, and no local recipe in the shipped files. |
| (f) Untouched files | Met. Only the four authorized files changed. The manual mismatch remains documentary debt. |
| (g) No new machinery | Met. No new command, field, hook, role, gate or installation change. The 7-checkbox gate and the audited consumer tests pass. |

## Closure categories

| Promise | Category | Limit |
|---|---|---|
| **P1** (PC-1, PC-2) | Supported within declared limits | Proves the instructions, not that branches get created. |
| **P2** (PC-3 to PC-5) | Supported within declared limits | No push was made and no real tree was certified. O1 is a residual edge case. |
| **P3** (PC-6 to PC-8) | Supported within declared limits | Links resolve and I checked their meaning in context. Installation was not tested. |
| **I-1 to I-5** | Supported within declared limits | Based on the diff and its consumers. |
| **I-6** | Supported within declared limits | Based on the declared operations and commit scope, not on environment isolation. |

The three focal tests check that concepts and references are present, not that the rules are correct. The semantic part rests on this contextual review.

## Verification

| Command | Result |
|---|---|
| `git diff --stat` / `--name-only bcef0902 a7d619c9` | 4 authorized files, +38/-1 |
| `git diff --check bcef0902 a7d619c9` | rc=0, no output |
| `pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py` | 3 passed at HEAD, **3 failed at base** |
| `pytest -q -p no:cacheprovider <audit selection>` | 65 passed |
| `python3 scripts/cdad-suite.py validate` | rc=0, status `ok`, 2232 nodeids, 270 modules |
| `bash tests/validate-consistency.sh` | **rc=1**, 182 PASS / 1 FAIL (F011) |
| `bash install.sh --check`, at base and at HEAD | rc=1 in both |

**F011 is pre-existing, but this unit adds to it.** The installed copies already differed from the repository at the base. This change adds 9 differences: three skill files in three installed locations. That is expected, because reinstalling is outside the mandate. Until a reinstall, the installed skills do not carry the new rules.

For the base runs I used a copy exported with `git archive`, running `make staging` there before the install check.

**Suite completa no realizada:** this is a feature inside epic 021, so the approved cadence omits it. The selection above does not accredit the rest of the suite.

## Pending for closure

- **Memory Bank:** `activeContext.md` still lists 021-007 as queued, and `progress.md` has no entry for it.
- **Closure document:** it does not exist yet. It should record the omitted full suite, its reason, the selection run and its limits.
- **Debt to record:** the manual (`CDAD_metodologia.md:1609,1705,2890`) and the installed-copy differences.
- **Decisions:** how O1 to O5 are handled, and the integration destination for `021-008` if epic 021 has no branch of its own.

## Abstentions

- **Agent behaviour:** the text cannot show whether agents will follow these instructions.
- **Contract projection digest:** I did not verify `c4b9db07…`, cited in spec §2.
- **Decisions table:** I found no conflict with the git-related rows (ADR-006 in particular), and the consistency script confirms that every row points to an existing file. I did not read every ADR or judge whether the table is complete.

## Role report

- **Modified files:** none in the repository; its status was the same before and after. Temporary files are in `/tmp/opencode/`, including the base copy `base007.lymG`.
- **Commit:** none created. HEAD is `c6cbe4f2`, and `docs/.cdad-state.json` was already modified.
- **Intake:** I validated Route C manually. The canonical render is byte-identical to `PACKET.md`, and `render --route C` matches the received identification, compared by reading. I did not run `intake` because I had no verbatim file of the message, so I do not claim automated validation of the dispatch.