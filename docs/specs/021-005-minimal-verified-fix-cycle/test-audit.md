# test-audit.md — 021-005, stage 3 AUDIT (audit family, round 1 of 2)

## 1. Result

- **No new, extended, replaced, consolidated or retired tests.** All 33 audited tests get **Mantener**.
- **No POST-AUDIT maintenance and no manufactured RED are needed.**
- The existing focal test fails for the reported defect, and `README.md:349` is its only offender.
- I found no blocking finding, so I see no reason to use audit round 2. I authorize no extra round.

## 2. Intake and identity

- **Route:** C, with a v2 execution context.
- **Manual validation:** `validate-request` returned rc=0 and `validate-packet` returned rc=0. The full render is byte-identical to `PACKET.md` (`cmp=0`). The `--route C` identification shows the same JSON values as the dispatch.
- **Limitation:** automated `intake` was **not** run. I had no verbatim file or stdin copy of the received message, and I did not retype it. This is not a validation of the received dispatch by `intake`.
- **Revision:** `20b52bc49e1496963eada156cde136f9e2248958`.
- **Spec sha256:** `e130bf87…b8d1b`, which matches the contract.
- **Unchanged since baseline:** `git diff --stat 80814be9 HEAD -- tests README.md` is empty.
- **Protected verifier** (`tests/test_005_006_t6_owner_reviewfix.py`): sha256 `f7f6b4a7595302599a1e686fedd0147b582a4e9802d013c99420901d08e6eb48`, blob `e60d6b2180adc8342b951f4e5807d5824d209e5d`.
- **README before any edit:** blob `51b50070ec0ef21cc3eeba492bfd7781f684934d`.
- **Working tree:** ` M docs/.cdad-state.json` was already there at my first status check. I did not touch it.
- **Isolation:** I did not open `README.md` or any implementation file. The tests read them when run, and the failure message quotes line 349. `sha256sum` and `git rev-parse` only computed README's identity.

## 3. Baseline failure

Command:

```
python3 -m pytest -p no:cacheprovider -q "tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_a2_cli_invocations_derived_from_skill_dir"
```

Output (rc=1, `1 failed in 0.21s`):

```
E       AssertionError: HALLAZGO A2 violado: invocaciones del CLI en el cableado sin la ruta derivada del directorio de la skill cargada (oráculo `<skill-dir>`): README.md:349: orientation (`cdad_packet.py status`; see. Cada invocación debe escribirse con el marcador explícito `<skill-dir>/scripts/cdad_*.py` (...)
E       assert not ['README.md:349: orientation (`cdad_packet.py status`; see']
tests/test_005_006_t6_owner_reviewfix.py:157: AssertionError
```

The test collects every offender across the seven wiring files before asserting. The list has one element, so no other offender exists in that set.

This is the **initial** baseline. Under spec §5.3 it does not replace the run required after the README procedural extension.

## 4. Selection results

Each module ran as `python3 -m pytest -p no:cacheprovider -q tests/<module>.py`, with `PYTHONDONTWRITEBYTECODE=1`.

| Module | rc | Output |
|---|---|---|
| `test_005_006_t6_owner_reviewfix` | 1 | `1 failed, 4 passed in 0.14s` (only the focal test fails) |
| `test_005_006_t4_readme` | 0 | `2 passed in 0.11s` |
| `test_021_004_native_result_recovery` | 0 | `10 passed in 76.10s` |
| `test_014_001_suite_evidence_defaults` | 0 | `4 passed in 0.19s` |
| `test_013_001_criterion_coherence` | 0 | `5 passed in 0.10s` |
| `test_013_002_live_inventory` | 0 | `7 passed in 0.17s` |

- `python3 scripts/cdad-suite.py validate` returned rc=0 with `"status": "ok"`. Its separate `timing` block reports `"status": "pending"`; I am recording that and did not investigate it.
- `git diff --check` returned 0.
- **Suite completa no realizada** (feature-level cadence). These results say nothing about the rest of the suite.

## 5. Dispositions

