## POST-AUDIT U6b

**Cambios comprometidos:** `43eb13bd` — `test: align delegation fixtures with D10`.

Se corrigió la resolución de `Path` en los helpers de config y record; los tres casos de delegación PC-15 pasan. También se reemplazaron las precondiciones de copia en los dos controles de rechazo, se actualizó el oráculo del runtime falso para consultar la entrada de config o la fuente instalada, y la integración opcional ahora prepara un agente mínimo instalado. El caso positivo de entrada propia usa una fuente instalada vacía para distinguir ambas vías.

**Verificación focal:** `6 passed, 1 skipped`. El skip corresponde a la integración real, que permanece deshabilitada; su recorrido habilitado no fue verificado.

La corrida solicitada de los cuatro archivos dio **12 passed, 6 failed, 1 skipped**. Los seis fallos restantes no se modificaron: todos se detienen en la precondición heredada que exige el manifiesto retirado `.cdad-derived.json`:

- `test_005_009_t2_opencode_adapter.py::TestPd4SubagentEntryDispatches::test_pd4_subagent_entry_no_longer_fails_closed`
- `test_005_009_t2_opencode_adapter.py::TestPd4FailClosedDurableIdentityMismatch::test_pd4_durable_identity_mismatch_fails_closed_without_delivery`
- `test_005_009_t2_opencode_adapter.py::TestPd4LoadModeSupported::test_pd4_supported_mode_dispatches_session_without_generic_fallback`
- `test_005_009_t2_opencode_adapter.py::TestAdapterCwdIndependent::test_delegation_completes_durable_from_foreign_cwd_without_pwd_resolution`
- `test_005_010_t2_load_mode_invocation.py::TestPd3DurableIdentityMismatch::test_pd3_durable_identity_mismatch_never_delivers_never_generic`
- `test_005_010_t2_load_mode_invocation.py::TestPd4PwdProjectDirectory::test_invocation_pwd_is_project_root_and_durable_row_directory_matches`

Comando de la corrida completa solicitada:

```bash
env -u CDAD_OPENCODE_INTEGRATION PYTHONPATH="$PWD:$PWD/tests" python3 -m pytest -q --tb=short tests/test_020_001_delegation.py tests/test_005_009_t2_opencode_adapter.py tests/test_005_010_t2_load_mode_invocation.py tests/test_005_010_t4_integration.py
```

No se ejecutó la suite completa. Ronda de auditoría: **1/2**; esta aplicación no abre otra ronda. No leí código de implementación.

**Intake:** se validaron request y packet publicados y se comparó manualmente la identificación Route C con el render canónico. Este runtime no ofreció captura verificable del mensaje recibido byte a byte, por lo que no se ejecutó ni se acredita la validación automatizada de la recepción.
