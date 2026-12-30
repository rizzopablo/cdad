# Informe RED — 021-006-minimal-contract

**RED cumplido:** los tres tests nuevos fallan por `AssertionError` sobre comportamiento que falta, sin errores de import ni de colección. La regresión focal de la spec §6 pasó completa (80 tests).

## Entrada
- Ruta C, con contexto de ejecución v2 (`exec-021-006-minimal-contract-001`).
- La validé a mano: `cdad_packet.py render … --execution-context …` es byte a byte igual a `PACKET.md` (`cmp`), la identificación de `render --route C` coincide con la recibida y el sha256 del contrato es `aca349fb…4dd5a`.
- No corrí `intake`: no tenía el mensaje recibido como archivo, así que no se acredita validación automática del despacho.

## Archivo y commit
- **Archivo:** `tests/test_021_006_minimal_contract.py` (nuevo, 307 líneas).
- **Commit:** `9176077af1eebd2920b0719da12ae780229260e2`, `test(021-006): RED for minimal but sufficient contract (PC-1..PC-3)`.
- `git status --short` muestra solo `M docs/.cdad-state.json`, que ya estaba así y no toqué.

## RED
Comando: `python3 -m pytest -q -p no:cacheprovider --tb=short tests/test_021_006_minimal_contract.py` → `3 failed in 1.79s`. Repetido tras el commit: `3 failed in 1.74s`.

| Test (`test_…`) | Promesa | Qué falta según el `AssertionError` |
|---|---|---|
| `pc1_architect_contract_asks_only_principal_conditions` | PC-1 | R1 en la fuente no pide condiciones principales indispensables. La plantilla no tiene «Application of R1». No hay puntero a R1 en stage 2, el prompt Draft, el checklist del architect, el paquete `architect-draft` ni `cdad-spec-and-test`. |
| `pc2_draft_review_assesses_minimality_and_sufficiency` | PC-2 | R3 no evalúa minimalidad contra R1 y la directiva del reviewer no lo referencia. Faltan las rutas en stage 2, stage 4, el paquete `reviewer-plan-review` y el checklist del dictamen, que además no pide minimalidad. |
| `pc3_default_reaches_runtimes_shipped_guidance_and_repository` | PC-3 | Los ocho agentes no llevan el deber. Ningún consumidor distribuido nombra la regla junto con las instrucciones de rol que la contienen. La plantilla no aplica R1, la skill legacy no llega a ella y el README no declara el default. |

**Ya en verde (retención, no cuentan como evidencia RED):**
- Los ocho agentes versionados son iguales a la generación fresca.
- La plantilla conserva `deferred-hardening` y la referencia a R7.

Comprobé, mirando solo longitudes y conteos, que los localizadores encuentran sus secciones (prompt Draft, los dos checklists, la revisión de borrador de stage 2 y la directiva).

## Regresión focal (spec §6)
Desde `tests/`:

```
python3 -m pytest -q -p no:cacheprovider --tb=short test_cdad_generate.py test_role_packet_consumers.py test_006_006_u2_review_procedure.py test_004_003_t2_plan_review.py test_006_006_u3_review_route_and_gate.py test_005_007_t1_progressive_detail_rule.py test_006_006_u4_reviewer_role_agents.py test_005_007_t6_templates.py test_006_004_u3_principle_single_source.py test_014_001_suite_evidence_defaults.py
80 passed in 27.24s
```

## Delta de inventario y mapa (para materializar)
- **Tests:**
  - `tests/test_021_006_minimal_contract.py::test_pc1_architect_contract_asks_only_principal_conditions`
  - `tests/test_021_006_minimal_contract.py::test_pc2_draft_review_assesses_minimality_and_sufficiency`
  - `tests/test_021_006_minimal_contract.py::test_pc3_default_reaches_runtimes_shipped_guidance_and_repository`
- **Capacidad:** `orientation-planning`.
- **Contrato:** `docs/specs/021-006-minimal-contract/spec.md`.
- **Procedencia:** 021-006 AUDIT, Añadir.
- **Mapa:** sin cambios.
- **Integridad:** `python3 scripts/cdad-suite.py validate` da `integridad insuficiente`. Lista solo el módulo y los tres nodeids nuevos sin inventariar; es lo esperado antes de materializar y no bloquea RED. El `rc=1` impreso es el del comando (`PIPESTATUS[0]`).

## Para GREEN: lo que exigen los tests
Los tests buscan marcadores, no prosa exacta. Estos son más concretos que la spec y conviene que el implementer los conozca:
- **Punteros:** cada uno debe tener cerca (±300 caracteres) `R1` o `R3`, el rol (`architect` o `reviewer`) y una palabra como `instructions`, `agent` o `role`.
- **Plantilla:** el párrafo «Application of R1» debe incluir `principal` o `indispensable`, `equivalent`, `distinct`, `deferred-hardening` y `reason`, sin rutas `sources/`.
- **Minimalidad:** stage 2 (revisión de borrador) y el checklist del dictamen deben decir `minimal` o `minimality`.
- **Skill legacy:** `R1` cerca de `template`.
- **README:** `R1`, `R3`, `architect` y `reviewer` juntos.

## Límites
- **Sin test, para revisión contextual:**
  - si el texto conserva solo condiciones indispensables;
  - los dos casos testigo;
  - el rechazo de quitar una garantía como «simplificación»;
  - que el exceso de detalle siga siendo opcional;
  - definiciones que compitan entre sí;
  - si cada ruta se puede usar por sí sola.
- **Sensibilidad:** no demostré que los tests pasen con un texto correcto; eso queda para GREEN.
- **Aislamiento:** no abrí implementación ni el README; los tests los leen al ejecutarse. Una búsqueda en `docs/` mostró líneas sueltas de copias de agentes instalados (`docs/specs/020-001-…/fixtures/installed-agents/`) y no las usé para derivar los tests.
- **Otros módulos:** no corrí los siete adicionales que recomienda la auditoría, porque el encargo pide la selección de la spec.
- **Suite completa no realizada:** la unidad es parte del epic 021.