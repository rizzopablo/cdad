# test-audit.md — U2, PC-3–PC-6

**Estado: propuesta para aprobación; no se modificaron tests ni se hizo commit.** La aprobación de este mapa y la verificación independiente corresponden al orquestador.

## Intake y límites

- Ruta C: `validate-packet` terminó con rc=0 y el render de identificación coincide con el bloque recibido. El runtime no proporcionó una captura nativa del mensaje completo: **no se ejecutó ni se acredita `intake` automatizado del despacho recibido**.
- No se leyó código de implementación ni el documento de producto verificado por el test documental.
- El paquete no declara número de ronda ni techo para este AUDIT. La spec propone tres rondas por familia, provisionalmente; **la ronda consumida y el techo adoptado deben confirmarse con el orquestador**, sin inferirlos del sufijo `005`.
- El análisis es estático: no se ejecutaron tests ni colección. Los nodeids parametrizados se indican por sus valores declarados y deben confirmarse con `pytest --collect-only` en el siguiente despacho autorizado.

## 1. Inventario y disposiciones

Abreviaturas: `CC` = `tests/test_005_004_t3_version_check_cc.py`; `VA` = `tests/test_005_011_t3_view_action.py`; `WR` = `tests/test_007_006_withdraw_and_republish.py`. Cada fila dispone una sola vez el test identificado.

