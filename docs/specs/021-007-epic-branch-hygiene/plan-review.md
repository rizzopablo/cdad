# Draft review: 021-007-epic-branch-hygiene

**Dictamen: changes requested, with 1 BLOCKING finding and 5 OPTIONAL.** This is a review, not an approval, and it does not authorize implementation.

- **Object reviewed:** `docs/specs/021-007-epic-branch-hygiene/spec.md`, draft-1. Its sha256 is `33fc26b3890ee1bc74804966ea74b20618b9f25e74b64b40c512c009391f6bd1`, recomputed and matching the packet.
- **Round:** draft family, round 1 of 2. The maximum is provisional, and spec and plan share it.

The two-owner design is sound, and the push rule matches the owner's request. The blocker is that merging a feature inside an epic still points to `main`, which bypasses the new epic branch.

## Findings

### F1. Stage 5 still sends each epic feature to `main`
**Severity:** Required · `Verdict: BLOCKING` · `Bucket: h`

**Evidence**
- The draft makes the epic branch the place where features are integrated (`spec.md:77` and PC-2).
- Every epic feature closes through `cdad-cycle` stage 5, because `feature-handoff.md` requires the feature to come back merged.
- That stage says "Merge to main" with no exception (`stage-5-merge.md:92`). "Per the project's convention" there covers only the strategy (squash, merge or rebase), not the destination.
- The draft misses this conflict:
  - Its consumer table assigns stage 5 only the push-hygiene change (`spec.md:33`).
  - P1's evidence compares against four other sources and leaves stage 5 out.
  - The stage 5 control compares only the menu, preconditions and safeguards against the snapshot (§7).

**Consequence**
- An agent following both instructions creates the epic branch and then merges the first feature into `main`. The branch stops being the integration point, and unfinished epic work reaches the main line.
- §5.6 step 2 only softens this. It confirms the base when none is recorded, but it does not say that the base for an epic feature is the epic branch.
- All the declared checks could pass with this contradiction still in place.

**Closure condition**
1. The spec requires stage 5 to integrate a feature belonging to an epic into that epic's branch. Standalone features keep today's destination, and the epic branch reaches the integration base at epic closure.
2. P1's acceptance and evidence, and the stage 5 row in §7, include §5.5 and the base confirmation in §5.6.

This is about one sentence in a file already authorized. It needs no new surface, state field or gate.

### F2. "Current publication base" is not defined for repeated pushes
**Severity:** Consider · `Verdict: OPTIONAL` · `Bucket: m`

- `spec.md:79` squashes against "la base de publicación vigente". For a second push to an open PR, that could mean `main` or the already published tip of the PR branch.
- Choosing `main` rewrites a published commit and needs a force push.
- P2's acceptance rules out destructive changes, so the contract can be read safely. However, §4 only says that rewriting remote history is not *required* (`spec.md:81`).
- **Suggested move:** define the base as the updated remote tip of the destination, or the integration base on first publication. State that the squash is prepared separately, keeps the local commits and never rewrites what is published.

### F3. The rule covers every push but is only reachable from closure
**Severity:** Consider · `Verdict: OPTIONAL` · `Bucket: m`

- `cdad-cycle/SKILL.md:467` loads each stage reference only "when you are in that stage". The draft adds one methodology pointer, from epic closure.
- An owner-ordered push in the middle of an epic may therefore never reach the rule.
- **Suggested move:** add a short pointer next to the branch definition in `epic-discovery.md`, which is already authorized. It should reference the rule, not restate it.

### F4. E1 does not say what to do when the integration base is unknown
**Severity:** Consider · `Verdict: OPTIONAL` · `Bucket: m`

- P1 promises that the coordinator can determine where to branch from. The draft only says not to assume `main` (`spec.md:75`).
- Stage 5 already has the safe rule: confirm the base with the user, never infer it silently (`stage-5-merge.md:120`).
- **Suggested move:** have E1 follow that rule by reference.

