# CDAD Scribe — Drafts for 021-007-epic-branch-hygiene (FINAL TEXT)

> Read-only: no files were edited, no commits created. Memory Bank update is approved under delegated HITL (D14, same reading as D3/D11/D13) and is reported to <owner>, who may revoke it. Drafts below are the FINAL TEXT for the orchestrator to materialize under ADR-003.

---

## Draft 1 — new `docs/activeContext.md` entry (top of the entries, after the epic status paragraph)

Insertion point: immediately after the epic status paragraph at the top of the entries (see Draft 2 for the exact old/replacement of that paragraph). The new entry goes **above** the `## 2026-12-26 — Feature: 021-006-minimal-contract` heading.

```markdown
## 2026-12-26 — Feature: 021-007-epic-branch-hygiene

**Closed** — epic 021 (`epic-021-cycle-efficiency`), seventh unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD now declares **branch per epic and push hygiene as methodology default**: `epic-discovery.md` owns the epic's own branch, created at confirmed epic start from the project's integration base (without assuming `main`; an unknown base goes to the stage 5 §5.6 user confirmation, never silent inference; queries and resumptions create no branch) and identifies the epic branch as the integration point for its features; `stage-5-merge.md` §5.5 routes an epic feature to the epic's own branch when it exists (otherwise the current destination plus §5.6 confirmation) and standalone features keep their current destination, the epic branch reaching the integration base at epic closure per convention; §5.6 Step 2 respects that distinction for local integration and PR destination; the new Step 4 "Push hygiene" requires, before each owner-authorized push, a single squash commit of the approved delta against the updated remote tip of the destination (or, on first publication of a new destination, the updated remote tip of the corresponding integration base), with successive publications adding only the new delta, local commits preserved, published history never rewritten, full candidate tree reviewed and sanitized (secrets, private data, local paths), an unresolved sensitive finding blocking publication, and the format neither authorizing the push nor imposing squash on local integration; `epic-closure.md` only references the owner; `README.md` declares this repository adopts the behaviour. Publication policy is referenced, not duplicated. Closing evidence: `docs/specs/021-007-epic-branch-hygiene/closure.md`.

**Relevant decisions.** *Two owners for two moments, not one rule in two places* — `epic-discovery.md` owns branch creation (at confirmed epic start) and `stage-5-merge.md` owns push preparation (at each push); centralizing both in closure would arrive too late to create the branch or prepare an intermediate publication, and a README-only rule would not reach adopting projects, while repeating it in every epic reference would create divergent definitions (trade-off: the consumer table and controls had to be extended so stage 5 covers both §5.5 and §5.6, and the pointer in E1 must stay a reference, not a restatement). *Branch of work and publication commit are distinct concepts* — local commits, auxiliary branches, per-role commit responsibility and existing integration strategies are preserved, and squash is required only for the authorized push, never for local integration (trade-off: two concepts to keep separate in wording; an agent working in order could otherwise push before reading the rule — O2, closed in round 2). *Single squash against the updated remote tip, successive delta only* — initial and successive publication bases are explicit (updated remote tip of the destination; updated remote tip of the integration base on first publication of a new destination), local commits are kept and published history is never rewritten (trade-off: if the integration base is not on the remote, it must be published first or confirmed with the user — O1, closed in round 2; the repository itself is 1569 commits ahead of `origin/main`). *Full candidate tree, not the last diff* — secrets, private data and identifiable local paths are excluded and an unresolved finding blocks publication; review is not deferred to PR integration (trade-off: no automatic scanner is promised; it remains a manual, documented step). *Adoption declared, policy not duplicated* — `README.md` links `epic-discovery.md`, `stage-5-merge.md` and `docs/publication-policy.md`; the protected local procedure keeps its authority (trade-off: the general methodology stays portable and depends on no private document for its explanation).

**Technical debt detected.** Spec §10 `deferred-hardening`, carried with dispositions: automation of branch creation and publication (**excluded** — would introduce executable behaviour and new permissions); branch naming conventions (**excluded** — not needed for a branch of its own and could compete with project conventions); secret scanners, hooks and remote controls (**excluded** — no automatic detection is promised; needs an independent contract); migration of active epics or modification of their history (**excluded** — scope is limited to new epics); simulations against real Git providers (**excluded** — no Git implementation is modified and publication is out of mandate); exhaustive verification of installations and adapters (**excluded** — no installation, generation or runtime interface is modified); update of the general manual (**deferred documental debt** — `CDAD_metodologia.md:1609,1705,2890` still describe integration into `main` and recommend squash on merge; aligned with the distinction between integration destination and publication preparation; resolution requires an orchestrator and competent decisor disposition; the manual does not substitute the corrected operational instructions). No committed promise deferred. Result-review dispositions (round 1/2, 0 blocking, no round 2 opened): **O1** (Consider, bucket m) first-publication base may not exist on the remote — closed in round 2 by the clause "if the integration base is not on the remote, publish it first or confirm the base with the user"; **O2** (Consider, bucket m) the push option did not point to the hygiene step — closed by adding "(apply Step 4 first)" to option 2, four choices unchanged; **O3** (Consider, bucket m) the closure note said more than a reference — closed by keeping "Closure does not authorize a push" and the pointer and dropping "Publishing the merged result is not part of closure"; **O4** (Nit, bucket h) two awkward sentences in epic start — closed by rewording "the coordinator has the epic's own branch created" and "The per-push hygiene rule is owned by …"; **O5** (Nit, bucket h) "current destination" should read "project's integration base" — closed in the round-2 review-fix commit (`3755d1ad`). Draft-review dispositions (round 1/2, F1 blocking closed, F2–F6 optional closed): **F1** stage 5 still sent every epic feature to `main` — closed by routing the epic feature to the epic branch in §5.5 and §5.6; **F2** "current publication base" undefined for repeated pushes — closed by defining initial and successive bases; **F3** rule reachable only from closure — closed by the short pointer beside the branch definition in E1; **F4** E1 did not state what to do when the integration base is unknown — closed by reference to §5.6 confirmation; **F5** cited policy range omitted binding rules — closed by citing `3-36,126-140`; **F6** manual missing from consumer analysis — closed by listing it and treating the mismatch as debt. Plan-review round-2 optionals **G1** and **G2** accepted as optional and recorded (G1: say "remote" for the integration base on first publication; G2: "the epic's own branch, when it has one", otherwise current destination plus base confirmation — the orchestrator may also record the destination for `021-008`). **Suite completa no realizada** for this feature (focused selection 3 + 65 tests passing, `validate-consistency.sh` 182/183 with only the pre-existing F011 failing; epic cadence). Nothing published, installed, pushed or branched.

**Next feature in queue.** `021-008-technical-debt` remains queued in epic 021. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

---

## Draft 2 — exact old and replacement text of the epic status paragraph at the top of `docs/activeContext.md`

**Old text** (the current paragraph, verbatim):

```
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle` and `021-006-minimal-contract` closed (entries below). Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

**Replacement text**:

```
## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract` and `021-007-epic-branch-hygiene` closed (entries below). Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.
```

Change: added `021-007-epic-branch-hygiene` to the closed list (seven closed features total).

---

## Draft 3 — exact old and replacement text of the epic-021 paragraph under `## In progress` in `docs/progress.md`