| Nodeid existente | Protección actual y PC | Disposición y motivo |
|---|---|---|
| `CC::test_pd3_cc_leg_reports_version_when_coherent` | Líneas 197–210: project, agents, CLI y CC iguales; COHERENT/0. PC-4/5, parcialmente. | **Extender** en el mismo nodeid: construir agentes instalados efectivos y eliminar la aserción de `project`; conservar CC detectable, valor y COHERENT/0. Sin él el usuario podría recibir coherencia sin que participe CC. |
| `CC::test_pd3_cc_leg_participates_in_verdict_drift` | 232–253: CC con versión distinta y propia; DRIFT/1. PC-4/5. | **Extender** en el mismo nodeid: fuente instalada efectiva en lugar de manifiesto; conservar comparación y frontera CC. Sin él un desacuerdo CC podría ignorarse o tomar prestada otra versión. |
| `CC::test_pd3_no_cc_installation_declares_absence_and_keeps_verdict` | 273–283: CC no detectable declarado ausente y COHERENT/0. PC-5. | **Extender** en el mismo nodeid: fixture de agentes instalados efectivos. Sin él una CC ausente podría alterar indebidamente la coherencia. |
| `CC::test_pd3_missing_cc_marker_is_unknown_with_cause_not_borrowed` | 303–319: ausencia de marcador CC, causa, no versión prestada ni cero; **no comprueba actualmente el veredicto ni rc**. PC-4/5. | **Extender** en el mismo nodeid: fixture instalado y afirmar además UNKNOWN/3. Sin la ampliación una CC detectable sin evidencia podría presentarse como coherente. |
| `CC::test_pd3_existing_verdicts_unchanged_without_cc[drift-DRIFT-1]` | 325–373: DRIFT/1 y CC ausente; hoy usa discrepancia de project. PC-5. | **Extender** el parámetro existente: discrepancia real entre agentes efectivos y CLI; mantener ausencia CC. Sin él se perdería el control de DRIFT sin CC. |
| `CC::test_pd3_existing_verdicts_unchanged_without_cc[unknown-UNKNOWN-3]` | 325–373: UNKNOWN/3 y CC ausente. PC-5. | **Extender** el parámetro existente con agente efectivo y marcador requerido ausente; conservar UNKNOWN/3 y ausencia CC. Sin él la ausencia de evidencia podría volverse coherencia. |
| `CC::test_pd3_existing_verdicts_unchanged_without_cc[no-project-agents-NO-PROJECT-AGENTS-4]` | Exige el veredicto y rc retirados. PC-5 supersede esa obligación. | **Retirar** sólo este parámetro; ya no existe la obligación. El caso de vista efectiva vacía se incorpora abajo con el contrato nuevo. |
| `CC::test_pd3_checkout_without_marker_stays_unknown_f2` | 392–403: CLI sin marcador, UNKNOWN/3 y CC ausente; también exige project. PC-4/5. | **Extender** en el mismo nodeid: agente instalado efectivo y sin project; conservar el marcador CLI ausente y no prestado. Sin él un checkout sin marca podría reclamar coherencia. |
| `VA::test_pd4_non_project_leg_drift_names_leg_without_prepare_promise` | 317–350: status DRIFT nombra agents y no promete reparación por prepare. PC-6. | **Extender** en el mismo nodeid con fuente efectiva explícita y CLI distinto; comprobar `divergent_legs` basado en evidencia y ausencia de reparación por republish/prepare. Sin él status podría sugerir una reparación falsa. |
| `VA::test_pd4_absence_is_distinguished_from_incoherence_without_resolution` | 353–418: UNKNOWN frente a DRIFT, `verified=false` y no resolución; también exige NO-PROJECT-AGENTS. PC-6. | **Extender** en el mismo nodeid: retirar sólo el caso eliminado, usar marcador de raíz efectiva ausente frente a conflicto real y preservar distinción de causas. Sin él ausencia y conflicto podrían confundirse. |
| `VA::test_pd5_prepared_packet_route_names_dispatch_action` | 424–456: prepared → dispatch, alternativa `--replace-packet`, entrada continuity-reconcile. PC-6, routing conservado. | **Mantener**, mismo nodeid. Sin él el usuario podría recibir una acción incorrecta para un paquete listo. |
| `VA::test_pd5_dispatched_packet_keeps_reconcile_route` | 460–496: dispatched → reconciliar antes de repetir; ruta distinta de prepared. PC-6. | **Mantener**, mismo nodeid. Sin él podría repetirse un despacho sin reconciliación. |
| `tests/test_005_003_t2_examples_execute.py::test_pd4_reference_distinguishes_absence_from_incoherence` | 664–693: orientación nombra checker, UNKNOWN y DRIFT y distingue ausencia de incoherencia; también exige NO-PROJECT-AGENTS. | **Extender** en el mismo nodeid durante **U4a**, no U2: retirar únicamente la obligación del veredicto eliminado y conservar UNKNOWN/DRIFT y su distinción. Sin él la guía podría volver a confundir ausencia con incoherencia. |
| `WR::test_status_preserves_prepared_situation_and_exposes_independent_drift_resolution` | 1149–1189: ausencia de `resolution`, situación prepared/validate-packet y ruta tras withdraw; no afirma realmente DRIFT. PC-6 y continuidad. | **Extender** en el mismo nodeid: fixture con discrepancia efectiva demostrada y conservar todas las aserciones de continuidad y ausencia de reparación. Sin ello el recorrido de continuidad bajo desacuerdo no queda demostrado. |
| `WR::test_prepared_begin_and_project_drift_recovery_both_orders` | 1239–1299 y continuación: estado no COHERENT, continuidad/withdraw y nuevo prepare. | **Extender** en el mismo nodeid: establecer explícitamente desacuerdo entre fuentes instaladas y comprobar DRIFT, sin debilitar cadena ni retiro. Sin ello UNKNOWN podría pasar por desacuerdo y el recorrido perder su precondición. |
| `WR::test_withdraw_and_republish_respect_suspended_units` | 1195–1233: rechazo de withdraw/replay en unidad suspendida y alternativas elegibles; el nombre es histórico, no comprueba republish. | **Mantener** el nodeid: obligación de suspensión vigente, independiente de PC-3–6. |
| `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes` | Rechazo del verbo republish, ayuda y ausencia de escrituras; PC-1, no status. | **Mantener**: no duplica la ausencia de una recomendación falsa en status. |

El supuesto `VA::test_pd4_project_leg_drift_names_leg_and_resolution` aparece **sólo en el docstring** (`VA:35`); no existe como función en el archivo leído. No se propone una baja de un nodeid inexistente. El fixture congelado `tests/fixtures/installed-agents/cdad-orchestrator.md:270–271` contiene texto histórico de reparación, pero no es un test; el plan lo preserva byte a byte.

### Qué queda protegido por PC

- **PC-3:** ninguno de los tests CC/status examinados verifica la unión HOME/XDG, precedencia, realpath o contribución por ganador. Son protecciones faltantes.
- **PC-4:** CC ya protege comparación y frontera CC; faltan múltiples raíces contribuyentes, conflictos de bytes, todos los conflictos y límites de marcador de agentes.
- **PC-5:** CC protege parcialmente los tres veredictos y ausencia CC, pero con fixtures dependientes del mecanismo retirado. Falta rechazo de `--install-root`, vista vacía y eliminación observable de project.
- **PC-6:** VA protege parcialmente distinción y routing; faltan causas estructuradas con raíces/ids, conflicto interno `agents`, ausencia de inferencia por mayoría y prohibición completa de reparación falsa.

