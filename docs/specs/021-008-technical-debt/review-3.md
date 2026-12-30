Checks are finished: I compared the drafts, recounted the figures and reran the focused tests. This is the full report.

# Post-scribe/closure review: `021-008-technical-debt`

**Result family, closing check within the round 2 of 3 verification.** Reviewed at `HEAD` `538f1aa9`, against the Stage 4 gate `3ac6ad29`.

## Verdict: 1 blocking, 6 optional, 1 FYI

The Memory Bank text, the pointer and the scope are correct. One documentary gap in `closure.md` (PC-9) blocks closure. Fixing it continues the correction loop, so it **opens round 3 of 3**. No product code or test needs to change. This is not an approval.

## Blocking

**B1. The PC-9 comparison lacks its counting commands and revision, and one figure is off as a result.**
`Verdict: BLOCKING` · `Bucket: h` · Required · `closure.md:176-188`; spec PC-9, its "Evidence" line, and §8
- **Contract:** each figure must identify its "source, revision or recoverable record, definition". The declared evidence includes "reproducible counting commands". §8 says missing evidence for a committed promise remains blocking.
- **Evidence:** the section is titled "reproducible counts", but the 021-008 column has no command and no revision. The `021-003` closure it extends has both. The `020-002` and `020-001` baseline also names no source file.
- **Wrong figure:** the published `021-003` method is `sed … | wc -c`, which counts the final newline. With it the progress bullet is **2,806** bytes, not 2,805, and the total is **8,727**, not 8,726. The 5,921 figure and the PC-2 figures already include the newline.
- **Consequence:** the table mixes two counting methods, and a later reader (such as the epic closure) cannot tell which one applies. The size of the error itself is trivial.
- **Closure condition:** `closure.md` names the revision, gives the commands and the baseline source, and its figures match their output. These commands are enough:

```sh
git show 538f1aa9:docs/activeContext.md | sed -n '13,23p' | wc -c   # 5921
git show 538f1aa9:docs/progress.md | sed -n '15p' | wc -c           # 2806
ls -d .cdad-execution/packets/021-008-technical-debt-*              # 13
git ls-files docs/specs/021-008-technical-debt                      # 11, plus review-3.md
```

- **Baseline source:** `docs/epics/epic-021-cycle-efficiency/plan.md`, "Baseline evidence".

## Optional

These can go in the same edit.

**O1. The test count for O4 is wrong.** `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:215`
- It says "Two new PC-5 tests and two PC-6 tests". There is **one** PC-5 test (four cases) and two PC-6 tests. Lines 40–41 already have it right.

**O2. "No change to … tests" contradicts the delivery.** `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:31`
- Commit `aa847f65` adds four tests, as line 11 says. Suggested wording: "no existing test assertion changed".

**O3. The progress bullet is listed as a required source.** `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:123-125,196`, `docs/activeContext.md:17`
- Spec §6.2 says it is "not an additional required read", because the first section already answers the question.
- Remedy: the required view is 7,985 bytes; report 1,837 as a separate measurement.

**O4. The new entries repeat verification results.** `Verdict: OPTIONAL` · `Bucket: h` · `docs/activeContext.md:17`, `docs/progress.md:15`, `closure.md:184,200-202`
- Both entries carry the PC-2 and PC-3 figures. The README convention says neither entry repeats the verification report.
- This makes "1" narrative place generous, and the debt list is not the only reason the entries are larger. "Seven debt dispositions" also doesn't match the eight items in spec §3.
- Remedy: trim the figures from the entries, or state this in the PC-9 limits. If the entries change, recount B1.

**O5. One phrase in the active-context entry has no meaning.** `Verdict: OPTIONAL` · `Bucket: h` · `docs/activeContext.md:19`
- "(not a non-repo real case)" should be deleted. It came from the draft, so record the deviation from `memory-drafts.md`.

**O6. The bounded-status figure has no snapshot.** `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:148`
- 2,940 bytes is consistent with `3ac6ad29`. Today the command prints 3,408, because this review's packet is prepared.
- Remedy: name the snapshot.

