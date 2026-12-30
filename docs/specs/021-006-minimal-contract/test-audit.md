# test-audit.md — 021-006-minimal-contract (Stage 3 AUDIT)

**Result:** the existing tests can all stay as they are. None checks the three new promises, so I propose **three new tests, one per promise**, for RED. There is no maintenance of current behaviour for POST-AUDIT.

- **Round:** audit family, round 1 of 2. No stop or escalation condition.
- **Still required:** approval of this audit, an independent review of the test-to-promise mapping, then RED.
- **Contract:** `docs/specs/021-006-minimal-contract/spec.md`, sha256 `aca349fb…4dd5a` (matches).
- **Revision:** `2b79ae111cc11a0e21e3734f08efd79ff0a0eb85`.
- **Baseline:** 80 tests pass in the ten modules of spec §6, and 43 pass in seven other relevant modules.

## 1. What is missing

| Promise | Already protected | Missing: without this test, the user… | Disposition |
|---|---|---|---|
| **PC-1** The architect's instruction asks for a minimal but sufficient contract | Template shape, stage 2 gates, handoff and re-entry structure, packet composition and size | …could get a release where drafting still asks for every variant and coverage case, or where the manual template only works with `sources/` or generated agents | **Añadir** (RED) |
| **PC-2** Draft review assesses both excess and omission | Reviewed object and digest, finding classes, confidence threshold, abstentions, "never approve the draft", draft-review re-entry | …could receive a draft verdict that says nothing about minimality, because no checklist, packet or stage reference asks for it | **Añadir** (RED) |
| **PC-3** Same default in both runtimes, the shipped guidance and this repository | Deterministic generation; tracked Claude Code agents equal fresh generation | …could use an OpenCode or Odoo agent without the new duty, follow a pointer to a file they never received, or find no declaration in this repository | **Añadir** (RED) |

## 2. Proposed new tests

All three go in `tests/test_021_006_minimal_contract.py`. They are new protection, not replacements. Assertions look for stable markers, not exact prose.

1. **`test_pc1_architect_contract_asks_only_principal_conditions`**
   - The shipped spec template has an application explicitly marked "of R1". It keeps `deferred-hardening` and the R7 reference, and does not depend on `sources/`.
   - These consumers route to R1: stage 2, the Draft handoff prompt, the architect spec-draft re-entry checklist, the `architect-draft` packet and `cdad-spec-and-test`.
   - The packet also names the architect instructions that carry the rule.
   - The legacy skill points to the template application.
2. **`test_pc2_draft_review_assesses_minimality_and_sufficiency`**
   - The reviewer's R3 rule assesses the draft against R1, and the draft duty references it.
   - Stage 2 draft review, stage 4, the `reviewer-plan-review` packet and the draft-verdict re-entry checklist route to R3.
   - The checklist asks for the minimality assessment explicitly.
3. **`test_pc3_default_reaches_runtimes_shipped_guidance_and_repository`**
   - All eight architect and reviewer agents (two runtimes, generic and Odoo) carry their R1 or R3 duty.
   - The eight tracked files equal fresh generation into a temporary folder.
   - Shipped pointers do not rely only on a `sources/` path.
   - README names both owners.

**Left to contextual review, with no test:**
- Whether the wording really keeps only indispensable conditions.
- The two witness decisions: a coverage-only variant is excluded, and a distinct promised failure outcome stays.
- Whether removing a needed guarantee would be rejected as "simplification".
- Whether excess detail stays optional by default.
- Whether any consumer defines a competing criterion.
- Whether each route is usable with only its own guidance.

**RED is not yet verified.** I have not read the product files, so some markers may already exist. Each test must fail at RED with an assertion about the missing behaviour; a marker that is already green is a retention check, not RED evidence.

## 3. Existing tests: all **Mantener**

Every test listed has the single disposition **Mantener**. None is Extender, Sustituir, Consolidar or Retirar. Names omit the `test_` prefix.

### Ten modules of spec §6 (80 tests)

