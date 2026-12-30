# Closure — 021-008-technical-debt

Closed on 2026-12-26 by the orchestrator under the HITL <owner> delegated for
`epic-021-cycle-efficiency` (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14).
Epic closure is not part of the order.

## Delivery and gates

- **Delivered:** bounded closure of the actionable technical debt recorded by epic 021,
  in two attributable product commits — `47258e05` (2 files, +51/−7) and the round-2
  correction `8a67df7b` (2 files, +41/−9) — plus the RED tests `aa847f65`
  (`tests/test_021_004_native_result_recovery.py`, harness options only; 244
  insertions, 8 deletions, no existing assertion changed) and the repository pointer
  materialized in `docs/systemPatterns.md`:
  - `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` — recovery JSON emitted with
    `ensure_ascii=True` (lossless transport for UTF-8-encodable text); recovery
    observation runs schema/session/message/part reads inside one explicit read
    transaction (`BEGIN`, `ROLLBACK` + `close()` in `finally`); `final_text` UTF-8
    encodability validated before serializing the recovery JSON (controlled
    non-traceback refusal, no staging/registration).
  - `skills/cdad-cycle/scripts/cdad_dispatch.py` — `_report_envelope` prints natural
    characters when `sys.stdout.encoding` can represent the text and falls back to
    ASCII escaping only on `UnicodeEncodeError`/`LookupError` (JSON and plain-text
    branches); controlled `DispatchError` diagnosis for unencodable recovered final
    text and for Route A stored dispatch text; Route C inert trailing text stays
    recoverable; no new command, field, hook, role, gate, state format or installation
    change.
  - `docs/systemPatterns.md` — PC-1 pointer beside the existing cadence and
    focused-route pointers to `README.md` §“Lean closing evidence for this
    repository” (no rule restated, no competing normative text).
  - No existing test assertion changed; `cdad_packet.py`, `cdad_result.py`,
    historical Memory Bank entries, epics 019/020 debt and earlier exclusions
    untouched.
- **Spec:** approved under delegated HITL after draft review round 1/3
  (`plan-review.md`: 1 blocking B1 — the O4 fix as scoped could stage a delivery then
  crash on output encoding — and 8 optional O1–O8; `plan-review-2.md`: B1 closed,
  O1–O8 resolved, new optional N1/N2, 0 blocking; round-1 verification closed, round
  2 not opened). Maximum adopted: 3 per family. Approved spec sha256
  `606f90b8d488d56b13811b6f7172e488b9c3140cec35065efe80611b57e7d119`.
- **Audit:** one pass: 158 audited nodeids (16 modules) all `Mantener`; no
  `Extender`/`Sustituir`/`Consolidar`/`Retirar`; no POST-AUDIT maintenance; four
  `Añadir` tests proposed in the existing recovery module (PC-5, PC-6 ×2, PC-7).
  Inventory delta materialized: assignments entry on the existing
  `tests/test_021_004_native_result_recovery.py` record (scope `nodeids`, capability
  `delivery-evidence`, contract `docs/specs/021-008-technical-debt/spec.md`, origin
  021-008 AUDIT `Añadir`), `static_test_nodeids` 10 → 14; no pc-map change.
- **RED:** four new tests failed by `AssertionError` about missing behaviour on the
  pre-change revision (test-writer `4 failed in 33.21s`; independent orchestrator run
  `4 failed in 27.71s`, commit `aa847f65`, tests only): PC-5 4/4 cases, PC-6 2/2 + 2/2,
  PC-7 4/4 (mixed delivery with the hook fired). Plain-text UTF-8 envelope wording was
  a retention check, not RED evidence. RED gate approved with R4 recorded (user
  consequence of each test: constrained output traceback or crash after staging; bad
  final text traceback instead of diagnosis; Route A traceback / Route C valid
  recovery lost to inert text; mixed successful recovery of later text).
- **GREEN:** implementer commit `47258e05`; no tests or docs touched. Implementer
  reported focal `4 passed`, focused selection `162 passed` (91+29+42); orchestrator
  independent run focal `4 passed in 32.32s` and selection `162 passed` (91 in
  393.56s, 29 in 37.72s, 42 in 103.57s); `cdad-suite.py validate` rc=0 (2236 nodeids,
  270 modules, 31 map entries); `git diff --check` clean.