**FYI. The current-decisions table has no mention of ADR-037, 038, 039 or 045.** `Verdict: OPTIONAL` · `Bucket: m` · `docs/systemPatterns.md`
- This predates the unit and is outside its scope. No ADR link in the file is broken.

## Requested checks

| Point | Result |
|---|---|
| **1. Literal match** | Applying the drafts to `3ac6ad29` reproduces all three Memory Bank files exactly. |
| **1. PC-1** | The pointer sits beside the cadence and focused-route pointers and resolves to `README.md:429`. It summarizes what the section covers and adds no competing rule. |
| **2. Closure accuracy** | Commits, spec hash, review rounds, audit, RED/GREEN figures and residue match their sources, except for the findings above. |
| **2. PC-4 matrix** | The cited owners and lines are correct in the current code, and the conclusions hold. |
| **2. PC-9 counts** | 13 packet IDs, 12 unit files (with `review-3.md`), 4 correction re-dispatches and the suite omission in all 7 earlier closures are confirmed. |
| **3. Scope since the gate** | Only the three Memory Bank files, `closure.md`, `memory-drafts.md` and `docs/.cdad-state.json` changed. There are no changes to product files, tests, scripts, `Makefile`, `install.sh`, the publication policy or the manual. |
| **4. Authority** | D14 keeps the delegated terms unchanged, so the D3/D11/D13 reading applies. The approval can be recorded under it and reported to <owner>, who may revoke it. No other pointer or ADR is needed. |

## Closure category per promise

| Promise | Category |
|---|---|
| PC-1 | Supported within declared limits |
| PC-2 | Supported within declared limits; see O3 |
| PC-3 | Supported, rechecked after the Stage 5 entries. The 1,725 original `stage_history` entries are still an identical prefix (1,742 at the gate, 1,744 now). |
| PC-4 | Supported within declared limits |
| PC-5 to PC-8 | Supported as in `review-2.md`; the code has not changed since |
| PC-9 | **Missing in part** (B1) |
| PC-10 | Supported. Every §3 item has an outcome, and the epic-level figures are marked pending. |

## Evidence

**Modified files:** none by me. `docs/.cdad-state.json` was already modified.
**Commit:** none.

| Command | Result |
|---|---|
| `pytest` on compact view, resting orientation, approval vigency, role approval and received intake | **49 passed** (206.64s) |
| `pytest tests/test_014_001_suite_evidence_defaults.py` (cadence rerun after the pointer) | **4 passed** (0.32s) |
| `python3 scripts/cdad-suite.py validate` | Printed its report; I did not capture its own exit code because the output was piped |
| `bash tests/validate-consistency.sh` | 182 PASS, 1 FAIL (F011, as the closure records) |
| `git diff --check 3ac6ad29 HEAD` | Clean |
| `cdad_packet.py status` | rc 0, 3,408 bytes, no `stage_history` |
| `git diff --name-status 3ac6ad29` | The six files listed under point 3 |

- **Cadence rerun:** the closure does not record it. D13 asked for it in the previous pointer change, so it can cite this run.
- **Status at the gate:** I ran it on an exported copy of `3ac6ad29`, which printed 2,948 bytes. The copy's longer path appears twice and accounts for the 8 extra bytes.
- **Packet:** the full render is byte-identical to `PACKET.md`, the Route C identification matches the dispatch, and the spec hash matches. I did not run `intake`, because I had no verbatim file of the received message. I claim no automated received-dispatch validation.
- **Scratch files:** I deleted the exported copies.

## Abstentions

- **Suite completa no realizada:** this is a closing review inside the epic. I claim nothing beyond the 53 tests above.
- **Recovery module:** not rerun, since neither the code nor its tests changed after round 2.
- **Orchestrator-run timings:** I checked the GREEN timings against the state record. I did not trace the review-fix reruns (91.09s and 101.49s) to a record.
- **Live session store, remotes and installed copies:** not examined.

## Next step

Correct B1 in `closure.md`, ideally with O1 to O6 in the same edit, and record it as the round 3 correction. The re-review then only needs to check that diff and rerun the counting commands. Round 3 is the last one under the adopted maximum, so anything still open after it goes to adjudication.