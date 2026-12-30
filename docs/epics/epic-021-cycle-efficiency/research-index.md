# Epic 021 — Research index

This index preserves evidence, conclusions and open questions. It does not amend
the [epic plan](plan.md), expand the [execution mandate](execution.md), or approve
new work. Some investigations were conducted in session histories; their
conclusions are summarized here, not presented as reproducible repository tests.

## Delivered and verified

- [021-001 — Evidence cadence](../../specs/021-001-evidence-cadence/closure.md):
  focused and proportional verification per feature and a complete run at epic
  closure, for CDAD's own repository. Not a blanket default for adopters.
- [021-002 — Focused route](../../specs/021-002-focused-route/closure.md) and
  [021-003 — Lean administration](../../specs/021-003-lean-administration/closure.md):
  repository conventions for contained fixes and consolidated closing evidence.
  The [administration baseline](../../specs/021-003-lean-administration/baseline.md)
  records observations and limits; shorter entries alone do not prove a cheaper cycle.
- [021-004 — Native result recovery](../../specs/021-004-native-result-record/closure.md):
  obtain the original OpenCode result without model transcription, bind it to
  the attempt, and use existing registration and reception. Other execution
  modes remain available. See the [store observation](../../specs/021-004-native-result-record/store-observation.md).
  A subsequent local deployment validated recovery and reception in a new OpenCode
  session; it was not a public release.
- [021-005 — Minimal verified fix](../../specs/021-005-minimal-verified-fix-cycle/closure.md):
  corrected a real README defect using a compact contract, an existing test,
  isolated implementation and independent review. The case already had an
  approved active unit. The rule lives in this repository; it does not compel a
  fresh distributed orchestrator to evaluate the route from rest.
- [021-006 — Minimal contract](../../specs/021-006-minimal-contract/closure.md):
  contract minimality as a methodology default: the architect keeps only the
  principal conditions indispensable to each observable promise and sends the
  rest to `deferred-hardening` with its reason; the reviewer assesses the draft
  against it. This repository declares the default by reference.
- [021-007 — Epic branch hygiene](../../specs/021-007-epic-branch-hygiene/closure.md):
  branch per epic and one squashed, sanitized commit per owner-authorized push
  as methodology defaults; local commits stay, published history is never
  rewritten, and this repository's publication policy is integrated, not
  duplicated.
- [021-008 — Technical debt](../../specs/021-008-technical-debt/closure.md):
  bounded closure of the actionable debt recorded by the epic: encoding-safe
  OpenCode recovery output, recovery observation over one consistent read
  snapshot, a `systemPatterns.md` pointer and measured targeted reading.
  Physical archive of historical Memory Bank entries and `stage_history`
  compaction were re-scoped, not migrated.

`021-006` to `021-008` were added by owner amendment on 2026-12-25 with those
scopes; the ideas once sketched under the same numbers (safe route selection,
minimal execution from rest, shared cycle efficiency) were not approved.

The complete suite run on the deployed `a199c3e5` revision recorded 2,219 passed,
2 failed and 5 skipped. Its purpose, command and duration were not recorded; it
was not a closing run and this is not a green full-suite result for the
corrected revision. The README wiring failure was later fixed and verified with
focused tests under 021-005. The SIGINT timing test passed three isolated reruns;
its cause remains undetermined.

## Investigations and operational consequences

- **Parallel epics.** Pilot one orchestrator and one product worktree per epic.
  Worktrees separate active checkouts, not integration. Resolve state, shared
  Memory Bank, numbering, installed tooling and test-environment ownership.
  Start with two disjoint scopes; success means merging without losing state,
  evidence or decisions. This targets elapsed time, not necessarily token cost.
  Parallel epics are outside the approved 021 scope.
- **Deferred regression.** The sampled histories did not establish a clear case
  of a defect detected only by the full suite after focused checks, lint and
  review; one near case was detected before review. This is not proof of safety.
  Select by affected behavior, run cheap checks early, and defer only under a
  declared cadence. A broader experiment would define what proceeds while tests
  run and how to resume or reopen with still-valid evidence after a late failure.
- **Transport and integrity.** CDAD uses digests and execution records, not
  digital signatures. Same-runtime operation still needs correspondence,
  continuity and durable reception. Retain all execution modes; optimize
  administration without dropping controls.
- **OpenChamber.** Native subagents were the best fit for role dispatch and
  parent–child correlation. The versions investigated did not give Workflows a
  drop-in equivalent for configured role models, role restrictions, literal
  result delivery and model-free checks. Independent sessions and Squads did not
  preserve the native role-dispatch contract either. Workflows remain useful
  candidates for independent research batches. Do not generalize this finding
  to future versions without checking.
- **Cost.** The 021-001 history had ten role dispatches, 75 orchestrator turns
  and 87 role turns. Role onboarding and context were separate costs from packet
  handling. The first receipt prompted ad hoc helpers; subsequent receipts
  often fit in one command. No measured before-and-after saving follows from
  that sample. Do not count mixed turns as entirely administrative or equate
  cache reads with new input.
- **Selective session reuse.** Test reuse for compatible corrections by the
  same architect or implementer, or for a reviewer's verification of a fix.
  Preserve independent initial review and the test-writer's limited context.
  Do not adopt a standing session per role or relax freshness and attempt
  correlation without a separate contract and experiment.

## Backlog and priority choices

These ideas were discussed during epic 021 and are **not approvals**. On
2026-12-25 the owner assigned the IDs `021-006`, `021-007` and `021-008` to
different scopes (minimal contract, epic branch hygiene, technical debt — see
above); the ideas once sketched under those numbers remain open:

1. **Shared administration:** group deterministic preparation and reception,
   emit the next valid command, avoid duplicate packet reads, send only necessary
   role context, and reuse still-valid evidence and records. Treat redundant
   waiting notices and test stalls separately from packet handling.
2. **Safe route selection:** evaluate both routes at entry, even when explicitly
   asked for the fast one. Unknown cause, shared-contract effects or material
   uncertainty can require the full route. Escalate from the first affected
   stage, preserving valid evidence.
3. **Minimal execution from rest:** prove authorization, compact contract, TDD
   where applicable, isolated implementation, independent review and traceable
   closure in a fresh session with no active unit. Include a negative case that
   must not take the minimal route.
4. **Shared cycle efficiency:** compare equivalent units on elapsed time,
   new/output/cached tokens, dispatches and administrative turns. Check that the
   retained guarantees still hold. Neither route is exempt.

Start with shared administration if the goal is immediate time and token savings
across both routes; start with route selection and execution from rest if the
goal is avoiding a full cycle for a contained fix. A parallel-epic pilot
addresses a separate bottleneck.

## Open debt after 021-008

- Epic closure still needs an integration review and one complete suite run.
- The minimal route relies on reading the README, not on enforcement.
- Physical archive or rotation of historical Memory Bank entries and
  `stage_history` compaction remain `deferred-hardening`; the re-scope and the
  accepted residue are recorded in the 021-008 closure.