- **Result review:** Stage 4 `review.md`, result family round 1/3: 0 blocking; PC-5
  ..PC-8 supported within declared limits; PC-3 supported so far; PC-1, PC-2, PC-4,
  PC-9, PC-10 pending closure evidence; three optional (O1 plain-text output escaped
  for every command and terminal; O2 split surrogate pair across two parts merged and
  delivered; O3 unencodable `model` value traceback in `_register_attempt`) and one
  FYI (refusals under ASCII output work). Corrective batch ordered, opening round 2/3:
  O1 and O2 fixed in commit `8a67df7b` (conditional escaping; adapter-side UTF-8
  validation before serialization), O3 left untouched as accepted non-blocking
  residue. Focused re-review `review-2.md`: 0 blocking; O1 and O2 closed (12 runs
  exit 0 with exact staged bytes; UTF-8 shows `España` and `—` unescaped, ASCII and
  Latin-1 fall back; split pair refused with diagnosis, no effects; valid emoji
  recovered; existing PC-6 cases pass), O3 untouched; new optional N1 (two corrected
  behaviours lack committed tests) recorded as deferred-hardening; FYI1 (non-ASCII
  project path traceback only when filesystem encoding is forced to ASCII with
  `PYTHONCOERCECLOCALE=0` and `PYTHONUTF8=0`; path-resolution limit, base also fails,
  PC-5 does not cover it) and FYI2 (trailing whitespace in pasted diff context lines
  of `review-fix-report.md`, not product). Round-2 verification closed, round 3 not
  opened. Reviewer reproduced 14 + 61 = 75 passed.
- **Memory Bank and pointer:** scribe drafts (attempt `021-008-scribe-a1`) were
  received but rejected for factual/residue defects and re-dispatched; corrected
  drafts (attempt `021-008-scribe-a2`) materialized under delegated HITL (D14, same
  reading as D3/D11/D13): PC-1 pointer in `docs/systemPatterns.md`, `docs/activeContext.md`
  entry and epic status (eight closed features; the eight features of this order are
  complete), `docs/progress.md` epic paragraph and Done bullet. Round-3 closure-review
  O4/O5 trimmed the measurement figures and a meaningless parenthetical from the
  Memory Bank entries (explicit deviation from `memory-drafts.md`, which stays
  byte-identical; no decision or outcome changed). No other `systemPatterns.md`
  pointer needed; No ADR suggested (bounded corrections and one pointer without new
  structure). The Memory Bank approval is recorded at closure registration under D14.
  Focused post-scribe/closure review: `review-3.md` (1 blocking B1 + 6 optional,
  opening result round 3 of 3; documentary correction in `closure.md` and the Memory
  Bank entry trims; verification `review-4.md`).

## Verification

- **Focused/executable:** `tests/test_021_004_native_result_recovery.py` (14 tests) —
  RED at base `4 failed` by `AssertionError` (orchestrator `27.71s`; reviewer `53.99s`
  on an export of `aa847f65`); GREEN `4 passed` (implementer `33.41s`; orchestrator
  `32.32s`; reviewer full module `14 passed` after GREEN and `14 passed in 172.16s`
  at round 2). PC-7 outcomes at HEAD: WAL writer committed at both interleaving points,
  rollback-journal writer locked; all four exit 0 with `delivery=staged` and the
  original text (at base, all four staged the rewritten text).
- **Proportional regression:** audit selection `162 passed` (test-writer audit `158
  passed`; implementer `91+29+42`; orchestrator `91 in 393.56s`, `29 in 37.72s`, `42
  in 103.57s`; reviewer round 1 `14+77+29+42 = 162` and round 2 `14+61 = 75`); after
  review-fix the orchestrator reran the recovery module `14 passed in 91.09s` and the
  entry selection `42 passed in 101.49s`; `python3 scripts/cdad-suite.py validate`
  rc=0 (2236 nodeids, 270 modules, 31 map entries); `git diff --check` clean on both
  product commits.
- **Consistency script:** `bash tests/validate-consistency.sh` gave 182 PASS / 1 FAIL
  (pre-existing F011 installed-copy drift, same as the previous feature).
