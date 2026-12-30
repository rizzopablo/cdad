# Audit adjudication — 020-001 (audit round 1/2)

Orchestrator decision under <owner>'s delegated HITL for epic-020, 2026-11-21.

## Gates

- **G-1 (contract says DRAFT).** Accepted. The gate approval is the authority; the
  status lines were stale. `spec.md` and `plan.md` are corrected to `Approved by
  the CDAD orchestrator under <owner>'s delegated HITL for epic-020 on 2026-11-21`
  and the gate is re-registered with the corrected bytes.
- **G-2 (fixture capture outside the test-writer's read scope).** Accepted and
  performed. The orchestrator captured the 11 installed `cdad-*.md` agents, a
  provenance manifest and the measured runtime leading rules under
  `.cdad-execution/evidence/020-001/fixtures/`. The RED packet names that path.
  The test-writer writes the `tests/fixtures/` copies in RED; it owns `tests/`.
- **G-3 (`t6_landing` is not an F6 case).** Accepted. The file is reworked for
  PC-2/PC-14; no F6 case is built on it. The plan's reason cell is corrected.
- **G-4 (audit round 1/2).** Accepted. No third audit round; remaining findings
  are adjudicated here.

## Dispositions and assumptions

- **T-1** = G-1.
- **T-2 (005-005 T3/T4).** Retire PD-12/13/14. Keep `test_005_005_t4`'s PD-18
  walkthrough and installed-doc tests.
- **T-3 (007-006 model/manifest clauses).** Retire the model-inheritance clause
  and the manifest `source_version`/`source_dir` + version-COHERENT clause; keep
  state/continuity/foreign/idempotency and the block assertion.
- **T-4 (005-011 project-leg DRIFT).** Retire
  `test_pd4_project_leg_drift_names_leg_and_resolution`; record the observed
  `NO-PROJECT-AGENTS` output as evidence. Keep the surviving-leg view tests.
- **T-5 (W-2 vs D6).** The W-2 no-grep-path rule applies to the **derived map
  region** only. The reset's grep entries are expected and must not fail W-2.
- **T-6 (PC-1 grep scope).** PC-1 is scoped to the owned artifacts and a clean
  fixture; foreign files preserved by PC-11/PC-12 are excluded.
- **T-7 (PC-3 fixture).** Add an empty-map policy variant to U1.
- **T-8 (F7 no-source write set).** With no source and no owned copies, the R9
  warning stays and **no** config or record is written. With owned copies, F7
  refuses and nothing is written.
- **T-9** = G-2.
- **T-10** = G-3.

## Consolidar items (PC-5/PC-6)

`test_006_005_u3b` (temporary permissions) and `test_006_005_u6fix7b` (write
stripping) are folded into the RED parity tests for PC-6 and PC-5. The originals
stay until the new parity tests are green; no separate POST-AUDIT packet is
opened for promises that cannot be green before the implementation exists.

## RED entry criteria

The anti-gaming conditions AG-1..AG-17 of `test-audit.md` are accepted as RED
entry criteria. In particular: the exact diff set for PC-7, leading rules on
both sides, the empty-map variant, the non-vacuous entry set, the mtime check,
the named-cause refusals, the positive delegation without `.opencode/agents/`,
and the fixture count assertion.

## Audit dispositions

The per-file and per-test dispositions of `test-audit.md` §3 and §6 are the
working authority for U5/U6/U7. Where they differ from the plan's class column,
the audit disposition wins and the plan is read as refined by this document.

## GREEN U2/U3 boundary (2026-11-21)

The RED `tests/test_020_001_renderer.py` exercises the renderer through
`prepare` (via `_020_001_support.run_prepare`), not at module level. U2 delivered
the module (commit `b8bd3791`, 269 lines, only that file) and verified it with an
ad hoc script, but the focal tests cannot go green without the `prepare` wiring,
which is U3. The orchestrator merges the renderer-test gate into U3: U2 is
accepted as the module delivery; U3 owns the wiring, the entry builder, the
transaction/retirement and the source checks, and must make the renderer,
prepare, parity and source tests green. No test edit is authorized.

## U2 packet disposition (2026-11-21)

The U2 packet `...-implementer-green-001` was dispositioned `abandoned` after its
dispatch returned a legitimate blocked report. Cause: the published request
declared `write_scope root=skills/cdad-cycle/scripts/cdad_opencode_config.py`;
`--write-scope CLASS=SELECTOR` always yields a directory `root`, and once the
role created that file the scope revalidation in `receive` refused it. That is
an orchestrator packet defect, not a role defect. The delivered module (commit
`b8bd3791`) is accepted; U3 was re-prepared as `...-implementer-green-002` with
the directory root `skills/cdad-cycle/scripts`. Rule for future packets: a
single-file write scope is expressed with the smallest directory root that
contains it, never with the file path.
The role's FINAL TEXT is preserved byte-identically at
`.cdad-execution/inbox/020-001-project-permissions-in-config-implementer-green-001/report.md`
(the packet has no receipt, so no materialized copy under `docs/specs/` exists).

## U3 verification and result-round 1 (2026-11-21)

Verified by the orchestrator at `5e48b61d` (330 insertions in
`skills/cdad-cycle/scripts/cdad_packet.py`, only that file).

**The 7 focal failures are test defects, each confirmed from its traceback:**

1. `prepare::test_pc1_pc2_config_record_and_no_agent_copies` — the tree-wide
   PC-2 check filters `name.startswith("cdad-")`, so it catches
   `docs/cdad-policy.json` (a policy file). It must match agent copies
   (`cdad-*.md`), never any `cdad-*` name.
2. `prepare::test_pc12_refusal_is_atomic`,
   `prepare::test_pc12_retirement_intact_modified_foreign`,
   `source::test_f1_missing_packet_agent_refused_named`,
   `source::test_f7_no_source_with_copies_refused` — the before/after snapshot is
   taken before the harness materialises its execution context, so the
   comparison counts the harness's own `.cdad-execution` tree. The PC-8
   "writes nothing" assertion must compare the project-visible tree after the
   context exists (or exclude the operational tree), not the harness's setup.
3. `parity::test_pc4_dot_env_family_named_subtests` — the last assertion
   compares a filename-order list with `sorted(...)`; both sides must be
   `sorted`.
4. `parity::test_pc4_verdict_parity_all_roles_actions_paths` — the harness
   policy adds `tests/exact_test.py`, which the frozen pre-change baseline
   lacks, so the expected block differs by one `edit` deny. The oracle must bind
   the frozen baseline's policy, or the harness must not add a file the baseline
   does not have.

None of the seven changes an asserted promise; no product change is authorized
for them.

**D11 XDG amendment (measured, see `decisions.md`).** The runtime reads
`$XDG_CONFIG_HOME/opencode/agents` when set and XDG wins for a repeated id. The
source resolution becomes the union (XDG first, then HOME) and the suite's
isolation must seed both directories. New RED: the XDG union test.

**F2 with no record.** A project cloned without `.cdad-execution/` carries the
owned entries but no record. Fail closed stays (the render differs after a
policy change and there is nothing recorded to trust), and the message must name
the real cause — no render record — not "differs from the recorded hash".
`test_004_002_t7_private_paths` currently expects success; it is reworked in U7
to expect the named refusal and the remedy.

**F1 and stack variants (`010_002`).** `F1` stands: an id that would be declared
must have an installed source, or its entry would create an allow-all primary
agent. A non-empty `stack` derives `cdad-<role>-<stack>`, so a stack project
must have that variant installed (or declare `CDAD_OPENCODE_AGENTS_DIR` with
it). `010_002_documentary_role_integration` and `_properties` encode the retired
project-local derivation; they are reworked in U7. The operational consequence is
recorded for the epic's closure notes.

**The 46 new failures outside the focal set are expected unit work, not U3
defects:** derived-copy assertions (U7), the adapter's `.opencode/agents`
precondition (U6), and the stack derivation (U7). Files discovered beyond the
31-file inventory and added to U7's rework set:
`test_004_002_t7_private_paths.py`, `test_006_001_t3_concurrency.py`,
`test_006_005_u2_opencode_module.py`, `test_006_005_u6fix5_write_ahead.py`,
`test_006_005_u6fix8_version_by_observation.py`,
`test_007_004_termination_not_success.py`, `test_008_001_home_xdg_isolation.py`,
`test_010_002_documentary_role_integration.py`,
`test_010_002_documentary_role_properties.py`. The first six belong to U6/U7 per
whether the assertion is the adapter's precondition or the retired artifact.

**Process rule (U3 packet).** The D11 amendment was registered while the U3
dispatch was in flight, so `receive` refused the receipt: it verifies the
contract digest against the current bytes. The delivery is accepted by
disposition with its report preserved in the inbox. Receive a delivery before
amending the contract it was dispatched against.

## U5b adjudication — the 007-006 project-DRIFT family (results round 3/3)

The role stopped before modifying anything and asked for an explicit decision. It
is right: the packet named the manifest and COHERENT clauses but did not dispose
of the whole project-DRIFT family. The governing facts: D4 retires the derived
copies and the manifest, the version check therefore reports
`NO-PROJECT-AGENTS` for the `project` leg (observed), and spec §7 says the
version-check output is **observed, not fixed**; 020-002 owns the version leg.
The `project`-leg DRIFT premise is unreachable, and the product's remaining
"next prepare republishes" text is dead code recorded as observed.

Dispositions, test by test:

1. `test_republish_agents_repairs_project_drift_without_cycle_changes` (PC-08) —
   **replace the premise, keep the unit's real promise.** The fixture keeps the
   v2 simulated install; `republish-agents` must succeed, publish the same block
   `prepare` would, leave the cycle untouched (state, packets, continuity,
   situation), and the status must report `version.verdict ==
   "NO-PROJECT-AGENTS"` (absence, never incoherence, no resolution clause). The
   name may change accordingly.
2. `test_republish_agents_inherits_installed_model_and_is_idempotent` — retire
   the model clause (PC-1/I-1); keep idempotency on the new block (same bytes,
   same mtime).
3. `test_republish_agents_preserves_existing_derivation_guards` —
   `missing-source`, `policy-illegible`, `policy-mismatch`, `context-unreadable`
   stay as they are. The four artifact guards are re-pointed, never deleted:
   `hand-modified-derived` → a hand-modified owned entry (F2) in the config;
   `destination-read-only` → the config path read-only; `second-destination-
   directory` → a directory at the config path; `manifest-write-failure` →
   an injected failure writing the config. Each keeps its promise: refusal with
   no partial write and no cycle change.
4. `test_status_preserves_prepared_situation_and_exposes_independent_drift_
   resolution` (PC-11) — keep the "prepared situation preserved" half; retire
   the "independent drift resolution" half (no project artifact can drift).
   Substitute: with a prepared packet, the status keeps naming the packet and
   its situation, and the version field reports `NO-PROJECT-AGENTS` with no
   resolution clause.
5. `test_prepared_begin_and_project_drift_recovery_both_orders` (PC-12) — keep
   both orders and their recoverability (state, packets, continuity intact);
   drop the project-DRIFT premise and assert the observed verdict after each
   order.
6. Every withdraw test is unchanged.

The simulated-install fixture that stages `skills/` and `agents/` is authorized
test staging. This is results round **3 of 3**: after it closes, no further
correction round of this family without a recorded unmet-promise adjudication.

## U7b2 corrections (2026-11-22)

The role rejected two clauses of the packet, both correctly:

1. **The R2/R7 clauses belonged to `test_004_002_t5_reviewfix.py`**, handled in
   U7a. `tests/test_006_005_reviewfix.py` holds B-1 (3 tests), B-2 (3) and B-3
   (3); it has no R-tests. Only `TestB1RoleBarrierWins` is migrated to the
   composed view; B-2 and B-3 are unchanged.
2. **`test_006_005_u3b_derived_temporary_permission.py` is not deleted whole.**
   The PC-6 parity test covers an ordinary temporary root (including
   `.cdad-execution/tmp/x` and `scratch/work/a.txt`) but not the two collision
   promises. Those stay, re-pointed to the config block:
   `test_pd24_private_path_overlapping_temporary_root_wins` and
   `test_pd24_derived_directory_overlapping_temporary_root_wins`. The other four
   retire: `test_pd24_declared_temporary_root_is_allow_in_edit_map`,
   `test_pd24_no_other_path_gains_permission`,
   `test_pd24_publication_path_and_manifest_are_unchanged` (manifest retired) and
   `test_pd24_empty_list_keeps_todays_edit_map` (covered by parity).

## Review 001 adjudication (2026-11-22)

- **F-1 (blocking): accepted.** PC-15 and D10 are amended: the installed file
  is required; an owned entry alone is never accepted. The adapter and the
  delegation test change in a review-fix round (test first, then product).
- **F-2 (optional): waived by the delegated owner, with the reviewer's
  structural capture as evidence.** The `debug agents` comparison proves the
  body/mode/model prefix is preserved and the block is last for the five entry
  roles; a live denied read needs an interactive session and is recorded as a
  declared limit, together with the evaluator/runtime matching abstention.
- **F-3 (optional): accepted as debt, closed in substance by F-1.** Stale
  entries may remain when the source disappears, but the adapter no longer
  dispatches on them; 020-002 owns removing the created files.
- **F-4 (nit): accepted.** The 007-006 guard's cause regex is tightened in the
  review-fix test round.
- **F-5, F-6 (nit/FYI): accepted.** The spec text is aligned with the code
  (`realpath` for both dedup and F6; the F1/F4 overlap noted), no behaviour
  change.
- **F-7 (FYI): accepted as disclosed.** The extra publication-site hardening
  is small, tested and was reported by the implementer.