## 2. Incorporaciones propuestas: `tests/test_020_002_version_check.py`

Los siguientes nodeids son **propuestos**, no existentes. Cada uno protege una promesa observable distinta; las variantes se ejecutan dentro del mismo test cuando pertenecen a esa promesa. Todos usan HOME y XDG aislados, instalaciones simuladas, marcadores sintéticos, procesos checker/status y snapshots antes/después de los árboles observados. Los tests existentes adaptados de CC y VA conservan sus responsabilidades indicadas arriba.

| Nodeid propuesto | PC; fixture, aserción y contribución |
|---|---|
| `::test_effective_agent_view_follows_prepare_sources` | **PC-3/4.** HOME y XDG absolutos con ids únicos y repetidos de bytes idénticos, marcadores distinguibles; variante con symlink realpath duplicado, XDG relativo, y fuente explícita con `~`. Verificar precedencia explícita exclusiva, unión XDG→HOME, ganador XDG, colapso realpath y que sólo raíces con ganadores aporten marcadores; adopted root no es fallback. **Sin él**, el usuario podría comprobar una instalación distinta de la que prepare usa. |
| `::test_empty_or_unmarked_effective_view_is_unknown_with_named_sources` | **PC-3/4/5.** Fuentes vacías o ausentes; después dos raíces ganadoras, una con marcador faltante, vacío o ilegible, otra marcado, CLI conocido y CC ausente. UNKNOWN/3, fuentes o raíz faltante nombradas y ninguna marca prestada. **Sin él**, la falta de agentes o de evidencia de una raíz podría parecer coherencia. La legibilidad debe verificarse con una fixture que realmente produzca fallo de lectura en el runner; si no es reproducible, declararlo, no simular éxito. |
| `::test_conflicting_duplicate_agents_report_all_ids_and_roots` | **PC-4/5.** XDG y HOME con varios ids repetidos, bytes distintos para al menos dos, marcadores iguales a CLI; incluir duplicado idéntico como control. DRIFT/1, cada id conflictivo y ambas raíces visibles, idéntico no conflictivo. Añadir una raíz ganadora con marcador ausente y verificar UNKNOWN y que los conflictos sigan visibles. **Sin él**, markers iguales podrían ocultar contenido incompatible o un diagnóstico parcial. |
| `::test_agent_markers_respect_installation_boundaries` | **PC-4/5.** Directorio explícito arbitrario y layout `.config/opencode/agents`, con marcadores deliberadamente distintos en directorio, raíz correspondiente y ancestros ajenos. Afirmar la frontera contractual y no recorrer ancestros buscando una marca conveniente. **Sin él**, una instalación podría tomar prestada evidencia de otra. |
| `::test_retired_checker_interfaces_cannot_override_installation_evidence` | **PC-3/5.** Agentes/CLI coherentes y proyecto sin manifiesto; luego manifiesto obsoleto contradictorio. Ambos producen el mismo resultado de tres patas sin `project` ni rc=4. `--install-root` produce error de uso rc=2, sin alias ni escrituras. **Sin él**, el pin retirado o el override podrían fabricar coherencia o seguir siendo una interfaz soportada. |
| `::test_status_preserves_evidence_without_inventing_a_culprit` | **PC-4/6.** Status sobre conflicto interno de ids con marcadores coincidentes; luego CLI sin marcador y agentes/CC conocidos discrepantes; y un caso coherente. Afirmar `verdict`, `verified`, `cause`, ids y raíces en causa, `agents` en `divergent_legs` para conflicto interno, únicamente patas supervivientes sustentadas y ningún culpable deducido por mayoría sin CLI. Ausencia de reparación project/republish/prepare; snapshots sin escrituras. **Sin él**, el usuario podría actuar sobre una causa fabricada o perder el conflicto real. |

**No duplicación:** estos tests añaden las protecciones concretas faltantes identificadas en §1. La coherencia, drift, ausencia y frontera **específicas de Claude Code** siguen en los nodeids CC; la distinción general de ausencia y las rutas prepared/dispatched siguen en VA. El caso status nuevo cubre únicamente evidencia estructurada y ausencia de inferencia que aquéllos no comprueban hoy.

