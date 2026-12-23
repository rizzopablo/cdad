Route C validated before drafting: the single identification block matches `cdad_packet.py render ... --route C` exactly; `validate-request` and `validate-packet` both exit 0; spec sha256 matches `a15a2fd0…b64b5f`. No files were edited.

---

# Draft 1 — `docs/activeContext.md`

Insert the new feature entry directly below the epic-021 summary and above the `021-003` entry, and supersede the epic summary paragraph with the line shown after it.

## New entry

```markdown
## 2026-12-22 — Feature: 021-004-native-result-record

**Closed** — epic 021 (`epic-021-cycle-efficiency`), fourth unit under <owner>'s delegated HITL. Native OpenCode result recovery: `cdad_dispatch.py record --recover-native` (mutually exclusive with `--native-result`) reads the finished child's exact final text from the configured session store (`session_part` text parts of the last assistant message in `ordinal` order, direct concatenation without trimming, normalisation or final newline), binds it to the unique `CDAD native attempt:` line, packet, child, parent, agent and pre-dispatch instant, requires a successfully terminated child (one `finish = stop` answer, one terminal idle, nothing after it), and stages it through the existing attempt, registration and reception path. Refusals — missing, conflicting or ambiguous binding; incomplete, failed, stale or later-turn capture; unsupported schema; unusable text; missing `session_part` — fail closed with a specific diagnosis and no new attempt, staged part, descriptor or receipt. Explicit `--native-result`, attempt-only mode, absent-config recording, external dispatch, server/standalone and both packet routes remain available. Closing evidence: `docs/specs/021-004-native-result-record/closure.md`.

**Relevant decisions.** *Opt-in recovery reusing the existing recording protocol* — `--recover-native` is a new switch, mutually exclusive with `--native-result`, store-specific interpretation stays in the OpenCode module, and registration/staging/reception are reused; omitting `--native-result` keeps its attempt-only meaning (trade-off: one more flag and localised schema knowledge, no new result protocol). *Explicit correlation instead of recency or a new reservation service* — a fresh attempt id is chosen before dispatch and an inert `CDAD native attempt: <id>` line travels in the dispatch preamble, together with the exact child session, dispatching parent and pre-dispatch `--since`; the line carries correlation evidence only, never authority (trade-off: the operator must retain the attempt line, child id and instant, and a prompt marker is not cryptographic attestation). *Only the observed `session_part` representation, exact bytes* — refuse inline-only and mixed inline/part text, concatenate ordered text parts without invented separators; order and fragments are never guessed (trade-off: older inline-only stores are unsupported and fail closed; compatibility is scoped to the observed OpenCode 2.6.7 server-mode store). *Completion is established by terminal evidence* — one completed answer, one terminal idle and no row between them; an earlier idle or a later turn is refused (trade-off: if the live runtime writes a row between the answer and the idle, recovery refuses safely and the explicit mechanism is used instead).

**Technical debt detected.** Spec §6 `deferred-hardening`, carried with dispositions: automatic discovery of child IDs or store locations (**excluded** — explicit correlation prevents selection by recency or guesswork); additional runtime adapters, older inline assistant content and undocumented formats (**deferred** — no evidence establishes equivalent completion and text semantics; unsupported captures fail closed); live-runtime compatibility matrix, performance campaign and exhaustive lock/crash testing (**deferred** — focused bounded-read and failure checks cover this unit's promises); new transactional ledger, cryptographic provenance and orchestrator automation beyond the recording invocation (**excluded** — not required to reuse the existing recording protocol). Review optional dispositions: **O2 accepted behaviour** — the same child may be registered under two attempts; the recovered attempt is the correctly bound one and the guidance deliberately uses a fresh attempt id when recovery is impossible; **O4 deferred-hardening** — a traceback instead of a diagnosis for text that cannot be encoded (no durable effects, rare case, diagnosis quality only); **O5 deferred-hardening** — several reads without a shared transaction (no harmful interleaving found; later turns are refused by the message checks). Limits: Route A recovery is exercised by fixtures only; no live end-to-end recovery on a real store; the observation is one host/version. No `systemPatterns.md` change.

**Next feature in queue.** None: the four features of epic 021 are closed; epic 021 stays open, and its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, deployed or installed.
```

## Superseding edit to the epic-021 summary paragraph

Replace the current sentence listing closed features:

> `021-001-evidence-cadence`, `021-002-focused-route` and `021-003-lean-administration` closed (entries below).

with:

> `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration` and `021-004-native-result-record` closed (entries below).

