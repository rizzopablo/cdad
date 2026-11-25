# RED — resultado parcial

**Resultado parcial: RED confirmado; retiros pendientes.**

Creé y commiteé `tests/test_020_002_retirement.py`, trazado a PC-1. El comando:

```text
python3 -m pytest -q tests/test_020_002_retirement.py
```

falló por la razón esperada: `AssertionError: PC-1: the retired verb remains in CLI help` — `1 failed in 2.66s`.

Commit: `790c4c91` (`test: capture retirement of republish interface`).

La validación manual de ruta C incluyó `validate-packet`, que terminó sin errores, y la comprobación de que el contexto es v2. **No pude validar automáticamente el despacho recibido**: no tengo un archivo ni una forma de pasar sus bytes originales a `intake`.

Queda pendiente aplicar los retiros autorizados, verificar nuevamente los consumidores antes de eliminar helpers y ejecutar las regresiones afectadas. Por tanto, no hay evidencia verde de esos archivos ni inventario de bajas para reportar. No leí código de implementación.
