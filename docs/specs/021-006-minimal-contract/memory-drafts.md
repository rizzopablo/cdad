# Scribe drafts — 021-006-minimal-contract (Stage 5 Memory Bank)

Drafts only — the user approves, the orchestrator materializes (ADR-003). No files were edited. Dates 2026-12-26. Language matches each document (Spanish entries; ADR headings per convention).

## Draft 1 — new `docs/activeContext.md` entry (top of entries, after the epic status line)

```
## 2026-12-26 — Feature: 021-006-minimal-contract

**Closed** — epic 021 (`epic-021-cycle-efficiency`), sixth unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD now treats **contract minimality as a methodology default for the architect and reviewer roles**: R1 extended in `sources/roles/architect.md` (principal conditions indispensable for each observable promise, decision test, equivalent scenarios without quota, distinct committed outcomes kept, reasoned `deferred-hardening`, minimality never weakens acceptance/R7) and R3 extended in `sources/roles/reviewer.md` (draft review assesses minimality against R1 and the declared intention, identifies excess detail and missing indispensable conditions, omission blocking under the sufficiency rule, excess detail optional by default). Shipped consumers route by reference (stage 2, stage 4, both substages, handoff Draft prompt, both re-entry checklists, legacy skill); the shipped template keeps an operative `Application of R1` usable without `sources/` or a generated agent; both runtimes' eight architect/reviewer agents regenerated with `make agents`; `README.md` declares this repository applies the default by reference without a competing definition. Closing evidence: `docs/specs/021-006-minimal-contract/closure.md`.

**Relevant decisions.** *Extend the two role owners, do not create a third* — R1/R3 remain the only normative owners and consumers route by reference; a repository-only convention would not reach adopting projects and a source-only pointer would leave shipped routes without usable guidance (trade-off: every consumer change must keep the pointer name and carrier, and the template keeps the operative text as an application, not a competing rule). *Keep a short operative application in the shipped template* — B1 of `plan-review.md` closed in `plan-review-2.md`: the template retains the `Application of R1` sentence and manual drafting does not depend on `sources/` or a generated agent (trade-off: the rule is stated twice in practice, once as owner text and once as application, so a future R1 change must be propagated by hand and the tests would not detect a stale copy). *Excess detail is optional by default* — R3 keeps the existing finding classification and blocks only on the existing evidence/consequence/closure grounds; no new verdict category, no PC quota (trade-off: a reviewer may still disagree on whether a condition is indispensable, which stays contextual). *Single-owner discipline survives the consumer spread* — the review found no competing definition; the five consumer paraphrases (O1) and the legacy skill's "contract default" wording (O2) were recorded as optional, not blocking.

**Technical debt detected.** Spec §7 `deferred-hardening`, carried with dispositions: automated semantic classification of arbitrary specifications (**excluded** — indispensability depends on the promise and its context; independent review is the committed verification); quantitative PC ceilings, coverage metrics and model-output benchmarks (**excluded** — they measure proxies); retrospective migration of historical specifications and external installations (**excluded** — not required to establish the default in shipped instructions); broader cleanup of historical guidance unrelated to this criterion (**excluded** — would expand the change without protecting an additional committed outcome). No committed promise deferred. Result-review optional dispositions (round 1/2, 0 blocking, no round 2): **O1** (Consider) paraphrase of the R1 criterion in five consumers besides the template — recorded as deferred-hardening residue (template keeps the operative text; pointers name R1/R3 plus the generated role instructions); **O2** (Consider) the legacy skill calls the template application "the contract default" and never names the architect as owner — recorded as deferred-hardening residue; **N1** (Nit) "R1" has two meanings in stage 4 — optional, recorded; **N2** (Nit) pointers name only the generic agent file, not the `-odoo` variants — optional, recorded, no guidance lost. **Suite completa no realizada** for this feature (focused selection 3 + 80 + 43 tests passing; epic cadence). Nothing published, installed or pushed.

**Next feature in queue.** `021-007-epic-branch-hygiene` and `021-008-technical-debt` remain queued in epic 021. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

## Draft 2 — epic status paragraph at the top of `docs/activeContext.md` (exact old → replacement)

**Old:**
```
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record` and `021-005-minimal-verified-fix-cycle` closed (entries below). Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

**Replacement:**
```
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle` and `021-006-minimal-contract` closed (entries below). Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

## Draft 3 — epic-021 paragraph under `## In progress` in `docs/progress.md` (exact old → replacement)

**Old:**
```
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record` y `021-005-minimal-verified-fix-cycle` cerradas** (ver `## Done`). Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

**Replacement:**
```
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle` y `021-006-minimal-contract` cerradas** (ver `## Done`). Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

## Draft 4 — `docs/progress.md` Done bullet for 021-006

```
- **021-006-minimal-contract** (2026-12-26, epic 021 — sexta unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara como default metodológico la minimalidad del contrato para los roles architect y reviewer: R1 en `sources/roles/architect.md` (condiciones principales indispensables, test de decisión, escenarios equivalentes sin cuota, resultados comprometidos distintos, `deferred-hardening` razonado, no debilita aceptación/R7) y R3 en `sources/roles/reviewer.md` (revisión de borrador evalúa minimalidad contra R1 e intención, exceso y omisión, omisión bloqueante, exceso opcional por defecto). Consumidores por referencia, plantilla con aplicación operativa de R1, ocho agentes regenerados, `README.md` declara la aplicación. Cierre: `docs/specs/021-006-minimal-contract/closure.md`. **Deuda:** §7 `deferred-hardening` con sus disposiciones (clasificación semántica automática, techos cuantitativos/benchmarks, migración retrospectiva y limpieza histórica excluidos) y opcionales O1/O2/N1/N2 de la revisión de resultado, detalladas en el cierre. **Suite completa no realizada** (3 + 80 + 43 tests). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
```

(8 lines.)

## Draft 5 — `docs/systemPatterns.md` pointer

**No pointer needed.** The approved spec states that `docs/systemPatterns.md:545,850` needs no normative change, and the existing 021-003 O1 pointer (permanent pointer in `systemPatterns.md`) remains outside this spec and open. No draft text required.

## Draft 6 — ADR decision

**No ADR suggested.** The change is a methodology default extension routed through existing role owners (R1/R3) and consumers; it introduces no new role, mode, stage, gate, command, schema field or installation requirement, and no irreversible architectural commitment beyond what the role sources and the shipped template already carry. The existing ADR index pattern (12 ADR files not cited by filename, per the review's FYI) is untouched. Confidence: n/a — no ADR proposed.

---

Note (for the record): the Memory Bank update is approved under the delegated HITL (D14, same reading as D3/D11/D13) and is reported to <owner>. Drafts are FINAL TEXT for approval; no files were modified.