**`test_cdad_generate.py` (10), PC-3 regression: determinism, failure handling and generated content**
`postcondition_2_identical_runs_are_byte_identical`, `postcondition_3a_incomplete_or_duplicated_section_fails_cleanly`, `postcondition_3b_duplicated_shared_block_fails`, `postcondition_3c_unsupported_combinations_fail`, `postcondition_4_manifest_hashes_sources_and_regeneration_command`, `postcondition_4_orchestrator_contract_is_composed_once_with_all_role_rows`, `pd_1e_generated_agents_carry_no_model_line`, `pd_7a_generated_orchestrators_name_no_model`, `postcondition_15_generated_agents_make_no_unbacked_sandbox_promises`, `postcondition_16_generated_agents_declare_legacy_loads_and_dual_path`

**`test_role_packet_consumers.py` (5), packet delivery and role boundaries**
`p6_installs_documented_consumer_entrypoint`, `p6_installed_cli_from_consumer_matches_source_bytes_and_results`, `p3_p6_base_consumers_use_rendered_packet_without_cycle_reload`, `p3_critical_opencode_permissions_survive_consumer_migration`, `p6_readme_and_installer_help_publish_python3_dependency`

**`test_006_006_u2_review_procedure.py` (7), PC-2 retained review obligations**
`pd6_pd12_u2_substage_reviewed_object_is_not_the_plan_alone`, `pd6_u2_substage_requires_the_dictamen_to_name_the_object_and_its_digest`, `pd12_u2_role_rule_names_the_contract_declared_object_with_its_form`, `pd12_u2_substage_keeps_its_vigente_obligations`, `pd12_u2_role_rule_keeps_its_vigente_obligations`, `pd12_control_negative_u2_substage_is_a_consumer_not_a_second_home`, `v5_pd12_u2_reviewer_static_block_is_measured_and_below_the_ceiling`

**`test_004_003_t2_plan_review.py` (5), the plan-review packet, also on the installed product**
`pd2_plan_review_packet_carries_plan_not_only_the_spec`, `pd3_plan_review_emission_carries_no_approval_marking`, `pd4_plan_review_runs_on_the_reviewer_role_only`, `pd9_plan_review_request_declares_the_full_encargo`, `pd4_installed_product_renders_plan_review_without_source_repo`

**`test_006_006_u3_review_route_and_gate.py` (12), review route, gate and authority**
`pd10_stage2_exit_gate_names_the_dictamen_artifact_and_the_blocker_condition`, `pd10_stage2_declares_the_draft_review_subphase`, `pd10_stage2_states_the_declared_form_of_the_exemption`, `pd10_skill_gate_2_to_3_names_the_dictamen_artifact_and_the_blocker_condition`, `pd10_skill_cycle_map_names_the_draft_review`, `pd10_reentry_has_the_draft_verdict_reentry`, `pd10_handoff_template_declares_the_form_and_the_double_identity_flags`, `pd10_control_negative_handoff_template_does_not_restate_the_procedure`, `pd16b_reentry_declares_the_compatibility_policy_between_revisions`, `pd16b_reentry_declares_the_two_exits_of_the_compatibility_policy`, `pd10_control_negative_vigente_approval_without_dictamen_is_not_rejected`, `pd10_control_negative_without_approval_the_same_prepare_is_rejected`

**`test_005_007_t1_progressive_detail_rule.py` (5), stage 2 and progressive detail**
`p1_pd1_canonical_home_declares_detail_marker_and_closed_values`, `p2_pd1_pd2_planned_fields_and_validation_plan_scoping`, `p3_pd12_format_section_41_declares_field_by_reference`, `p4_pd12_reviewer_plan_review_consumes_marker_by_reference`, `p5_pd12_single_source_no_second_copy_of_closed_value_set`

**`test_006_006_u4_reviewer_role_agents.py` (13, parametrized cases counted), reviewer role and agents**
`pd11_role_source_contract_row_declares_stages_2_and_4`, `pd11_role_source_contract_row_declares_the_plan_review_artifact`, `pd11_role_source_contract_row_says_the_draft_review_is_part_of_the_role`, `pd11_role_source_directive_names_the_review_of_an_unapproved_draft`, `pd11_generated_reviewer_agents_carry_the_declaration` (4 cases), `pd11_promoted_reviewer_agents_carry_the_declaration` (4 cases), `pd11_make_staging_is_deterministic_across_two_runs`

