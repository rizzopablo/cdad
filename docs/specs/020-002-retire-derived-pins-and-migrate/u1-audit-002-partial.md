# Auditoría U1 — resultado parcial (ronda 2 de la familia audit)

**Ronda 2 de 3. No autoriza RED ni el retiro de tests.** No completé el mapa individual exigido para todos los tests y helpers, ni resolví cada guarda transaccional. El informe de la ronda 1 sigue vigente en sus hallazgos verificados y en todo lo que aquí no se resuelve.

## Hallazgos adicionales

### Cobertura propuesta para PC-1 y PC-2

- **PC-1 — Añadir:** `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes`. La cobertura existente examinada ejercita la interfaz anterior; no establece su ausencia de la ayuda, el rechazo con `rc=2` ni la ausencia de escrituras. Sin esta prueba, el usuario podría seguir encontrando o invocando la interfaz retirada.
- **PC-2 — No añadir el test propuesto en ronda 1:** duplica la protección combinada de:
  - `tests/test_020_001_prepare.py:94`: prepare publica config y registro, sin copias ni manifiesto.
  - `tests/test_020_001_renderer.py:65`: entradas de permisos y ausencia de claves de modelo, versión y commit.
  - `tests/test_020_001_renderer.py:387`: esquema exacto del registro y hashes.
  - `tests/test_020_001_renderer.py:318,360`: idempotencia y conservación de configuración ajena.

### Cobertura que debe preservarse antes de retirar

- `test_020_001_republish.py:101` comprueba que un **cambio en la fuente instalada** modifica los permisos renderizados. `test_020_001_renderer.py:139` prueba un cambio de *política*, no de fuente; por tanto, no acredité equivalencia. La eliminación del rol huérfano sí está cubierta por `test_020_001_renderer.py:257`, y la conservación de claves ajenas por `:360`. **Reubicar primero la protección específica del cambio de fuente en un test de prepare**, sujeto a aprobación del mapa.
- `test_007_006_withdraw_and_republish.py:1362` parametriza ocho guardas de republicación. Algunas tienen análogos de prepare identificados en la ronda 1, pero **no quedó acreditada la equivalencia de cada guarda**, especialmente los fallos de destino y publicación. No retirar el test ni sus fábricas hasta decidir qué obligaciones sobreviven y dónde se verifican.
- `test_007_006_withdraw_and_republish.py:1496` no puede retirarse sin un sustituto de comportamiento vigente: debe conservar retiro con discrepancia de instalación, continuidad y evidencia, integridad del paquete y prepare posterior. La construcción de una discrepancia válida depende de la coordinación con U2; el sustituto requiere **verde y sensibilidad** antes de retirar el original.

### Consumidores de helpers de republicación

La búsqueda limitada a `tests/*.py` encontró:

- `run_republish`: solo lo importa y utiliza `test_020_001_republish.py`.
- `_assert_republish_surface`: lo usan los tests de las líneas 1272, 1325, 1362 y 1496 de `test_007_006_withdraw_and_republish.py`.
- `_republish`: lo usan las ocho fábricas de guardas, los dos helpers de orden, y los tests de las líneas 1272, 1325, 1440 y 1496 del mismo archivo.

Pueden retirarse los helpers exclusivos **solo después** de disponer los consumidores y preservar las obligaciones vigentes señaladas. `append_agent_rule` no es exclusivo: también lo usa el archivo mixto.

## Inventario y verificación pendiente

**Alta propuesta en texto:** nodo `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes`; capacidad candidata `retirement`; contrato `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, PC-1; procedencia: comportamiento nuevo aprobado por esa spec. La clasificación y el delta completo de bajas/modificaciones quedan pendientes de adjudicación con el mapa individual; no deben materializarse como definitivos.

Los tests públicos no establecen por sí solos ni la eliminación completa de la cadena interna muerta ni la conservación de los lectores necesarios para migración. Ambas requieren la **revisión independiente de referencias** indicada por la spec.

Falta completar el mapa por test y helper de los ocho archivos solicitados, resolver las ocho guardas y el sustituto de drift, y producir el delta completo de inventario. Luego se requiere revisión independiente y aprobación. Una corrección consume la ronda 3; al alcanzar el techo, los hallazgos restantes van a adjudicación, sin extensión automática.

## Evidencia y límites

- **Validación:** `validate-packet` terminó correctamente y `render --route C` produjo la identificación recibida. No dispongo de captura nativa literal del mensaje para alimentar `intake`; **no afirmo validación automatizada del dispatch recibido**.
- **Comandos:** ayudas de `cdad_packet.py`; `validate-packet` y `render --route C` con el paquete identificado; `sed -n '20,21p'` sobre `PACKET.md`; `rg -n '^(def |    def |class )'` sobre los ocho archivos solicitados; búsqueda de `run_republish|_assert_republish_surface|_republish\(` limitada a `tests/*.py`.
- **Salida relevante:** render de ruta C coincidente; búsqueda de consumidores con 23 coincidencias, desglosadas arriba.
- **Tests ejecutados:** ninguno; el comando de integridad no se ejecutó en AUDIT. Suite completa no realizada.
- **Archivos modificados / commit:** ninguno.
- **Aislamiento:** no leí código de implementación.