- **Independent review:** draft review round 1/3 with focused re-review
  (`plan-review.md`, `plan-review-2.md`); Stage 4 result review `review.md`
  (0 blocking, 3 optional, 1 FYI) + round-2 correction and verification `review-2.md`
  (0 blocking, O1/O2 closed, N1/FYI1/FYI2); focused post-scribe/closure review
  `review-3.md` (1 blocking B1 + 6 optional, opening result round 3 of 3) and
  round-3 correction verification `review-4.md`; pointer cadence rerun
  `tests/test_014_001_suite_evidence_defaults.py` 4 passed.
- **`suite completa no realizada`:** feature inside epic 021. Motive: epic 021
  cadence (focused + proportional verification per feature; one ordinary full run at
  epic closure). Selection: focal 4 + audit selection 162 + `cdad-suite.py validate` +
  `git diff --check` + bounded status + `tests/validate-consistency.sh` (182 PASS /
  1 FAIL, pre-existing F011 installed-copy drift); limits: no full-suite green, no
  installation/publication/push claim, no live-runtime concurrency benchmark, no
  runtime-read reduction claim, no general terminal/output-stream support claim.
- **Installation/publication:** product-root validation only; no installation,
  reinstall, deployment, publication, push, branch creation or epic closure.

## PC-2 — bounded reading measurement (snapshot `3ac6ad29`)

Question: “What was the last completed feature, what was its outcome and what is
next?” The required source at the fixed snapshot is the 021-007 section of
`docs/activeContext.md` (lines 13–22, 7,985 bytes); the 021-007 Done bullet of
`docs/progress.md` (line 15, 1,837 bytes) is a separate measurement, not an additional
required read for a question already answered by the first source. Full-file sizes
are size references only: `activeContext.md` 654,170 bytes (6,567 lines);
`progress.md` 256,668 bytes (1,982 lines). The selected section states the feature is
closed, its outcome and “Next feature in queue: `021-008-technical-debt` remains
queued … Epic 021 stays open; its closure … awaits <owner>'s order”, so the selection
answers the question. Historical required-reading baseline: **not recorded** (no
attributable source establishes that reading the whole file was previously required).
Lines are snapshot locators, not permanent constants.

```text
sed -n '13,22p' docs/activeContext.md | wc -c   → 7985
sed -n '15p' docs/progress.md | wc -c            → 1837
wc -lc docs/activeContext.md docs/progress.md    → 6567 654170 / 1982 256668
```

## PC-3 — preservation and bounded orientation

- **Earlier entries preserved:** the Memory Bank diff since `3ac6ad29` is limited to
  adding the new 021-008 entry, the new Done bullet and updating the two epic status
  paragraphs; earlier entries remain unchanged.
- **`stage_history`:** the 1,725 entries at `90075d37` are a byte-identical prefix of
  the 1,742 at measurement (17 appended, append-only order kept) and of 1,744 at `538f1aa9` and
  1,745 once `review-3.md` was received; closure registration appends only.
- **Bounded orientation:** at snapshot `3ac6ad29`, `cdad_packet.py status` emitted
  2,940 bytes in this repository path with zero occurrences of `stage_history` (the
  figure varies with path length; the reviewer's exported copy printed 2,948; a later
  run includes the active review packet and is not comparable).
- **Consumers preventing destructive migration:** `cdad_packet.py` reads
  `stage_history` for approval discovery and provenance; `re-entry.md` and
  `bounded-review-cycles.md` depend on retained evidence; historical Memory Bank
  sections remain durable references. A future migration requires an approved
  migration and reference-preservation design (deferred-hardening).

## PC-4 — receiver validation / render equivalence matrix

| Check | Actual owner (current code) | Conclusion |
|---|---|---|
| Request validation | `cdad_packet.py` `validate_request` (1913), called by `_intake_route_a` (11039) and `_route_c_identification_document` (10843) | Required; cannot be removed |
| Complete canonical comparison (Route A) | `_intake_route_a` (11040–11041): received block vs complete canonical rendering | Performed by `intake`; a separate `render \| cmp` is the avoidable operator invocation |
| Route C identification, context and publication checks | `_route_c_identification_document` (10823–10865), shared by `render --route C` (10870) and `_intake_route_c` (11176, call at 11216) | Same comparison in both paths; a separate `render --route C` plus visual compare is the avoidable operator invocation |
| Received-message comparison (verbatim capture) | `_intake_route_a` block equality and `_intake_verbatim_guard` (11140) | Cannot be replaced by a render: a valid request does not establish the received bytes; manual fallback retained when faithful capture is unavailable |
| Publication check | `cdad_packet.py` validate-packet; `cdad_result.py` 708–711 (receive) and 1442–1445 (materialize): packet bytes equal canonical rendering | Independent; cannot be removed |
| Result registration | `cdad_result.py` `receive` (re-entry) | Independent from received-dispatch; cannot be removed |

