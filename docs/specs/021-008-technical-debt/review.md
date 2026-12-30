# Stage 4 result review: `021-008-technical-debt`

**Result family, round 1 of 3 (provisional).** Base `aa847f65`, product commit `47258e05`, reviewed at `HEAD` `f927f219`.

## Verdict: 0 blocking, 3 optional, 1 FYI

The code meets PC-5 to PC-8 within the limits the spec declares, and no finding continues the correction loop. O1 needs a recorded decision because it departs from an explicit clause of §4.1.

The feature is not yet eligible for acceptance: PC-1, PC-2, PC-4, PC-9 and PC-10 still lack their evidence. This review is not an approval.

## Findings

**O1. Plain-text output is now escaped for every command and every terminal, not only where the encoding requires it.**
`Verdict: OPTIONAL` · `Bucket: h` · `cdad_dispatch.py:528-541`, spec §4.1 ("Preserve unrelated CLI behavior")
- **Evidence:** I ran the same cases on the base and at `HEAD`, on a UTF-8 terminal without `--json`:

| Case | Base | HEAD |
|---|---|---|
| Recovery in a project under `España/` | `delivery_ref='…/España/…'` | `delivery_ref='…/Espa\xf1a/…'` |
| Ordinary `record`, no recovery | `… project) — the session …` | `… project) \u2014 the session …` |

- **Reach:** `dispatch` uses the same function (`:623`), so it changes too. I confirmed that by reading, not by running it.
- **Consequence:** a displayed path with accents can no longer be copied and used, and diagnoses are harder to read.
- **Why it does not block:** §4.1 authorizes this function, nothing fails, and the values remain unambiguous. With `--json`, the parsed values are identical.
- **Remedy:** escape only when `sys.stdout.encoding` cannot represent the text. Otherwise, record the wider change as accepted.

**O2. Two halves of a split character in separate text parts are now joined and delivered.**
`Verdict: OPTIONAL` · `Bucket: h` · `cdad_delegate_opencode.py:2898-2902`, PC-6 and invariant 3
- **Evidence:** I stored one part ending in `\ud83d` and the next starting with `\ude00`. The base gave a traceback with no effects. `HEAD` exits 0 and stages `😀`.
- **Cause:** the adapter's joined string cannot be encoded as UTF-8. The JSON round trip merges the two halves before `record` checks it, so the comment "JSON escapes are lossless" is not true in this case.
- **Why it does not block:** I found no realistic path to it. Joining the halves is also what a UTF-16 runtime would mean by that text.
- **Remedy:** check that `final_text` can be encoded inside the adapter, before serializing it. Otherwise, correct the comment and record the case.

**O3. An unencodable `model` value still gives a traceback.**
`Verdict: OPTIONAL` · `Bucket: h` · `cdad_dispatch.py:1163-1164`
- **Evidence:** a lone surrogate in `session_v2.model` raises `UnicodeEncodeError` in `_register_attempt`. No attempt is registered and nothing is staged.
- **Why it does not block:** PC-6 covers only the final text and the stored dispatch text. The base also failed on this case, but earlier.

**FYI. Refusals under ASCII output have no test.** The audit asked the reviewer to look at this path. I ran it with and without `--json`, and also under `LC_ALL=C`. Each run exited 1 with a clear diagnosis, no traceback and no effects.

## Review by requested point

| Point | Result |
|---|---|
| **(a) PC-5** | Exact bytes and exit 0 on routes A and C, with and without `--json`, under ASCII. A valid recovery also works under `LC_ALL=C` with Python's UTF-8 fallbacks disabled. The surface is authorized, subject to O1. |
| **(b) PC-6** | The final-text diagnosis names the encoding problem and the position, and is raised before registration. Route A rejects a bad character in the compared body. Route C recovers when it is only in the inert trailing text. A bad character inside the route C identification or the attempt line is also refused without a traceback. |
| **(c) PC-7** | Schema, session, messages and parts share one snapshot. The project tests do not cover a write between the schema check and the session read, so I tested it. In WAL, a writer dropped the `directory` column and committed, and recovery still used the original state. In rollback-journal mode the writer got `database is locked`. |
| **(d) PC-8** | The connection is `mode=ro` with zero timeout and a deferred `BEGIN`. `ROLLBACK` and `close()` run in `finally`, before the result is built or printed. There is no polling or retry. The locked and missing store cases pass without effects. |
| **(e) Other flows** | Apart from O1, I found no change to dispatch entry, correlation, eligibility or fail-closed behaviour. There is no new command, field, hook, role, gate, state format or installation change. |

