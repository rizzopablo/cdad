# POST-AUDIT — bloqueado (ronda 4 reemitida)

**Ronda 4 de 4, reemitida.** Me detuve porque uno de los tests modificados no quedó verde, como exige el paquete. No ejecuté RED ni la suite completa.

El comando focal sobre los cuatro tests modificados terminó con **3 passed, 1 failed**:

```bash
python3 -m pytest -q \
  tests/test_007_006_withdraw_and_republish.py::test_status_preserves_prepared_situation_and_exposes_independent_drift_resolution \
  tests/test_007_006_withdraw_and_republish.py::test_withdraw_and_republish_respect_suspended_units \
  tests/test_007_006_withdraw_and_republish.py::test_prepared_begin_and_project_drift_recovery_both_orders \
  tests/test_008_001_home_xdg_isolation.py::TestPC2LazyOrigin::test_pc2_global_agents_origin_follows_current_home
```

```text
TypeError: _opencode_agents_sources() missing 1 required positional argument: 'project_root'
1 failed, 3 passed in 10.89s
```

La invocación que introduje en el driver no suministró `project_root`. El fallo ocurre en la preparación del test, no acredita un defecto contractual del producto. No corregí ni volví a ejecutar el test porque el paquete ordena detenerse ante un test modificado que no esté verde.

## Cambios y evidencia pendiente

- `tests/test_007_006_withdraw_and_republish.py`: conservé las modificaciones preexistentes y cambié las dos aserciones de `DRIFT` a `!= "COHERENT"`. Los tres tests modificados de este archivo pasaron en la corrida focal.
- `tests/test_008_001_home_xdg_isolation.py`: adapté el probe y sus aserciones, pero el driver falla por el argumento faltante.
- No se eliminó ningún test ni se crearon sustitutos; el delta pretendido es de **modificaciones solamente**.
- **Tests intactos:** no ejecutados. Tampoco ejecuté ambos archivos completos ni pude verificar el test compartido de precedencia.
- **Commit:** no realizado; los cambios quedan sin commit para adjudicación del orquestador.

No leí código de implementación. La validación manual de ruta C confirmó el paquete publicado y la identificación canónica; no tuve una captura literal nativa del mensaje para `intake`, por lo que no afirmo validación automatizada del dispatch recibido.
