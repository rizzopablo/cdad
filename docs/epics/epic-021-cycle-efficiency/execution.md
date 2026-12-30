# Epic 021 — Delegated execution authority

<owner> approved the epic plan and granted delegated HITL for epic 021 on
2026-12-22. His order, as relayed by the parent session:

> "Adelante, avanza hasta completar la primer feature."

Terms of the grant, as relayed with it: HITL in force for epic 021 according to
its execution; approved scope is **CDAD only**; keep the model assigned to each
CDAD agent; apply the agreed evidence cadence; do not advance decentralization,
worktrees, reopening or OpenChamber; a gate that exceeds this mandate is
escalated to <owner> with evidence, never self-approved.

The orchestrator may decide and approve specs, gates, reviews, evidence and
closure inside `epic-021-cycle-efficiency`, recording every decision. The
first order ran up to the completion of `021-001`; on 2026-12-22 <owner> extended it:
"Ok, continúa hasta completar 021-002 y 021-003". On 2026-12-22 <owner> explicitly
approved adding feature `021-004-native-result-record` to this epic ("Si, adelante")
and the order now runs up to that feature's closure only. On 2026-12-23 <owner>
explicitly approved adding and implementing feature `021-005-minimal-verified-fix-cycle`
("De acuerdo, adelante") with the `README.md:349` defect as first real acceptance
without fixing it in advance; the order now runs up to that feature's closure only.
On 2026-12-25 <owner> approved adding `021-006-minimal-contract`,
`021-007-epic-branch-hygiene` and `021-008-technical-debt` and delegated HITL until
completing the three features ("De acuerdo, adelante, te delego hitl hasta completar
los tres features, pero no cierres la epic"); the order now runs up to the
completion of those three features only, and epic closure remains expressly
excluded: it needs a new owner order. Epic closure is not part of any order.
Publication, deployment, push, reinstall and changes to the installation are outside
this mandate. It expires at epic closure, cancellation or revocation, and does not
carry over to other epics.

## Decisions

- **D1 (2026-12-22, <owner>).** Plan approved. `021-001` reaches CDAD's own project
  only; the evidence defaults for other projects stay unchanged.
- **D2 (2026-12-22, orchestrator, delegated).** Spec `021-001` approved after the
  independent review (round 1 of 2; B1 and B2 closed). Maximum of correction rounds
  adopted: 2 per family.
- **D4 (2026-12-22, <owner>).** Order extended to `021-002` and `021-003`.
- **D3 (2026-12-22, orchestrator, delegated).** The grant ("evidence and closure")
  is read as covering the approval of this feature's Memory Bank update, which
  Stage 5 reserves to the user unless expressly delegated (same practice as epic
  017). Reported to <owner>, who may revoke it.
- **Note for the closure (review N1).** Re-run
  `tests/test_014_001_suite_evidence_defaults.py` after the `systemPatterns.md`
  pointer is materialized.
- **D5 (2026-12-22, orchestrator, delegated).** Spec `021-002` approved after the
  independent review (draft family, 1 of 2 correction rounds used; B1 and B2 closed
  in `plan-review-2.md`). Maximum adopted: 2 per family. N1 accepted: the comparison
  is prepared by the orchestrator before the result review and reviewed there.
- **D6 (2026-12-22, orchestrator, delegated).** Spec `021-003` approved after the
  independent review (draft family, 1 of 2 correction rounds used; B1 closed in
  `plan-review-2.md`). Maximum adopted: 2 per family. At approval only the status line
  changed and the architect's transport report above the title was removed. O4 accepted
  as an operating rule for this unit: after the focused post-scribe review, only its
  outcome and the closure registration are added to the closure; any other change to the
  reviewed text returns to that review. The entries are reviewed as the text that takes
  effect at registration.
- **D7 (2026-12-22, orchestrator, delegated).** `021-003` closed after `review-2.md`. Its
  O1 was inserted literally in the closure with the reviewer's verified text; under D6
  this needs no new review, as the reviewer stated no further objection to that text.
- **D8 (2026-12-22, <owner>).** Plan amended to add `021-004-native-result-record` as
  the epic's fourth feature. The delegated HITL terms above remain unchanged and apply
  to this feature; the order ends at its closure. Epic closure, publication,
  deployment and installation changes remain outside the mandate.
- **D9 (2026-12-22, orchestrator, delegated).** Spec `021-004` approved after the
  independent draft review and focused re-review (draft family, round 1 of 3; B1 closed
  in `plan-review-2.md`). Maximum adopted: 3 per family. N1–N3 were inserted literally as
  the reviewer wrote them, with the status line; the transport report was removed; no
  other contract text changed. The store observation in
  `docs/specs/021-004-native-result-record/store-observation.md` evidences only the
  observed OpenCode 2.6.7 server-mode representation and grants no compatibility claim.
- **D10 (2026-12-22, orchestrator, delegated).** Stage 4 result approved after the
  closing re-review `review-2.md` (result family, round 1/3; 0 blocking; B1 closed,
  O1/O3/O6 applied, all PC-1..PC-7 supported within declared limits). O2 is recorded as
  accepted behaviour with its reason (the recovered attempt stays the correctly bound
  one; guidance uses a fresh attempt id when needed); O4 and O5 are carried to the
  closure as non-blocking deferred-hardening. The feature may proceed to Stage 5 and
  closure. `suite completa no realizada` per epic 021 cadence.
- **D11 (2026-12-22, orchestrator, delegated).** Under the same reading as D3, the
  grant covers approval of this feature's Memory Bank update, including the scribe's
  ADR-047 suggestion (high confidence) and its `systemPatterns.md` row; materialized
  by the orchestrator and reported to <owner>, who may revoke it.
- **D12 (2026-12-23, <owner>).** Plan amended to add `021-005-minimal-verified-fix-cycle`
  as the epic's fifth feature ("De acuerdo, adelante", relayed by the parent session),
  with the `README.md:349` defect
  (`test_hallazgo_a2_cli_invocations_derived_from_skill_dir`) as first real acceptance,
  without fixing it in advance. The orchestrator evaluates the focused route first also
  for post-closure findings: known cause, bounded scope, unambiguous result, no new
  design or sensitive risk, reliable test; the compact contract travels integrated in
  the dispatch, existing diagnosis and tests are reused without inventing RED, redundant
  bureaucracy is avoided and `021-004` is used to automate native result recording when
  applicable, retaining the implementer, focal evidence, independent reviewer and
  compact traceability, and escalating on uncertainty. No redesign, no lost mode, no
  skipped current rule; validate in the product without changing the installation. The
  delegated HITL terms above remain unchanged and apply to this feature; the order ends
  at its closure. Epic closure, publication, deployment, push and installation changes
  remain outside the mandate.

- **D13 (2026-12-23, orchestrator, delegated).** Under the same reading as D3/D11, the
  grant covers approval of this feature's Memory Bank update: the scribe's activeContext
  and progress entries and the PC-1 pointer in `docs/systemPatterns.md` (no ADR
  suggested). Materialized by the orchestrator and reported to <owner>, who may revoke
  it. The focused post-scribe/closure review checks the pointer, the post-pointer
  cadence rerun and this closure before closure registration.
- **D14 (2026-12-25, <owner>).** Plan amended to add three features, after <owner>
  asked to incorporate two criteria as methodology defaults (and in this project)
  before closing epic 021 and to complete the actionable technical debt recorded by
  epic 021. The delegated HITL terms above remain unchanged: scope CDAD only, the
  model assigned to each CDAD role is kept, and decisions, specifications, gates,
  reviews, evidence and closure of the three features may be approved by the
  orchestrator, recording every decision. The order runs up to the completion of
  `021-006-minimal-contract`, `021-007-epic-branch-hygiene` and
  `021-008-technical-debt`. Epic closure is not part of the order: it needs a new
  owner order. Publication, deployment, push, reinstall and changes to the
  installation remain outside the mandate.
- **D15 (2026-12-30, <owner>).** Owner order for epic closure and publication:
  «ok, quiero cerrar el epic, squashear, sanitizar y pushar, y luego pr y
  mezclar en main». The order authorizes closing `epic-021-cycle-efficiency`
  (epic integration, one ordinary complete run at the closure gate, closure
  records and epic closure) and publishing the accumulated work under this
  repository's publication policy: one sanitized squash commit on the updated
  remote `main`, fast-forward, then a pull request merged into `main`. It does
  not carry over to other epics; the publication exclusion of the earlier
  feature orders is replaced by this explicit order for the epic's publication.
