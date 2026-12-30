# Epic epic-021-cycle-efficiency — Integration

**Stage E3, 2026-12-30.** Independent integration review by the `cdad-reviewer`
(2026-12-30) over the epic at `6028da7c`, compared with `966d4af3` (the commit before
the epic plan). The tree was clean before and after. This review accredits no CDAD
dispatch and approves nothing; the orchestrator records the transition.

## Cross-feature E2E tests

**None were written, and none is declared.** The epic's cross-feature criteria are
methodological, documentary and tooling consistency, not end-to-end behavioural
flows; there is no cross-feature E2E file to mark green. Criterion 2 and criterion
3 were verified by independent contextual review plus the executable consistency
checks listed below; criteria 1, 4, 5, 6 and 7 are verified by records and, where
the criterion requires it, by the closure gate and the closure document. This
follows the epic 019 precedent ("No existe una suite E2E cross-feature separada, y
no se declara una que no exista").

## Acceptance criteria (from the plan)

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | The eight features are done individually | **Met** | All eight are `done` in `docs/.cdad-state.json`; each recorded closure sha256 matches its file (8/8). |
| 2 | Policy, role sources, stage and epic references state one cadence, with no conflicting text (independent review) | **Met** for the named surfaces | `skills/cdad-cycle/references/stage-3-tdd.md` owns the defaults; role sources and stage/epic/packet texts agree; `README.md` §"Evidence cadence for this repository" limits CDAD's own choice to this repository and separates it from the general default; the focused route and lean closing evidence sections link to it. The general manual still contradicts the cadence (`CDAD_metodologia.md:1557-1565`), outside this criterion, recorded as documentary debt (F3). |
| 3 | The methodology defaults delivered by 021-006 and 021-007 are stated by their single owners and this repository applies them | **Met** | Minimal contract: R1 in `sources/roles/architect.md`, R3 in `sources/roles/reviewer.md`. Branch per epic: `epic-discovery.md`. Push hygiene: `stage-5-merge.md` §5.6 Step 4. README declares both by reference; a fresh generation matches 22/22 agents; `docs/publication-policy.md` is compatible; R1 paraphrases defer to the owner. |
| 4 | The actionable technical debt recorded by the epic is completed or re-scoped with its reason (021-008) | **Met** | `docs/specs/021-008-technical-debt/closure.md` §PC-10; the PC-1 pointer is in `docs/systemPatterns.md`; O4 and O5 are fixed and their tests pass; archiving and `stage_history` compaction are re-scoped with reasons. |
| 5 | The epic's own records show no full-suite run at feature level without a named reason, and one ordinary full run at closure | **Partially met; closing run pending** | All eight closures record `suite completa no realizada` with selection or limits. A complete run on `a199c3e5` (2,219 passed, 2 failed, 5 skipped) is recorded in `research-index.md` and was not reconciled (F1); the closure reconciles it by reference. The ordinary complete run at the closure gate is executed after this review. |
| 6 | The closure compares before and after with sources: full-suite runs and minutes and, for a comparable unit, required reads, records and re-dispatches; non-comparable or unrecorded figures declared as such | **Pending the closure document** | Sources exist (020-002 full-suite baseline 73 min 47 s; 021-003 comparison; 021-008 PC-2/PC-9; 021-003 `baseline.md` reads; packet and file counts). They are sufficient for an honest comparison, not for a savings claim; the closure document must state it. |
| 7 | Every existing mode remains available and no committed check is lost | **Met** | No tracked file deleted or renamed; no pre-epic test line removed; no inventory path lost; README has no removed lines; `stage_history` keeps the 1,606 earlier entries as an exact prefix (1,748 now); recovery is opt-in; `--native-result` and attempt-only recording remain. |

## Checks run

| Command | Result |
|---|---|
| `bash tests/validate-consistency.sh` | rc 0, 183 PASS / 0 FAIL (F011 now passes) |
| `bash tests/validate-odoo-specialization.sh` | rc 0, 68 PASS / 0 FAIL |
| `python3 scripts/cdad-doctrine-check.py --quiet` | rc 0 |
| `python3 scripts/cdad-suite.py validate` | rc 0, `ok`: 2,236 nodeids, 270 modules, 31 map entries |
| `bash install.sh --check` | rc 0, 420 groups in sync |
| Focused cross-feature selection: `tests/test_021_006_minimal_contract.py`, `tests/test_021_007_epic_branch_hygiene.py`, `tests/test_021_004_native_result_recovery.py`, `tests/test_005_006_t4_readme.py`, `tests/test_005_006_t6_owner_reviewfix.py`, `tests/test_role_packet_consumers.py`, `tests/test_014_001_suite_evidence_defaults.py`, `tests/test_013_001_criterion_coherence.py`, `tests/test_013_002_live_inventory.py` | **48 passed** in 107.04 s |
| Full suite | **Not run in this review**; it is the closure gate (below) |

## Findings during integration

- **F1 (blocking for closure; resolved in the closure).** The epic's records disagree
  about full-suite runs: `021-008` §PC-9 says "No full run was executed inside epic
  021", while `research-index.md` records a complete run on `a199c3e5` (2,219
  passed, 2 failed, 5 skipped); `a199c3e5` closed 021-004, so the run belongs to
  the epic. Its purpose, command and duration are not recorded, and the run is not
  green. The closure reconciles it by reference, without rewriting the 021-008
  closure: it lists the run as a non-green, non-closing observation, and the
  ordinary closing run is the one executed at the closure gate.
