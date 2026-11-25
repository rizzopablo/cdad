Eliminé únicamente la precondición contradictoria de `tests/test_020_001_activation.py`. Se conservan la reconstrucción explícita del registro anterior y todas las demás aserciones.

### Verificación

```text
$ python3 -m pytest -q tests/test_020_001_activation.py
7 passed in 7.44s

$ python3 -m pytest -q tests/test_003_006_t2_activation.py
18 passed in 7.69s
```

También se ejecutaron ambos archivos juntos: **25 passed in 15.93s**. No se ejecutó la suite completa.

El diff elimina solo este bloque:

```diff
-        self.assertNotIn(
-            PROJECTION_MARKER,
-            registry_path.read_text(encoding="utf-8"),
-            "fixture precondition: the first activation writes no projection marker",
-        )
```

Commit: `e119f179` (`test: remove contradictory activation migration precondition`).

La identificación Route C se comparó manualmente con el render canónico y el paquete publicado se validó con el CLI. No fue posible acreditar una captura nativa literal del mensaje para ejecutar `intake`. No leí código de implementación.