Conclusion: the existing combined `intake` capability already performs the ordinary
combined validation when the original received bytes are available; the redundant
operator invocations (separate `render` + `cmp`, or separate `render --route C` +
visual compare) are avoidable, while request validation, publication verification,
received-message comparison, the manual fallback and independent result registration
cannot be removed. No new receiver command, alias, bypass or validation cache.
Assessment built in spec §2.3, equivalence reasoning verified in draft review and
owners rechecked on the current code at closure.

## PC-9 — feature-level comparison (reproducible counts)

Published contrast reused from `docs/specs/021-003-lean-administration/closure.md`
(comparison section; commands `git show bc77094a:… | sed … | wc -c`), with 021-008
added as a separate observation at revision `8d4019d5`:

| Measure | 021-002 | 021-003 | 021-008 |
|---|---:|---:|---:|
| Both new Memory Bank entries | 3,865 B | 3,333 B | 8,087 B (5,509 activeContext entry + 2,578 progress bullet) |
| Detailed verification narrative places | 3 | 1 | 1 (this closure) |
| Correction-caused re-dispatches | 2 | 2 | 5 (draft correction + re-review; result correction + re-review; round-3 verification with `review-4`) |
| Other re-dispatch | — | — | 1 (scribe first draft rejected for defects, re-dispatched) |
| Distinct packet IDs | 7 | 7 (8 with final review) | 13 at `8d4019d5` (including `review-3`; 14 with `review-4`) |
| Tracked unit files | 5 | 6 (7 with `review-2.md`) | 12 at `8d4019d5` (including `memory-drafts.md`, `review-3.md` and this closure; 13 with `review-4.md`) |

Counting method and commands for the 021-008 column (same `sed … | wc -c` method as the
published 021-003 contrast; it counts the trailing newline):

```text
git show 8d4019d5:docs/activeContext.md | sed -n '13,23p' | wc -c   → 5509
git show 8d4019d5:docs/progress.md | sed -n '15p' | wc -c           → 2578
git show 8d4019d5:docs/.cdad-state.json | grep -o '"packet_id": "021-008-[^"]*"' | sort -u | wc -l   → 13
git ls-tree -r --name-only 8d4019d5 docs/specs/021-008-technical-debt | wc -l                         → 12
```

- **Full-suite runs and minutes (baseline source:
  `docs/epics/epic-021-cycle-efficiency/plan.md`, “Baseline evidence”):** all seven
  closed epic 021 features record `suite completa no realizada` (7/7 closures
  verified), and 021-008 records it (8/8). The recorded baseline is epic 020:
  `020-002` full suite 255 files, 2,211 passed, 5 skipped, 0 failed, **73 min 47 s**
  in two sequential halves (21:33 + 52:14; source
  `docs/specs/020-002-retire-derived-pins-and-migrate/closure.md`, “Full suite”);
  `020-001` also ran the full suite the same day (single-process runs about 75 min;
  source the same plan section). No full run was executed inside epic 021; the
  epic-close ordinary run awaits <owner>'s order.
- **Reading result (PC-2):** 7,985 bytes required (1,837 separate measurement) vs
  full-file size references 654,170 and 256,668 bytes; historical baseline not
  recorded.
- **Limits:** historical observations from different units are not controlled
  experiments; minute savings between epics cannot be quantified from recorded data
  and are not claimed (an omitted run is an omission, not saved minutes); the 021-008
  Memory Bank entries remain larger than the 021-002/021-003 pair because the unit
  carries the eight debt items of spec §3 and their residue (round-3 correction
  removed the measurement figures and a meaningless parenthetical from the entries,
  O4/O5; counts above are at `8d4019d5` after that trim), reported as an observation
  without a savings claim; runtime reads remain unmeasured; epic-level measurements
  (one ordinary full run and the close comparison) are pending epic closure.

## PC-10 — debt dispositions

