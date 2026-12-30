## Route C intake (validated, no file edits / no commit / no approval)

- Identification (Route C, no inline body): `packet_id=021-008-technical-debt-scribe-memory-002`, `execution_id=exec-021-008-technical-debt-001`, `execution_context=v2` (`.cdad-execution/executions/exec-021-008-technical-debt-001/execution.json`), `contract=compact-task`, packet/request match the named paths. Matches validated `REQUEST.json`.
- Canonical validation: `python3 <repo>/skills/cdad-cycle/scripts/cdad_packet.py render --project-root <repo> --request .cdad-execution/packets/021-008-technical-debt-scribe-memory-002/REQUEST.json` produced a render identical to `PACKET.md` (11,433 bytes each). `validate-request` and `validate-packet` rc=0. Spec sha256 confirmed `606f90b8d488d56b13811b6f7172e488b9c3140cec35065efe80611b57e7d119` (`docs/specs/021-008-technical-debt/spec.md`). No other packet looked up.
- Inputs read (declared): `docs/specs/021-008-technical-debt/spec.md`, `plan-review.md`, `plan-review-2.md`, `test-audit.md`, `red-report.md`, `green-report.md`, `review.md`, `review-2.md`, `review-fix-report.md`, `docs/epics/epic-021-cycle-efficiency/execution.md`, `README.md` (lean closing convention), `docs/activeContext.md`, `docs/progress.md`, `docs/systemPatterns.md` (lines ~846-858), `docs/projectbrief.md`, `docs/specs/021-002-focused-route/closure.md`, `docs/specs/021-006-minimal-contract/closure.md`. `docs/specs/021-008-technical-debt/closure.md` does not exist (orchestrator materializes/finalizes). No files modified; no commit.

## 1) PC-1 pointer — `docs/systemPatterns.md` (exact old/replacement)

**Old text (exact):**
```md
  consulta la ruta enfocada aplicable a este repositorio en `README.md` §«Focused
  route for contained corrections»; no se reproduce aquí.
- **El reemplazo valida el encargo resultante completo (005-005 PD-1..PD-7;
```

**Replacement text (exact):**
```md
  consulta la ruta enfocada aplicable a este repositorio en `README.md` §«Focused
  route for contained corrections»; no se reproduce aquí. La convención compacta de
  evidencia de cierre de este repositorio (qué va al `closure.md` de la feature y
  qué conservan las entradas vivas) está definida en `README.md` §«Lean closing
  evidence for this repository»; no se reproduce aquí.
- **El reemplazo valida el encargo resultante completo (005-005 PD-1..PD-7;
```

## 2) `docs/activeContext.md` — new entry (insert at top, after the `---` following the epic status block)

