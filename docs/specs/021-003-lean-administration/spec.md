# 021-003 — Lean administration

**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md`) on 2026-12-22. Independent re-review: `plan-review-2.md` (no blocking finding). Adopted correction maximum: 2 per family.  
**Epic:** `epic-021-cycle-efficiency` · **Dependencies:** `021-001`, `021-002`, both closed.  
**Type:** Documentary, semantic-only. CDAD's own development only.

## 1. Functional description

Make a feature's closing evidence readable in one place. Keep the Memory Bank useful for deciding what to do next without repeating the verification report in both living documents. Use targeted reads when the current decision does not require the entire history.

Apply the convention to this feature's own closure. Do not rewrite earlier entries, change the shipped methodology or introduce an administrative tool.

Authority: `docs/epics/epic-021-cycle-efficiency/{plan.md,execution.md}`, particularly the plan's scope, cross-feature contracts and acceptance criteria, and execution decisions D1–D5. Approval remains with the competent delegated approver; this specification does not authorize epic closure.

## 2. Consumer analysis and decisions

Sources below refer to `61b65cfbe240facd6a30893b546d8d251725de97`, unless otherwise stated. `baseline.md` means `docs/specs/021-003-lean-administration/baseline.md`.

| Candidate | Actual consumers and evidence | Decision |
|---|---|---|
| Closing facts repeated three times | `docs/specs/021-002-focused-route/closure.md:1–14` and `docs/{activeContext.md:13–23,progress.md:15–17}` repeat delivery, review, checks and omission. Humans need the outcome; recovery records the closure path and digest (`skills/cdad-cycle/scripts/cdad_packet.py:9245`; `tests/test_019_004_lifecycle_layout.py:609–620`). | **Remove** the two redundant verification narratives from new Memory Bank entries. Keep the complete evidence in the closure and point to it. |
| Growing `activeContext.md` | State detection checks for the feature entry (`references/state-detection.md:73`); the scribe owes decisions with reasons and trade-offs, debt with dispositions and the next feature (`sources/roles/scribe.md:21–34`). Humans use these to resume work. | **Shorten** new entries to those functions plus the outcome and closure link. Keep historical entries and required debt. |
| Growing `progress.md` | Stage 5 requires Done and explicit unresolved diagnostics or absent-CI debt (`references/stage-5-merge.md:175–187`). Scribe materials retain separate destinations (`tests/test_006_005_u7_scribe_role_report.py:154–185`). | **Shorten** new Done entries to an index: date, identity, outcome, closure link and required outstanding debt. Keep current status accurate. |
| Growing `stage_history` | Approval resolution searches actual history (`cdad_packet.py:3035–3152`); re-entry needs pinned approvals and exemptions (`references/re-entry.md:279,304`). Lifecycle tests preserve history (`tests/test_019_004_lifecycle_layout.py:939–942`). | **Keep** intact. Archival or pruning needs a recovery contract and tooling change. |
| Repeated packet validation/render | All 16 measured sessions performed validation or rendering (`baseline.md`, “Reads per role session”). The receiver must independently establish the admitted request and representation (`references/handoff-prompts.md`, “Self-contained dispatch”; `cdad_packet.py:11203–11247`; `tests/test_019_004_received_intake.py`, `test_019_004_installed_intake.py`). | **Keep** receiver validation. Defer any consolidation of redundant invocations requiring a change to the receiver instructions or tooling. |
| Whole-file reads | The existing compact operational view excludes history (`cdad_packet.py:190–201`; `tests/test_005_003_t1_compact_view.py`). The scribe needs the full diff and current Memory Bank context (`sources/roles/scribe.md:21–22`; `references/handoff-prompts.md:701–705`). | **Shorten** optional orientation reads: use existing projections, current sections and targeted historical searches. Expand on uncertainty. Never replace a required complete read. |
| Corrections and re-dispatches | `baseline.md`, “Failed preparations and re-dispatches”, distinguishes rejected preparations from actual corrections. The preceding unit's `closure.md`, “Administrative comparison”, attributes its extra work to findings. | **Keep** required correction and independent verification dispatches. No demonstrated unused dispatch to remove. |

References abbreviated `references/` and `cdad_packet.py` above belong to `skills/cdad-cycle/`.

The narrower change is intentional: deleting a living record would break consumers, whereas shortening its new content removes repetition without changing their interfaces. The evidence does not establish that an entire historical file can be discarded safely.

## 3. Contract and ownership

**Product:** `README.md`, a short repository-only convention alongside “Evidence cadence for this repository” and “Focused route for contained corrections”. Reference those sections; do not restate their policies.

| Role | Responsibility and editable files |
|---|---|
| Implementer | `README.md` only, under the approved documentary packet. |
| Independent reviewer | Read-only Stage 4 review of the convention, sources and measurement method, followed by one focused independent review of the actual entries, closure and final figures after the scribe drafts. Report through the ordinary channel. |
| Scribe | Draft the three ordinary Memory Bank outputs, including the compact entries for this unit and updates to both current epic summaries; no file edits. |
| Orchestrator | Materialize approved drafts in `docs/activeContext.md` and `docs/progress.md`, updating both epic summaries in place; maintain `docs/specs/021-003-lean-administration/closure.md`, review records, decisions and ordinary state transitions. No manual history rewrite. |

The approved contract, baseline, preceding unit, epic records, shipped references, role sources, scripts, tests and existing Memory Bank history are protected inputs, not GREEN targets. The two current epic summaries are living status, not protected history. No new ADR or `systemPatterns.md` change is required by this convention.

## 4. Observable promises and verification

### Review sequence

The ordinary Stage 4 independent review covers PC-1, PC-2, PC-4 and the measurement method in §5. Its report assigns every promise a closure category under `references/stage-4-review.md:74–84,209–219`. For promises A and C, the evidence still awaiting Stage 5 is **Missing**: PC-3, PC-5 and PC-6 remain pending and unaccredited. The report distinguishes the supported convention and method from those outstanding obligations. The ordinary exit gate otherwise applies unchanged.

After the scribe drafts and approved materialization, **one focused independent review** checks PC-3, PC-5 and PC-6 against the approved specification, Stage 4 report, approved drafts, actual Memory Bank diff including both summaries, closure, baseline and final measurement commands, revisions and outputs. It records the resulting closure categories. The orchestrator's materialization check does not substitute for this review. **Closure registration waits for independent support for all six postconditions.**

### A. A reader finds the evidence once and can still resume the project

- **PC-1.** The README assigns detailed delivery, gates, verification results, suite omission with its required particulars, and debt dispositions to the feature closure. Both living entries identify the feature and link to that exact repository-relative closure; neither repeats the verification report.
- **PC-2.** The active-context entry retains the outcome, relevant decisions with reasons and trade-offs, technical debt including every deferred-hardening disposition, and next work. Progress retains current status, the dated Done outcome and any debt independently required there. The convention preserves the ordinary ADR decision.
- **PC-3.** This unit uses the convention. Its approved entries and closure agree with the reviewed result, both current epic summaries are updated in place to reflect the feature's completion and epic 021 remaining open, and every earlier feature entry is retained. The closure distinguishes structural evidence from independent semantic review.

**Method:** Contextual review. **Acceptance:** all three conditions hold; a reader starting from either new entry can locate the complete evidence and determine the next authorized action. **Evidence:** Stage 4 independent review against §2 for PC-1 and PC-2; focused independent review of the actual entries, summaries, closure and supporting evidence for PC-3. The orchestrator checks materialization against the approved drafts at ordinary Stage 5 re-entry. **Limit:** readable references and retained fields do not by themselves prove semantic accuracy; contrast their claims with the actual review and evidence.

### B. Routine orientation does not require replaying history

- **PC-4.** The README directs CDAD's own operators to use the existing bounded operational view for orientation and current or specifically relevant Memory Bank sections for local questions. The scribe still reads the full diff and consults the current and relevant sections of the required Memory Bank sources, expanding on doubt. Missing context, conflicting evidence, recovery and explicitly required complete reads take precedence. No scope or packet-validation requirement is relaxed.

**Method:** Contextual review. **Acceptance:** the guidance distinguishes routine orientation from evidence gathering and describes when to expand. **Evidence:** Stage 4 reviewer contrast with the compact-view implementation and scribe requirements in §2. **Limit:** the guidance does not enforce runtime behavior or establish actual tool-call savings.

### C. The reduction is demonstrated, not assumed

- **PC-5.** The closure reports the reproducible before/after comparison in §5. Both redundant evidence narratives disappear, and the two new feature entries together occupy fewer bytes than the two preceding entries. Required content takes precedence: a failed reduction leaves PC-5 unmet and goes to adjudication; reporting the failure does not satisfy it.
- **PC-6.** The comparison reports packet IDs, tracked unit-directory artifacts and correction re-dispatches separately, with sources and attribution limits. It counts the planned post-scribe independent review as a separate verification dispatch, not a correction. It distinguishes observed records from required reads and does not infer a runtime saving from smaller documents.

**Method:** Contextual review supported by repository measurements, not a new executable product or test harness. **Acceptance:** counts can be reproduced, the reduction meets PC-5, and the interpretation meets PC-6. **Evidence:** Stage 4 independent review of the measurement method; focused independent review of the final materialized figures, commands, revisions, outputs and interpretation before closure registration. **Limit:** changes in feature complexity, corrective work and untracked runtime operations prevent causal comparisons.

## 5. Measurement and proportional regression

**Before:** `021-002-focused-route` at `61b65cfb`. Git 2.47.3, raw repository bytes, no newline normalization.

```sh
git show 61b65cfb:docs/activeContext.md | sed -n '13,23p' | wc -c
git show 61b65cfb:docs/progress.md | sed -n '15,17p' | wc -c
git show 61b65cfb:docs/specs/021-002-focused-route/closure.md | wc -c
git show 61b65cfb:docs/.cdad-state.json |
  grep -o '"packet_id": "021-002-[^"]*"' | sort -u
