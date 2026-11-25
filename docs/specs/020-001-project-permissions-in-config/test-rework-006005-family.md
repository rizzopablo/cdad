**POST-AUDIT completado** y registrado en el commit `1d5d8e97` (`test: migrate permission barrier checks to config`).

Se migraron las tres pruebas B-1 y las dos pruebas de colisión al bloque de configuración; se retiraron los tests indicados y el archivo consolidado de PC-5. No se leyó código de implementación ni se ejecutaron B-2, B-3 o la suite completa.

**Verificación ejecutada:**

- `python3 -m pytest -q tests/test_006_005_reviewfix.py -k TestB1RoleBarrierWins` → 3 passed, 6 deselected.
- `python3 -m pytest -q tests/test_006_005_u3b_derived_temporary_permission.py` → 2 passed.
- `python3 -m pytest -q tests/test_006_005_u6fix7_write_lever.py` → 6 passed.
- `python3 -m pytest -q tests/test_020_001_parity.py::ParityCase::test_pc5_write_ask_gives_the_edit_verdict` → 1 passed.

La evidencia de sensibilidad de los sustitutos PC-5 y PC-6 consta en el archivo adjunto al paquete; no se repitieron esas mutaciones.

**Intake:** se validaron manualmente la solicitud y el paquete publicado contra el render canónico de ruta C. No se ejecutó la validación automatizada del mensaje recibido porque este runtime no proporcionó una captura verificablemente literal para `intake`.

**Verificación del orquestador** (supervisión, archivos completos): `test_006_005_reviewfix.py` + `test_006_005_u3b_derived_temporary_permission.py` + `test_006_005_u6fix7_write_lever.py` + `test_020_001_parity.py` → **23 passed**. `tests/test_006_005_u6fix7b_derived_strips_write.py` ya no existe.
