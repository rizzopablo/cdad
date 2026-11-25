# Auditoría U1 — ronda 3 de 3

**Resultado: parcial; requiere adjudicación del orquestador.** No autoriza todavía el retiro de los tests ni RED. Se agotó la ronda ordinaria indicada en el paquete; no autorizo una extensión.

La validación manual de ruta C confirmó que el paquete publicado coincide con su render canónico y que la identificación renderizada coincide con la recibida. No tuve una captura literal nativa del mensaje para alimentar `intake`; **no afirmo validación automatizada del dispatch recibido**.

## Decisiones verificadas

Las referencias anteriores a 020-002 son contractuales históricas; los números PC sin prefijo corresponden a la spec 020-002.

### Tests de republicación 020-001

| Test | Disposición | Motivo y protección |
|---|---|---|
| `tests/test_020_001_republish.py::RepublishCase::test_pc14_republish_no_copies_same_block_as_prepare` | **Retirar**, tras aprobación | Comparaba la salida de dos interfaces. PC-1 retira una de ellas, de modo que esa equivalencia deja de ser una promesa. La ausencia de copias en prepare permanece verificada en `test_020_001_prepare.py:94–124`. |
| `tests/test_020_001_republish.py::RepublishCase::test_pc14_second_republish_same_bytes_no_write` | **Retirar**, tras aprobación | La idempotencia de una segunda *republicación* muere con el verbo. La promesa vigente de prepare queda en `test_020_001_renderer.py:318–357`, que compara bytes y mtimes de config y registro. |
| `tests/test_020_001_republish.py::RepublishCase::test_pc14_source_update_changes_block_and_drops_role` | **Sustituir** | Destino propuesto: `tests/test_020_002_retirement.py::test_prepare_updates_permissions_after_installed_source_changes`. Debe preparar, completar legítimamente el paquete del fixture, cambiar una regla de la fuente instalada y volver a preparar; afirmar que la nueva regla llega a los permisos y que cambia el registro correspondiente. Sin el sustituto, el usuario podría conservar permisos obsoletos tras cambiar la fuente. El retiro de huérfanos ya se comprueba en `test_020_001_renderer.py:257–285`, y las claves ajenas en `:360–380`. El destino requiere **verde y sensibilidad** antes de retirar el original. |

`test_020_001_renderer.py:139` cambia la **política**, no la fuente instalada; no acredita por sí solo el reemplazo de la última prueba.

### Withdraw y pruebas mixtas 007-006

| Test | Disposición | Cambio |
|---|---|---|
| `test_republish_agents_repairs_project_drift_without_cycle_changes` (`:1272`) | **Retirar**, tras aprobación | La reparación independiente del drift de proyecto y la promesa de que *republicar* no altera el ciclo desaparecen con esa interfaz. La preservación de archivos ajenos durante prepare sigue en `test_020_001_prepare.py:129–162`; no se presenta como equivalencia de la operación retirada. |
| `test_republish_agents_inherits_installed_model_and_is_idempotent` (`:1325`) | **Retirar**, tras aprobación | Ya no existe la republicación cuyo segundo llamado debía evitar escrituras; prepare conserva su propia prueba de idempotencia en `test_020_001_renderer.py:318–357`. |
| `test_status_preserves_prepared_situation_and_exposes_independent_drift_resolution` (`:1391`) | **Modificar in situ** | Mantener `packet-prepared`, identidad, `validate-packet` y, tras withdraw, `execution-active → resume` sin ruta al paquete retirado. Sustituir `NO-PROJECT-AGENTS` por evidencia de instalación vigente; no inventar una reparación. Coordinar el fixture y veredicto con U2. |
| `test_withdraw_and_republish_respect_suspended_units` (`:1440`) | **Modificar in situ** | Eliminar exclusivamente la llamada y aserciones de republicación (`:1471–1476`); mantener rechazo de withdraw y replay, árbol intacto, registro de suspensión y proyección de alternativas. |
| `test_prepared_begin_and_project_drift_recovery_both_orders` (`:1496`) | **Sustituir** | Destino propuesto: `tests/test_007_006_withdraw_and_republish.py::test_withdraw_during_installation_drift_preserves_continuity_and_allows_prepare`. Con un desacuerdo de instalación **válidamente demostrado**, afirmar withdraw exitoso, checkpoint enlazado al begin y conservación de su evidencia, bytes del paquete intactos, transición registrada y prepare posterior con nuevo paquete `prepared`. Sin esto, withdraw podría quedar bloqueado o dañar continuidad ante drift. El fixture de desacuerdo y su señal requieren coordinación con U2; **verde y sensibilidad antes del retiro**. |

### HOME lazy

`tests/test_008_001_home_xdg_isolation.py::TestPC2LazyOrigin::test_pc2_global_agents_origin_follows_current_home`: **modificar in situ**, reemplazando en el driver de `:415` la sonda retirada por la fuente sobreviviente `_opencode_agents_sources`, y adaptando las aserciones a su resultado real sin perder la comprobación de dos cambios de HOME en el mismo proceso ni los marcadores publicados (`:477–484`). El driver también es usado por `test_pc2_precedence_override_activation_fallback`; debe mantenerse funcional. La equivalencia necesita ejecución y sensibilidad antes de retirar la sonda anterior; no he ejecutado esa verificación.

## Ocho guardas: lo resuelto y lo que bloquea

