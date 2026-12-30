# Closure — 021-006-minimal-contract

Closed on 2026-12-26 by the orchestrator under the HITL <owner> delegated for
`epic-021-cycle-efficiency` (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14).

## Delivery and gates

- **Delivered:** the methodology default for contract minimality, in one attributable
  product commit `c43f642e` (19 files, +234/−46) plus its RED tests `9176077a`:
  - `sources/roles/architect.md` — R1 extended: for each observable promise retain
    only the principal conditions indispensable to establish it; decision test (a
    condition is principal when, without it, the promise could be accepted while the
    user does not receive what was promised); equivalent scenarios no quota; distinct
    committed outcomes remain explicit; reasoned `deferred-hardening`; minimality is
    not a quota and never weakens acceptance or R7.
  - `sources/roles/reviewer.md` — R3 extended: draft review assesses minimality
    against R1 and the declared intention, identifies excess detail and missing
    indispensable conditions; omission is blocking under the existing sufficiency
    rule; excess detail is optional by default and blocks only on the existing
    evidence/consequence/closure grounds; existing classification, verdict and the
    approved-contract baseline kept. Directive routes the draft duty to R1/R3.
  - Shipped consumers routing by reference: `stage-2-specification.md`,
    `stage-4-review.md`, `handoff-prompts.md` Draft prompt, `re-entry.md`
    (architect spec-draft and reviewer draft-verdict checklists; the verdict
    checklist requires the minimality assessment), `packets/substages/architect-draft.md`
    and `reviewer-plan-review.md`, `skills/cdad-spec-and-test/SKILL.md`.
  - `skills/cdad-cycle/assets/spec-template/spec.md` keeps a short operative
    `Application of R1` (usable without `sources/` or a generated agent).
  - `README.md` declares this repository applies the default by reference (R1,
    architect, R3, reviewer) with no competing definition.
  - Eight regenerated agents (`agents/` and `agents/claude-code/`, generic and
    `-odoo`) via `make agents`; never edited by hand.
  - `tests/test_021_006_minimal_contract.py` (new, 307 lines, 3 tests, one per
    promise PC-1..PC-3).
- **Spec:** approved after draft review round 1/2 (`plan-review.md`: B1 blocking
  — template lost its shipped guidance and pointed to undeployed `sources/` — and
  O1–O5; `plan-review-2.md`: B1 closed, O1–O5 incorporated, no blocking, round 2
  not opened). Adopted correction maximum: 2 per family. Rounds: draft 1/2
  (assessment, correction, focused re-review), audit 1/2 (one pass, no correction),
  result 1/2 (one assessment, 0 blocking, no correction); no exhaustion
  adjudication. Approved spec sha256
  `aca349fba0f8d146d318171f3c07964bc7d57e3b0633668f95d15f9d3244dd5a`.
- **Audit:** one pass: 80 audited tests in the ten spec §6 modules and 43 in seven
  further consumer modules, all `Mantener`; no POST-AUDIT maintenance; three
  `Añadir` tests proposed (one per promise). Audit round 1/2, no blocking.
- **RED:** three new tests failed by `AssertionError` about missing behaviour on
  the pre-change revision (test-writer `3 failed in 1.79s`; independent orchestrator
  run `3 failed in 1.89s`, commit `9176077a`, tests only). Inventory/map delta
  materialized: `tests/test_021_006_minimal_contract.py`, capability
  `orientation-planning`, contract `docs/specs/021-006-minimal-contract/spec.md`,
  origin 021-006 AUDIT; `python3 scripts/cdad-suite.py validate` rc=0.
- **RED gate:** approved under delegated HITL with R4 recorded (user consequence
  of each test: bloated/non-minimal contracts from a regressed instruction or
  template; a draft verdict silent on minimality; generation drift or an
  unreachable pointer leaving one runtime or skills-only route without the default).
- **GREEN:** implementer commit `c43f642e`; no tests touched; `make agents`
  changed only the eight expected agent files. Implementer reported focal
  `3 passed`, spec §6 selection `80 passed`, audit extension `43 passed`.
  Orchestrator independent run of focal + spec §6 selection: `83 passed in 50.54s`.
- **Result review:** Stage 4 `review.md`, result family round 1/2: 0 blocking;
  PC-1, PC-2 and PC-3 supported within declared limits (witnesses: a coverage-only
  variant excluded; removing a necessary guarantee not accepted as simplification;
  excess detail optional by default); 22/22 tracked agents match fresh generation;
  first-heading guards and the static-block ceiling (6,618/12,000 bytes) hold; no
  test/script/Makefile/install.sh/docs change in the product diff. Optional
  dispositions: **O1** R1 criterion paraphrased in five consumers besides the
  template — accepted non-blocking residue (copies agree and defer to R1/R3; the
  template keeps the operative text; single-owner requirement not breached);
  **O2** the legacy skill calls the template application "the contract default" —
  accepted non-blocking residue; **N1** "R1" has two meanings in stage 4 —
  recorded; **N2** pointers name only the generic agent file — recorded, no
  guidance lost. No round 2 opened.
