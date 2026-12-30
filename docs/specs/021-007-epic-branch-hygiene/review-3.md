# Focused closure review: 021-007-epic-branch-hygiene

**Verdict: nothing blocks closure. 0 BLOCKING, 4 OPTIONAL.** This is a review, not an approval.

- **Object:** HEAD `7d84c82d`, against the approved spec. Its sha256 `36b93962…4ca34` was recomputed and matches.
- **Round:** closing check within the verification of result round 2 of 2. No finding continues the correction loop, so none needs a new round or adjudication.
- **Recommended before registration:** apply O1 and O2, because both fix false statements in lasting records. I give literal text and have no further objection to it. Inserted exactly, it needs no new review, following the D7 precedent. Different wording would come back to review (D6).

## Findings

### O1. The Memory Bank says round 2 was not opened, but it was
**Consider** · `Verdict: OPTIONAL` · `Bucket: h` · `docs/activeContext.md:19`

- **Evidence:** the entry reads "Result-review dispositions (round 1/2, 0 blocking, no round 2 opened)". The corrective batch opened round 2: commit `3755d1ad`, `review-2.md`, and the `round=2/2` records in the state history.
- **Consequence:** a reader who uses only that phrase would think the feature still has a correction round available.
- **Why it does not block:** the same paragraph says O1 was "closed in round 2" and names the round-2 commit. The closure also describes round 2, and no committed promise is affected.
- **Literal replacement:** `Result-review dispositions (round 1/2 assessment, 0 blocking; round 2/2 correction and verification, 0 blocking and 0 optional):`

### O2. Three evidence details in the closure are wrong or unsupported
**Consider** · `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:51,107,112`

| Line | Problem | Literal replacement |
|---|---|---|
| 51 | Says "result 1/2", then describes round 2 | `result 2/2 (round 1` |
| 107 | Credits `14.24s` to the reviewer for 65 tests. It was the test-writer's audit run of **55** tests, with the other 10 taking `2.10s` (`test-audit.md:94`). The reviewer's round-1 run has no recorded time. | Replace "reviewer `14.24s` audit, `16.53s` round 2" with `reviewer 65 passed in round 1, no time recorded, and 16.53s in round 2; the audit itself ran 55 passed in 14.24s and 10 passed in 2.10s` |
| 112 | Says `validate-consistency.sh` gave rc=1 "at base and HEAD". The unit's reports record a base run only for `install.sh --check`. | `rc=1 at HEAD; base not run separately` |

The results themselves hold, so acceptance does not change.

### O3. Progress calls F1 optional
**Nit** · `Verdict: OPTIONAL` · `Bucket: h` · `docs/progress.md:15`

- **Evidence:** the new bullet lists "las opcionales O1–O5 … y F1–F6/G1–G2" under **Deuda**. F1 was blocking, and all of these are closed or incorporated.
- **Literal replacement**, from "y las opcionales" to "detalladas en el cierre": `y los hallazgos ya cerrados o incorporados de las revisiones (O1–O5 de resultado; F1 bloqueante, F2–F6 y G1–G2 de borrador), detallados en el cierre`

### O4. Active context leaves out part of the debt and uses old wording
**Nit** · `Verdict: OPTIONAL` · `Bucket: m` · `docs/activeContext.md:15,17,19`

- **Installed copies (`:19`):** the entry mentions only the pre-existing F011. It omits this unit's 9 new differences and that installed skills keep the old rules until a reinstall. The closure records both, and `review.md` listed them as debt to record.
  - **Literal addition after "epic cadence)."**: `Installed copies keep the previous rules until a reinstall, which is outside the mandate (9 differences added by this unit).`
- **Old wording (`:15`):** it says "current destination" twice, the phrase result-review O5 replaced. The meaning is the same. Suggested: `the project's integration base`.
- **Commit count (`:17`):** "is 1569 commits ahead" was measured at `445cec78`. HEAD is now 1584 ahead. Suggested: `was 1569 commits ahead … when the draft was reviewed`.

## Answers to the objective