```md
## 2026-12-26 — Feature: 021-008-technical-debt

**Closed** — epic 021 (`epic-021-cycle-efficiency`), eighth unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD closed the actionable technical debt recorded by epic 021 without changing the installation: the epic's lean closing convention is now reachable from the normal Memory Bank route (`docs/systemPatterns.md` pointer to `README.md` §"Lean closing evidence for this repository"); the bounded-reading measurement is recorded as evidence; native recovery (`cdad_delegate_opencode.py`, `cdad_dispatch.py`) keeps exact final text on a coherent observation and reports encoding failures cleanly at the recovery/result boundary. Closing evidence: `docs/specs/021-008-technical-debt/closure.md`.

**Relevant decisions.** *PC-1 pointer by reference, not a copied rule* — the `systemPatterns.md` note points beside the existing cadence/focused-route pointers to the README owner section; it does not redefine the rule or rewrite historical Memory Bank entries (trade-off: discoverability depends on that one pointer and session-time reading). *PC-2/PC-3 recorded as measured evidence, not as a before/after claim* — at fixed snapshot `3ac6ad29`, the named orientation question ("What was the last completed feature, what was its outcome and what is next?") is answered from the 7,985-byte 021-007 section of `docs/activeContext.md` (lines 13-22) plus the 1,837-byte `docs/progress.md` Done bullet; full-file sizes 654,170 and 256,668 bytes are size references only. The historical required-reading baseline is not recorded. Preservation is recorded, not inferred: earlier Memory Bank entries were preserved; the `stage_history` prefix is identical (1,725 entries at `90075d37` are a prefix of 1,742 at the measurement, appended only); bounded status emitted 2,940 bytes with no `stage_history`. *PC-4 equivalence by actual owners, no new surface* — the assessment mapped request validation, complete canonical comparison (Route A), Route C identification/context/publication checks, received-message comparison and result registration to their actual owners, retaining the existing combined intake (no new receiver command, bypass or validation cache). *PC-5/PC-6 encoding handled at the real boundary* — the adapter validates `final_text` UTF-8 encodability before serializing recovery JSON; the result envelope (JSON and plain text) prints natural characters when stdout encoding can represent them and falls back to ASCII escaping only when it cannot; unencodable recovered final text / Route A dispatch text fail with a controlled diagnosis and no durable effect, while Route C inert trailing text remains inert. *PC-7/PC-8 consistent read snapshot* — native recovery reads schema/session/message/part under one explicit read transaction (`BEGIN`/`ROLLBACK`/`close()` in `finally`, no poll/retry), so a concurrent committed change cannot produce a mixed successful result (WAL scenario; a rollback-journal writer refusal is a coherent locked outcome, not a mixed recovery).

**Technical debt detected / residue.** Spec §10 `deferred-hardening` carried: physical archive/rotation of historical Memory Bank entries (needs approved migration/reference-preservation design); destructive history compaction/partition (needs compatibility tooling and demonstrated equivalence); automatic read enforcement and runtime-wide telemetry; new receiver command, validation bypass or reusable validation cache; live-runtime concurrency campaign, exhaustive crash testing and additional adapters; automatic semantic classification, quantitative postcondition ceilings and historical specification migration; branch creation/publication automation, new hooks, scanner infrastructure and remote-provider simulations; general manual modernization and unrelated historical wording cleanup (021-007 general manual references `CDAD_metodologia.md:1609,1705,2890` re-scoped to a separate documentary alignment decision; no broader methodology rewrite authorized here); new full-suite benchmark or epic-close timing. Dispositions: **021-002 O2** section density pending optional edit, retained non-blocking (not a non-repo real case). **O3** accepted non-blocking residue — unencodable `model` value traceback in `_register_attempt` (`cdad_dispatch.py`), out of PC-6 scope (PC-6 covers recovered final text and stored dispatch text); base also failed earlier; no durable effects. **N1** deferred-hardening — two corrected behaviours lack committed tests (natural UTF-8 envelope output and split-surrogate refusal); promised PC-5/PC-6 behaviour is tested and both corrections were observed in review. **FYI1** limit (not a blocking finding) — a non-ASCII project path still tracebacks only when Python filesystem encoding is forced to ASCII with `PYTHONCOERCECLOCALE=0` and `PYTHONUTF8=0` (path-resolution limit; base also fails; PC-5 does not cover that configuration). 021-006 O1/O2/N1/N2 retained; 021-005 optional wording retained; earlier exclusions retained; no epics 019/020 debt. No committed promise deferred.

**Suite / limits.** `suite completa no realizada` (epic 021 cadence): motive feature inside epic 021; selection = the focused 021-008 tests plus the proportional regression selected by the test-writer/audit (see `docs/specs/021-008-technical-debt/closure.md`); limits = no full-suite green, no installation/publication/push, no live-runtime concurrency benchmark, no runtime-read reduction claim, no general terminal/output-stream support claim. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order.

**Next feature in queue.** None queued inside epic 021: the eight features planned for this delegated order are closed. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---
```

## 3) `docs/activeContext.md` — epic status paragraph (exact old/replacement)

**Old text (exact):**
```md
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract` and `021-007-epic-branch-hygiene` closed (entries below). Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

**Replacement text (exact):**
```md
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract`, `021-007-epic-branch-hygiene` and `021-008-technical-debt` closed (entries below). The eight features delegated for this order are complete. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

## 4) `docs/progress.md` — epic paragraph under `## In progress` (exact old/replacement)

**Old text (exact):**
```md
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract` y `021-007-epic-branch-hygiene` cerradas** (ver `## Done`). Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

**Replacement text (exact):**
```md
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract`, `021-007-epic-branch-hygiene` y `021-008-technical-debt` cerradas** (ver `## Done`). Las ocho features delegadas para esta orden están completas. Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