**`test_005_007_t6_templates.py` (4), PC-1 retained template shape**
`case1_pd5_spec_template_opens_from_user_journey`, `case2_pd6_feature_plan_template_block_validates_with_product`, `case3_pd6_pd10_stage2_references_template_and_use_acceptance_recipe`, `case4_pd12_single_source_format_and_rule`

**`test_006_004_u3_principle_single_source.py` (15), single-owner pattern, role duties and packet size**
`pd10_the_canonical_file_exists_and_carries_the_principle_and_its_limit`, `pd10_the_normative_text_of_the_principle_lives_in_exactly_one_installable_file`, `pd10_no_installable_surface_copies_the_principle_text`, `pd10_the_architect_source_names_its_duty_and_points_to_the_canonical_owner`, `pd10_the_architect_static_block_carries_the_duty_and_the_pointer`, `pd10_the_reviewer_source_names_its_duty_and_points_to_the_canonical_owner`, `pd10_the_reviewer_static_block_carries_the_limit_and_the_pointer`, `pd10_the_reviewer_criterion_names_the_four_consequences_and_the_limit`, `pd8_stage4_review_names_the_alignment_check_against_docs_adr`, `pd8_stage4_review_names_the_respect_check_for_the_role_decisions`, `pd10_skill_md_references_table_has_the_row_of_the_new_file`, `pd13_the_generated_agents_carry_the_duty_after_make_agents`, `pd13_the_promoted_agents_of_the_repo_carry_the_duty`, `pd13_make_staging_is_deterministic_across_two_runs`, `pd13_the_static_block_of_the_fourteen_role_substage_pairs_is_under_the_ceiling`

**`test_014_001_suite_evidence_defaults.py` (4), evidence policy, unchanged by this unit**
`A_defaults_inequivocos_y_autorizacion_suficiente`, `B_cierres_honestos_ante_resultados_incompletos_o_adversos`, `C_politica_llega_coherentemente_a_todas_sus_entradas`, `D_costo_y_entorno_explicitos_sin_exenciones_implicitas`

### Seven further modules (43 tests)

I recommend adding these to the focused regression. Spec §6 allows it for a named consumer or risk.

**`test_005_004_t1_dispatch_tool_name.py` (7). Risk: tracked Claude Code agents differ from fresh generation (in the idempotence test)**
`pd1_i_cc_orchestrator_declares_agent_dispatch_tool`, `pd1_ii_no_cc_agent_declares_task_as_dispatch_tool`, `pd1_ii_opencode_side_keeps_its_tool_name`, `pd1_iii_adapter_owns_the_cc_dispatch_tool_name`, `pd1_iii_adapter_and_derived_orchestrator_name_the_same_tool`, `pd1_iv_generator_staging_is_idempotent`, `pd1_iv_ten_cc_agents_keep_their_tools_lines`

**`test_004_003_t5_reentry_equivalence.py` (8). Consumer: `re-entry.md`**
`pd5_reentry_cites_registered_run_when_equivalence_shown`, `pd6_material_change_forces_new_run_and_declares_uncertainty`, `pd7_focal_objects_local_transversal_expands`, `g3_skill_md_carries_orchestrator_conduct`, `pd10_reentry_reconciles_two_attempts_with_new_info_or_no_progress`, `g2_stage3_tdd_gate_cites_the_equivalence_clause`, `d4_skill_md_references_reentry_rule`, `d4_stage4_review_references_reentry_rule`

**`test_005_005_t2_docs_policy.py` (6). Consumers: re-entry and packets**
`pd8_single_evidence_policy_section_with_five_points`, `pd9_no_per_green_full_suite_retake_and_consumers_reference_policy`, `pd10_canonical_packet_aligned_to_policy` (3 cases), `pd11_dated_amendment_of_pd17_with_pin_decision`

**`test_005_006_t4_readme.py` (2). Consumer: README**
`pd11_readme_guided_start_section_short_statement_and_procedure_reference`, `inv6_no_long_prompt_block_and_no_template_for_the_start`

