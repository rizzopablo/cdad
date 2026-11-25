# POST-AUDIT — bloqueado (ronda 4 de 4)

**Ronda 4 de 4.** Me detuve al comprobar que uno de los tests modificados no permanece verde, como exige el paquete. No debilité la aserción ni continué con RED.

El test de retiro durante un desacuerdo de instalación esperaba `DRIFT`, pero el `status` vigente devolvió `NO-PROJECT-AGENTS`, con `verified: false`. Por tanto, no pude acreditar que el retiro ocurra durante un drift reconocido.

## Cambios y evidencia

Archivo modificado, sin commit: `tests/test_007_006_withdraw_and_republish.py`.

- Se actualizaron las comprobaciones de instalación y la proyección tras withdraw.
- Se quitó la llamada a republicación del test de unidades suspendidas.
- Quedó una modificación **incompleta y fallida** del test de withdraw durante drift.
- No se modificó todavía el probe de `test_008_001_home_xdg_isolation.py`.

Comando:

```bash
python3 -m pytest -q \
  tests/test_007_006_withdraw_and_republish.py::test_status_preserves_prepared_situation_and_exposes_independent_drift_resolution \
  tests/test_007_006_withdraw_and_republish.py::test_withdraw_and_republish_respect_suspended_units
```

Resultado: **2 passed in 8.39s**.

Comando:

```bash
python3 -m pytest -q tests/test_007_006_withdraw_and_republish.py::test_prepared_begin_and_project_drift_recovery_both_orders
```

Resultado: **1 failed in 3.17s**. La aserción `doc["version"]["verdict"] == "DRIFT"` recibió `NO-PROJECT-AGENTS`.

No ejecuté los tests intactos de ambos archivos ni la suite completa: la instrucción era detenerme ante este fallo. No hay sustituto nuevo ni evidencia de sensibilidad que declarar. No leí código de implementación.

La validación manual de ruta C confirmó el paquete publicado y su identificación canónica. No dispuse de una captura literal nativa del mensaje para `intake`, por lo que no afirmo validación automatizada del dispatch recibido. Queda al orquestador adjudicar el bloqueo.