git ls-tree --name-only 61b65cfb:docs/specs/021-002-focused-route
```

Observed: **2,425 + 1,440 = 3,865 bytes** of feature entries, **3,040 bytes** of closure, **7** distinct packet IDs and **5** tracked unit-directory files. Two correction-related re-dispatches are documented in `baseline.md`. Closing evidence appears in three places.

**After:** record the actual revision containing the approved Memory Bank entries. Repeat the commands with `021-003` and its actual paths and inclusive entry ranges: active-context heading through its last nonblank content line, and Done bullet through its last continuation line. Exclude separators, other entries and changing epic summaries on both sides. Report the two sizes, sum, difference, closure size separately, and number of locations containing the detailed verification narrative. Identify the revision used for final packet and artifact counts; a later state transition is not evidence that an earlier snapshot already contained it. Identify the focused post-scribe verification dispatch separately from correction-related re-dispatches.

For reads, compare the content required to answer “what closed and what is next?” versus “what verification ran?” Identify the sections consulted and where a link must be followed. Do not count file size as bytes actually read. The baseline's session calls and returned characters are historical observations from a non-repository database, not reproducible after-measures. Report actual runtime reads as **unmeasured** unless independently recorded and comparable.

**Regression:** retain the existing checks; no new tests for prose.

- `tests/test_role_packet_consumers.py` — public README dependency and existing consumer obligations.
- `tests/test_006_005_u7_scribe_role_report.py` — scribe report and materialization boundaries.
- `tests/test_005_003_t1_compact_view.py` — existing bounded operational view.

Run the proportional selection under the existing repository cadence and record the actual outcomes. The lifecycle and intake modules cited in §2 protect unchanged machinery; they are not evidence that compact prose is faithful. Apply the existing doctrine, inventory and closure checks where required. No feature-level full-suite claim without its evidence.

## 6. Invariants and deferred-hardening

**Invariants:** all modes, existing checks, independent reviews, approval records, receipts, packet integrity, recovery paths, stage history and prior Memory Bank entries survive. No new gate, mode, tool, installation or deployment. Review the scoped diff and ordinary closure evidence against these restrictions.

### deferred-hardening

| Deferred item | Reason and expected effect |
|---|---|
| Archive or rotate historical Memory Bank entries | Could reduce total file sizes, but historical consumers and retained references need a separate migration assessment. This unit reduces future growth, not total history. |
| Partition or compact `stage_history` | Could reduce state-file I/O; approval lookup and recovery currently consume the live sequence. Requires owner decision and compatible tooling. |
| Consolidate receiver validation/render commands | Could reduce repeated calls; the observed calls do not establish which checks are equivalent for each route. Requires owner review of receiver instructions and tooling. |
| Enforce targeted reads or benchmark runtime savings | Requires instrumentation or changed role instructions; repository evidence cannot demonstrate actual session savings. |

All are non-blocking for the stated promises. Preserve their dispositions in closure and active context.

## 7. Correction maximum

**Provisional maximum: 2 correction rounds independently for draft, audit and result families**, pending adoption with the specification. The change is small and reversible, but closing evidence, scribe persistence and recovery have overlapping consumers. One correction may expose a second omission when the compact entries are checked against the actual closure. No separate allowance for a plan or a changed packet.

**Current draft:** correction round 1 of 2 addresses B1 and O1–O3 from `plan-review.md`. Focused independent re-review must verify the review sequence and closure categories, both epic summaries, failed-reduction adjudication, scribe reading obligations and any regressions introduced by these corrections.