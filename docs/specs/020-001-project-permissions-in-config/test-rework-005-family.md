Completé los cuatro archivos pendientes y conservé los valores esperados de los veredictos. W-2 ahora examina la región derivada, distinguiéndola del reset.

**Verificación por archivo:**

| Archivo | Resultado |
|---|---:|
| `test_005_008_t1_nested_tests.py` | 9 passed |
| `test_005_008_t2_language_commands.py` | 2 passed |
| `test_005_008_t3_acceptance.py` | 5 passed |
| `test_005_011_t3_view_action.py` | 4 passed |

Cada uno se ejecutó por separado con `python3 -m pytest -q tests/<archivo>` y timeout de 300 segundos. No ejecuté la suite completa ni leí código de implementación.

Commit: **`54b1c062`** (`test: migrate path verdicts to composed permissions`). El commit parcial anterior es `02c6734b`.

La validación manual Route C coincidió con el paquete publicado; no hubo validación automatizada del mensaje recibido por falta de una captura textual nativa.

### Entregas previas del mismo packet

- `02c6734b`: eliminado `tests/test_005_005_t3_provenance.py` (PD-12/13/14 retirados con el manifiesto y `source_version`) y retirado `TestT4Pd14ProvenanceInSitu` de `test_005_005_t4_integration.py`, conservando `TestT4Pd18Walkthrough` y `TestT4InstalledPolicyDocs` (4 passed).

**Verificación del orquestador** (independiente): los cinco archivos supervivientes → **24 passed**; `test_005_005_t3_provenance.py` ya no existe.
