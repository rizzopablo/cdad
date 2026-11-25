# U1 audit — ceiling adjudication (audit family, 3 rounds of 3 consumed)

Unit U1 (promise A: PC-1/PC-2). Inputs: `u1-audit-001-partial.md`,
`u1-audit-002-partial.md`, `u1-audit-003.md`. The role closed at the ceiling and
declined to extend, correctly.

## Verdict

**The audit is sufficient for its substage product and is approved with the
conditions below.** The installed substage (`packets/substages/test-writer-audit.md`)
asks for exactly one disposition per test that leaves or changes, its promise and
substitution operations, and it places the physical `Sustituir`/`Consolidar`
destinations in **POST-AUDIT**. The role delivered that: every retirement,
modification and substitution has a disposition, a reason and a named protection.

Its self-declared "bloqueos" are **not audit defects**. They are obligations
whose proof requires executing a substitute, which the substage assigns to
POST-AUDIT. Adjudicating them by demanding a fourth audit round would move the
same work to a substage that cannot execute; adjudicating them as harmless
residue would drop live promises. They become **conditional retirements with a
named verification and a stop rule**, which is what follows.

## Ratified dispositions

| Item | Disposition | Condition |
|---|---|---|
| `test_020_001_republish.py::test_pc14_republish_no_copies_same_block_as_prepare` | Retirar | none: the retired interface's equivalence dies with it; prepare's no-copies promise lives at `test_020_001_prepare.py:94–124` |
| `test_020_001_republish.py::test_pc14_second_republish_same_bytes_no_write` | Retirar | none: prepare idempotency lives at `test_020_001_renderer.py:318–357` |
| `test_020_001_republish.py::test_pc14_source_update_changes_block_and_drops_role` | Sustituir | POST-AUDIT: `test_020_002_retirement.py::test_prepare_updates_permissions_after_installed_source_changes`, green and sensitive, **before** the original is deleted |
| `test_007_006::test_republish_agents_repairs_project_drift_without_cycle_changes` (`:1272`) | Retirar | foreign-file preservation during prepare lives at `test_020_001_prepare.py:129–162`; the `republish` clause dies with the verb |
| `test_007_006::test_republish_agents_inherits_installed_model_and_is_idempotent` (`:1325`) | Retirar | idempotency at `test_020_001_renderer.py:318–357`; the inherited-model clause is the pin this feature retires |
| `test_007_006::test_status_preserves_prepared_situation…` (`:1391`) | Modificar in situ | keep `packet-prepared`, identity, `validate-packet`, withdraw → `execution-active`; replace the `NO-PROJECT-AGENTS` premise with present-day installation evidence; no invented repair route |
| `test_007_006::test_withdraw_and_republish_respect_suspended_units` (`:1440`) | Modificar in situ | remove only the `republish` call and its assertions (`:1471–1476`) |
| `test_007_006::test_prepared_begin_and_project_drift_recovery_both_orders` (`:1496`) | Sustituir | POST-AUDIT: `test_withdraw_during_installation_drift_preserves_continuity_and_allows_prepare`, green and sensitive. Built with the drift machinery U1 leaves untouched; **U2 inherits its re-pointing** to installation-only drift when it retires the project leg |
| `test_008_001::TestPC2LazyOrigin::test_pc2_global_agents_origin_follows_current_home` | Modificar in situ | POST-AUDIT: swap the `_derived_source_dir` probe for `_opencode_agents_sources`, keep both HOME changes in one process and the published markers, prove green and sensitive; the shared driver must keep `test_pc2_precedence_override_activation_fallback` working |
| `_020_001_support.py::run_republish` | Retirar | after its only consumer (`test_020_001_republish.py`) is disposed |
| `_assert_republish_surface`, `_republish`, `_run_order_*`, the eight `_guard_case_*` factories, `_stage_changed_permissions` | Retirar | only after `:1272`, `:1325`, `:1362`, `:1440` and `:1496` are disposed and the substitutes exist |
| `append_agent_rule` and the installation/drift helpers | Mantener | not exclusive to republication; their final form follows `:1391` and the `:1496` substitute |

No PC-2 test is added: the round-2 finding is ratified — the combination of
`test_020_001_prepare.py:94`, `test_020_001_renderer.py:65`, `:387`, `:318` and
`:360` already protects it, and a duplicate would violate the selection rule
(one test per observable user promise, never per coverage quota).

## The eight guards of `test_republish_agents_preserves_existing_derivation_guards`

The test's *operation* retires with the verb; its surviving content is prepare's
own refusal and rollback. Two variants already have a recoverable reference:
`[missing-source]` → `test_020_001_source.py:327–370` (with the named rc
difference: refusal with owned copies, warning rc=0 without them) and
`[hand-modified-derived]` → `test_020_001_renderer.py:182–214`.

The remaining six — `[policy-illegible]`, `[policy-mismatch]`,
`[context-unreadable]`, `[destination-read-only]`, `[second-destination-directory]`,
`[manifest-write-failure]` — protect PC-9/PC-10 obligations that survive:
publication/retirement transaction and rollback, pre-transaction refusal leaving
bytes and mtimes unchanged. **Adjudication:** POST-AUDIT must establish each one
either with an existing recoverable assertion it can name, or with a green and
sensitive substitute; the retirement of the guard test is conditional on that.

**Stop rule (binding on POST-AUDIT and on me):** for any of the six whose
surviving obligation cannot be established green and sensitive in POST-AUDIT, the
guard variant is **preserved** — the original test keeps that variant, rewritten
to exercise prepare instead of republish — and only the variants with proven
protection are dropped. No variant is deleted on the strength of a name, a
neighbouring test, or an unexecuted equivalence claim.

## Inventory

The delta is **not** materialized now, and the role is right about that: the
physical set is decided by POST-AUDIT (substitutes) and RED (the PC-1 test), and
materializing a candidate list would write a false inventory. At POST-AUDIT
re-entry the orchestrator materializes the altas/modificaciones it actually
produced; at RED re-entry, the PC-1 alta. The declared command
(`python3 scripts/cdad-suite.py validate`) is run at Review entry and closure,
where it blocks — never at AUDIT as evidence of the audit.

## Limits carried forward unchanged

No public test establishes the dead-chain removal or the retention of the
migration readers; that is the independent reference review's job (spec PC-2,
plan U1). The audit does not claim it.

## Round accounting

Audit family: rounds 1, 2 and 3 consumed; ceiling reached. This adjudication
resolves what remained, without an extra round and without dismissing any
finding. Verification of the conditions happens in POST-AUDIT, whose own family
has its ceiling of 3.
