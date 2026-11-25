Cerré los dos archivos restantes y los commiteé en **`83f38b19`**.

- `test_004_002_t5_runtime.py`: **16 passed**. Migré los veredictos al bloque compuesto, conservé el archivo ajeno durante el retiro de copias y adapté las pruebas de edición manual y reconciliación.
- `test_004_002_t7_private_paths.py`: **11 passed**. Migré los veredictos de rutas privadas, comprobé el rechazo del clon sin registro y su remedio, y comparé config y registro byte a byte entre dos publicaciones equivalentes sin `private_paths`.

Ambos se ejecutaron por separado con `timeout 600 python3 -m pytest -q <archivo> --tb=short`. No se ejecutó la suite completa ni se leyó implementación.

La identificación Route C coincidió manualmente con el render canónico y `validate-packet` terminó correctamente. No pude acreditar `intake` sobre una captura literal del mensaje.

### Entregas previas de este mismo packet

- `65f1b4ff`: exact-set de archivos añadidos en `test_packet_prepare.py` (incluye `opencode.jsonc` y el registro, sin copias ni manifiesto) y retiro de `tests/test_004_002_t7_l1_derived.py` (la regla L-1 queda protegida por `test_004_002_t7_limits_rule.py`).
- `e3b4027a`: `test_004_002_t5_reviewfix.py` (10 passed; B1/B3 al bloque y PC-7, R2/R7 retirados, R3/R9 y el guard conservados) y `test_004_002_t6_landing.py` (8 passed; flujo consumidor sobre la entrada de config, sin aserciones de copia/manifiesto).
- `192e0d5c`: `test_008_001_home_xdg_isolation.py` (8 passed; origen y precedencia override > XDG > HOME demostrados por el bloque) y retiro de una comparación de cuerpos derivados.

**Verificación del orquestador** (independiente, con timeout amplio): los cuatro archivos de `004_002` → **45 passed**; `test_packet_prepare` + `008_001` + `test_020_001_prepare` → **31 passed**; `test_004_002_t7_l1_derived.py` ya no existe.