| Item | Outcome | Protective check |
|---|---|---|
| 021-003 O1 permanent pointer | **Completed** (PC-1) | Pointer in `systemPatterns.md` beside existing pointers; destination `README.md:429` resolves; post-materialization review |
| Historical Memory Bank rotation | **Re-scoped** to measured targeted reading + migration assessment; physical archive/rotation deferred-hardening | PC-2 measurement, PC-3 preservation, consumer analysis |
| `stage_history` partition/compaction | **Re-scoped** to bounded orientation + documented consumer analysis; no schema/history migration | PC-3 checks; bounded status 2,940 bytes |
| Receiver validation/render consolidation | **Completed equivalence assessment**; existing combined intake retained | PC-4 matrix; admission regressions |
| Targeted reads | **Completed measurement**; no enforcement/telemetry | PC-2 commands and outputs |
| 021-004 O4 | **Completed** (PC-5, PC-6) | One new PC-5 test (four cases) and two new PC-6 tests; RED/GREEN |
| 021-004 O5 | **Completed** (PC-7, PC-8) | Interleaving test 4/4; existing lock tests |
| Claimed savings | **Feature-level comparison and handoff** (PC-9, PC-10) | Reproducible counts; epic-level measurements pending epic closure |
| 021-002 O2 | Retained non-blocking (section density pending optional edit) | Recorded |
| 021-006 O1/O2/N1/N2 | Retained non-blocking | Recorded |
| 021-007 general manual (`CDAD_metodologia.md:1609,1705,2890`) | **Re-scoped** to a separate documentary alignment decision; not presented as aligned | Recorded |
| 021-005 optional wording | Retained | Recorded |
| Earlier exclusions; epics 019/020 debt | Retained; out of scope | Spec §3 |

## Limits, dispositions and debt

- **Spec §10 `deferred-hardening` carried:** physical archive or rotation of historical
  Memory Bank entries — needs approved migration/reference-preservation design and
  present repository convention preserves earlier entries; destructive history
  compaction or partition — needs compatibility tooling and demonstrated equivalence;
  automatic read enforcement and runtime-wide telemetry — would introduce
  instrumentation beyond the selected measurement; new receiver command, validation
  bypass or reusable validation cache — existing combined intake covers the ordinary
  operation and trust boundaries remain independent; live-runtime concurrency campaign,
  exhaustive crash testing and additional adapters — committed behavior is bounded
  recovery consistency; automatic semantic classification, quantitative postcondition
  ceilings and historical specification migration, branch creation/publication
  automation, new hooks, scanner infrastructure and remote-provider simulations —
  earlier explicit exclusions remain binding; general manual modernization and
  unrelated historical wording cleanup — separate documentary alignment decision; new
  full-suite benchmark or epic-close timing — epic closure outside D14. No committed
  promise deferred.
- **Optional residue:** **O3** accepted non-blocking (unencodable `model` value
  traceback in `_register_attempt`; out of PC-6 scope, which covers recovered final
  text and stored dispatch text; base also failed earlier; no durable effects);
  **N1** deferred-hardening (two corrected behaviours lack committed tests — natural
  UTF-8 envelope output and split-surrogate refusal; the promised PC-5/PC-6 behaviour
  is tested and both corrections were observed in review); **FYI1** limit (a non-ASCII
  project path still tracebacks only when Python filesystem encoding is forced to
  ASCII with `PYTHONCOERCECLOCALE=0` and `PYTHONUTF8=0`; path-resolution limit; base
  also fails; PC-5 does not cover that configuration); **FYI2** trailing whitespace
  in pasted diff context lines of `review-fix-report.md` (not product). No
  accumulation-unit residue admitted.
- **Limits:** executable tests exercise temporary SQLite fixtures and a `sqlite3`
  hook that depends on fixture table names and queries; the live session store and
  its journal mode were not examined; no live-runtime concurrency benchmark; the
  guarantee does not extend to broken output streams, arbitrary terminal
  configuration, unrelated CLI diagnostics or filesystem-encoding-forced paths;
  agent behaviour is not judged; reviewers used manual Route C validation, not
  automated `intake`.

## Next

Feature closed under epic `epic-021-cycle-efficiency`. The eight features delegated
for this order are complete; epic 021 stays open, and its closure (integration review
and one ordinary full-suite run) awaits <owner>'s order. Nothing published, deployed,
installed, pushed or branched.