**Invariants:**
- **I-1, I-2, I-4, I-5 and I-6:** hold in this diff.
- **I-3:** holds, except for the O2 case.
- **I-7:** nothing in the reviewed diff breaches it. I did not check remotes or installed copies.

## Closure category per promise

| Promise | Category now | What closure must contain |
|---|---|---|
| PC-1 | **Missing** (pending) | The pointer in `docs/systemPatterns.md`, beside the cadence and focused-route pointers, without restating the rule. It needs independent review after it is materialized. |
| PC-2 | **Missing** (pending) | Snapshot, exact sections, byte counts, commands, and proof that the text answers the question. The historical baseline stays "not recorded". |
| PC-3 | Supported so far; recheck at closure | `stage_history` keeps its earlier entries in order (1725 → 1738 since `90075d37`), and the three Memory Bank files are unchanged. Bounded status prints 3,409 bytes. Repeat after the Stage 5 entries. |
| PC-4 | **Missing** in part | The admission tests pass, but the equivalence matrix does not exist yet as a deliverable. Spec §2.3 is only its starting point. |
| PC-5, PC-6, PC-7 | **Supported within declared limits** | Cite this evidence and the disposition of O1 to O3. |
| PC-8 | **Supported within declared limits** | Transaction release and absence of retries rest on reading the code. |
| PC-9 | **Missing** (pending) | Runs and minutes, the PC-2 reading result, records and correction re-dispatches, with sources and limits. 021-008 goes in as a separate observation. |
| PC-10 | **Missing** (pending) | An outcome for every §3 item and the related residue, migration consumers and requirements, and the missing epic-level measurements. |

Closure also needs:
- the `activeContext` and `progress` entries, and `closure.md`
- the record **`suite completa no realizada`** with motive, selection and limits
- independent review of these documents
- a statement that epic closure still awaits a new owner order

## Evidence

**Modified files:** none by me. `docs/.cdad-state.json` was already modified. The product commit contains exactly the two scripts (+51/−7), and `git diff --check` is clean. The wider base-to-`HEAD` range also includes state, inventory and report files.

All test runs used `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider`.

| Run | Result |
|---|---|
| Four new tests on an exported copy of `aa847f65` | **4 failed**, 10 deselected (53.99s), all `AssertionError` |
| Full recovery module at `HEAD` (10 existing + 4 new) | **14 passed** (91.92s) |
| Received intake, adapter module, native selection, compact view, approval vigency, role approval, resting orientation | **77 passed** (281.25s) |
| Intake guards, orchestrator intake, bounded output, frozen reception | **29 passed** (35.67s) |
| Receive, dispatch entry, single entry, write-ahead | **42 passed** (101.50s) |
| `python3 scripts/cdad-suite.py validate` | `status: ok`, 2236 nodeids, 270 modules, 31 map entries |

That is **162 passed: 158 existing and 4 new**, on the committed code. It also closes the gap in the GREEN report, whose full selection ran before a final variable rename.

**PC-7 outcomes at `HEAD`:** both WAL cases gave `writer=committed`, and both rollback-journal cases gave `writer=locked`. All four exited 0 with `delivery=staged` and the original text. On the base, all four staged the rewritten text.

**Packet validation:** the full render is byte-identical to `PACKET.md`. The route C identification matches the dispatch, and the spec hash is `606f90b8…7d119`. I did not run `intake`, because I had no verbatim file of the received message. I claim no automated received-dispatch validation.

**Scratch files:** my probes and the base copy are in `/tmp/opencode/rev021008*`, outside the product.

## Limits and abstentions

- **Suite completa no realizada:** this is a feature review inside the epic. I claim nothing outside the 162 tests and my own probes.
- **Live session store:** I did not examine it or its journal mode, as the spec already declares.
- **Pending documents:** I abstain on the fidelity of the pointer, the comparison, the matrix and the closure, because they do not exist yet.

## Next step

The orchestrator should record a disposition for O1, O2 and O3, then proceed to the pending documents. If any of the three is fixed, it needs a focused re-review and a rerun of the recovery module. An O1 fix also needs the dispatch-entry tests.