## 5) `docs/progress.md` — Done bullet for 021-008 (insert at top of `## Done`, before 021-007)

```md
- **021-008-technical-debt** (2026-12-26, epic 021 — octava unidad; cierre bajo la HITL delegada del epic, D14, sin publicación, instalación ni push) — Cierra la deuda técnica accionable registrada por el epic 021: puntero en `docs/systemPatterns.md` a `README.md` §"Lean closing evidence for this repository" (sin redefinir la regla); medición de lectura acotada registrada en snapshot fijo `3ac6ad29` (sección 021-007 de `activeContext.md` 7.985 bytes, líneas 13-22, + bullet Done de `progress.md` 1.837 bytes; tamaños completos 654.170 y 256.668 bytes como referencia; baseline histórico "not recorded"; `stage_history` prefijo idéntico 1.725 en `90075d37` de 1.742 en la medición, solo anexado; status acotado 2.940 bytes sin `stage_history`); evaluación de equivalencia PC-4 mapeada a dueños reales (validación de request, comparación canónica completa, checks de ruta C, comparación del mensaje recibido y registro de resultado), conservando el intake combinado existente; recovery nativa con validación UTF-8 del `final_text` antes de serializar y sobre de resultado (JSON/texto) en caracteres naturales cuando la codificación de salida los representa, con escape ASCII solo como fallback, más observación consistente por transacción de lectura. Cierre: `docs/specs/021-008-technical-debt/closure.md`. **Deuda/residuo:** §10 `deferred-hardening` con disposiciones (archivo/rotación histórica, compactación de `stage_history`, enforcement/telemetría de lectura, nuevo comando/bypass/caché de validación, campaña de concurrencia en vivo/adaptadores extra, clasificación semántica/techos cuantitativos/migración histórica de specs, automatización de ramas/publicación/hooks/escáneres, modernización del manual general fuera de alcance — refs `CDAD_metodologia.md:1609,1705,2890` re-encuadradas a decisión documental separada, benchmark/tiempo de cierre de epic); 021-002 O2 pendiente de edición opcional (no bloqueante); O3 residuo aceptado no bloqueante (traceback por `model` no encodable en `_register_attempt`, fuera de PC-6; base también fallaba; sin efectos durables); N1 hardening diferido (faltan tests comprometidos para salida UTF-8 natural del sobre y rechazo de surrogates partidos; PC-5/PC-6 probados y correcciones observadas en review); FYI1 límite (path no ASCII solo tracebacks con `PYTHONCOERCECLOCALE=0` y `PYTHONUTF8=0`; límite de resolución de path; base también falla; PC-5 no cubre esa configuración). Se retienen O1/O2/N1/N2 de 021-006, wording opcional de 021-005 y exclusiones anteriores; sin deuda de epics 019/020. **Suite completa no realizada** (cadencia epic 021; selección focal/proporcional registrada en el cierre). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
```

## 6) Other `systemPatterns.md` pointer needed?

No. The approved spec requires only the PC-1 pointer (spec §4.1 authorizes `docs/systemPatterns.md` for "One repository-convention pointer through the existing Memory Bank materialization route" and PC-1 defines that single pointer to `README.md` §"Lean closing evidence for this repository"). The existing related pointers (evidence cadence and focused route) already exist beside it; no other systemPatterns.md pointer is required or authorized by this contract.

## 7) ADR decision

**No ADR suggested.**

Reason: this feature closes recorded technical debt with bounded corrections and one repository-convention pointer. It introduces no new role, mode, stage, gate, command, schema field, installation requirement, or durable state/history format. The PC-5/PC-6/PC-7 fixes stay within existing authorized surfaces and preserve existing contracts (exact text preservation, fail-closed registration, read-only bounded recovery, existing combined intake). The PC-4 outcome is an evidence-backed equivalence assessment that explicitly retains the existing combined intake and trust boundaries; it does not add a new receiver command, bypass, or validation cache. The pointer defers to the existing README owner section (same single-owner pattern already used for cadence and focused route). No architectural decision of ADR-level significance is implied beyond the approved spec. Confidence: High (that no ADR is needed).