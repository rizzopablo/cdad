**POST-AUDIT U6c completado**, en la ronda de auditoría 1/2. No se inició RED ni se leyó código de implementación.

Se reemplazó la precondición compartida que exigía el manifiesto y la copia retirados por comprobaciones de la entrada del agente en la configuración y del render record. También se actualizó el mensaje de la comprobación del runtime falso para reflejar las dos fuentes admitidas por D10; se conservó su aserción y las del recorrido durable.

Archivos modificados:
- `tests/test_005_009_t2_opencode_adapter.py`
- `tests/test_005_010_t2_load_mode_invocation.py`

**Verificación focal**, incluidos los tests intactos de los tres archivos solicitados:

```text
env -u CDAD_OPENCODE_INTEGRATION PYTHONPATH="$PWD:$PWD/tests" python3 -m pytest -q --tb=short tests/test_005_009_t2_opencode_adapter.py tests/test_005_010_t2_load_mode_invocation.py tests/test_020_001_delegation.py

18 passed in 58.43s
```

No se ejecutó la suite completa. Commit: `1cbcd5e8` (`test: update adapter publication preconditions`).

**Intake:** se validó el packet publicado y se comparó manualmente la identificación Route C con el render canónico. El runtime no proporcionó una captura verificable del mensaje recibido byte a byte; por eso no se acredita validación automatizada de la recepción.