Keep the remainder unchanged (epic 021 stays open; closure awaits <owner>'s order; nothing published, installed or pushed).

---

# Draft 2 — `docs/progress.md`

## Current status paragraph replacement

In the `## In progress` epic-021 paragraph, replace:

> **`021-001-evidence-cadence`, `021-002-focused-route` y `021-003-lean-administration` cerradas** (ver `## Done`).

with:

> **`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration` y `021-004-native-result-record` cerradas** (ver `## Done`).

Everything else in that paragraph stays as is (epic 021 open; closure awaits <owner>'s order; nothing published, installed or pushed).

## New Done entry

Insert at the top of `## Done`, before the `021-003-lean-administration` entry:

```markdown
- **021-004-native-result-record** (2026-12-22, epic 021 — cuarta unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — recuperación nativa del resultado de OpenCode: `cdad_dispatch.py record --recover-native` lee el texto final exacto del store de sesión configurado (`session_part` del último mensaje del asistente, orden `ordinal`, sin normalización), lo vincula a la línea única de intento, paquete, hijo, padre, agente e instante previos al despacho, exige cierre terminal exitoso y lo entrega por el registro/recepción existente; rechaza capturas incompletas, ambiguas o contradictorias sin efectos. Los modos explícitos y ambas rutas de paquete quedan disponibles. Cierre: `docs/specs/021-004-native-result-record/closure.md`. **Deuda:** `deferred-hardening` de la spec §6 con sus disposiciones y las opcionales O2 (comportamiento aceptado), O4 y O5 (hardening diferido), detalladas en el cierre. Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado.
```

No verification counts or test narrative are repeated here; the closure owns them.

---

# Draft 3 — ADR suggestion

**Suggested: ADR-047 (MADR draft). Confidence: High.**

```markdown
# ADR-047 — Recuperación nativa del resultado por observación de solo lectura del store y correlación explícita de intento

- **Estado:** Propuesto (borrador para aprobación del Memory Bank por el dueño).
- **Fecha:** 2026-12-22.
- **Decisor:** <owner> (pendiente de aprobación).
- **Confianza:** Alta — la decisión está fijada en la spec aprobada y cerrada con 0 hallazgos bloqueantes en revisión independiente; la confianza en compatibilidad en vivo es media (una sola versión/host observados).
- **Origen:** `docs/specs/021-004-native-result-record/{spec.md,closure.md,store-observation.md}`; commits `acf108c5`, `c833b6ab`.

## Contexto y problema

El resultado de un hijo nativo de OpenCode puede registrarse sin retranscribir FINAL TEXT, pero el texto final del niño no está disponible por los consumidores actuales: la observación existente ignora `session_part`, y la ruta de registro ordinaria admite identidad no verificada porque recibe bytes explícitos. Una búsqueda por padre/agente/tiempo no distingue trabajos concurrentes ni reintentos del mismo paquete, y aceptar un turno posterior o una captura incompleta vaciaría la promesa de atribución.

## Drivers de decisión

- Atribuir el resultado al intento exacto del despacho, no por recencia ni por confianza del prompt.
- Preservar el texto exacto y reutilizar registro, staging y recepción existentes sin protocolo nuevo.
- Fallar cerrado ante capturas ambiguas, incompletas, fallidas o incompatibles, sin efectos durables.
- No ampliar autoridad ni crear ledger, servicio de reserva o automatización del orquestador.

## Decisión

1. **Recuperación opt-in.** `record` acepta `--recover-native` (mutuamente exclusivo con `--native-result`); la interpretación del store vive en el módulo de OpenCode y se reutilizan registro, staging y recepción. Omitir `--native-result` conserva su significado de solo-intento.
2. **Correlación explícita.** Se elige un identificador de intento antes del despacho; el preámbulo lleva una línea inerte `CDAD native attempt: <id>`, junto con el ID de sesión del hijo, el padre que despacha y un instante `--since` previo. El preámbulo es evidencia de correlación, nunca autoridad.
3. **Representación observada, bytes exactos.** Se soporta solo `session_part`: últimos mensajes `session_part` del último mensaje del asistente, orden `ordinal`, concatenación directa de las partes de texto sin separadores, trim ni normalización. Se rechaza texto inline-only o mixto, ordinales inválidos y fragmentos malformados.
4. **Cierre terminal comprobado.** Se exige una única respuesta con `finish = stop`, un único idle terminal exitoso y ninguna fila entre ambos ni posterior; un turno previo o posterior, o un hijo fallido/interrumpido/pendiente, se rechaza sin efectos.
5. **Reutilización del protocolo existente.** La recuperación registra el intento y prepara la parte y el descriptor ordinarios para recepción; no crea recibo ni aprobación, y un reintento no reemplaza evidencia en conflicto.

## Consecuencias

- *Positivas:* el resultado nativo se recupera sin retranscripción y con atribución verificable; las rutas explícitas, el modo solo-intento, la configuración ausente, el despacho externo y las rutas A/C de paquete no cambian.
- *Costos y trade-offs:* el operador debe construir el preámbulo y retener ID de hijo e instante; la compatibilidad queda acotada al store observado (OpenCode 2.6.7, modo servidor); ciertos estados de captura se rechazan aunque la ejecución haya ocurrido, dejando `--native-result` como salida deliberada.
- *Deuda y límites:* O2 se registra como comportamiento aceptado (mismo hijo bajo dos intentos); O4 (traceback en lugar de diagnóstico para texto no codificable) y O5 (varias lecturas sin transacción compartida) quedan como `deferred-hardening`; Route A solo por fixtures, sin prueba en vivo end-to-end ni matriz de compatibilidad.

## Alternativas consideradas

- **Seleccionar el hijo por recencia, padre, agente o tiempo:** rechazada; no distingue concurrencia ni reintentos del mismo paquete.
- **Registrar automáticamente el último mensaje del asistente sin línea de intento:** rechazada; permitiría atribuir un turno posterior o de otro intento.
- **Soportar también texto inline y formatos no documentados:** diferida; no hay evidencia de semántica equivalente de cierre y texto; esos casos fallan cerrado.
- **Introducir un ledger transaccional o attested provenance criptográfica:** excluida; no es necesario para reutilizar el protocolo de registro y ampliaría el alcance.
```

Note for the orchestrator: if this ADR is approved, the `docs/systemPatterns.md` decisions table row and the file under `docs/adr/` are the orchestrator's to materialize; this scribe draft does not edit them.