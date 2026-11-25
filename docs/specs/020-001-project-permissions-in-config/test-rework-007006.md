Tests commiteados en `2c5ccba0`. La ronda queda con **un guard rojo intencional** para habilitar la corrección de atomicidad; no se tocó ni leyó implementación.

### Cambios en las aserciones

- Republicación: compara el bloque no vacío con el de `prepare` y conserva estado, política, paquetes, continuidad, situación y archivo ajeno. El veredicto observado es `NO-PROJECT-AGENTS`.
- Idempotencia: verifica bytes y mtime del config, sin exigir el pin de modelo retirado.
- Status y recuperación: conservan la situación del paquete preparado y los dos órdenes de retiro/republicación, con el veredicto observado.
- Guardas: conservan la entrada propia editada, config de solo lectura, directorio en el destino y fallo inyectado de escritura. Las dos pruebas de escritura ahora fuerzan un cambio pendiente en la fuente instalada.
- Se eliminó `test_lite_derived_model_overlay.py`, cuya promesa de pin de modelo fue retirada.

### Verificación

```text
python3 -m pytest -q tests/test_007_006_withdraw_and_republish.py \
  tests/test_020_001_republish.py tests/test_020_001_prepare.py

1 failed, 67 passed in 104.47s
```

Las guardas de **solo lectura** y **fallo inyectado** pasan. La guarda de **directorio en el destino** rechaza la operación, pero permanece roja porque queda un archivo temporal. Mensaje exacto:

```text
AssertionError: PC-10 (_guard_case_second_destination_directory): sin publicación parcial — el árbol queda byte a byte idéntico; cambios: ['.opencode/.opencode.jsonc.cdad-tmp']
```

La aserción de árbol intacto no se debilitó. No se ejecutó la suite completa.