**Verificación adicional necesaria:** PC-5 conserva resolución CC por registro de activación antes del global y su fallback. Los tests CC leídos construyen instalación global, no un registro. Antes de RED, buscar en `tests/` el verificador existente de esa precedencia y comprobar sus nodeids; si no existe, incorporar esa protección al test CC pertinente mediante fixture de registro, sin leer implementación ni inventar el formato del registro: si el contrato autorizado no lo define suficientemente, bloquear y pedir al orquestador el input contractual.

## 3. Destinos y operaciones de migración de fixtures

- **Claude Code:** mantener los nodeids CC de §1. Sustituir `_project(... source_version/source_dir ...)` como fuente de versión por un proyecto vacío y agentes CDAD reales en la fuente efectiva aislada; `_opencode_root` debe crear al menos un agente ganador. `_run` debe fijar explícitamente HOME/XDG o la variable de fuente, sin heredar el entorno real. Mantener `_cc_home` y `_bare_home`, con marcadores CC en su propia frontera. Eliminar la aserción de pata project, no las de CC.
- **Routing 005-011:** permanecen exactamente en `VA::test_pd5_prepared_packet_route_names_dispatch_action` y `VA::test_pd5_dispatched_packet_keeps_reconcile_route`. Los dos nodeids PD-4 permanecen y se adaptan como indica la tabla; no se trasladan al archivo nuevo.
- **No hay sustitutos físicos de comportamiento vigente propuestos.** Por ello no corresponde presentar esos tests nuevos como RED sustitutiva de cobertura vigente. Las adaptaciones se hacen en los tests existentes; las incorporaciones nuevas corresponden a protecciones faltantes del contrato. Cualquier sustitución física posterior exige aprobación del mapa y POST-AUDIT con verde y sensibilidad antes de retirar originales.

## 4. Delta de inventario — propuesta, no aplicado

El inventario es `docs/specs/008-002-suite-by-capability/suite-inventory.json`, fuera del alcance de escritura de este rol.

- **Alta:** módulo `tests/test_020_002_version_check.py`, contrato `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, capacidad a confirmar por el responsable del inventario —propuesta `generation-install-permissions` y/o `orientation-planning`, según el esquema admitido—, superficies checker/status y dependencias reales de fixtures. Se proponen seis funciones estáticas; confirmar mediante la herramienta de inventario y colección real.
- **Modificaciones:** registros CC y VA para reflejar contrato 020-002 y superficies efectivas sin project; ajustar conteos al resultado real. El registro VA declara actualmente **5** nodeids estáticos, aunque la lectura encontró **4 funciones**: reconciliar con el mecanismo de inventario, sin asumir la causa. CC declara seis funciones estáticas; retirar una variante parametrizada no necesariamente cambia ese conteo.
- **Modificaciones adicionales propuestas:** actualizar la descripción/superficies del registro WR si se ajustan sus fixtures; `005-003` sólo cuando U4a realice la adaptación.
- **Bajas de módulo:** ninguna. Baja sólo del parámetro `NO-PROJECT-AGENTS/4`; no dar de baja el test ni el archivo CC.
- Ejecutar la validación de inventario en el cierre autorizado; este informe no altera ni acredita el inventario.

## 5. Evidencia y gates pendientes

**Comandos ejecutados:** `cdad_packet.py --help`, ayuda de `validate-packet`, `validate-request` y `render`; `validate-packet` con las rutas de la identificación; `render --route C`; lectura de inputs declarados y búsquedas acotadas en `tests/`. Las búsquedas incluyeron `NO-PROJECT-AGENTS`, `--install-root`, `divergent_legs`, `republish`, `source_version`, `cdad-version-check` y términos de resolución. Se inspeccionaron los hits relevantes; algunos eran comentarios históricos, fixtures congelados o contratos ajenos.

**Resultados:** validación de packet rc=0; identificación renderizada coincide. Sin ejecución de tests, sin RED/GREEN, sin archivos modificados y sin commit. **Suite completa no realizada:** AUDIT estático focal; no se autoriza inferir ningún resultado de ejecución.

**Antes de implementar:** aprobación del mapa; confirmar ronda/techo; completar búsqueda focal de la precedencia CC por registro y resolver su fixture contractual; confirmar nodeids mediante colección; ejecutar adaptaciones y RED por despachos separados. Al techo adoptado, cualquier hallazgo pendiente se eleva al orquestador para adjudicación; este informe no autoriza otra ronda.