### F5. The cited policy range omits binding rules
**Severity:** Nit · `Verdict: OPTIONAL` · `Bucket: h`

- The draft cites `docs/publication-policy.md:3-25` as the comparison source (`spec.md:36` and P2).
- That range leaves out:
  - fast-forward and single-commit verification (lines 26-27);
  - the next-publication base (lines 29-36);
  - the permanent anonymization rule (lines 126-140).
- **Suggested move:** cite `3-36` and `126-140`, or the whole policy.

### F6. The methodology manual is missing from the consumer analysis
**Severity:** Nit · `Verdict: OPTIONAL` · `Bucket: h`

- `CDAD_metodologia.md` tells readers to merge to main at lines 1609, 1705 and 2890. Line 1705 recommends squash.
- The draft neither lists the manual nor explains why it stays unchanged.
- **Suggested move:** add a row with that decision. If the manual is left as is, record the reason or the debt.

## Assessment of the five questions

1. **Design:** the split is the smallest coherent one. Branch creation and push preparation happen at different times, and a README-only rule would not reach adopting projects. The skills are shared sources, so no per-runtime copy is needed. README and the local policy are linked without duplicating the procedure.
2. **Precision and safety:**
   - Adequately stated: creation only at confirmed start, preserved local commits and auxiliary branches, full-tree review, blocking on sensitive findings, and the owner's push decision.
   - Gaps: F1, F2 and F4.
3. **Surfaces:** the four files are sufficient, including for the F1 correction. The analysis of stage 5 is incomplete (F1), and the manual is not listed (F6).
4. **Verification:**
   - The combined method suits all three promises, and the limits are honest. P1's evidence is insufficient until F1 is fixed.
   - I-1 to I-6 are verifiable.
   - The deferred items are reasoned.
   - The two-round maximum has a concrete justification.
   - Omitting the full suite follows the epic 021 cadence.
5. **Losses or implicit authority:** I found no lost mode, gate or role, and no implicit push permission.

**Fidelity and minimality:** the draft matches row 7 of the approved plan and stays within D14. Its detail is somewhat repetitive between PC-8, I-4 and I-5, but not enough to raise as a finding.

## Next verification

Correct F1, then run a focused re-review of the changed P1, stage 5 and §7 text. That check belongs to round 1. If its findings continue the correction loop, it opens round 2, the last one currently allowed.

## Abstentions

- **Contract projection digest:** I did not verify `c4b9db07…` (`spec.md:22`). In the places I searched, it appears only in the draft.
- **Existing tests:** I did not run them or determine whether they would accept the future wording. Several read stage 5, epic closure or README, so that belongs to the audit.
- **Agent behaviour:** I cannot judge from this text whether agents in either runtime will follow the instructions.

## Role report

- **Modified files:** none.
- **Commit:** none created. The reviewed tree is at `a8f70146`, and `docs/.cdad-state.json` was already modified.
- **Intake:** I validated Route C manually. I did not run `intake`, because I had no verbatim file of the received message, so I do not claim automated validation of the dispatch.

| Command | Result |
|---|---|
| `cdad_packet.py validate-request --execution-context … --request …` | rc=0 |
| `cdad_packet.py validate-packet --execution-context … --request … --packet …` | rc=0 |
| `cdad_packet.py render … \| cmp - PACKET.md` | both rc=0, byte-identical |
| `cdad_packet.py render … --route C` | identification agrees with the one received, compared by reading |
| `sha256sum docs/specs/021-007-epic-branch-hygiene/spec.md` | matches the contract |
| `git cat-file -t f80ad1c4…` | `commit` |
| `git diff --stat f80ad1c4 HEAD` | only the state file and this spec changed since the snapshot |

I also used read-only `cat`, `sed`, `grep` and `rg` on the declared inputs and their consumers. **Suite completa no realizada:** this was a contextual draft review, and no tests were run.