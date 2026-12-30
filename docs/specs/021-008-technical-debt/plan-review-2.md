# Focused re-review: `021-008-technical-debt` (draft family, verification of round 1 of 3 provisional)

**Object reviewed:** `docs/specs/021-008-technical-debt/spec.md`, plan version `draft-2`, sha256 `afa93ee3fbd4745d59757f5b78ab856f35cec779903f70f922018fcf61264960`. I rehashed it after the review and it is unchanged.

**Dictamen: 0 blocking, 2 optional.** B1 is closed and O1–O8 are resolved. No finding continues the correction loop, so the round-1 verification closes and round 2 does not open. Nothing in this review blocks approval. That decision belongs to the competent approver; this review is not an approval.

## B1: closed

- **Surface:** §2.4 now names the recovery path's own result output. The §4.1 row for `cdad_dispatch.py` authorizes encoding-safe reporting, including `_report_envelope`.
- **Promise:** PC-5 and its acceptance require exit 0 with a readable envelope under constrained output encoding. PC-5 also rules out an encoding failure after registration or staging.
- **Limits:** the P4 limits now include constrained output explicitly and no longer contradict PC-5.

I tested this on two scratch copies of `HEAD`. One was unmodified. The other had a trial fix confined to the two scripts §4.1 authorizes.

| Case | Current code | Trial fix |
|---|---|---|
| Valid text, UTF-8, Routes A and C | exit 0, exact text staged | same |
| Valid text, ASCII output, Routes A and C, `--json` | traceback, no effects | exit 0, exact text staged |
| Valid text, non-UTF-8 C locale, Routes A and C, `--json` | traceback, no effects | exit 0, exact text staged |
| Unencodable final text | traceback, no effects | controlled diagnosis, no effects |
| Unencodable dispatch text, Route A | traceback, no effects | controlled rejection, no effects |
| Unencodable inert trailing text, Route C | traceback, no effects | exit 0, exact text staged |

PC-5 and PC-6 can therefore be met without leaving the authorized surface. The existing recovery module also passes on the trial fix (10 passed).

## Optional findings from round 1

| Item | Status | Basis |
|---|---|---|
| O1 | Resolved | PC-6 separates final text from dispatch text, and Routes A and C behave as it describes (table above). |
| O2 | Resolved | PC-8, the acceptance and the limits match what I observed. With a shared transaction, the rollback-journal writer got `database is locked` and the WAL writer committed. Neither gave a mixed result, and a later write succeeded in both modes. |
| O3 | Resolved | Full files are size references only, and the historical reading baseline is "not recorded" (PC-2, §6.2). |
| O4 | Resolved | PC-9 and §6.1 reuse the published 021-002/021-003 contrast and add 021-008 as a separate observation. |
| O5 | Resolved | §3 retains 021-002 O2 as non-blocking. The citation to closure line 12 is correct. |
| O6 | Resolved | The suite inventory is listed in §4.1. |
| O7 | Resolved | PC-2 owns the reading measurement and PC-9 consumes it. PC-10 owns the migration evidence, and PC-3 is preservation only. |
| O8 | Resolved | §2.1 and §2.4 record the mixed observation. I reproduced it on the current code in both journal modes, so a real RED for PC-7 is achievable. |

## New findings

**N1. The plain-text result output has the same failure, but §2.4 names only the JSON branch.**
`Verdict: OPTIONAL` · `Bucket: h` · spec §2.4 (line 87), PC-5; `cdad_dispatch.py:532-534`
- **Evidence:** my trial fix escaped only the JSON branch. Without `--json` and under ASCII output, a valid recovery exited 1 with `UnicodeEncodeError`, after registering the attempt and staging the text.
- **Consequence:** someone following §2.4 literally could fix only the JSON branch. Operators who omit `--json` would then hit the crash B1 describes.
- **Why it does not block:** PC-5 makes no exception for output format, and §4.1 authorizes the whole function. The promise and the surface already cover this case.
- **Remedy:** the RED tests for PC-5 should cover both output formats. No spec change is needed. If the draft is edited anyway, §2.4 could say "both branches".

**N2. One line reference is off.**
`Verdict: OPTIONAL` · `Bucket: h` · Nit · spec §2.4 (line 87)
- The em dash in the success note is at `cdad_dispatch.py:1029`, inside `correlate`. Line 1412 is the call that prints it.
- My round-1 review introduced this wrong reference. It has no effect on the contract.

## Conservation and proportionality

- **Promises:** P1–P6 and PC-1..PC-10 all remain, each with its method, acceptance, evidence and limits. Moving the migration evidence from PC-3 to PC-10 loses nothing.
- **Unchanged text:** the seven invariants, §8 (including the evidence cadence) and §10 are identical to draft 1. In §3, the only disposition edits are the expanded O4 row and the added 021-002 O2 line.
- **Correction maximum:** still 3, provisional, with a concrete justification that now also names result reporting.
- **Wording:** proportionate. "Not recorded" appears in several places, but the statements agree. PC-6 is long because it covers two different values, and both conditions are needed.
- **New conflicts:** none found. The draft adds no command, field, hook, role or installation change.

## Evidence and limits

- **Modified files:** none in the product. `docs/.cdad-state.json` was already modified. I deleted my scratch copies.
- **Commit:** none. The review ran at `HEAD` `b54ddf02`.
- **Packet validation:** `render` is byte-identical to `PACKET.md`, `validate-packet` returned 0, and the Route C identification matches. I did not run `intake`, because I had no verbatim file of the received message. I therefore claim no automated received-dispatch validation.
- **Commands run:**
  - `cdad_packet.py render` (full and `--route C`), `validate-packet` and `status`
  - `git diff be4d4627~1 be4d4627 -- docs/specs/021-008-technical-debt/spec.md`
  - an ad hoc probe over the 021-004 fixtures, on both scratch copies
  - `python3 -m pytest -q -p no:cacheprovider tests/test_021_004_native_result_recovery.py` on the trial fix: **10 passed in 90.59s**
  - read-only `git`, `grep`, `sed`, `wc` and `sha256sum`
- **Measurements rechecked:** the three Memory Bank sizes and the 7,985 and 1,837 byte samples match the spec.
- **`suite completa no realizada`:** this is a draft review. The selection was the module and probe above, and I claim nothing outside it.

## Abstentions

- **Live store journal mode and live recovery:** not examined. The spec declares the journal mode as not established.
- **Final implementation, comparison figures and Memory Bank text:** they do not exist yet and belong to the result review. My trial fix shows feasibility only; it is not a proposed implementation.

## Next step

The draft can go to the competent approver. No further draft verification is required. If it is approved, pass N1 to the test-writer so that RED covers both output formats.