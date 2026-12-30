---
epic_id: epic-021-cycle-efficiency
epic_name: CDAD cycle efficiency
created_at: 2026-12-22
approved_by: <owner>
approved_at: 2026-12-22
---

<!-- cdad:plan-anchors
{"history": ["Plan changes", "Cambios al plan"], "authorization": ["Stakeholders", "Autoridad"]}
-->

# Epic 021: CDAD cycle efficiency

## Summary

Owner request (<owner>, 2026-12-22): open the next efficiency epic and move forward. CDAD
spends too much time on repeated verification, administration and re-reading. The epic
reduces that cost without removing any mode or weakening a promised check, and shows
the result with recorded evidence.

## Scope

**In scope:**

- One evidence cadence for CDAD itself (first delivery).
- A proposed focused, proportional route for small changes.
- Less administration and fewer re-reads per unit.
- Automatic recovery and recording of native role results, avoiding manual retranscription.
- A minimal verified fix cycle for post-closure findings, reusing the focused route and
  native result recording without adding modes or skipping existing rules.
- Minimal contract postconditions as a methodology default for the architect and
  reviewer roles (principal conditions, not coverage or excessive detail).
- One branch per new epic and a single, sanitized, squashed commit per push, as
  methodology defaults.
- Completion of the actionable technical debt recorded by this epic.
- An efficiency comparison based on recorded evidence.

**Out of scope (left aside, none is a prerequisite):** work deferred until after closure,
reopening, decentralization, worktrees, OpenChamber integration, the earlier deferred
drafts in `docs/planning/`, installation, deployment and publication.

**Kept:** every current mode (epic, feature, light, legacy path, packets, native and
external delegation, documentary work) stays available.

## Evidence cadence: in force versus proposed

Canonical owner today: `skills/cdad-cycle/references/stage-3-tdd.md`, "Test evidence
policy" (ADR-042).

| Moment | In force today | Proposed change (021-001) |
|---|---|---|
| Each task | Focused tests and proportional regression; no routine full suite | Unchanged |
| Feature inside an epic | Full suite recommended; omission recorded with reason, selection and limits | Proportional integration; full suite omitted by default, with the same record |
| Standalone feature | Same as above (recommended) | One ordinary full-suite run at closure |
| Epic closure | Full suite mandatory by default; owner exemption to omit | Unchanged: one ordinary run |
| Repetition | A recorded run may be cited when equivalence is shown (`re-entry.md`) | State the rule positively: repeat only for a named risk or invalidated evidence |

**Applied to this epic from its first task, within the policy in force:** focused
checks per task; proportional integration per feature with the full suite omitted and
the reason recorded; one ordinary full-suite run at epic closure. This needs no
exemption. A red, stale or non-attributable result is never reported as green.

## Baseline evidence

- Feature `020-002` full suite: 255 files, 2211 passed, 5 skipped, 0 failed, **73 min
  47 s** in two sequential halves (21 min 33 s + 52 min 14 s). Source:
  `docs/specs/020-002-retire-derived-pins-and-migrate/closure.md`, "Full suite".
- Feature `020-001`, the same day, had already run the full suite (254 files, in two
  halves; its single-process runs took about 75 min). So epic 020 paid for a full run
  per feature. Source: `docs/specs/020-001-project-permissions-in-config/closure.md`.
- After `020-002`, a documentation-only delta was checked with the five affected test
  files (49 passed) instead of a new full run: the behaviour we want as the norm.
- A parallel runner exists (`scripts/cdad-suite.py parallel`, ADR-043): 2593 s on
  2054 tests at an older revision (epic 017). Not directly comparable with 73:47.
- Administration: the epic 020 closure records that five of the thirteen dispatches of
  its first unit failed on orchestrator packet defects, not on the work.

## Decomposition into features

