# Epic epic-021-cycle-efficiency — Closure

**Closed:** 2026-12-30, under <owner>'s order D15 (`execution.md`), which authorized
epic closure (integration, the ordinary complete run at the closure gate and the
closure records) and the publication that follows under `docs/publication-policy.md`.
The features were approved under the delegated HITL recorded in `execution.md`.
Closure itself does not authorize a push.

## Summary

Epic 021 reduced the cost of running the CDAD cycle on this repository without
removing any mode or weakening any committed check: CDAD's own evidence cadence,
a focused route and a minimal verified fix cycle for contained corrections, lean
closing evidence, native OpenCode result recovery, contract minimality and epic
branch/push hygiene as methodology defaults, and the epic's actionable technical
debt. The epic was developed on `main` (the branch-per-epic rule of 021-007
applies to new epics only).

## Features delivered

| Feature | Closed | Contract (`spec.md` sha256) |
|---|---|---|
| `021-001-evidence-cadence` | 2026-12-22 | `9147645b…be33a71030` (`9147645b98c0983e41edb10342d77f8490f40693a28e5255815581bc33a71030`) |
| `021-002-focused-route` | 2026-12-22 | `4f92f593…99fcc837` (`4f92f593a992d6930d67e0acf26fbb8d6783efc943878a7e38b3596e99fcc837`) |
| `021-003-lean-administration` | 2026-12-22 | `554993e2…09c831` (`554993e2e4b8b074231bd34869c380e3ff3794103259adc2c86526eec409c831`) |
| `021-004-native-result-record` | 2026-12-22 | `a15a2fd0…1db64b5f` (`a15a2fd0e42f001b18bd7ea4941584234ac0bf7067e2f770d67cd7871db64b5f`) |
| `021-005-minimal-verified-fix-cycle` | 2026-12-23 | `e130bf87…747b8d1b` (`e130bf87469cd7a231a437d9b502a2f86d2c215ef6066778eca2a61c747b8d1b`) |
| `021-006-minimal-contract` | 2026-12-26 | `aca349fb…244dd5a` (`aca349fba0f8d146d318171f3c07964bc7d57e3b0633668f95d15f9d3244dd5a`) |
| `021-007-epic-branch-hygiene` | 2026-12-26 | `36b93962…3040ca34` (`36b93962b5750a3f432c2ee1f5070006178801c1ec1c70305b93b8673040ca34`) |
| `021-008-technical-debt` | 2026-12-26 | `606f90b8…57e7d119` (`606f90b8d488d56b13811b6f7172e488b9c3140cec35065efe80611b57e7d119`) |

## Acceptance criteria (from the plan)

1. **The eight features are done individually.** ✅ Verified — the eight are `done`
   in `docs/.cdad-state.json` and their closures exist (integration review criterion 1;
   8/8 contract sha256 match).
2. **Policy, role sources, stage and epic references state one cadence, with no
   conflicting text (independent review).** ✅ Verified — `stage-3-tdd.md` owns the
   defaults; role sources and stage/epic/packet texts agree; `README.md`
   §"Evidence cadence for this repository" limits CDAD's own choice to this repository
   and separates it from the general default; the focused route and lean closing
   sections link to it (integration review criterion 2). The general manual still
   contradicts the cadence at `CDAD_metodologia.md:1557-1565`, outside this criterion,
   recorded as documentary debt (F3).
3. **The methodology defaults delivered by `021-006` and `021-007` are stated by
   their single owners and this repository applies them.** ✅ Verified — minimal
   contract: R1 in `sources/roles/architect.md`, R3 in `sources/roles/reviewer.md`
   (021-006); branch per epic: `epic-discovery.md`; push hygiene: `stage-5-merge.md`
   §5.6 Step 4 (021-007); README declares both by reference; a fresh generation
   matches 22/22 agents; `docs/publication-policy.md` is compatible (integration
   review criterion 3).
4. **The actionable technical debt recorded by the epic is completed or re-scoped
   with its reason (`021-008`).** ✅ Verified — `021-008` closure §PC-10; the PC-1
   pointer is in `docs/systemPatterns.md`; O4 and O5 are fixed with passing tests;
   archiving and `stage_history` compaction are re-scoped with reasons (integration
   review criterion 4).
