**Fixtures corregidos y verificados.** Se copiaron los cuerpos congelados de `tests/fixtures/installed-agents/` a las fuentes aisladas usadas por los tests, sin debilitar aserciones. No se leyó código de implementación.

Commit: `f587655b` — `test: seed installed agent bodies in delegation fixtures`

| Archivo ejecutado por separado | Resultado final | Seeding |
|---|---:|---|
| `test_005_010_t1_durable_signal.py` | 6 passed | HOME aislado |
| `test_006_003_rf_review_fixes.py` | 4 passed | XDG o HOME aislado |
| `test_006_003_u4_delegation_config.py` | 8 passed | XDG aislado |
| `test_006_003_u8_acceptance.py` | 5 passed | Fuente temporal mediante `CDAD_OPENCODE_AGENTS_DIR` |
| `test_006_005_reviewfix.py` | 9 passed | Fixture compartido U6Fix8 |
| `test_006_005_reviewfix2.py` | 7 passed | Fixture compartido U6Fix8 |
| `test_006_005_u6fix8_version_by_observation.py` | 5 passed | XDG aislado |
| `test_008_002_variant_controls.py` | 4 passed | Fixture PD-6 compartido |

Cada archivo se ejecutó con `python3 -m pytest -q tests/<archivo> --disable-warnings`. En la primera ejecución de U8 falló un test porque el seeding agregaba un directorio dentro de XDG; se trasladó a una fuente temporal separada y la repetición pasó completa. `git diff --check` no produjo errores.

**Intake:** validación manual de Route C; `validate-packet` terminó correctamente y el render de identificación coincidió.

**Verificación del orquestador:** los ocho archivos juntos → **48 passed in 247.75s**.
