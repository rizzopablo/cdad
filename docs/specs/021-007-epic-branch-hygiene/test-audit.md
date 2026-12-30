# test-audit.md — 021-007-epic-branch-hygiene (AUDIT, etapa 3)

**Contrato:** `docs/specs/021-007-epic-branch-hygiene/spec.md`, sha256 `36b93962…4ca34` (verificado).
**Ronda:** 1 de 2 de la familia de auditoría. No hay condición de parada ni escalada; la segunda ronda solo se usa si hay que corregir esta.
**Estado:** propuesta pendiente de aprobación. No se modificó ningún test.

## 0. Conclusión

- Ningún test existente protege las tres promesas nuevas. Ninguno de los auditados lee `epic-discovery.md`, y los que leen etapa 5, el cierre de epic o el README vigilan otros comportamientos.
- Los 65 tests auditados se conservan tal cual (**Mantener**).
- Se propone **Añadir** tres verificadores estructurales, uno por promesa, para RED.
- No hay mantenimiento de comportamiento vigente para POST-AUDIT (nada que Extender, Sustituir, Consolidar o Retirar).

## 1. Admisión (ruta C)

No ejecuté `intake`: el despacho llegó solo como mensaje de chat, sin archivo, y pasarle una copia retecleada no está permitido. Hice la validación manual:

- `render --request REQUEST.json` es idéntico byte a byte a `PACKET.md` (`cmp`).
- `render --route C` coincide por inspección visual con la identificación recibida.
- El sha256 de la spec coincide.

No declaro validación automática del despacho recibido.

## 2. Disposición de los tests existentes

### 2.1 Selección pedida (55 tests)

| Test(s) | Qué protege hoy | Relación con 021-007 | Disposición |
|---|---|---|---|
| `test_005_006_t3_epic_features.py` (4): `test_pd12_epic_planning_assigns_epic_features_sync_owner`, `test_pd12_project_start_names_drift_and_routes_sync_to_cdad_epic`, `test_pd12_enforcement_lock_cdad_packet_epic_features`, `test_inv3_sole_state_writer_remains_orchestrator_in_sync_section` | Sincronización de `epic_features` y escritor único del estado | Archivos que no cambian. Acompaña a I-1 y I-3 solo en esa sección | **Mantener** |
| `test_005_005_t2_docs_policy.py` (6): `test_pd8_single_evidence_policy_section_with_five_points`, `test_pd9_no_per_green_full_suite_retake_and_consumers_reference_policy`, `test_pd10_canonical_packet_aligned_to_policy` ×3 (green, refactor, review-fix), `test_pd11_dated_amendment_of_pd17_with_pin_decision` | Política de evidencia | `pd9` lee etapa 5: GREEN no puede perder su referencia a la política | **Mantener** |
| `test_005_006_t4_readme.py` (2): `test_pd11_readme_guided_start_section_short_statement_and_procedure_reference`, `test_inv6_no_long_prompt_block_and_no_template_for_the_start` | Arranque guiado en el README | Guarda de regresión al editar el README. No cubre PC-7 | **Mantener** |
| `test_005_006_t1_start_procedure.py` (15): `pd1`, `pd3`, `pd4`, `pd5`, `pd6`, `pd7`, `pd8`, `pd9`, `pd10`, `pd13`, `pd15`, `inv1`, `inv2`, `inv3`, `inv4` | Procedimiento de arranque de proyecto | Archivos que no cambian | **Mantener** |
| `test_014_001_suite_evidence_defaults.py` (4): `test_A_…`, `test_B_…`, `test_C_…`, `test_D_…` | Defaults de evidencia | `test_C` lee etapa 5 y el cierre de epic: deben seguir remitiendo a la política | **Mantener** |
| `test_006_002_u2_neutral_skill.py` (4): `test_pd1_no_concrete_model_in_delegation_context`, `test_pd1_no_dispatch_tool_form_in_installable_skill_text`, `test_pd3_section4_keeps_the_seven_points_in_abstract_form`, `test_pd3_section4_names_no_runtime_tool_form` | Skills neutrales respecto del runtime | El barrido alcanza el texto nuevo de las skills | **Mantener** |
| `test_006_002_u3_runtime_references.py` (6): los cuatro `test_pd9_…` (historia preservada, sin punteros a referencias retiradas, filas fuera de la tabla, referencias retiradas del árbol) y los dos `test_pd10_…` (contrato del adaptador, regla de transporte retirada) | Referencias de runtime | Barrido del árbol instalable | **Mantener** |
| `test_006_004_u4_decisions_table.py` (9): `TemplateSection` ×2, `test_pd7_the_exit_gate_of_stage_5_did_not_gain_checkboxes`, `test_pd8_stage5_merge_names_the_upkeep_of_the_table`, `CasRule` ×2, `TextBlock` ×3 | Tabla de decisiones y regla CAS | El exit gate de etapa 5 debe conservar **7 casillas** y §5.4 su mantenimiento de la tabla | **Mantener** |
| `test_role_packet_consumers.py` (5): `permissions_survive_consumer_migration`, `use_rendered_packet_without_cycle_reload`, `installed_cli_…matches_source_bytes_and_results`, `installs_documented_consumer_entrypoint`, `readme_and_installer_help_publish_python3_dependency` | Consumidores instalados y dependencia Python | El último exige que el README siga declarando Python 3 | **Mantener** |

### 2.2 Guardas adyacentes que añadí (10 tests)