- **Memory Bank:** scribe drafts materialized under delegated HITL (D14, same
  reading as D3/D11/D13): `docs/activeContext.md` entry and epic status (six
  closed features), `docs/progress.md` epic paragraph and Done bullet. No
  `docs/systemPatterns.md` pointer needed (spec declares no normative change
  there) and No ADR suggested (extension of existing role owners; no new role,
  mode, stage, gate, command, schema field or installation requirement).
  Recorded operational note: the first scribe dispatch (`021-006-scribe-a1`) failed
  at runtime startup by provider policy before producing any output; retried as
  `021-006-scribe-a2` after the owner enabled the setting and recovered/received
  normally. Independent focused post-scribe/closure review: `review-2.md` — nothing
  blocks closure; optional O1, O2 and nits N1, N2 recorded; literal wording applied
  (D7 precedent) and round 2 not opened. The Memory Bank approval is recorded in
  the closure registration under D14.

## Verification

- **Focused/executable:** `tests/test_021_006_minimal_contract.py` — RED at base
  `3 failed` by `AssertionError`; GREEN `3 passed` (implementer `2.00s`;
  orchestrator in the combined run; reviewer `4.35s`). Red-at-base reproduced
  independently by the reviewer on an export of `f7dd5739`.
- **Proportional regression (spec §6):** ten modules `80 passed in 30.96s`
  (implementer) and `80 passed in 40.24s` (reviewer); orchestrator combined run
  with the focused tests `83 passed in 50.54s`; audit consumer
  extension (seven modules) `43 passed in 135.68s` (implementer) and
  `43 passed in 142.09s` (reviewer); `python3 scripts/cdad-suite.py validate`
  rc=0; `git diff --check f7dd5739 c43f642e` clean; reviewer `make staging` on an export of
  `c43f642e`: 22/22 agents identical; product diff `git diff --name-only
  f7dd5739 c43f642e -- tests scripts Makefile install.sh docs` empty.
- **Independent review:** draft review round 1/2 with focused re-review
  (`plan-review.md`, `plan-review-2.md`); Stage 4 result review `review.md`
  (0 blocking); focused post-scribe/closure review `review-2.md` (no blocking).
- **`suite completa no realizada`:** feature inside epic 021. Motive: epic 021
  cadence (focused + proportional verification per feature; one ordinary full run
  at epic closure). Selection: the modules above; limits: no claim outside that
  selection, no full-suite green, no installation or cross-runtime adoption claim.
  Intermittent SIGINT and unrelated suite issues stay outside this bounded change
  and were not hidden.
- **Installation/publication:** product-root validation only; no installation,
  reinstall, deployment, publication, push or epic closure. Epic 021 stays open.

## Limits, dispositions and debt

- **Spec §7 deferred-hardening carried:** automated semantic classification of
  arbitrary specifications — excluded (indispensability depends on the promise and
  its context; independent review is the committed verification); quantitative PC
  ceilings, coverage metrics and model-output benchmarks — excluded (they measure
  proxies); retrospective migration of historical specifications and external
  installations — excluded (not required to establish the default in shipped
  instructions); broader cleanup of historical guidance unrelated to this criterion
  — excluded (would expand the change without protecting an additional committed
  outcome). No committed promise deferred.
- **Optional residue:** O1, O2, N1 and N2 recorded above (non-blocking). O1 and O2
  are accepted as they stand; no accumulation-unit residue is carried.
  `021-008-technical-debt` may reconsider them when its scope is specified.
- **Limits:** structural tests check stable markers, not meaning (text that
  contradicts the rule while keeping the words could pass; the spec declares this
  limit and the contextual review covers the current text); future agent behaviour
  is not judged; installed copies and external adoption were not examined (checkout
  and fresh generation only); reviewers used manual Route C validation, not
  automated `intake`, and did not verify the runtime store directly; the semantic
  witnesses are review evidence, not a mandatory scenario quota.

## Next

Feature closed under epic `epic-021-cycle-efficiency`. `021-007-epic-branch-hygiene`
and `021-008-technical-debt` remain queued. The epic stays open; its closure
(integration review and one ordinary full-suite run) awaits <owner>'s order. Nothing
published, deployed, installed or pushed.
