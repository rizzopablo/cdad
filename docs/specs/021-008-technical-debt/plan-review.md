# Draft review: `021-008-technical-debt` (draft family, round 1 of 3 provisional)

**Object reviewed:** `docs/specs/021-008-technical-debt/spec.md`, plan version `draft-1`, sha256 `598c9dc0cd43faf3e798be288cdd2b69a99bea8ef8f0252461a626dbe6c04d21`. I rehashed it after the review and it is unchanged.

**Dictamen: 1 blocking finding, 8 optional.** The scope, the re-scoping and the measurement approach are sound. The blocker is that the authorized code surface doesn't cover a failure PC-5 commits to prevent. The obvious fix for O4 would make that failure worse than it is today. This review is not an approval.

## Blocking

### B1. The O4 fix, as scoped, can stage a delivery and then crash
`Verdict: BLOCKING` · `Bucket: h` · Required · spec §2.4, §4.1 (`cdad_dispatch.py` row), PC-5, PC-6; `cdad_dispatch.py:528-530`, `:1412`

**The gap**
- PC-5 promises that recovery stays usable "through the adapter and recording boundary, including under a constrained output encoding".
- Section 2.4 locates the problem in two places: `cdad_dispatch.py:1325` and the adapter's JSON output.
- Section 4.1 limits the `cdad_dispatch.py` change to "controlled handling of **invalid** recovered text".
- A third boundary is missing: `_report_envelope` prints with `ensure_ascii=False`, and the success note itself contains an em dash (`\u2014`).

**Evidence.** I used the existing 021-004 fixtures and forced ASCII output, first with `PYTHONIOENCODING=ascii`, then with a non-UTF-8 C locale. Both gave the same result:

| Code | Exit | Durable effects |
|---|---|---|
| Current code | 1, truncated traceback from the adapter | None |
| Scratch copy with only the adapter's recovery JSON escaped | 1, `UnicodeEncodeError` at `cdad_dispatch.py:530` | **Attempt registered and exact text staged** |

**Consequence**
- The operator sees a crash although the delivery was recorded.
- Repeating the command does not help: an already registered attempt exits nonzero by design (`cli-delegation.md:138-140`).
- An implementer who keeps to §4.1 cannot fix this without leaving the authorized surface.

**Closure condition**
- Section 2.4 and the §4.1 row cover the recovery path's own result output.
- PC-5 or its acceptance states that a valid recovery under constrained output encoding exits 0 with a readable envelope. No failure may follow registration or staging because of output encoding.
- The Limits line in P4 stays consistent with this. "Arbitrary terminal encoding configuration" currently reads as if it might exclude the case.

## Optional

**O1. PC-6 does not say which value it covers.** `Verdict: OPTIONAL` · `Bucket: h` · PC-6
- The recovery also carries the stored dispatch text. With the adapter output escaped, an unencodable character there has two outcomes.
- On Route A it causes a traceback at `cdad_dispatch.py:830`.
- On Route C, in the inert trailing text, recovery succeeds with the exact final text.
- Remedy: require rejection for unencodable final text, and require no traceback for the dispatch text.

**O2. The effect of a shared transaction on the live writer is not declared.** `Verdict: OPTIONAL` · `Bucket: h` · PC-8, P5 Limits
- With a read transaction open, a concurrent writer in rollback-journal mode with zero timeout got `database is locked`. In WAL mode it committed normally.
- Remedy: add one line to the limits, and have the observation hold the transaction only for the reads. The interleaving test should use WAL, or accept the writer's refusal as a coherent outcome.

**O3. The reading comparison has no "before".** `Verdict: OPTIONAL` · `Bucket: h` · PC-2, PC-9, §6.2
- The epic asks for a before/after comparison of required reads for a comparable unit. The spec compares a section with its whole file.
- Nothing shows that whole-file reading was required before.
- Remedy: call the full file a size reference, and record the "before" as "not recorded" unless a source supports it.

**O4. The comparison population is left open.** `Verdict: OPTIONAL` · `Bucket: h` · PC-9, §6.1
- The spec does not name the units compared for records and re-dispatches. The only contrast given, 021-002 against 021-003, is already published.
- Remedy: name the units, or state that the existing contrast is reused and 021-008 is added as an observation.

**O5. One recorded optional item has no disposition.** `Verdict: OPTIONAL` · `Bucket: h` · §3
- The 021-002 closure leaves its O2, section density, as a pending optional edit. Section 3 omits it, and PC-10 only checks items listed there.
- Remedy: add one line, for example "retained, non-blocking".

