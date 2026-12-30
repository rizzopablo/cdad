# Informe RED — 021-007-epic-branch-hygiene

Los tres tests nuevos fallan por `AssertionError`, cada uno porque falta el comportamiento que promete la spec. Quedaron en el commit `ce73147cacb5e2ca95c20cb20a27d50cd36fe907`.

## Admisión (ruta C)

No ejecuté `intake`: el despacho llegó solo como mensaje, sin archivo, y pasarle una copia retecleada no está permitido. Hice la validación manual:
- El render de `REQUEST.json` es idéntico byte a byte a `PACKET.md` (`cmp`).
- La salida de `render --route C` coincide con la identificación recibida (comparación visual).
- El sha256 de la spec coincide.

No declaro validación automática del despacho.

## Archivo modificado

`tests/test_021_007_epic_branch_hygiene.py` (nuevo, 167 líneas), sha256 `a89dc0cc…769f9b`. No modifiqué código ni documentos del producto. `docs/.cdad-state.json` ya figuraba modificado y quedó sin tocar.

## Qué protege cada test y por qué falla hoy

| Test (nombre abreviado) | Sin él, quien use la metodología… | Falta hoy |
|---|---|---|
| `test_p1_…` (PC-1, PC-2) | podría integrar cada feature de una epic directo en la base del proyecto | La definición de la rama de epic en `epic-discovery.md`, sus referencias a etapa 5 §5.6, y el tratamiento de la rama de epic en §5.5 y §5.6 |
| `test_p2_…` (PC-3, PC-4) | podría subir commits sin condensar y un árbol sin sanear | La regla en etapa 5: la sección más cercana no cubre destino existente, destino nuevo, secretos, datos privados ni rutas locales |
| `test_p3_…` (PC-6, PC-7, PC-8) | no encontraría la regla desde el inicio, el cierre o el README | Las referencias a la regla en `epic-discovery.md` y `epic-closure.md`, y en el README la rama y los enlaces a `epic-discovery.md` y `publication-policy.md` |

Dentro de P3, la comprobación de que las tres referencias de skills no dependen de `publication-policy` ya pasa hoy. Es un control de conservación, no evidencia RED.

## Comandos y salidas

```text
python3 -m pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py   → 3 failed in 0.18s
  P1: AssertionError: PC-1/PC-2: epic-discovery.md: no section defines the epic branch; missing
      ['epic branch', 'reference to stage-5-merge.md', 'reference to §5.6']; …§5.5 does not handle
      the epic branch; …§5.6 does not handle the epic branch
  P2: AssertionError: PC-3/PC-4: … closest section is missing ['existing destination',
      'new destination', 'secrets', 'private data', 'local paths']
  P3: AssertionError: PC-6/PC-7: epic-discovery.md: no pointer to the publication rule; …
      epic-closure.md: no pointer …; README.md: … missing ['branch',
      'reference to epic-discovery.md', 'reference to publication-policy.md']

python3 -B /tmp/opencode/red-021-007/sat.py <test> <directorio temporal>             → PASS P1, P2, P3
pytest -q -p no:cacheprovider <11 módulos de la auditoría §2 + 1 test de 021_006>   → 65 passed in 14.43s
pytest --collect-only tests/test_021_007_epic_branch_hygiene.py                      → 3 tests collected
python3 scripts/cdad-suite.py validate                                               → rc=1 (1 módulo y 3 nodeids sin inventariar)
git diff --check                                                                     → sin salida
git commit -m "test(021-007): RED for epic branch and push hygiene"                  → ce73147c, 1 archivo, 167 inserciones
```

La prueba con `sat.py` usa documentos ficticios que cumplen la spec. Solo demuestra que los tres tests pueden pasar, no que rechacen toda redacción defectuosa.

El `rc=1` de `validate` es el esperado hasta que materialices el delta, y no bloquea RED.

## Delta para materializar

- **Módulo (+1):** `tests/test_021_007_epic_branch_hygiene.py`
- **Nodeids (+3):**
  - `…::test_p1_epic_branch_is_defined_at_start_and_used_as_integration_target`
  - `…::test_p2_stage5_defines_squash_before_each_push`
  - `…::test_p3_adoption_and_rule_are_reachable_from_their_entry_points`
- **Capacidad:** `orientation-planning`
- **Contrato:** `docs/specs/021-007-epic-branch-hygiene/spec.md`
- **Procedencia:** 021-007 AUDIT §3
- **Disposición:** Añadir
- **Mapa:** sin cambios
- **Integridad:** `python3 scripts/cdad-suite.py validate`

## Límites

- **Para GREEN:** los tests buscan conceptos en inglés o español dentro de una misma sección, con estas condiciones:
  - P1 exige que la sección de `epic-discovery.md` mencione la confirmación del inicio, la rama de epic, `stage-5-merge.md` y 5.6.
  - P2 exige toda la regla de publicación dentro de una sola sección de nivel `##` o inferior.
  - P3 exige que el README reúna la declaración y los tres enlaces en una sola sección.
- **Falsos fallos posibles:** una redacción correcta con sinónimos no previstos podría hacer fallar un test. En ese caso hay que informarlo, no forzar el texto.
- **Solo revisión contextual:** que las reglas estén bien formuladas y sin contradicciones, las bases de publicación, la conservación de la historia y la autorización del dueño, y PC-5 e I-1 a I-6.
- **Regresión:** la spec no nombra tests concretos, así que usé la selección de la auditoría aprobada. No corrí `tests/validate-consistency.sh`; la auditoría recomienda incluirlo en GREEN.
- **Suite completa:** no realizada, porque es una feature dentro de la epic 021.
- **Aislamiento:** no abrí los cuatro archivos del producto ni código de implementación. Sí leí tests existentes y ejecuté el CLI de paquetes y `cdad-suite.py`.