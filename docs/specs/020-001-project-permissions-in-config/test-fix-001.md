**Entrega RED completada** en el commit `783eeee3` (`test: correct permission checks and cover source union`).

La ruta C se validó manualmente contra el packet publicado y su render canónico. No pude acreditar la validación automática del mensaje recibido: el runtime no proporcionó un archivo ni un mecanismo para entregar sus bytes exactos a `intake`. No leí código de implementación.

### Correcciones

- PC-2 ahora busca `cdad-*.md`, sin confundir la política JSON con una copia de agente.
- Las cuatro comprobaciones de rechazo crean el contexto de ejecución antes de la instantánea; conservan la comparación de rutas, bytes y mtimes.
- La comparación de roles ordena ambos lados.
- La prueba de paridad usa la política de la línea base congelada, sin `tests/exact_test.py`.
- La fixture siembra agentes tanto en HOME como en XDG. El helper aísla XDG cuando se declara un HOME de prueba.

### Verificación de las siete pruebas corregidas

`7 passed in 4.91s`, ejecutadas con `python3 -m pytest -q` y los siete selectores individuales de `test_020_001_prepare.py`, `test_020_001_source.py` y `test_020_001_parity.py`.

### RED de las dos promesas pendientes

Comando:

```bash
python3 -m pytest -q --tb=line \
  tests/test_020_001_source.py::TestF6AndPC16::test_d11_xdg_union_precedence_and_home_fallback \
  tests/test_020_001_source.py::TestF2::test_f2_owned_entry_without_record_names_missing_record
```

Salida relevante:

```text
AssertionError: 2 != 0 : ERROR: F1: no installed agent file for cdad-implementer in .../union-home/.config/opencode/agents; refusing to declare an entry without its agent ...
AssertionError: Regex didn't match ... : F2: refusal must name the missing render record: error: f2: owned entry cdad-test-writer in .opencode/opencode.jsonc was hand-edited (it differs from the new render and from the recorded hash) ...
2 failed in 2.30s
```

Ambas fallan por aserciones sobre el comportamiento pendiente, no por errores de importación o sintaxis. La primera muestra que no se encuentra el agente presente solo en XDG; la segunda, que el rechazo atribuye el problema a un hash registrado en vez de nombrar la ausencia del registro. La aserción de bytes y mtimes del segundo caso pasó antes de llegar al mensaje incorrecto.

No se ejecutó la suite completa. Los cambios preexistentes fuera de `tests/` quedaron sin incluir en el commit.