5. **The epic's own records show no full-suite run at feature level without a named
   reason, and one ordinary full run at closure.** ✅ Verified — all eight closures
   record `suite completa no realizada` with motive, selection and limits; the one
   complete run inside the epic that was not a feature closing run (`a199c3e5`) is
   reconciled below; the closing run was executed at the closure gate on `7cf88b7a`
   (clean tree) in two sequential halves per README §"Evidence cadence for this
   repository": 258 files, half A 129 files 960 passed + 4 skipped (1,541.20 s),
   half B 129 files 1,271 passed + 1 skipped (3,244.79 s), **2,231 passed, 5 skipped,
   0 failed, 4,788 s = 79 min 48 s**; logs in `.cdad-execution/work/epic-021-suite/`.
6. **The closure compares before and after with sources.** ✅ Verified — §Comparison
   below; figures that are not comparable or not recorded are declared as such, and
   no saving is claimed.
7. **Every existing mode remains available and no committed check is lost.** ✅
   Verified (integration review criterion 7) — no tracked file deleted or renamed; no
   pre-epic test line removed; no inventory path lost; README has no removed lines;
   `stage_history` keeps the 1,606 earlier entries as an exact prefix (1,748 at the
   review); native recovery is opt-in; `--native-result` and attempt-only recording
   remain.

## Before/after comparison (sources stated)

**Full-suite runs and minutes.**
- *Before:* `020-002` full suite (255 files, 2,211 passed, 5 skipped, 0 failed,
  73 min 47 s in two sequential halves 21:33 + 52:14; source
  `docs/specs/020-002-retire-derived-pins-and-migrate/closure.md` §"Full suite"), and
  `020-001` ran the full suite the same day (~75 min single-process runs; source
  `plan.md` §"Baseline evidence") — epic 020 paid a full run per feature.
- *During:* all eight `021-*` closures record `suite completa no realizada` (8/8).
  One complete run inside the epic on `a199c3e5` (2,219 passed, 2 failed, 5 skipped;
  `research-index.md`) was not a feature closing run, not green, and its purpose,
  command and duration were not recorded (see §Reconciliation).
- *At closure:* `7cf88b7a`, 258 files, 2,231 passed, 5 skipped, 0 failed, 4,788 s
  (79:48), in two halves (1,541.20 s + 3,244.79 s); logs
  `.cdad-execution/work/epic-021-suite/`.

**Reads (required reads).**
- `docs/specs/021-003-lean-administration/baseline.md` (local OpenCode DB,
  read-only): `021-001` 9 sessions, 147 tool calls, 1,426,899 characters (first
  architect session not measured); `021-002` 7 sessions, 109 calls, 921,229
  characters. No equivalent figure exists for a later unit or for epic 020 —
  **not comparable / not recorded**, declared as such.
- `021-008` PC-2: 7,985 bytes answer "what was last closed and what is next" (1,837
  bytes separate measurement) vs full-file size references 654,170
  (`activeContext.md`) and 256,668 (`progress.md`); historical required-reading
  baseline **not recorded**. Runtime reads remain unmeasured.

**Records and dispatches.**
- `021-003` (published contrast): both new Memory Bank entries 3,865 → 3,333 B
  (−13.8%); entries + closure 6,905 → 7,101 B (did not shrink); detailed narrative
  places 3 → 1; correction-caused re-dispatches 2 → 2; packet IDs 7 → 7 (8 with final
  review); unit files 5 → 6 (7 with `review-2.md`).
- `021-008`: entries 8,087 B (5,509 + 2,578 at `8d4019d5`), 13 distinct packet IDs,
  12 tracked unit files (14/13 with `review-4.md`), 5 correction re-dispatches and
  1 other re-dispatch (scribe first draft rejected for defects).
- Packet IDs and tracked unit files at HEAD (integration review): 001 10/7, 002 7/5,
  003 8/7, 004 12/13, 005 11/11, 006 10/10, 007 12/12, 008 14/13.

**Reading the numbers.** **No general administrative saving is demonstrated.**
Omitted feature-level full runs are not measured minutes saved; the closing run
(79:48) was longer than the baseline it was compared with (73:47) and collected three
more files (258 vs 255); packet IDs do not count every runtime attempt; units differ
in content and debt (021-008's entries are larger than 021-002/021-003's). The
closure states this rather than claiming a saving.

## Reconciliation (F1)

`021-008` closure §PC-9 states "No full run was executed inside epic 021", while
`research-index.md` records a complete run on `a199c3e5` (2,219 passed, 2 failed,
5 skipped). That commit closed `021-004`, so the run belongs to epic 021. Its
purpose, command and duration were not recorded; it is **not green** and is **not the
closing run** (the README wiring failure was fixed later under `021-005`; the SIGINT
timing test passed three isolated reruns and its cause is undetermined). This epic
closure corrects that statement **by reference**, without rewriting the `021-008`
closure: the `a199c3e5` run is a non-green observation, and the ordinary closing run
is the closure gate run recorded under criterion 5.

