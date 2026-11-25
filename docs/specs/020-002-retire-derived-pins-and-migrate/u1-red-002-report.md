# RED — retiros aplicados

**Retiros completados y commiteados** en `cbc68908` (`test: retire republish-only coverage`). No leí código de implementación.

### Consumidores medidos

Antes de borrar cada grupo de helpers, busqué recursivamente en `tests/**/*.py` con `ast.parse`, considerando cargas `Name` y `Attribute` e imports explícitos.

- Tras retirar los tests, `_assert_republish_surface`, ambos `_run_order_*`, `run_republish` y las ocho fábricas `_guard_case_*` ya no tenían consumidores.
- `_republish` aún era usado por las fábricas y los dos helpers de orden; `_stage_changed_permissions`, por dos fábricas. Después de retirar esos consumidores, una segunda búsqueda confirmó cero referencias para ambos.
- La búsqueda final confirmó **cero cargas o imports** de los nombres eliminados. `append_agent_rule` y los helpers de instalación/drift se conservaron.

### Evidencia

- `python3 -m pytest -q tests/test_007_006_withdraw_and_republish.py` → **50 passed in 84.40s**.
- Ningún otro archivo superviviente importaba los helpers eliminados.
- `python3 -m pytest -q tests/test_020_002_retirement.py` → **1 failed in 1.98s**, con el mismo `AssertionError: PC-1: the retired verb remains in CLI help` registrado previamente. RED permanece por la razón esperada.
- Suite completa no realizada: el encargo autorizaba selección focal, no la suite completa.

### Inventario

**Bajas:** los tres tests de `RepublishCase` en `test_020_001_republish.py`; los dos tests de republicación y las ocho variantes parametrizadas de `test_republish_agents_preserves_existing_derivation_guards` en `test_007_006_withdraw_and_republish.py`. La variante de actualización de fuente queda en deferred-hardening según la adjudicación.

**Altas:** ninguna. **Modificaciones de tests:** ninguna; solo retiros y eliminación de helpers sin consumidores.

El commit afecta únicamente los tres archivos autorizados de `tests/`. El cambio preexistente en `docs/.cdad-state.json` quedó fuera del commit.

**Intake:** validé manualmente la ruta C con `validate-packet` y comparación con el render canónico. No pude ejecutar validación automática del despacho recibido: no disponía de un archivo ni de una vía para pasar sus bytes originales a `intake`.