**1. Memory Bank: literal match confirmed.** Both files equal their version at the Stage 4 gate plus the drafts, with no text difference. The only addition is the `---` separator between entries. The entries are otherwise faithful on:
- outcome, decisions and next work;
- the spec §10 dispositions;
- the manual recorded as documentary debt, with its three cited lines confirmed.

**2. Closure: accurate apart from O2.** I confirmed:
- the three commits and their sizes, and the spec digest;
- the F, G and O dispositions, and the draft and audit rounds;
- 182 PASS / 1 FAIL, and the 9 installed-copy differences;
- the omitted full suite, with motive, selection and limits;
- `021-008` depending on 006 and 007.

**3. Scope: confirmed.**
- Since the gate, only the two Memory Bank files, `closure.md`, `memory-drafts.md` and the ordinary state file changed.
- The only uncommitted change is the `active_packet` record for this review.
- No product file or test has changed since `3755d1ad`.
- `Makefile`, `install.sh`, the publication policy, the manual, `systemPatterns.md` and `docs/adr` are unchanged since the spec's snapshot.

**4. Authority: confirmed.**
- D14 keeps the delegated terms, including evidence and closure. D3 reads those as covering Memory Bank approval, and D11 and D13 repeat that reading.
- The state history still says this approval is pending. The closure registration should name it explicitly under D14, and it should be reported to <owner>, who may revoke it.
- **No `systemPatterns.md` pointer is needed:** that file already refers to stage 5 and the publication policy.
- **No ADR is needed:** the feature extends existing owners without adding structure.

**Promises:** P1 to P3 and I-1 to I-6 remain **supported within declared limits**. The product is unchanged since the round-2 review, and I reread its full diff.

## Verification

| Command | Result |
|---|---|
| `python3 /tmp/opencode/lit7.py` (gate version plus drafts, compared with HEAD) | `True` for both files |
| `git diff --name-only a1a1a307 HEAD` | 5 files, all under `docs/` |
| `git diff --stat f80ad1c4 HEAD -- . ':!docs'` | the 4 authorized files plus the new test |
| `git diff --check a1a1a307 HEAD` | rc=0, no output |
| `python3 -m pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py` | 3 passed in 0.14s |
| `python3 -m pytest -q -p no:cacheprovider <audit selection>` | 65 passed in 15.20s |
| `python3 scripts/cdad-suite.py validate` | rc=0, `ok`, 2232 nodeids, 270 modules, 31 map entries |
| `bash tests/validate-consistency.sh` | rc=1, 182 PASS / 1 FAIL (F011) |
| `bash install.sh --check` | rc=1, including 9 differences in this unit's three skill files |
| `git rev-list --left-right --count origin/main...main` | `20 1584`, without a fetch |

The audit selection is the 12-item list in `review-fix-report.md`.

**Suite completa no realizada:** this is a feature inside epic 021, so the approved cadence omits it. The selection above does not accredit the rest of the suite.

## Abstentions

- **Closure registration:** it has not happened yet, so I could not check it.
- **Consistency script at base:** I did not run it there, so O2 says the claim is unsupported, not that it is false.
- **Orchestrator timings:** `0.13s` and `15.38s` match the state history. I found no separate record of `16.06s` in the evidence I read.
- **Agent behaviour:** the text cannot show whether agents will follow these instructions.
- **Contract projection digest:** I did not verify `c4b9db07…`, cited in spec §2.

## Role report

- **Modified files:** none in the repository. `git status` was the same before and after the test runs. My temporary files are in `/tmp/opencode/`: `r3.md`, `lit7.py`, `vc7c.txt` and `ic7.txt`.
- **Commit:** none created. HEAD is `7d84c82dc928abce9c1cf470ab90aa7194aaae3b`.
- **Intake:** I validated Route C manually.
  - `validate-request` returned rc=0, and the canonical render is byte-identical to `PACKET.md`.
  - `render --route C` matches the received identification, compared by reading.
  - I did not run `intake`, because I had no verbatim file of the message. I therefore do not claim automated validation of the dispatch.