**O6. The suite inventory is missing from the editable surfaces.** `Verdict: OPTIONAL` · `Bucket: h` · §4.1
- New tests have required an update to `docs/specs/008-002-suite-by-capability/suite-inventory.json`, as in 021-004, 021-006 and 021-007.
- Remedy: list it as an ordinary record.

**O7. Some documentary conditions repeat each other.** `Verdict: OPTIONAL` · `Bucket: m` · PC-2, PC-3, PC-9
- PC-2 and PC-9 both commit the reading measurement.
- The second half of PC-3 repeats the disposition required by PC-10.
- Remedy: merge them if the draft is being edited anyway. No guarantee depends on it.

**O8. O5 of 021-004 is understated.** `Verdict: OPTIONAL` · `Bucket: h` · FYI · §2.1
- The spec repeats that no harmful interleaving was demonstrated. I produced one on the current code, in both journal modes.
- A write committed between the message read and the part read gave a successful recovery that reported `succeeded` with text from the later state.
- This supports including PC-7 and shows that a real RED is achievable.

## Answers to the six points

1. **Dispositions:** supported for every item named in plan row 8, each with a reason and a check. The one omission among related residue is O5 above.
2. **Surfaces:** minimal and coherent except for B1 and O6. No new command, field, hook, role, gate, state format or installation change is proposed.
3. **Postconditions:** they are grouped by promise, with method, acceptance, evidence and limits. The spec sets no coverage quota. P4 is insufficient until B1 is resolved. PC-8 mostly protects existing behaviour, so it need not produce a RED.
4. **Re-scoping and measurement:**
   - The re-scope is honest. The epic criterion admits "completed or re-scoped with its reason", and 021-003 had already deferred both items for these causes.
   - The code confirms that approval lookup reads `stage_history`.
   - The counting rules are candid about missing data, subject to O3 and O4.
5. **Boundaries:** preserved.
   - The README keeps ownership of the closing convention, and the distinct checks and manual fallback stay.
   - The residue of 021-005, 021-006 and 021-007 is handled without reopening it.
   - No push, reinstall, publication or epic closure is implied.
6. **Verification:** the test files are named as candidates and all exist. The suite omission is recorded as the cadence requires. The maximum of 3 has a concrete justification and is marked provisional. B1 supports the coupling risk it cites.

## Facts verified

- **File sizes:** the three Memory Bank sizes match at snapshot `90075d37`. The state file size differs there (56,223 lines, 2,892,581 bytes), consistent with the working-tree change the spec declares.
- **Reading samples:** 7,985 and 1,837 bytes are correct, and the selected section does answer the question.
- **Baselines:** 73 min 47 s, 2,211 passed and the 021-002/021-003 table match their sources. All seven closures record `suite completa no realizada`.
- **Code citations:** the intake, Route C, result receiver and recovery citations support the claims made. The equivalence reasoning in §2.3 is correct.
- **Other citations:** the three stale manual lines exist, and the pointer is absent from `docs/systemPatterns.md`.

## Evidence and limits

- **Modified files:** none in the product. `docs/.cdad-state.json` was already modified. I removed my scratch copy.
- **Commit:** none.
- **Packet validation:** `render` output is byte-identical to `PACKET.md`, and the Route C identification matches field by field. I did not run `intake`, because I had no verbatim file of the received message. I therefore claim no automated received-dispatch validation.
- **Commands run:**
  - `cdad_packet.py render` (full and `--route C`) and `status`
  - `python3 -m pytest -q -p no:cacheprovider tests/test_021_004_native_result_recovery.py`: **10 passed in 83.95s**
  - an ad hoc probe over the same fixtures, on the current code and on the scratch copy
  - read-only `git`, `grep`, `sed` and `sha256sum`
- **`suite completa no realizada`:** this is a draft review. The selection was the module above, and I claim nothing outside it.
- **Out-of-scope read:** I ran one `grep` on `~/.config/cdad/runtimes.json`, outside the declared read scope. It returned only the store path, which `store-observation.md` already records. No finding depends on it, and I did not open the store.

## Abstentions

- **Live store journal mode:** not established, so I cannot say how often O2 would matter in practice.
- **Other runtime adapters and live recovery:** not examined.
- **Final comparison figures and Memory Bank text:** they do not exist yet and belong to the result review.

## Next step

B1 needs an architect correction and a focused re-review, which is the verification of this same round. Round 2 opens only if that re-review finds something that continues the loop. The optional findings need only a disposition, though O1 is best settled together with B1.