**`test_010_004_t4_red.py` (2) and `test_010_004_t6_b1_guard.py` (1). Risk: editing `architect.md` damages its shared intake block**
`pc03_pc12_dispatch_surfaces_name_the_route_c_path`, `pc12_declaration_and_derived_orchestrators_survive_regeneration`, `b1_intake_core_and_derived_role_agents_keep_c_v2_and_a_plus_c_rejection`

**`test_role_packet_render.py` (17). Consumer: packet composition and the 12,000-byte limit**
`p1_all_role_substage_pairs_render_and_validate`, `p1_excludes_representative_other_role_and_substage_sources`, `p1_p3_each_pair_matches_public_instruction_sources_byte_for_byte`, `p1_repeated_render_is_byte_deterministic`, `p1_static_instruction_block_is_delimited_and_within_12000_bytes`, `p2_metadata_is_canonical_and_matches_request`, `p2_paths_inputs_and_symlinks_are_rejected`, `p2_validate_packet_rejects_tampered_body_metadata_and_hash`, `p3_exact_file_scopes_are_accepted_for_declared_implementation_and_docs`, `p3_forbidden_role_scopes_are_rejected`, `p5_render_rejects_each_active_packet_request_mismatch`, `p5_metric_accepts_all_four_closed_outcomes`, `p5_metric_accepts_distinct_configured_and_reported_models`, `p5_metric_accepts_unknown_nulls`, `p5_metric_rejects_identity_and_numeric_errors`, `p5_metric_rejects_valid_rfc3339_end_before_start`, `p1_p2_seeded_100_valid_requests_are_deterministic_and_canonical`

## 4. Risks for GREEN

- **Packet size is not tight.** The largest static block is `reviewer/plan-review` at 6151 of 12000 bytes; `architect/draft` is 4522.
- **Opening sentence:** the first sentence of the `reviewer-plan-review` packet must still name both spec and plan.
- **Headings:** existing tests take the first draft-review heading in `re-entry.md` and stage 2, and the first `plan-review` section in the handoff prompts. A new similar heading placed earlier would change what they check.
- **Tracked OpenCode agents:** my search found no existing byte comparison against fresh generation for the role agents. The PC-3 test covers the eight affected files.

## 5. Live inventory and map

- **`python3 scripts/cdad-suite.py validate`:** rc=0, `status: ok`, 2226 collected tests, 268 modules, 31 map entries.
  - It also lists three pre-existing placeholder targets and a pending timing target.
  - This shows structural consistency only, not that the tests protect the behaviour.
- **The ten §6 modules** are all inventoried as `mantener`; a search of the map entries for them found none.
- **Delta from this audit:** none.
- **Delta expected at RED**, for the orchestrator to record:
  - Three test ids in `tests/test_021_006_minimal_contract.py`.
  - Capability `orientation-planning`, contract `docs/specs/021-006-minimal-contract/spec.md`, origin "021-006 AUDIT, Añadir".
  - No map change, since nothing is replaced.

## 6. Evidence

- **Modified files:** none. **Commit:** none. `git status --short` shows only `M docs/.cdad-state.json`, which I did not edit.
- **Intake:** `cdad_packet.py intake --project-root <root> --received -` returned rc=0, `structural-dispatch`, route C.
  - I fed it the received message retyped on stdin, not a native capture, so it confirms structure only.
  - `cdad_packet.py render … | cmp - PACKET.md` returned a match.
- **Ten §6 modules:** `python3 -m pytest -q -p no:cacheprovider --tb=line <10 modules>` gave `80 passed in 27.39s`.
- **Seven further modules:** same command on those modules gave `43 passed in 133.04s`.
- **Packet sizes:** `pytest -q -s …::TestPd13StaticBlockCeiling` gave `1 passed`.
- **Isolation:** I read tests, the spec, `docs/suite-maintenance.md` and summaries of the inventory and map, and searched `docs/systemPatterns.md`. I did not open implementation files or the README; running the tests and the packet tool executes them.
- **Full suite:** not run (*suite completa no realizada*). This unit uses focused verification inside epic 021, so these results do not show repository-wide integration.