**Old text** (verbatim, first paragraph under `## In progress`):

```
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle` y `021-006-minimal-contract` cerradas** (ver `## Done`). Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

**Replacement text**:

```
**`epic-021-cycle-efficiency` abierto el 2026-12-22 a pedido de <owner>, con plan aprobado por <owner>** (`docs/epics/epic-021-cycle-efficiency/plan.md`), HITL delegada para el epic. **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract` y `021-007-epic-branch-hygiene` cerradas** (ver `## Done`). Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado. Lo que sigue en esta sección es el estado de reposo anterior.
```

Change: added `021-007-epic-branch-hygiene` to the closed list (seven closed features total).

---

## Draft 4 — `docs/progress.md` Done bullet for 021-007

Insertion point: at the top of the `## Done` list, above the existing `- **021-006-minimal-contract** …` bullet.

```markdown
- **021-007-epic-branch-hygiene** (2026-12-26, epic 021 — séptima unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara como default metodológico la rama por epic y la higiene de publicación: `epic-discovery.md` dispone la rama propia de la epic al confirmar su inicio (base de integración, sin asumir `main`; base desconocida → confirmación de etapa 5 §5.6) y la identifica como punto de integración; `stage-5-merge.md` §5.5 enruta las features de epic a esa rama y las independientes conservan su destino; la nueva §5.6 Step 4 exige, antes de cada push autorizado, un único commit squash del delta aprobado sobre la punta remota actualizada del destino (o, en la primera publicación de un destino nuevo, sobre la punta remota actualizada de la base de integración correspondiente), con delta nuevo únicamente en publicaciones sucesivas, commits locales preservados, historia publicada nunca reescrita, árbol candidato completo saneado y hallazgo sensible sin resolver bloqueante; `epic-closure.md` solo referencia al dueño; `README.md` declara la adopción. Cierre: `docs/specs/021-007-epic-branch-hygiene/closure.md`. **Deuda:** §10 `deferred-hardening` con sus disposiciones (automatización de ramas/publicación, convenciones de nombres, escáneres/hooks/controles remotos, migración de epics activas, simulaciones contra proveedores reales, verificación exhaustiva de instalaciones y actualización del manual general excluidos/pendientes), y las opcionales O1–O5 de la revisión de resultado y F1–F6/G1–G2 de la revisión de borrador, detalladas en el cierre. **Suite completa no realizada** (3 + 65 tests; epic cadence). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
```

