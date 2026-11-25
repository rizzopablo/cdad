# RED U2, resultado A

**Entrega parcial; RED no está listo para el gate.** Creé y commiteé `tests/test_020_002_version_check.py` en `127ded9e`. No leí código de implementación.

- **Intake:** la validación manual de Route C pasó y la identificación coincidió con el render. No se ejecutó `intake` automatizado porque el runtime no proporcionó una captura literal del mensaje recibido.
- **Colección:** `python3 -m pytest --collect-only -q tests/test_020_002_version_check.py` → **7 tests recolectados**.
- **Ejecución:** `python3 -m pytest -q tests/test_020_002_version_check.py --tb=short` → **7 fallos por AssertionError**, sin errores de importación ni de fixture. Todos alcanzaron una aserción del contrato, pero el veredicto antiguo enmascara las comprobaciones posteriores:
  - Vista efectiva y retiro de interfaces: esperaban `COHERENT/0`; recibieron `NO-PROJECT-AGENTS/4`.
  - Vista vacía y frontera de marcador: esperaban `UNKNOWN/3`; recibieron `NO-PROJECT-AGENTS/4`.
  - Duplicados conflictivos y precedencia CC: esperaban `DRIFT/1`; recibieron `NO-PROJECT-AGENTS/4`.
  - Status: esperaba `DRIFT` y recibió `NO-PROJECT-AGENTS`.

**Pendiente antes de aceptar RED:** completar las variantes exigidas para deduplicación por realpath, adopted root, frontera del layout instalado y status sin CLI ni deducción de culpable; validar que la fixture mínima del registro CC represente fielmente una activación; y comprobar la variante de marcador ilegible solo si el runner permite reproducirla. La suite completa no se ejecutó.