| Test | Promise it protects | Relation to 021-005 | Disposition |
|---|---|---|---|
| **t6** `test_hallazgo_a2_cli_invocations_derived_from_skill_dir` | CLI invocations in the wiring derive from `<skill-dir>` | PC-8, PC-10; protected verifier for PC-9 | **Mantener** (unchanged) |
| t6 `test_hallazgo_a1_no_install_root_in_wiring` | No install variable in runtime wiring, README included | Regression for the README edits | Mantener |
| t6 `test_hallazgo_b1_concrete_start_command_sequence` | Concrete project-start command sequence | Surrounding wiring | Mantener |
| t6 `test_hallazgo_b2_single_version_check_not_manual_diff` | A single version check | Surrounding wiring | Mantener |
| t6 `test_hallazgo_c_project_conventions_first_cdad_labeled` | Project conventions come first | Surrounding wiring | Mantener |
| t4 `test_pd11_readme_guided_start_section_short_statement_and_procedure_reference` | Short guided-start section in README | README regression | Mantener |
| t4 `test_inv6_no_long_prompt_block_and_no_template_for_the_start` | No long prompt or template for the start | README regression | Mantener |
| 021-004 `test_recover_native_stages_exact_final_text_and_receives` | Exact final text is recovered and received | PC-6 (behavior referenced) | Mantener |
| 021-004 `..._identity_contradiction_blocks` | Contradictory identity blocks | PC-6 | Mantener |
| 021-004 `..._unattributable_dispatch_refuses` | Unattributable dispatch is refused | PC-6 | Mantener |
| 021-004 `..._incomplete_or_failed_child_never_delivers_earlier_answer` | No stale answer is delivered | PC-6 | Mantener |
| 021-004 `..._unusable_text_refuses` | Unusable text is refused | PC-6 | Mantener |
| 021-004 `..._retry_never_overwrites` | A retry never overwrites | PC-6 | Mantener |
| 021-004 `..._unavailable_or_invalid_leaves_no_effects` | A failed recovery leaves no effects | PC-6 | Mantener |
| 021-004 `..._respects_suspension_and_continuity` | Suspension and continuity are respected | PC-6, PC-5 | Mantener |
| 021-004 `..._refuses_anything_past_the_dispatch_answer` | Content after the dispatch answer is refused | PC-6 | Mantener |
| 021-004 `..._refuses_null_part_ordinal` | A null ordinal is refused | PC-6 | Mantener |
| 014-001 `test_A_defaults_inequivocos_y_autorizacion_suficiente` | Unambiguous evidence-cadence defaults | §6 cadence | Mantener |
| 014-001 `test_B_cierres_honestos_ante_resultados_incompletos_o_adversos` | Honest closure on incomplete or adverse results | PC-5, §6 | Mantener |
| 014-001 `test_C_politica_llega_coherentemente_a_todas_sus_entradas` | The policy reaches every entry point | §6 | Mantener |
| 014-001 `test_D_costo_y_entorno_explicitos_sin_exenciones_implicitas` | Explicit cost and environment | §6 | Mantener |
| 013-001 `test_A_selection_by_contribution` | AUDIT separates existing from missing protection | PC-5, reuse | Mantener |
| 013-001 `test_B_maintenance_with_post_audit_substitute` | One disposition per test | PC-5 | Mantener |
| 013-001 `test_C_coherent_instructions_without_quota_or_read` | No quota and no implementation reading | PC-5 | Mantener |
| 013-001 `test_D_budget_declared_before_campaign` | Property budget is declared first | Not affected | Mantener |
| 013-001 `test_E_authorized_only_with_clean_install` | Canonical home and authorization | §6 | Mantener |
| 013-002 `..._A_inventario_efectivo_y_validate_rc0` | Effective inventory | §6 consistency | Mantener |
| 013-002 `..._A_contratos_recuperables_y_seleccion_cubre_union` | Recoverable contracts | §6 | Mantener |
| 013-002 `..._B_clasificacion_no_es_acreditacion` | Classification is not accreditation | §6 | Mantener |
| 013-002 `..._C_mapa_inicial_B1_identificado_por_entrada` | Map entries are identifiable | §6 | Mantener |
| 013-002 `..._C_conserva_origen_y_metadatos_historicos` | History is preserved | §6 | Mantener |
| 013-002 `..._D_inventario_vivo_declarado_momentos_y_handoffs` | Live inventory moments and handoffs | §6 | Mantener |
| 013-002 `..._D_limites_y_surface_collect_only` | Limits of `surface` | §6 | Mantener |

## 6. Contract-to-verification map

| PCs | Verification | Missing protection to add |
|---|---|---|
| PC-1 to PC-4, PC-7 (promises A and B) | Contextual review. The text is semantic-only, so a phrase-matching test would be a manufactured oracle. | None executable |
| PC-5, PC-6 | Contextual review. Existing 013, 014 and 021-004 tests protect the referenced mechanisms, not the new README wording. | None |
| PC-8 | The focal test, run after the procedural extension and before the example fix | None |
| PC-9 | Dispatch and trace review, plus verifier identity (hashes in §2) | None |
| PC-10 | The focal test turns green, plus contextual review of the points below | None |
| PC-11 | Independent result review | None |

**What the focal test does not prove for PC-10** (leave these to the reviewer):

- It does not check that the `status` operation is preserved. Deleting the invocation would also pass.
- It does not check agreement with `orientation.md:25`, which I did not read.
- It does not require the `scripts/` segment exactly.
- It works line by line, so one correct `<skill-dir>` path would hide a second bare invocation on the same line.

**Note for the first README dispatch:** any new line naming a `cdad_*.py` file, for example one citing `record --recover-native` through `cdad_dispatch.py`, must use `<skill-dir>/scripts/`. Otherwise it adds a new offender and breaks PC-8. The text must also not mention `CDAD_INSTALL_ROOT`.

## 7. Inventory and map delta

**None.** No test is added, moved or removed, so `suite-inventory.json` and `pc-map.json` need no change.

The six audited modules are all inventoried with `decision: mantener`, and none of them has an entry in `pc-map.json`. The confidence for `test_021_004` is `media`; that is a classification field, not evidence of protection.

## 8. Limits

- Other test modules mention `README`. I searched them for the focused-route and lean-closing headings and found no test protecting that wording. I did not audit them in full or run them, and no named risk justifies widening the selection.
- `docs/systemPatterns.md:850` mentions the existing evidence-cadence pointer. The new PC-1 pointer is a Stage 5 obligation, checked contextually.

## Evidence summary

- **Modified files:** none.
- **Commit:** none (read-only substage).
- **Temporary logs:** `/tmp/opencode/021-005-audit/`.
- **Next step:** user approval of this audit, under the epic's delegated HITL.