| # | Feature ID | Description | Dependencies | Parallelizable |
|---|---|---|---|---|
| 1 | `021-001-evidence-cadence` | Consolidate the cadence above for CDAD: one owner text, consistent consumers, and the project's declared full-suite command, cost and strategy | — | No |
| 2 | `021-002-focused-route` | Propose a proportional route for small, contained changes, reusing existing modes: entry criteria, minimum gates, escalation back to the full cycle. The proposal is approved before it is applied | 001 | No |
| 3 | `021-003-lean-administration` | Measure the reads, records and re-dispatches of one unit, then remove the duplicated or unused ones | 001; after 002 (shared files) | No |
| 4 | `021-004-native-result-record` | Automate recovery and recording of native (OpenCode) role results from the finished child, linked unambiguously to the attempt, preserving the exact final text and rejecting ambiguous, incomplete or stale captures; keep the explicit mechanism and every mode | 001 | No |
| 5 | `021-005-minimal-verified-fix-cycle` | Let the orchestrator evaluate the focused route first for post-closure findings too: known cause, bounded scope, unambiguous result, no new design or sensitive risk, reliable test; integrate the compact contract in the dispatch, reuse existing diagnosis and tests without inventing RED, avoid redundant bureaucracy and automate with `021-004` when applicable, retaining the implementer, focal evidence, independent reviewer and compact traceability, and escalating on uncertainty. First real acceptance: the `README.md:349` defect with `test_hallazgo_a2_cli_invocations_derived_from_skill_dir` failing, without correcting it in advance | 002; 004 | No |
| 6 | `021-006-minimal-contract` | Make contract minimality a methodology default for the architect and reviewer roles: reduce the postconditions to the indispensable principal conditions of each observable promise, not code coverage nor overly detailed; the rest goes to `deferred-hardening` with its reason. The architect writes it and the reviewer evaluates the draft against it. Homes: role sources and their canonical stage references; regenerated agents for both runtimes; declared in this repository | — | No |
| 7 | `021-007-epic-branch-hygiene` | Make branch per epic and push hygiene a methodology default: each new epic is developed on its own branch; before each push the tree to upload is squashed and sanitized so each push is a single, controllable commit. Documented where the epic and merge flows live; this repository's publication policy is integrated, not duplicated | — | No |
| 8 | `021-008-technical-debt` | Complete the actionable technical debt recorded by epic 021: pending `systemPatterns.md` pointer, archival or rotation of historical Memory Bank entries, partition or compaction of `stage_history`, consolidation of receiver validation and render commands, enforcement or measurement of targeted reads, `021-004` O4/O5, and measurement of the claimed savings. Items excluded by earlier owner decisions stay excluded | 006; 007 | No |

Feature specs, tests and file lists are decided in each feature, not here.

### Accumulation unit

No residue admitted.

## Cross-feature contracts

- The evidence policy keeps a single owner; consumers point to it and do not copy it.
- `021-002` and `021-003` use the cadence of `021-001`; they do not redefine it.

## Epic acceptance criteria

- [ ] The eight features are done individually.
- [ ] Policy, role sources, stage and epic references state one cadence, with no
      conflicting text (independent review).
- [ ] The methodology defaults delivered by `021-006` and `021-007` are stated by
      their single owners and this repository applies them.
- [ ] The actionable technical debt recorded by the epic is completed or re-scoped
      with its reason (`021-008`).
- [ ] This epic's own records show: no full-suite run at feature level without a named
      reason, and one ordinary full run at closure.
- [ ] The closure compares before and after with sources: full-suite runs and minutes,
      and, for a comparable unit, required reads, records and re-dispatches. Figures
      that are not comparable or not recorded are declared as such.
- [ ] Every existing mode remains available and no committed check is lost.

## Risks

- A later full run finds an integration failure that feature checks missed. Mitigation:
  proportional integration, and a named risk allows an earlier full run.
- "Lean" removes a record that recovery needs. Mitigation: remove only with a shown
  consumer analysis in `021-003`.

## Decisions taken at approval

1. **Reach of `021-001`:** CDAD's own project only. The methodology defaults for other
   projects stay unchanged.
2. **Delegation:** HITL delegated for this epic; see `execution.md`. Publication,
   deployment and installation changes are excluded.

## Stakeholders

- **Epic plan approver**: <owner>
- **Feature spec approver**: <owner> (delegated to the orchestrator for this epic)
- **Result operator**: <owner>

## Plan changes

- **2026-12-22 — feature added by owner approval.** <owner> approved adding
  `021-004-native-result-record` to this epic ("Si, adelante", relayed by the parent
  session). It keeps the epic's scope, restrictions and delegated authority
  (`execution.md` D8); the order runs up to that feature's closure only.
- **2026-12-23 — feature added by owner approval.** <owner> approved adding and
  implementing `021-005-minimal-verified-fix-cycle` to this epic ("De acuerdo,
  adelante", relayed by the parent session), with the `README.md:349` defect as first
  real acceptance without fixing it in advance. It keeps the epic's scope,
  restrictions and delegated authority (`execution.md` D12); the order runs up to that
  feature's closure only. No push, reinstall, installation change or epic closure.
- **2026-12-25 — features added by owner approval.** <owner> approved adding three
  features before closing the epic: `021-006-minimal-contract` and
  `021-007-epic-branch-hygiene` (two criteria incorporated as methodology defaults
  and in this project) and `021-008-technical-debt` (complete the actionable
  technical debt recorded by epic 021), with delegated HITL until completing the
  three features and epic closure expressly excluded ("De acuerdo, adelante, te
  delego hitl hasta completar los tres features, pero no cierres la epic"). It keeps
  the epic's scope, restrictions and delegated authority (`execution.md` D14); the
  order runs up to the completion of the three features only. No push, reinstall,
  installation change or epic closure.

---

Status: Approved by <owner> on 2026-12-22 (amended 2026-12-22: feature `021-004` added by owner approval; amended 2026-12-23: feature `021-005` added by owner approval; amended 2026-12-25: features `021-006`, `021-007` and `021-008` added by owner approval)
