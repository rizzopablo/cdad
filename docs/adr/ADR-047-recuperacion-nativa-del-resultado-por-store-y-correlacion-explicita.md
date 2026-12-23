# ADR-047 — Recuperación nativa del resultado por observación de solo lectura del store y correlación explícita de intento

- **Estado:** Aceptado (aprobación del Memory Bank delegada por <owner> para `epic-021-cycle-efficiency` el 2026-12-22; `execution.md` D11).
- **Fecha:** 2026-12-22.
- **Decisor:** <owner> (HITL delegada al orquestador para `epic-021-cycle-efficiency`).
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