Todas pertenecen a `tests/test_007_006_withdraw_and_republish.py::test_republish_agents_preserves_existing_derivation_guards`.

| Variante | Evaluación |
|---|---|
| `[missing-source]` | La negativa genérica de *republicar* muere con el verbo. **La seguridad de prepare sobrevive**, pero no es idéntica: con copias propias se rechaza sin escrituras (`test_020_001_source.py:327–346`); sin copias se advierte con rc=0 (`:349–370`). No trasladar ciegamente el rc anterior. |
| `[policy-illegible]` | La ejecución de republicar muere; no acredité una aserción recuperable de prepare que verifique la política ilegible y el árbol sin cambios. **Bloqueo de disposición.** |
| `[policy-mismatch]` | Igual: no acredité una prueba equivalente para discrepancia con la política aceptada y ausencia de escrituras. **Bloqueo de disposición.** |
| `[context-unreadable]` | Igual: no acredité la protección equivalente del contexto de ejecución ilegible. **Bloqueo de disposición.** |
| `[hand-modified-derived]` | Aunque el nombre sugiere una copia, la fábrica modifica **config** (`:710–716`). La protección vigente está en `test_020_001_renderer.py:182–214`: rechazo nombrando el agente, config y registro intactos. La obligación específica de republicar muere con el verbo. |
| `[destination-read-only]` | El fallo de escritura de republicación muere; PC-9 conserva rollback de prepare. No acredité una prueba equivalente ni que el fixture chmod discrimine bajo el usuario del runner. **Bloqueo de disposición.** |
| `[second-destination-directory]` | La fábrica convierte el destino config en directorio (`:745–750`), no demuestra por sí sola fallo del segundo destino de prepare. PC-9 conserva transacción/rollback; no acredité su equivalente exacto. **Bloqueo de disposición.** |
| `[manifest-write-failure]` | Pese al nombre, bloquea el temporal de **config** (`:753–759`), no el manifiesto. La publicación de republicación muere; no acredité el rollback equivalente de prepare ante ese fallo. **Bloqueo de disposición.** |

Estos bloqueos no autorizan eliminar las variantes ni inventar cobertura. El orquestador debe adjudicar los casos con evidencia recuperable o disponer una vía legítima para completarla.

## Helpers

- `tests/_020_001_support.py::run_republish`: **retirar** únicamente después de disponer sus consumidores; la ronda 2 identificó como único consumidor `test_020_001_republish.py`.
- `_assert_republish_surface` y `_republish` en `test_007_006_withdraw_and_republish.py`: **retirar** únicamente después de disponer `:1272`, `:1325`, las ocho variantes de `:1362`, `:1440` y `:1496`, incluyendo sus fábricas y órdenes.
- `_run_order_republish_first` y `_run_order_withdraw_first`: su composición de dos órdenes desaparece con republicación; retirar solo después de que exista y se acredite el sustituto de `:1496`.
- Las ocho fábricas `_guard_case_*` y `_stage_changed_permissions` no deben retirarse todavía: dependen de las disposiciones bloqueadas anteriores.
- `append_agent_rule` **no es exclusivamente de republicación**; no retirarlo por asociación. Los helpers de instalación/drift tienen otros consumidores, entre ellos `:1391` y el sustituto propuesto: su disposición final depende de esos cambios.

## Delta de inventario: parcial, no materializable

**Altas propuestas:**

1. `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes` — **Añadir**, PC-1: ayuda sin verbo, rechazo de parser rc=2 y ausencia de escrituras. Sin esta prueba, el usuario podría seguir encontrando o invocando la interfaz retirada.
2. `tests/test_020_002_retirement.py::test_prepare_updates_permissions_after_installed_source_changes` — sustituto POST-AUDIT de `:101`.
3. `tests/test_007_006_withdraw_and_republish.py::test_withdraw_during_installation_drift_preserves_continuity_and_allows_prepare` — sustituto POST-AUDIT de `:1496`, sujeto al fixture de U2.

**Bajas candidatas:** los tres nodeids de `RepublishCase` y los tests de `:1272`, `:1325`, `:1362` y `:1496` identificados arriba. La baja de `:1362` está bloqueada; las de `:101` y `:1496` están condicionadas a sus sustitutos.

**Modificaciones candidatas:** los tests de `:1391`, `:1440` y `TestPC2LazyOrigin::test_pc2_global_agents_origin_follows_current_home`, más el driver compartido. No añadir la prueba de PC-2 propuesta en ronda 1: la ronda 2 identificó protección combinada existente en prepare y renderer.

Este delta **no es completo**: faltan disposiciones de guardas y la comprobación final de consumidores/helpers. No debe materializarse como inventario definitivo.

## Revisión y evidencia pendientes

Ningún test público citado establece por sí solo la **eliminación completa de la cadena interna muerta** ni la **retención de los lectores de migración**. PC-2 exige revisión independiente del diff y de referencias para ambas cosas.

- **Comandos ejecutados:** ayudas de `cdad_packet.py`; `validate-packet` con el request, paquete y contexto identificados; `render --route C`; búsquedas limitadas a tests y lecturas de los inputs indicados.
- **Salida relevante:** `validate-packet` terminó sin error; el render de ruta C coincidió con la identificación recibida.
- **Tests ejecutados:** ninguno. **Suite completa no realizada**; este informe no afirma verde ni sensibilidad.
- **Archivos modificados:** ninguno. **Commit:** ninguno.
- **Aislamiento:** no leí código de implementación.
