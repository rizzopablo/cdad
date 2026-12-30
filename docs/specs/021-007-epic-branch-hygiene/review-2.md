# Stage 4 focused re-review: 021-007-epic-branch-hygiene

**Verdict: no BLOCKING findings and no OPTIONAL findings. O1 to O5 are closed, and the round-2 verification closes.** This is a review, not an approval.

- **Object:** commit `3755d1ad` over base `bcef0902`, against the approved spec. Its sha256 `36b93962…4ca34` was recomputed and matches.
- **Round:** result family, round 2 of 2. Nothing here continues the correction loop, so no further round or adjudication is needed. Any new wording change would return to review.
- **State of the product:** the product files and tests are unchanged between `3755d1ad` and HEAD (`74b45bff`).

## Closure of the round-1 findings

| Finding | Location | Result |
|---|---|---|
| **O1**, first-publication base missing on the remote | `stage-5-merge.md:151` | **Closed.** It adds "If the integration base is not on the remote, publish it first or confirm the base with the user." |
| **O2**, push option did not point to the hygiene step | `stage-5-merge.md:142` | **Closed.** It reads "**Push + PR** (apply Step 4 first)". The four choices (`:132-135`) are unchanged. |
| **O3**, closure note said more than a reference | `epic-closure.md:100` | **Closed.** Only "Closure does not authorize a push" and the pointer to the owner remain. |
| **O4**, awkward sentences | `epic-discovery.md:27,31` | **Closed.** They now read "the coordinator has the epic's own branch created" and "The per-push hygiene rule is owned by…". |
| **O5**, "current destination" | `stage-5-merge.md:94,95,126` | **Closed.** All three say "the project's integration base". The old phrase no longer appears in `skills/`, `sources/` or `README.md`. |

## Does the fix introduce a conflict?

I looked for one in the places where the new wording could cause it, and found none:

- **"Publish it first" does not grant permission to push.** That earlier publication is itself a push, so Step 4 applies to it too: it needs authorization (`:148`) and the format does not supply it (`:157`).
- **The new clause does not loop.** An unpublished epic branch leads to the project's integration base. If that is not on the remote either, the user confirms the base.
- **The base is still never inferred.** Confirming with the user matches Step 2 (`:124`).
- **O5 did not change any destination.** Epic features go to the epic branch if it exists, and otherwise to the project's base with confirmation. Standalone features go to the project's base.
- **O3 removed the possible clash with the "Epic merged" gate.** The closure note no longer comments on publishing the merged result.
- **The local policy is compatible and untouched.** `docs/publication-policy.md` still starts each publication from the updated remote, with one squash commit and explicit owner instruction.

## Promises and invariants

| Promise | Category | Basis and limit |
|---|---|---|
| **P1** (PC-1, PC-2) | Supported within declared limits | The path from epic start to §5.5 and §5.6 gives one destination per case. It does not prove that agents create the branches. |
| **P2** (PC-3 to PC-5) | Supported within declared limits | Initial and successive bases, full-tree review, blocking on sensitive findings and owner authorization are all present. O1's edge case is now covered. No push was made. |
| **P3** (PC-6 to PC-8) | Supported within declared limits | The references resolve, and the shipped files do not depend on the local policy. Installation was not tested. |
| **I-1 to I-5** | Supported within declared limits | The fix only changes wording in three authorized files. It adds no command, field, hook, role or gate. |
| **I-6** | Supported within declared limits | Based on declared operations and commit scope, not on environment isolation. |

The focal tests check that concepts and references are present, not that the rules are correct. That part rests on this contextual review.

## Verification

| Command | Result |
|---|---|
| `git show --stat 3755d1ad` | 3 files, +8/-8, all authorized |
| `git diff --name-only bcef0902 3755d1ad` | The 4 authorized product files, plus `docs/.cdad-state.json`, `green-report.md` and `review.md` |
| `git diff --check bcef0902 3755d1ad` | rc=0, no output |
| `python3 -m pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py` | **3 passed** in 0.12s |
| `python3 -m pytest -q -p no:cacheprovider <audit selection>` | **65 passed** in 16.53s |
| `bash tests/validate-consistency.sh` | **rc=1**, 182 PASS / 1 FAIL (F011) |

The audit selection is the same 12-item list recorded in `review-fix-report.md`.

**F011** is the same failure recorded in round 1: the installed copies differ from the repository. Until a reinstall, which is outside this mandate, the installed skills do not carry these rules.

**Suite completa no realizada:** this is a feature inside epic 021, so the approved cadence omits it. The selection above does not accredit the rest of the suite.

## Pending for closure

These carry over from round 1 and do not affect this verdict:

- Memory Bank update.
- Closure document, including the omitted full suite with its reason, selection and limits.
- Debt to record: the manual (`CDAD_metodologia.md:1609,1705,2890`) and the installed-copy differences.

## Abstentions

- **Agent behaviour:** the text cannot show whether agents will follow these instructions.
- **Contract projection digest:** I did not verify `c4b9db07…`, cited in spec §2.
- **Decisions table:** I did not repeat the round-1 contrast with `docs/adr/`, because the fix only changes wording.
- **RED at base:** I did not rerun the focal tests against `bcef0902`. Round 1 recorded 3 failures there, and this fix does not touch the tests.

## Role report

- **Modified files:** none in the repository. `docs/.cdad-state.json` was already modified before I started. I wrote one temporary log, `/tmp/opencode/vc007.txt`.
- **Commit:** none created. HEAD is `74b45bff667f62223a7e43cf93e7b9bd668122d0`.
- **Intake:** I validated Route C manually.
  - `validate-request` and `validate-packet` returned rc=0, and the canonical render is byte-identical to `PACKET.md`.
  - `render --route C` matches the received identification, compared by reading.
  - I did not run `intake`, because I had no verbatim file of the message. I therefore do not claim automated validation of the dispatch.