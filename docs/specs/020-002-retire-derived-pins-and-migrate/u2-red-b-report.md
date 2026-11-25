# RED U2, resultado B

**Entrega RED parcial**, commit `4c9ebd5e` (`test: adapt installation coherence checks`). Se modificaron únicamente los cuatro archivos de tests indicados en el paquete; `tests/test_005_003_t2_examples_execute.py` no se tocó. No leí código de implementación.

### Evidencia

Ejecuté:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider \
  tests/test_020_002_version_check.py \
  tests/test_005_004_t3_version_check_cc.py \
  tests/test_005_011_t3_view_action.py \
  tests/test_007_006_withdraw_and_republish.py --tb=line
```

```text
18 failed, 50 passed in 81.50s
```

Los 18 fallos fueron `AssertionError`, no errores de importación ni de setup. El veredicto antiguo `NO-PROJECT-AGENTS` enmascara las aserciones posteriores:

- **7** fallos del archivo nuevo: las seis expectativas de checker recibieron rc 4 en vez de `COHERENT`, `UNKNOWN` o `DRIFT`; status también recibió `NO-PROJECT-AGENTS`.
- **7** fallos de los tests Claude Code adaptados: el checker todavía depende de la pata de proyecto retirada.
- **2** fallos PD-4 de status: esperaban `DRIFT` y `UNKNOWN`, respectivamente, y recibieron `NO-PROJECT-AGENTS`.
- **2** fallos de continuidad/withdraw: esperaban `DRIFT` real y recibieron `NO-PROJECT-AGENTS`.

**Límite:** las nuevas variantes añadidas dentro de funciones existentes quedan detrás de esas primeras aserciones; esta corrida no demuestra que se hayan alcanzado.

La fixture CC ahora usa una **activación real**. Una ejecución aislada de esa activación terminó con rc 0 y produjo un registro con `adopted_root`, `manifest_sha256` y `paths`, incluyendo hashes de archivos y destinos de enlaces. El marcador con permisos `000` produjo `PermissionError` en el runner, por lo que se añadió esa variante; también queda enmascarada por la primera aserción RED.

La validación manual de Route C pasó con `validate-packet`; no se acredita `intake` automatizado porque no había captura literal del mensaje recibido. La suite completa no se ejecutó. El cambio preexistente en `docs/.cdad-state.json` quedó fuera del commit.