## Brief retrospective

**What worked.** Measuring before changing: the `021-003` baseline and the `021-008`
bounded reading turned "less re-reading" into recorded figures with reproducible
commands. Single-owner routing by reference (R1/R3, `epic-discovery.md`,
`stage-5-merge.md`) kept the defaults in one place without duplicating definitions.
Independent review kept earning its keep: `021-004` caught a later turn being accepted
(B1), `021-008` a fix that could stage a delivery then crash on output encoding
(B1), `021-007` that stage 5 still sent every epic feature to `main` (F1), and the
earlier features' draft reviews each found blocking items. Native recovery
(`021-004`) reused the existing protocol and was exercised for real in `021-005`,
where every native result was recovered with `--recover-native` and then received,
with no retranscription. The epic's own cadence held: eight features closed without a
feature-level full run, and one ordinary run at closure.

**What got complicated.** Records disagreed about full-suite runs — `021-008` §PC-9
against the `a199c3e5` run in `research-index.md` — and the run's purpose, command and
duration were never recorded, so the closure reconciles it rather than measuring it
(F1). Installed-copy drift (`F011`) pre-existed across `021-007` and `021-008`
(`validate-consistency.sh` 182/183) until the local deployment of 2026-12-30 at
`6028da7c` (integration check: 183/0). Operational friction: the first `021-006`
scribe dispatch failed at runtime startup by provider policy before producing output
and was retried after the owner enabled the setting; the `021-008` scribe's first
draft was rejected for factual/residue defects and re-dispatched, and that unit's
result family reached its 3/3 ceiling (round-3 documentary correction) while its
draft round stayed at 1/3; and the plan's baseline records that five of `020-001`'s
thirteen dispatches failed on orchestrator packet defects, not on the work. The
`021-005` first application used the already active unit and did not exercise the
no-active-unit case (contextual verification only).

**Lessons.** Record purpose, command and duration of any run you make — the
`a199c3e5` run cost a reconciliation; keep closing evidence in one place
(`021-003`) while remembering it does not by itself shrink total closing text
(6,905 → 7,101 B); the installed tree is a separate copy until deployed; unit size
follows content and debt (`021-008`), not the convention alone.

## Technical debt carried forward

- **Per-feature `deferred-hardening`** with the dispositions recorded in each closure
  (no committed promise deferred).
- **Accepted residue:** 021-002 O2 (section density pending optional edit);
  021-006 O1/O2/N1/N2; 021-005 optional wording O1; 021-007 G1/G2; 021-008 O3
  (non-blocking unencodable-`model` traceback), N1 (two corrected behaviours without
  committed tests), FYI1 (non-ASCII path limit under forced ASCII filesystem encoding).
- **General-manual documentary debt:** `CDAD_metodologia.md:1609,1705,2890`
  (021-007/021-008) and `1557-1565` (cadence; F3), re-scoped to a separate alignment
  decision; not presented as aligned.
- **Deferred administration:** Memory Bank rotation/archival and `stage_history`
  compaction (re-scoped in 021-008; need migration/reference-preservation design).
- **Undetermined cause:** the SIGINT timing failure in the `a199c3e5` run; not listed
  among the known instabilities in `docs/suite-maintenance.md`.
- **Optional record:** `docs/runtime-adopted-version.md` has no December 2026 entry
  although the installed copy was deployed on 2026-12-30 at `6028da7c`
  (`install --check` PASS 420 groups, version-check `COHERENT`).
- **Not published at closure:** publication is ordered by D15 (`execution.md`) and
  governed by `docs/publication-policy.md` and stage-5-merge §5.6; closure does not
  authorize a push.

## Architectural decisions made

- **ADR-047** (created under `021-004`, 2026-12-22): native OpenCode result recovery
  by read-only store observation and explicit attempt correlation — confidence High
  in the decision, medium in live compatibility (one host/version observed).
- **No other ADR** was created during the epic, and **no new ADR is proposed at
  closure** (confidence N/A): `021-006` and `021-007` extend existing role/stage
  owners by reference; `021-001`, `021-002`, `021-003` and `021-005` are
  repository-only declarations and a repository-only procedure; `021-008` is bounded
  corrections and one pointer.
