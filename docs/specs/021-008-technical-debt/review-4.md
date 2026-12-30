# Round-3 re-review: `021-008-technical-debt`

**Result family, round 3 of 3.** Reviewed at `HEAD` `514d7ef6`: commits `8d4019d5` and `c8940a96`, over the base `538f1aa9` / `a475943d`.

## Verdict: 0 blocking, 1 optional, 1 nit

B1 is closed and O1 to O6 are resolved. No finding continues the correction loop, so **the round-3 verification closes and nothing I found blocks closure**. Nothing needs adjudication beyond recording the two optional notes as accepted residue. This is not an approval.

## Requested checks

| Point | Result |
|---|---|
| **B1** | **Closed.** PC-9 names `8d4019d5`, the commands and the baseline source. Rerun: 5,509 + 2,578 = 8,087 bytes, and 12 unit files. The packet count is 13 at that revision (see N1). |
| **B1, baseline** | `plan.md` "Baseline evidence" holds 255 files, 2,211 passed, 5 skipped, 73 min 47 s (21:33 + 52:14) and the 75 min figure for `020-001`. |
| **O1** | Fixed. `aa847f65` adds one PC-5 test, two PC-6 tests and one PC-7 test. The closure now says so. |
| **O2** | Fixed. The wording is now "No existing test assertion changed". The lines that commit removes are harness code, not assertions. |
| **O3** | Fixed. The required view is 7,985 bytes and the 1,837 bytes are a separate measurement. Both reproduce at `3ac6ad29`. |
| **O4** | Fixed. The measurement figures are gone from both entries, and the closure says "eight debt items of spec §3", which matches the spec table. |
| **O5** | Fixed. The meaningless parenthetical is gone and the closure records the deviation. `memory-drafts.md` is unchanged since `7e8d61b0`. |
| **O6** | Fixed. The 2,940 bytes are tied to `3ac6ad29`, with the 2,948 export explained. Today's run prints 3,408, which the closure correctly calls not comparable. |
| **Literal comparison with the drafts** | Applying the drafts to `3ac6ad29` reproduces `538f1aa9` exactly. Against `HEAD`, only `activeContext.md` lines 17 and 19 and `progress.md` line 15 differ, and only by the documented trims and their connecting words. |
| **Meaning of the entries** | No decision, outcome, debt disposition or evidence conclusion changed. The entries still say that the historical baseline is not recorded, that history is append-only and that status emits no history. |
| **Scope since `3ac6ad29`** | Only the three Memory Bank files, `closure.md`, `memory-drafts.md`, `review-3.md` and the state file changed. The diff is empty for product, tests, scripts, `Makefile`, `install.sh`, publication policy, README and manual. |
| **Review-3 points** | They still hold. The pointer is unchanged and resolves to `README.md:429`. The 1,725 original `stage_history` entries remain an identical prefix, now of 1,746. |

## Optional findings

**N1. Two PC-9 counting commands are not tied to the revision.** `Verdict: OPTIONAL` · `Bucket: h` · `closure.md:206-207` (table row at `:199`)
- **Evidence:** the `ls` over the packets now prints **14**, because this review's packet exists. `git ls-files` will print 13 once `review-4.md` is tracked.
- **Why it does not block:** the table gives the revision and says "13 (including `review-3`)". The state file at `8d4019d5` also yields exactly 13, so the figure is correct and recoverable.
- **Remedy, if the text is ever touched:** use these commands and add "14 with `review-4`" to the packet row:

```sh
git show 8d4019d5:docs/.cdad-state.json | grep -o '"packet_id": "021-008-[^"]*"' | sort -u | wc -l   # 13
git ls-tree -r --name-only 8d4019d5 docs/specs/021-008-technical-debt | wc -l                          # 12
```

- **Related:** the 4 correction re-dispatches are right at `8d4019d5`. This re-review is a fifth, so the epic comparison should count it.

**N2. One history count is attributed to the wrong moment.** `Verdict: OPTIONAL` · `Bucket: h` · Nit · `closure.md:155-156`
- The closure gives 1,744 entries "after `review-3.md`". The count was 1,744 while that review ran (`538f1aa9`) and 1,745 once it was received (`a475943d`).
- The claim it supports, an identical prefix with entries only appended, holds at every revision I checked.

## Closure category per promise

| Promise | Category |
|---|---|
| PC-1 to PC-4 | Supported within declared limits |
| PC-5 to PC-8 | Supported as in `review-2.md`; the code has not changed since |
| PC-9 | Supported within declared limits (was missing in part) |
| PC-10 | Supported; epic-level figures remain marked pending |

## Evidence

**Modified files:** none by me. `docs/.cdad-state.json` was already modified; its diff only registers this packet.
**Commit:** none.

| Command | Result |
|---|---|
| `git show 8d4019d5:docs/activeContext.md \| sed -n '13,23p' \| wc -c` | 5509 (same at `HEAD`) |
| `git show 8d4019d5:docs/progress.md \| sed -n '15p' \| wc -c` | 2578 (same at `HEAD`) |
| `ls -d .cdad-execution/packets/021-008-technical-debt-*` | 14 today, including `review-004` |
| `git ls-files docs/specs/021-008-technical-debt` | 12 |
| `git show 3ac6ad29:… \| sed … \| wc -c` (PC-2) | 7985 and 1837 |
| `git show 3ac6ad29:… \| wc -lc` | 6567 / 654170 and 1982 / 256668 |
| `git diff --name-status 3ac6ad29` | The seven files listed under scope |
| `git diff --check 3ac6ad29 HEAD` | rc 0 |
| Python script applying the drafts to `3ac6ad29` | Equal to `538f1aa9`; only the trims differ at `HEAD` |
| `cdad_packet.py status` | rc 0, 3,408 bytes, 0 occurrences of `stage_history` |
| `python3 scripts/cdad-suite.py validate` | rc 0 |
| `pytest tests/test_014_001_suite_evidence_defaults.py` | **4 passed** (0.15s) |

**Packet:** the full render is byte-identical to `PACKET.md`, `validate-packet` returned 0, the Route C identification matches the dispatch and the spec hash matches. I did not run `intake`, because I had no verbatim file of the received message. I claim no automated received-dispatch validation.

## Abstentions

- **Suite completa no realizada:** this is a focused documentary re-review inside the epic. I ran only the 4 tests above.
- **Recovery module and `tests/validate-consistency.sh`:** not rerun, since no product or test file changed. I rely on the earlier recorded results.
- **Review-fix rerun timings (91.09s and 101.49s):** still not traced to a record, as in `review-3.md`.
- **Live session store, remotes and installed copies:** not examined.