---

## Draft 5 — `docs/systemPatterns.md` pointer

**No pointer needed.** The approved spec (`docs/specs/021-007-epic-branch-hygiene/spec.md` §4 and the consumer analysis in §2) does not require a `systemPatterns.md` change: the ownership of branch creation lives in `epic-discovery.md` and push preparation in `stage-5-merge.md`, and `systemPatterns.md` already remits to stage 5 and to the publication policy (lines 99 and 1581) without creating a third owner. The spec explicitly states "No ADR suggested" is not applicable here because the spec does not require a pointer at all — the answer to "whether a pointer is needed" is **no**, with reason. If the orchestrator still wants a consistency pointer, the minimal location would be alongside the existing stage-5 reference at line 99, but the approved contract does not require it and adding one would create a third owner the spec forbids.

---

## Draft 6 — ADR decision

**No ADR suggested.** Reason: the feature does not introduce a new architectural decision that is not already captured by the methodology's existing ownership split (branch creation in `epic-discovery.md`, push preparation in `stage-5-merge.md`) and by the protected local publication policy. The two-owner design is a separation of responsibilities at different moments, not a new architecture, and the spec's invariants (I-1 to I-6) explicitly forbid adding fields, commands, hooks, roles, stages, gates or installation dependencies. No `systemPatterns.md` change is required (Draft 5), and there is no ADR-eligible decision that would not duplicate the existing ownership lines. Confidence: N/A (no ADR proposed).

---

## Notes for the orchestrator

- All drafts are FINAL TEXT; no files were modified (write_scope is empty).
- The Memory Bank update is approved under the delegated HITL (D14, same reading as D3/D11/D13) and reported to <owner>, who may revoke it.
- Detailed delivery, gates, verification results, suite omission and debt dispositions live in `docs/specs/021-007-epic-branch-hygiene/closure.md` (the orchestrator finalizes it); these drafts identify the feature, link to that closure and keep only what is needed to resume, without repeating the verification narrative, per README §"Lean closing evidence for this repository".
- Epic closure remains expressly excluded: it needs a new owner order (D14).
- Nothing published, installed, pushed or branched.