- **F2 (blocking for closure; resolved in the closure).** The owner order for epic
  closure was not recorded (D14 reserved it) and the state still said
  `epic_stage: features-loop`. Recorded as D15 in `execution.md` and the stage
  advanced through the gate.
- **F3 (optional; documentary debt carried).** `CDAD_metodologia.md:1557-1565` states
  the full suite is mandatory before every merge; it is the same general-manual
  debt recorded in 021-007/021-008, now extended to those lines. Not introduced by
  this epic.
- **F4.** This file states that no cross-feature E2E test exists and none is
  declared; none is marked green.

## Technical debt detected

- General manual lines `CDAD_metodologia.md:1557-1565` added to the documentary-ear
  alignment debt of 021-007/021-008.
- The SIGINT timing failure observed in the `a199c3e5` run has no known cause and is
  not listed among the known instabilities in `docs/suite-maintenance.md`; it may
  reappear in the closing run and would then need disposition.
- `docs/runtime-adopted-version.md` has no December 2026 entry although the installed
  copy matches HEAD since 2026-12-30 (optional record).
- Residue already accepted in 021-008 stays non-blocking (O3, N1, FYI1).

## Pending for the closure gate and the closure document

1. Ordinary complete run in two sequential halves per README §"Evidence cadence for
   this repository": record revision, file lists, results, skips and duration.
2. Full-suite comparison: before (020-002: 73 min 47 s, 255 files, 2,211 passed, 5
   skipped; 020-001 also ran it, about 75 min), during (the `a199c3e5` run),
   at closure (the gate run); omitted runs are not measured minutes saved, and
   collections differ in size.
3. Reads: `021-003/baseline.md` records 147 calls / 1,426,899 characters for 021-001
   (first architect session unmeasured) and 109 calls / 921,229 characters for
   021-002; no equivalent figure exists for a later unit or epic 020. The closure
   declares it not recorded rather than inventing one; the 7,985 bytes of 021-008
   answer one question and do not measure a unit's reads.
4. Records and dispatches: packet IDs and unit files per unit (counted at HEAD:
   001: 10/7; 002: 7/5; 003: 8/7; 004: 12/13; 005: 11/11; 006: 10/10; 007: 12/12;
   008: 14/13); correction re-dispatches published as 2 (021-002), 2 (021-003),
   5 (021-008); the closest published pair is 021-002/021-003 (entries −13.8%,
   closing text 6,905 → 7,101 bytes). No general administrative saving is
   demonstrated; the closure states so.
5. Closing records: `closure.md`, Memory Bank updates, plan checkboxes; note that
   the epic was developed on `main` (branch rule applies to new epics only) and
   that closure itself does not authorize a push.

## Limits and abstentions

- The checks cover the focused selections above, not the whole suite; structural
  tests do not prove meaning, and criteria 2 and 3 also rest on contextual reading.
- The reviewer did not re-review each feature against its full specification; past
  test runs and review rounds are taken from the closures.
- Why the `a199c3e5` run was made and how long it took: not recorded.
- Live native recovery and runtime reads: not exercised.