| Test(s) | Motivo | Disposición |
|---|---|---|
| `test_005_006_t6_owner_reviewfix.py` (5): `hallazgo_a1`, `a2`, `b1`, `b2`, `c` | `a1` barre el README | **Mantener** |
| `test_006_002_reviewfix.py` (4): tres `TestB1OracleSelfCheck` y `test_pd1_inv2_no_bare_runtime_model_alias_or_concrete_gateway_in_installable_skill_text` | Barrido de las skills | **Mantener** |
| `test_021_006_minimal_contract.py::test_pc3_default_reaches_runtimes_shipped_guidance_and_repository` | Exige la declaración R1/R3 en el README | **Mantener** |

**Límite:** otros módulos barren `skills/` de forma genérica y `tests/validate-consistency.sh` afirma textos de etapa 5. No los audité test por test ni corrí ese script. Conviene incluirlo en la regresión proporcional de GREEN.

## 3. Protección que falta (Añadir, para RED)

Archivo propuesto: `tests/test_021_007_epic_branch_hygiene.py`. Las comprobaciones miran ubicación y referencias, no una redacción literal.

| Verificador | Qué comprueba | PC | Sin este test, quien use la metodología… | Fallo esperado hoy (según spec §2) |
|---|---|---|---|---|
| **P1** `test_p1_epic_branch_is_defined_at_start_and_used_as_integration_target` | El inicio confirmado en `epic-discovery.md` define la rama de epic y remite a §5.6. Las secciones §5.5 y §5.6 de etapa 5 tratan el caso de la feature de epic | PC-1, PC-2 | …podría integrar cada feature de una epic directamente en la base del proyecto | No hay definición de rama y §5.5 integra en `main` sin distinguir |
| **P2** `test_p2_stage5_defines_squash_before_each_push` | Etapa 5 tiene, dentro del flujo Git seguro, una regla que une push y squash y cubre destino existente, destino nuevo y revisión de contenido sensible | PC-3, PC-4 | …podría subir los commits locales sin condensar ni sanear el árbol | La regla no existe |
| **P3** `test_p3_adoption_and_rule_are_reachable_from_their_entry_points` | E1 y el cierre de epic remiten a etapa 5. El README enlaza E1, etapa 5 y `docs/publication-policy.md`, y los destinos existen. Las referencias distribuidas no dependen de esa política local | PC-6, PC-7, PC-8 | …llegaría al inicio, al cierre o al README sin encontrar la regla, o dependería de un documento privado | Faltan las referencias. La comprobación de no dependencia es un control que puede pasar ya |

**Solo revisión contextual, sin tests:**

- **PC-1 y PC-2:** destinos sin contradicciones, base desconocida nunca inferida, consultas y reanudaciones sin rama nueva, commits locales y ramas auxiliares.
- **PC-3 y PC-4:** que las bases de publicación sean correctas, que no se reescriba lo publicado y que un hallazgo sin resolver bloquee. P2 solo prueba que la regla está y cubre esos temas, no que esté bien formulada.
- **PC-5 y PC-6:** se conservan la decisión del dueño y las alternativas de cierre, sin duplicar la regla ni ordenar un push.
- **I-1 a I-6:** contraste del diff. No propongo tests de alcance ni del menú de cierre.

## 4. Inventario vivo

**Estado actual** (`python3 scripts/cdad-suite.py validate`, rc=0, `status: ok`):

- 2229 nodeids recolectados, 269 módulos inventariados y 31 entradas en el mapa.
- Preexistente y ajeno a esta unidad: 3 `placeholder_targets` y `timing: pending`.

**Delta previsto si se aprueba** (lo materializa el orquestador tras RED; las cifras son una proyección):

- **Inventario:** +1 módulo y +3 nodeids.
  - Módulo: `tests/test_021_007_epic_branch_hygiene.py`.
  - Nodeids: los tres de §3.
  - Capacidad propuesta: `orientation-planning`.
  - Contrato: la spec de 021-007.
  - Procedencia: este AUDIT §3.
- **Mapa:** sin cambios, porque no hay sustituciones ni retiros.

## 5. Evidencia

**Archivos modificados en el repositorio:** ninguno. Solo escribí un render temporal en `/tmp/opencode/render-021-007.md`.
**Commit:** ninguno. HEAD es `87b5f1e5`. `docs/.cdad-state.json` ya figuraba modificado y no lo toqué.

**Comandos y salidas:**

```text
cdad_packet.py render --project-root . --request <packet>/REQUEST.json ; cmp … PACKET.md  → rc=0, IDENTICAL
python3 scripts/cdad-suite.py validate                                                    → rc=0, 2229 / 269 / 31, ok
pytest -q -p no:cacheprovider <9 módulos de §2.1>                                         → 55 passed in 14.24s
pytest -q -p no:cacheprovider <guardas de §2.2>                                           → 10 passed in 2.10s
pytest --collect-only <todo lo anterior>                                                  → 65 tests
git diff --check                                                                          → sin salida
```

**Suite completa:** no realizada, por la cadencia de evidencia de epic 021. La selección son los 65 tests anteriores, así que no acredita el resto de la suite.

**Aislamiento:** no abrí los cuatro archivos del producto ni código de implementación; el estado actual lo tomé de la spec §2. Sí ejecuté el CLI de paquetes y vi las líneas de `validate-consistency.sh` que devolvió mi búsqueda.