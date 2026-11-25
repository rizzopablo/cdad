# Review-fix (test side) — F1, F2, F3

**Trabajo de tests completado** en el commit `197c24db`.

- **F1:** el test verifica la regla explícita de denegación en la configuración renderizada para los cinco agentes. Pasó.
- **F2:** el fixture copia `cdad_layout.py` junto al checker. El test de precedencia del registro pasó.
- **F3:** se agregó la comprobación de causa UNKNOWN con conflicto y marcador ausente. Falló por la razón esperada: la causa contiene `absence, not incoherence` junto a una línea `conflict:`.

**Evidencia**

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider \
  tests/test_020_002_retirement.py tests/test_020_002_version_check.py
1 failed, 8 passed in 6.37s
```

El fallo fue un `AssertionError` en `test_status_preserves_evidence_without_inventing_a_culprit`, en la nueva aserción de F3.

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider \
  tests/test_020_002_retirement.py::test_rendered_agents_keep_explicit_local_agent_edit_deny \
  tests/test_020_002_version_check.py::test_cc_installation_root_prefers_activation_registry
2 passed in 1.67s
```

`git diff --check` no produjo errores. Inventario: **dos archivos de tests modificados, ningún módulo nuevo**. `docs/.cdad-state.json` ya figuraba modificado y quedó fuera del commit. No leí código de implementación; la suite completa no se ejecutó.

La admisión fue **manual por ruta C**: validé el packet publicado y comparé la identificación con el render canónico. No ejecuté `intake` sobre una copia reconstruida porque el runtime no proporcionó una captura verificable y literal del mensaje recibido.
