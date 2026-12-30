# Progress

Estado de features del proyecto.

## In progress

**Ningún epic ni feature abiertos.** `epic-021-cycle-efficiency` **cerró el 2026-12-30** con sus ocho features (`021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract`, `021-007-epic-branch-hygiene` y `021-008-technical-debt`), todas en `## Done`; el cierre está en `docs/epics/epic-021-cycle-efficiency/closure.md` (revisión de integración: `integration.md`). Estado en reposo declarado sobre la evidencia del cierre: gate sobre `7cf88b7a` (árbol limpio), suite completa ordinaria en dos mitades secuenciales **2,231 passed, 5 skipped, 0 failed** sobre 258 archivos en 79 min 48 s; la comparación no demuestra ahorro administrativo general, y la corrida sobre `a199c3e5` (2,219 passed, 2 failed, 5 skipped) queda reconciliada por referencia en el cierre (no verde, no es la corrida de cierre). La instalación local se desplegó el 2026-12-30 en `6028da7c` (`install --check` PASS 420 grupos; version-check `COHERENT`). **Lo que queda no es ciclo**: la publicación ordenada por D15 (`docs/epics/epic-021-cycle-efficiency/execution.md`), bajo `docs/publication-policy.md` y la etapa 5 §5.6; el cierre no autoriza un push. Epic 021 se desarrolló sobre `main` (la regla de rama por epic aplica a epics nuevas). Lo que sigue en esta sección es el estado de reposo anterior.

**Ningún epic ni feature abiertos.** `epic-020-project-agents-from-system` **cerró el 2026-11-22** con sus dos features (`020-001-project-permissions-in-config` y `020-002-retire-derived-pins-and-migrate`), ambas en `## Done`; el cierre del epic está en `docs/epics/epic-020-project-agents-from-system/closure.md`. El estado queda en reposo declarado sobre la evidencia del cierre: suite completa del epic en dos mitades secuenciales **A 932 passed + 4 skipped, B 1279 passed + 1 skipped, 0 failed** sobre 255 archivos; inventario vivo rc=0; `layout` y `validate-policy` rc=0. **Lo que queda no es ciclo**: **publicar**, reservado al dueño. El **despliegue se hizo** el 2026-11-22 a pedido del dueño (`install.sh` rc=0, `--check` PASS 420 grupos, `make validate` PASS; F011 era el drift por no desplegar) y el checker instalado informa `COHERENT` en las tres patas sobre `b282a4f2…`; ver `docs/runtime-adopted-version.md` v10. Los proyectos con copias propias las retiran en su **próximo `prepare`** (ver el cierre del epic). El `epic-019-discovery-dialogue` sigue cerrado (6/6, 2026-11-17; detalle en `## Done`).

## Done` y en `docs/epics/epic-019-discovery-dialogue/closure.md`. `019-006` **nunca se abrió**: su id quedó retirado cuando el dueño decidió que el despacho autocontenido se absorbiera en `019-005`. Estado en reposo declarado sobre la evidencia del cierre: suite completa **exit 0 — 2201 passed, 5 skipped, 0 failed, 5215.49 s** sobre `56e667ee` (`.cdad/orchestration/epic-019/final-suite-epic-6/`). **Lo que queda no es ciclo**: publicar (reservado al dueño), la decisión sobre una unidad de acumulación (no admitida en este epic) y la ventana de PD-11 o su presupuesto (`docs/suite-maintenance.md`). El despliegue se realizó dos veces el 2026-11-17 (`019-004` y `019-005`) y **no se publicó**.

## Done

- **epic-021-cycle-efficiency** (cerrado **2026-12-30**, **8/8**; cierre bajo la orden D15 de <owner>; epic desarrollada sobre `main`; **no publicado** al cierre) — eficiencia del ciclo CDAD sin quitar modos ni checks perdidos: cadencia de evidencia propia del repo, ruta focal para correcciones contenidas, evidencia de cierre compacta, recuperación nativa del resultado por store (ADR-047), minimalidad del contrato (R1/R3), rama por epic e higiene de push, y la deuda técnica accionable del epic (`021-001`..`021-008`, todas en `## Done`). **Gate de cierre** sobre `7cf88b7a` (árbol limpio): suite completa ordinaria en dos mitades secuenciales, 258 archivos, **2,231 passed, 5 skipped, 0 failed** en 79 min 48 s (A 960 + 4 skipped en 1,541.20 s; B 1,271 + 1 skipped en 3,244.79 s; logs `.cdad-execution/work/epic-021-suite/`). **Comparación honesta:** antes `020-002` 255 archivos, 2,211 passed, 5 skipped, 73 min 47 s en dos mitades (y `020-001` también corrió la completa, ~75 min); durante el epic las ocho features registraron `suite completa no realizada`; **no se demuestra ahorro administrativo general** — una corrida omitida no son minutos medidos, las colecciones difieren en tamaño (255 vs 258) y las cifras no comparables o no registradas se declaran así. **Reconciliación F1:** la corrida completa sobre `a199c3e5` (2,219 passed, 2 failed, 5 skipped, en `research-index.md`) pertenece al epic 021, no es verde ni es la corrida de cierre, y corrige por referencia la frase de `021-008` §PC-9 sin reescribir su cierre; la causa del fallo de timing SIGINT queda sin determinar. **Deuda que se lleva:** `deferred-hardening` de cada feature con sus disposiciones; deuda documental del manual general (`CDAD_metodologia.md:1609,1705,2890` y cadencia `1557-1565`) re-encuadrada a decisión de alineación separada; residuos aceptados (021-002 O2; 021-006 O1/O2/N1/N2; 021-005 wording; 021-007 G1/G2; 021-008 O3/N1/FYI1); rotación del Memory Bank y compactación de `stage_history` diferidas; `runtime-adopted-version.md` sin entrada de diciembre 2026 pese al despliegue local en `6028da7c`. **Lo que queda no es ciclo:** la publicación ordenada por D15 bajo `docs/publication-policy.md` y etapa 5 §5.6 (el cierre no autoriza push). Detalle: `docs/epics/epic-021-cycle-efficiency/closure.md`; revisión de integración: `docs/epics/epic-021-cycle-efficiency/integration.md`.
- **021-008-technical-debt** (2026-12-26, epic 021 — octava unidad; cierre bajo la HITL delegada del epic, D14, sin publicación, instalación ni push) — Cierra la deuda técnica accionable registrada por el epic 021: puntero en `docs/systemPatterns.md` a `README.md` §"Lean closing evidence for this repository" (sin redefinir la regla); medición de lectura acotada, preservación y status acotado registrados en `docs/specs/021-008-technical-debt/closure.md` (baseline histórico "not recorded"; `stage_history` solo anexado); evaluación de equivalencia PC-4 mapeada a dueños reales (validación de request, comparación canónica completa, checks de ruta C, comparación del mensaje recibido y registro de resultado), conservando el intake combinado existente; recovery nativa con validación UTF-8 del `final_text` antes de serializar y sobre de resultado (JSON/texto) en caracteres naturales cuando la codificación de salida los representa, con escape ASCII solo como fallback, más observación consistente por transacción de lectura. Cierre: `docs/specs/021-008-technical-debt/closure.md`. **Deuda/residuo:** §10 `deferred-hardening` con disposiciones (archivo/rotación histórica, compactación de `stage_history`, enforcement/telemetría de lectura, nuevo comando/bypass/caché de validación, campaña de concurrencia en vivo/adaptadores extra, clasificación semántica/techos cuantitativos/migración histórica de specs, automatización de ramas/publicación/hooks/escáneres, modernización del manual general fuera de alcance — refs `CDAD_metodologia.md:1609,1705,2890` re-encuadradas a decisión documental separada, benchmark/tiempo de cierre de epic); 021-002 O2 pendiente de edición opcional (no bloqueante); O3 residuo aceptado no bloqueante (traceback por `model` no encodable en `_register_attempt`, fuera de PC-6; base también fallaba; sin efectos durables); N1 hardening diferido (faltan tests comprometidos para salida UTF-8 natural del sobre y rechazo de surrogates partidos; PC-5/PC-6 probados y correcciones observadas en review); FYI1 límite (path no ASCII solo tracebacks con `PYTHONCOERCECLOCALE=0` y `PYTHONUTF8=0`; límite de resolución de path; base también falla; PC-5 no cubre esa configuración). Se retienen O1/O2/N1/N2 de 021-006, wording opcional de 021-005 y exclusiones anteriores; sin deuda de epics 019/020. **Suite completa no realizada** (cadencia epic 021; selección focal/proporcional registrada en el cierre). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
- **021-007-epic-branch-hygiene** (2026-12-26, epic 021 — séptima unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara como default metodológico la rama por epic y la higiene de publicación: `epic-discovery.md` dispone la rama propia de la epic al confirmar su inicio (base de integración, sin asumir `main`; base desconocida → confirmación de etapa 5 §5.6) y la identifica como punto de integración; `stage-5-merge.md` §5.5 enruta las features de epic a esa rama y las independientes conservan su destino; la nueva §5.6 Step 4 exige, antes de cada push autorizado, un único commit squash del delta aprobado sobre la punta remota actualizada del destino (o, en la primera publicación de un destino nuevo, sobre la punta remota actualizada de la base de integración correspondiente), con delta nuevo únicamente en publicaciones sucesivas, commits locales preservados, historia publicada nunca reescrita, árbol candidato completo saneado y hallazgo sensible sin resolver bloqueante; `epic-closure.md` solo referencia al dueño; `README.md` declara la adopción. Cierre: `docs/specs/021-007-epic-branch-hygiene/closure.md`. **Deuda:** §10 `deferred-hardening` con sus disposiciones (automatización de ramas/publicación, convenciones de nombres, escáneres/hooks/controles remotos, migración de epics activas, simulaciones contra proveedores reales, verificación exhaustiva de instalaciones y actualización del manual general excluidos/pendientes), y los hallazgos ya cerrados o incorporados de las revisiones (O1–O5 de resultado; F1 bloqueante, F2–F6 y G1–G2 de borrador), detallados en el cierre. **Suite completa no realizada** (3 + 65 tests; epic cadence). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
- **021-006-minimal-contract** (2026-12-26, epic 021 — sexta unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara como default metodológico la minimalidad del contrato para los roles architect y reviewer: R1 en `sources/roles/architect.md` (condiciones principales indispensables, test de decisión, escenarios equivalentes sin cuota, resultados comprometidos distintos, `deferred-hardening` razonado, no debilita aceptación/R7) y R3 en `sources/roles/reviewer.md` (revisión de borrador evalúa minimalidad contra R1 e intención, exceso y omisión, omisión bloqueante, exceso opcional por defecto). Consumidores por referencia, plantilla con aplicación operativa de R1, ocho agentes regenerados, `README.md` declara la aplicación. Cierre: `docs/specs/021-006-minimal-contract/closure.md`. **Deuda:** §7 `deferred-hardening` con sus disposiciones (clasificación semántica automática, techos cuantitativos/benchmarks, migración retrospectiva y limpieza histórica excluidos) y opcionales O1/O2/N1/N2 de la revisión de resultado, detalladas en el cierre. **Suite completa no realizada** (3 + 80 + 43 tests). Epic 021 sigue abierto: su cierre espera la orden de <owner>. Nada publicado, instalado ni pusheado.
- **021-005-minimal-verified-fix-cycle** (2026-12-23, epic 021 — quinta unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara en `README.md` §"Focused route for contained corrections" un ciclo mínimo de corrección verificada para hallazgos posteriores al cierre (seis condiciones de elegibilidad; contrato compacto = la única spec aprobada de la unidad que porta el arreglo, fijada por ruta y digest; verificación, diagnóstico y evidencia de test existentes reutilizados sin fabricar RED; implementer aislado, verificación focal, regresión proporcional, revisión independiente de resultado y recuperación/recepción nativas conservados; sin modo, esquema, comando, rol ni exención nuevos) y aplica por primera vez ese procedimiento a la corrección del ejemplo de orientación (`<skill-dir>/scripts/cdad_packet.py status`, commit `db471912`; extensión `dcb99508`; decisión de elegibilidad y gate RED `fe118612`). Cierre: `docs/specs/021-005-minimal-verified-fix-cycle/closure.md`. **Deuda:** `deferred-hardening` de la spec §8 con sus disposiciones (detección/enforcement automático y formatos nuevos excluidos; compatibilidad/rendimiento de recuperación excluidos; fallas ajenas y SIGINT fuera del alcance acotado; instalación/publicación fuera del mandato) y las opcionales O1/O2/O3 de la revisión de resultado, detalladas en el cierre. **epic-021 sigue abierto**: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado.
- **021-004-native-result-record** (2026-12-22, epic 021 — cuarta unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — recuperación nativa del resultado de OpenCode: `cdad_dispatch.py record --recover-native` lee el texto final exacto del store de sesión configurado (`session_part` del último mensaje del asistente, orden `ordinal`, sin normalización), lo vincula a la línea única de intento, paquete, hijo, padre, agente e instante previos al despacho, exige cierre terminal exitoso y lo entrega por el registro/recepción existente; rechaza capturas incompletas, ambiguas o contradictorias sin efectos. Los modos explícitos y ambas rutas de paquete quedan disponibles. Cierre: `docs/specs/021-004-native-result-record/closure.md`. **Deuda:** `deferred-hardening` de la spec §6 con sus disposiciones y las opcionales O2 (comportamiento aceptado), O4 y O5 (hardening diferido), detalladas en el cierre. Epic 021 sigue abierto: su cierre (revisión de integración y una corrida completa de la suite) espera la orden de <owner>. Nada publicado, instalado ni pusheado.
- **021-003-lean-administration** (2026-12-22, epic 021 — tercera unidad; cierre bajo la HITL delegada del epic, sin publicación, instalación ni push) — CDAD declara en `README.md` §"Lean closing evidence for this repository" la convención de evidencia de cierre compacta: el `closure.md` de cada feature concentra entrega, gates, verificación, omisión de suite y disposiciones de deuda, y las dos entradas vivas (`activeContext.md`, `progress.md`) solo identifican la feature, enlazan al cierre y conservan lo necesario para retomar. Aplica solo a CDAD y a entradas nuevas. Evidencia de cierre: `docs/specs/021-003-lean-administration/closure.md`. **Deuda pendiente:** los cuatro ítems `deferred-hardening` de la spec §6 (archivar o rotar entradas históricas; particionar `stage_history`; consolidar validación/render del receptor; hacer cumplir lecturas dirigidas o medir el ahorro de runtime) y el puntero permanente de O1 en `systemPatterns.md`, fuera de esta spec y abierto.
- **021-002-focused-route** (2026-12-22, epic 021 — segunda unidad; cierre bajo la HITL delegada del epic, sin publicación ni instalación registradas) — CDAD declara una **ruta focal para correcciones contenidas** en `README.md` §"Focused route for contained corrections" (commit `2c6c2241`, +64 líneas), aplicable solo al desarrollo de CDAD y enlazada a la cadencia existente. Contrato `docs/specs/021-002-focused-route/spec.md` sha256 `4f92f593…c837`; revisión de resultado (`review.md`) ronda 1: 0 bloqueantes, 2 opcionales (O1/O2, solo disposición; no se abrió ronda 2); comparación y hechos de cierre en `closure.md` (`d29e4291`).
  **Evidencia:** selección focal (los cinco módulos de la §4 de la spec) **23 passed**; `cdad-doctrine-check.py --quiet` rc=0; `cdad-suite.py validate` rc=0 (inventario); `git diff --check 2c6c2241~1 2c6c2241` rc=0. **Suite completa: `suite completa no realizada`** — motivo: feature dentro de un epic y cambio documental; selección: los cinco módulos citados; límites: nada afirmado fuera de la selección.
  **Deuda:** `deferred-hardening` de la spec §6 con su disposición (enforcement automático y formatos abreviados; retiro de registros administrativos y reducción de lecturas → `021-003`; benchmarks de costo de runtime); ningún postcondicionado comprometido diferido. **epic-021 sigue abierto**: `021-003-lean-administration` en cola. **Nada publicado ni instalado.**
- **021-001-evidence-cadence** (2026-12-22, epic 021 — primera unidad; cierre bajo la HITL delegada del epic, sin publicación ni instalación registradas) — CDAD declara su propia cadencia de evidencia en `README.md` §"Evidence cadence for this repository" (commits `6636531d` y `87860645`), sin cambiar los defaults de la metodología para proyectos adoptantes (`stage-3-tdd.md` §«Test evidence policy» sigue siendo el dueño). Contrato aprobado `docs/specs/021-001-evidence-cadence/spec.md` sha256 `9147645b98c0983e41edb10342d77f8490f40693a28e5255815581bc33a71030`; revisión de resultado ronda 1 (`review.md`): B1 bloqueante (faltaba el comando con `CDAD_TEST_TMP_BASE` para las mitades ordinarias) más O1/O2 opcionales; corregidos en `87860645` y cerrados en la re-revisión de cierre (`review-2.md`): 0 bloqueantes, 0 opcionales nuevos. **Producto:** tabla de cuatro momentos (tarea; feature dentro de un epic — completa omitida por defecto con `suite completa no realizada`, motivo, selección y límites; feature standalone — una corrida completa ordinaria sujeta a autorización suficiente; cierre de epic — una corrida ordinaria, dispensa expresa del dueño para omitir), reglas de reutilización/repetición contra `re-entry.md` §«Equivalence of a registered run», comandos y entorno (`python3 -m pytest -q`; selección completa `tests/` con `CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite`), costo atribuible histórico 73 min 47 s en dos mitades (21 min 33 s + 52 min 14 s; 255 archivos, 2 211 passed, 5 skipped, 0 failed) y rango CI 46–103 min, presupuesto de 120 min, y estrategia ordinaria en dos mitades secuenciales; disposiciones de `suite-maintenance.md` y `ci-gate.md` compatibles sin cambios. **Memory Bank:** puntero directo de `docs/systemPatterns.md` (PC-12) materializado y verificado en forma independiente (`review-3.md`, 0 bloqueantes), con la focal repetida (28 passed). **Evidencia:** selección focal (los cinco módulos de la spec §5 más `tests/test_role_packet_consumers.py`) **28 passed** en la re-revisión (ronda 1: 23 passed en los módulos de la §5, 5 en `test_role_packet_consumers.py` y 48 en `test_010_002_documentary_role_integration.py` + `test_008_005_ci_gate.py`, estos dos solo antes de la corrección); `python3 scripts/cdad-doctrine-check.py --quiet` rc=0; `python3 scripts/cdad-suite.py validate` rc=0 (inventario, no ejecución). **Suite completa: `suite completa no realizada`** — motivo: feature dentro de un epic y cambio documental; selección: los módulos focales citados; límites: no se afirma nada sobre módulos fuera de la selección ni una corrida completa verde. **Deuda:** `deferred-hardening` de la spec §9 con su disposición (enforcement automático de cadencia; benchmarks frescos y optimización paralela; mejoras de confiabilidad del host; ningún postcondicionado comprometido se difiere). **epic-021 sigue abierto**: `021-002-focused-route` y `021-003-lean-administration` en cola. **Nada publicado ni instalado.**
- **020-002-retire-derived-pins-and-migrate** (2026-11-22, epic 020 — segunda y última unidad; cierre bajo la HITL delegada del epic, sin publicación ni despliegue registrados) — el proyecto deja de fijar versión y modelo y el verificador deja de mirar un registro de proyecto. Contrato `spec.md` sha256 `73440893…384dee68`; plan `38ab37a4…`; `decisions.md` D1–D11 con la **D8 enmendada** (el `deny` de `.opencode/agents/**` **se conserva**) y la **D11** (la referencia documental no rige este engagement de código). **Promesas entregadas:** (A) PC-1/PC-2 — el verbo `republish-agents` se retira entero (deletion-only: 483 líneas, 0 inserciones, `d0afa5fd`), el parser responde `invalid choice` con rc=2, `--help` no lo lista y no hay alias ni stub; `prepare` sigue publicando permisos y el registro hash-only, sin copias ni manifiesto. (B) PC-3..PC-6 — el chequeo resuelve la **vista efectiva** igual que `prepare` (variable explícita sola si está; si no, XDG y luego HOME, deduplicadas por `realpath` con XDG ganando un id repetido; la raíz adoptada no es fuente; sólo una raíz con ganadores aporta su marcador) y compara tres patas —agents, CLI y claude-code detectable— con tres veredictos (0/1/3, uso 2); un mismo id con bytes distintos es `DRIFT` nombrando el id y ambas raíces **aunque los marcadores coincidan**, un marcador faltante es `UNKNOWN` aunque haya conflicto y las líneas de conflicto se imprimen igual; `status` informa `verdict`/`verified`/`cause` con `divergent_legs` sostenidas por evidencia y **no ofrece reparación**; la pata `project`, `NO-PROJECT-AGENTS`, `rc=4` y `--install-root` se retiraron. (C) PC-7/PC-8 — el `deny` explícito sobre `.opencode/agents/**` se conserva para los cinco agentes, con la razón medida (el runtime prefiere el agente local del mismo nombre, 006-005 V-14); paridad y oráculo congelado byte-idénticos. (D) PC-9/PC-10 — retiros adjudicados antes de retirar y cobertura superviviente con hogares nombrados (`test_pc12_refusal_is_atomic`, F2/F3/F4 del renderer); ningún sustituto inventado. (E) PC-11/PC-12 — trece superficies operativas reescritas o regeneradas y `make agents` idempotente; guardianes de 005-003, 005-006 (re-anclado en el comando único) y 008-001 (promesa de HOME diferido conservada, enganche movido al resolver superviviente). (F) PC-13 — **este checkout migrado por su propio `prepare`**: once copias intactas (11/11 contra su `derived_sha256`) y el manifiesto retirados, config con once bloques de permisos y sin `model`/versión/`source_dir`, y la idempotencia medida —el siguiente `prepare` ordinario dejó config y registro con sha256 **y** `mtime_ns` idénticos, con digests de `path_policy`/`temporary_roots` iguales desde la política aceptada. **Enmiendas (U4b):** notas aditivas en 007-006, 005-011, 005-004, 005-005, 003-006, 008-001, 005-003, 006-005 (preservación), 020-001 §7 (retiro de su último ítem pendiente), ADR-017/020/027 y el plan del epic — trece documentos, **0 líneas borradas**, mapa en `u4b-supersession-record.md`. **Revisión:** `review-001` (U1+U2, `claude-opus-5-5`) aceptó ambos sin bloqueantes y exigió F1 (aserción explícita del `deny` en los cinco); `review-002` (U4a/U4b/U5, sesión y modelo distintos) aceptó U4a y la migración, retuvo U4b por dos notas que sobreafirmaban y **falsificó mi afirmación de idempotencia** (`--record-dispatch` nunca llega al renderer): la afirmación se retiró y se rehizo sobre un `prepare` real; F5/F6 cerrados en `02cc180`. **Evidencia:** suite completa del epic sobre 255 archivos en dos mitades secuenciales **A 932 passed + 4 skipped, B 1279 passed + 1 skipped, 0 failed**; inventario vivo rc=0 con el módulo nuevo incorporado (7 nodeids contados por colección); `layout` y `validate-policy` rc=0. **Deuda:** despliegue del CLI nuevo (decisión del dueño; mientras no ocurra, la copia instalada replica el comportamiento anterior y `make validate` conserva F011 preexistente), F8 (el barrido del guardián B2 quedó acotado a la ventana del comando, con disparador de promoción) y los ítems heredados de `deferred-hardening` de 020-001. **Límites aceptados:** un checkout sin `version.txt` informa `UNKNOWN` y no toma prestado un marcador; la preservación de archivos ajenos se sostuvo de forma vacía en este checkout (no había ninguno); la migración cubre este proyecto y no otros.

- **020-001-project-permissions-in-config** (2026-11-22, epic 020 — primera unidad; cierre bajo la HITL delegada del epic, sin publicación ni despliegue registrados en el `closure.md`) — el proyecto de OpenCode deja de materializar agentes y declara **solo permisos**. Contrato `spec.md` sha256 `754da5eb…b62dd` (D1–D17 con D6/D6-a, D11, D12, D15 y D16 enmendadas; D17 del dueño; enmienda de review a D10/PC-15) y plan sha256 `ca3d0c32…524ce6`. **Promesas entregadas:** (A) PC-1/PC-2/PC-3 — cada entrada propia es exactamente `{"permissions": [...]}`, sin `model`, `mode`, versión ni commit, y no se escribe ninguna copia `cdad-*.md` ni manifiesto; un rol con mapas vacíos no recibe entrada. (B) PC-4/PC-5/PC-6 — paridad de veredictos probada para 11 roles × seis acciones sobre el conjunto de rutas congelado, con las reglas líderes del runtime en ambos lados y el `write: ask` y los roots temporales cubiertos; PC-5 y PC-6 se mostraron sensibles por mutaciones acotadas antes de retirar los originales. (C) PC-7 — `edit .opencode/opencode.jsonc` resuelve `deny` para todo rol con entrada, y es la única diferencia admitida por la paridad. (D) PC-8 — F1–F7 rechazan nombrando la causa y sin cambiar bytes ni mtime (F1 agente instalado ausente; F2 edición manual, incluida una entrada con cualquier clave distinta de `permissions`; F3 archivo no parseable como JSON estricto; F4 entrada huérfana en ambas direcciones; F5 catch-all de cualquier efecto, acción `*` y el caso D8; F6 declaración sobre el directorio de agentes de la raíz adoptada; F7 con y sin copias), y PC-16 — un proyecto activado contra una raíz aislada, sin variable, prepara rc=0 contra la vista global. (E) PC-9 — activación→prepare y prepare→activación combinan sin «destino en conflicto»; PC-10 segunda corrida sin escritura (mtime); PC-11 claves ajenas y `agents.<other>` preservadas; PC-12 retiro de copias propias intactas y del manifiesto en la transacción, con negativa ante una copia modificada y directorio borrado solo si queda vacío; PC-13 registro previo de archivo completo aceptado una vez y reescrito como proyección `managed-keys-v1`; PC-14 `republish-agents` comparte el plan y no escribe `.md`. (F) PC-15 enmendada por review F-1 — el adaptador exige el **cuerpo instalado**; acepta «entrada + instalado», rechaza «entrada sin instalado» nombrando el agente y nunca cae a un agente genérico. **Producto:** renderer único `skills/cdad-cycle/scripts/cdad_opencode_config.py`; `prepare` como único escritor del bloque, con retiro y registro en la misma transacción y rollback antes del rename del state; fuente de agentes `CDAD_OPENCODE_AGENTS_DIR` o, si no, la unión `$XDG_CONFIG_HOME/opencode/agents` + `$HOME/.config/opencode/agents` deduplicada por `realpath` con XDG ganando para un mismo id (medido en opencode v2.3.0); la raíz adoptada aporta solo `skills`; Claude Code intacto (D17). **Revisión:** `review-001` con **F-1 bloqueante**, corregido en una ronda review-fix con test primero y enmienda de PC-15/D10/spec §2; F-2 dispensado por el dueño delegado con la captura estructural de `debug agents` del reviewer (cuerpo/modo/modelo idénticos y bloque al final para los cinco roles con entrada) y límite declarado para la lectura denegada en vivo; F-3 deuda aceptada, cerrada en sustancia por F-1; F-4 endurecido en el guard de 007-006; F-5/F-6 alineados en el texto; F-7 aceptado por divulgado. **Evidencia:** suite completa el 2026-11-22 sobre la colección entera (254 archivos, 2222 tests) en **dos mitades secuenciales: A 929 passed + 4 skipped, B 1288 passed + 1 skipped, 0 failed** (los cinco skips son las omisiones de integración gateadas por entorno ya declaradas). Las corridas en un solo proceso mostraron **dos anomalías de concurrencia sensibles a la carga** que **pasan en aislamiento** (`test_003_002_t1_reviewfix::test_r2a_kill_before_publish_retry_completes` 12/12; `test_006_001_t3_concurrency.py` 3/3) y se registran como límite de carga de la suite, no como fallo del producto; la corrida en dos mitades es la evidencia completa. Inventario vivo `python3 scripts/cdad-suite.py validate` rc=0, con los ocho módulos nuevos de 020-001 y dos helpers incorporados, los cuatro archivos retirados dados de baja y `tests/install_backup_oracle.py` movido a su contrato recuperable (009-001 §9). **Enmiendas:** notas en ADR-017 (OpenCode deja de cargar agentes de la raíz adoptada; Claude Code sin cambios), 003-006 §2.2 y `references/runtime-adoption.md`, 008-001 §4 (precedencia de agentes OpenCode: variable, luego vista global XDG+HOME), plan del epic (D4 y D17) y las specs afectadas 004-002, 005-005, 005-008, 005-009, 005-010, 006-005 y 009-002; 009-001 §9 por el movimiento de contrato del oráculo del instalador. **Rondas:** audit 1/2 (sin segunda); familia de resultados con dos rondas de test y un fix de producto; sin adjudicación de promesa incumplida en el techo. **Deuda:** `deferred-hardening` del spec conservado con su disposición (reglas líderes re-derivadas del runtime vivo; rechazo de catch-all instalado para `edit`; comparación del módulo entre checkout e instalación —prohibida por D17—; verificación de la declaración contra el runtime; `opencode.json` de raíz que también declare agentes; runtimes distintos de OpenCode v2.3.0). **Límites aceptados:** un proyecto con `stack` no vacío necesita la variante `cdad-<rol>-<stack>` instalada o la variable declarada; el registro del render es operacional, así que un clon sin él conserva las entradas propias y se niega (F2); la pata `project` del verificador informa `NO-PROJECT-AGENTS` y el texto muerto sobre republicar derivados queda para 020-002; la coincidencia evaluador↔runtime (`*`/`**`) no se demostró con una lectura denegada en vivo; F6 compara `realpath` de la declaración, no la vista del runtime.

- **native-record-without-external-config-2026-11-20** (2026-11-20, standalone maintenance; not part of epic 019) — recording a native delegation no longer requires the configuration used to launch an external worker. `record` reads the runtime section optionally: an absent `runtimes.json`, `runtimes` map or section is `{}`, while unreadable/invalid JSON, a present non-object section, forbidden keys and a missing or invalid runtime module still reject and write nothing; `dispatch`, `capabilities`, migration, retired-option rejection and the installer stay unchanged and fail-closed. Observation keeps its motive (declared session, declared parent, absent payload) and is delegated exactly once with the available section, even `{}`; availability belongs to the module, not to an entry-level `sessions_db` check. Unverified identity is recorded as `completed + staged` with null session/model and explicit provenance; contradictory evaluable identity still returns `blocked + none + null` with no attempt or staging. **Product:** `5be4ff93` (2 files, +33/−7). **Tests:** `2f7e1d7f`, `51b89346`, `2140c64a`; same 36 `u1b`/`u1a` nodeids, no original assertion removed. **Evidence:** orchestrator proportional selection 95 passed (419.98 s, nine modules, `.cdad-execution/native-record-proportional-verification.txt`); independent reviewer 63 passed (129.08 s, rc=0) with the same 36 focal ids and no blockers; `cdad-suite.py validate` rc=0 (2208 nodeids, 260 modules). **Rounds:** draft 1/2, audit 0/2, result 2/2; the two corrected defects were test-fixture defects and the product required no additional correction round. **Not run:** the full suite — selection, motive and limits are recorded above; no full-suite green, live client recovery, deployment or publication is claimed. **Debt:** spec `deferred-hardening` (no runtime-config schema/version enforcement; no store discovery, live-runtime provisioning, exhaustive timeout testing or upstream attestation; no orchestrator or installer redesign; no new epic) plus owner-accepted F1 (malformed top-level document or `runtimes` map treated as absent on the native path), F2 (synthetic `runtime` key no longer passed to `--observe`; third-party reliance unverified) and N1 (`suite-inventory.json` indentation). Direct-to-disk agent delivery remains deferred.

- **Mantenimiento del harness del instalador** (2026-11-20, solo tests; agendado el 2026-11-19) — un único soporte `tests/install_harness.py` (raíz de producto mínima por proceso: `install.sh` + `scripts/`, staging de 3 agentes por runtime con manifiesto de forma real, 8 skills stub) reemplaza la instalación del producto completo en seis módulos (`test_009_001_installer_agent_overlay`, `test_install_ownership`, `test_install_review5_regressions`, `test_006_003_u7_prune_obsolete`, `test_006_003_rf2_review_fixes`, `test_012_installer_ignore_pycache`). Se conservan en el árbol completo los casos cuya promesa es el producto entero (p. ej. `test_pc5_validator_rejects_installable_model_but_accepts_installed_overlay`). **Evidencia:** mismos 51 ids antes y después, ninguna aserción eliminada; los seis módulos en serie 2:27 (antes ~24 min bajo carga); los 62 módulos del instalador en paralelo (6 workers, 949 s): 494 passed, 0 failed, 2 skipped, veredicto `accepted`. Commit `9d178e56`.
- **Corrección: rutas de metodología según la base declarada** (2026-11-20, mantenimiento ligero autorizado por el dueño; sin spec) — un proyecto con `methodology_dir: "cdad"` no podía preparar ningún paquete: `cdad_packet.py` buscaba contrato, plan, plan de épica y registro de estado bajo `docs/` fijo (`approval pending: ... 'docs/specs/<f>/spec.md' does not exist`). **Producto:** `6656dd44` deriva esas rutas de la base declarada (helper `_methodology_relpath`; `cdad_continuity.py` pasa la raíz a `disposition_selection`); proyectos `docs/` sin cambio de bytes (árbol y stdout idénticos contra la base). **Tests:** `a70f9051` + `88ad36d6` adaptan `test_019_004_lifecycle_layout.py` (variante `cdad/` en un caso existente y fixture de `relocate()` coherente); 0 tests nuevos. **Evidencia:** suite completa en paralelo (6 workers, 3607 s): 2198 passed, 1 failed, 5 skipped; el fallo (`test_006_001_t3_concurrency::...pd6...`) y 4 errores de setup de `TestT5StagingIsSourceOfTruth` (copia del repo durante un `git worktree add` concurrente) pasan aislados (5 passed). Desplegado en HOME (`install.sh` rc=0, `--check` PASS 417). **Residuo aceptado:** mensajes de `_validate_idle_coherence` y la ayuda de argparse siguen nombrando `docs/` como texto.

- **020-001-versioned-layout-local-execution** (2026-11-19) — declaración versionada fija en `cdad/project-layout.json`, almacenamiento operativo local declarado (`.cdad-execution/` por defecto) y un único accesorio compartido; migración manual con rechazo previo a escrituras y guía canónica; históricos byte-idénticos. **Evidencia:** suite completa **2202 passed, 1 failed, 5 skipped**, canary delta 0 (`f6424903`); el único fallo es un timeout de carga en un test de concurrencia preexistente que pasa en aislamiento; inventario rc=0; 2 tests nuevos y 26 renombrados por cambios deliberados de promesa; revisión independiente 2/2 con dos bloqueantes corregidos. **Deuda:** replay histórico, detección de ediciones de misma versión y sincronización automática de upgrades, fuera de alcance por decisión.
- **epic-019-discovery-dialogue** (cerrado **2026-11-17**, **6/6**; **desplegado localmente dos veces con autorización del dueño; no publicado**) — el epic del **diálogo de discovery efectivo y las instrucciones que los agentes pueden aplicar**: un solo interlocutor sin fingir conversación del arquitecto, verificación elegida por promesa, despacho autocontenido, layout por proyecto con intake único y rondas de revisión acotadas. **Unidades:** `019-001` (diseño operativo documental, R1–R12, PC-1..PC-12, `review-004` sin bloqueos), `019-003` (estrategia de verificación por promesa; `review-009` sin bloqueos tras nueve rondas y ocho correcciones), `019-002` (activación en instrucciones y consumidores; suite **2069 passed, 5 skipped, 0 failed**, 4534.18 s sobre `65d0ba62`), `019-004` (layout por proyecto + `cdad_packet.py intake` para rutas A y C; suite **2195 passed, 5 skipped, 0 failed**, 5063 s sobre `64ff624d`), `019-005` (rondas acotadas, agotamiento dispuesto, un unit de acumulación, despacho autocontenido) y `019-007` (selector de suite por `source` del manifiesto). **Gate:** **2201 passed, 5 skipped, 0 failed en 5215.49 s (1:26:55)**, `exit 0`, raíz del repositorio, `CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite-epic2`, sin trabajo concurrente (`56e667ee`). Las cuatro corridas anteriores del gate se conservan con diagnóstico y no se presentan como regresiones del producto (`final-suite-epic-2` por base temporal y cwd; `-3` por la ventana sensible a carga de PD-11; `-4`/`-5` por el selector ambiguo que corrigió `019-007`). **No hay suite E2E cross-feature separada:** la superficie compartida paquete/intake la ejercitan la suite completa y la trayectoria registrada de `019-005`. **Sin unidad de acumulación admitida** (los hallazgos de la ronda 5 de `019-005` fueron suplidos por adjudicación 002, no aceptados como residuo). **Deuda que se lleva:** enforcement automático y parseo de notas diferidos, resolución de acumulación fuera de alcance, ventana de PD-11 sensible a carga, captura nativa no verificada y paráfrasis no detectable, `deferred-hardening` de las seis specs conservados en cada `closure.md`. **No publicado.** Detalle: `docs/epics/epic-019-discovery-dialogue/closure.md`.

- **019-007-suite-selector-maintenance** (2026-11-17, epic 019; **cerrada, cambio solo de tests**) — el `find_deployed()` de la suite devolvía la **primera** coincidencia de `rglob(filename)`, mientras `install.sh` despliega el mismo nombre de agente a `.claude/agents/` y `.config/opencode/agents/` con bytes distintos: el test comparaba a veces la variante equivocada y bloqueó dos veces el gate del epic. Ahora ambas copias del helper seleccionan por el `source` exacto registrado en `.cdad-install-manifest.json`, exigen un destino (o un prefijo de runtime declarado) y verifican existencia, **sin fallback por basename**; cada llamador pasa su origen staged. Commits: `b08d1ad8` (tres archivos de tests, +257/−22). Contrato `3ba4f69f…d14`, plan `d2e54daf…6c`. **Verificación:** clase **4 passed** (42.55 s) y tres módulos **32 passed** (299.28 s); sensibilidad **3 fallos** con el selector anterior; revisión independiente **1/2 sin bloqueantes** (6 focales passed, con abstenciones declaradas); gate del epic **2201 passed, 5 skipped, 0 failed** (5215.49 s, `56e667ee`). **Rondas:** draft 1/2 y resultado 1/2, sin correcciones; **sin residuo admitido**. **Límites:** el fallo original dependía del orden de enumeración y no se reprodujo antes del cambio (se ejercita con fixture de homónimos); el mutante no fue reproducido por el revisor; captura nativa no verificada; un verde no prueba ausencia universal de regresiones. Cierre: `docs/specs/019-007-suite-selector-maintenance/closure.md`. Sin artefacto desplegable.

- **019-005-bounded-review-cycles** (2026-11-17, epic 019; **cerrada; desplegada en local el 2026-11-17; no publicada**) — las correcciones se detienen en un **techo conocido y persistente** sin que "presupuesto agotado" se convierta en éxito. **Producto:** una ronda = evaluación + disposición + un lote correctivo (si hace falta) + verificación aplicable; tres familias con allowance propia (draft, audit, result) bajo un máximo por unidad que propone el architect y adopta el aprobador con la spec; consumo perteneciente a unidad+familia que sobrevive re-despacho, cambio de digest, substage renombrado, retry idéntico y reemplazo de execution; agotamiento con disposición por hallazgo (origen, promesa, evidencia, consecuencia, clasificación, criterio/destino, autoridad) y continuación solo por adjudicación registrada con techo finito y ordinal arrastrado; nota fija dentro del `--note` existente (sin ledger nuevo); **un solo** unit de acumulación no recursivo; y despacho autocontenido (Promise E). Casa canónica: `skills/cdad-cycle/references/bounded-review-cycles.md`. Contrato `spec.md` sha256 `8caa1e1a…9203` con enmienda 001. **Rondas:** review de resultado consumió 3 y dos adjudicaciones autorizaron 4 y 5 con techo finito; adjudicación 002 calificó la ronda 5 como evidencia y suplió ambos artefactos sin abrir otra ronda. **Verificación observada:** traza de receptor completada, recepción idéntica con recibo byte-idéntico (`029cd543…eb6ae`, `2026-11-17T14:25:52.003216Z`), y dos casos de Promise E (receptor que se detuvo por localizador faltante; recurso fuera de scope reportado, incluido el primer intento con permiso denegado). **Deuda:** enforcement automático, parseo de notas en prosa, normalización retrospectiva y medición cross-model diferidos; la traza es un escenario declarado y no ejercita el CLI. Despliegue: `--check` PASS, 410 grupos, 22 registros de modelo sin cambios (`docs/specs/019-005-bounded-review-cycles/deployment.md`). Cierre: `docs/specs/019-005-bounded-review-cycles/closure.md`. **No publicada.**

- **019-004-project-layout-and-dispatch-intake** (2026-11-17, epic 019 — orden **4/5**; **cerrada con suite completa**) — layout por proyecto (existentes sin cambios, nuevos en `cdad/`), declaraciones por raíz de repositorio, un solo comando de intake (`cdad_packet.py intake`) validando Ruta A (igualdad completa del cuerpo) y Ruta C (identificación + REQUEST/PACKET contra render canonical; exige contexto v2), y la enmienda que convirtió la evidencia de ambigüedad en lista cerrada. Producto: resolución read-only del layout en `cdad_continuity.py`/`cdad_packet.py`, guards y materialización layout-aware, bootstrap/intake alineados en `sources/` y `skills/`, 20 agentes regenerados por el generador. Verificación: `tests/test_019_004_layout.py` (7), `test_019_004_lifecycle_layout.py` (19), `test_019_004_received_intake.py` (21), `test_019_004_installed_intake.py` (HOME aislado), tests de ambigüedad/enumeración; suite completa **2195 passed, 5 skipped, 0 failed** (5063 s, `.cdad/orchestration/epic-019/final-suite-019-004/`). Desplegada localmente el 2026-11-17 (backup `/home/<user>/<workspace>/archive/cdad-deploy-019-004-20261117-094730`; `--check` PASS, 379 grupos; 22 registros de modelo sin cambios). Límites declarados: journey fresh-role post-reubicación no demostrado, procedencia Route C histórica ausente (wrappers sintéticos), captura nativa no verificada, paráfrasis arbitraria no detectable, reconciliación del índice ADR opcional. Cierre: `docs/specs/019-004-project-layout-and-dispatch-intake/closure.md`. Commits `c99b57b4`, `847e3c9d`, `3a9d3b30`, `71e3d694`, `aad01db5`. No publicada.


Historical note retained below (predates epic 018; not the current state):
El último epic cerrado es `epic-017-suite-performance` (**2026-11-08**, **1/1**:
`017-001-suite-performance`): suite instrumentada con base reproducible y lote paralelo medido —
serial 4459 s → paralela **2593.15 s** con 2 workers (**−41.84 %** de pared) y equivalencia exacta
por nodeid (2059 vs 2059, 0 diferencias; 2054 passed + 5 skipped en ambos regímenes), sobre la
revisión `bf0e7483`. No publicado ni desplegado. Detalle:
`docs/epics/epic-017-suite-performance/closure.md`.

Antes: `epic-016-traceability-and-suite-review` **cerrado el 2026-11-04** con las 3/3 features
(`016-001-contract-test-link`, `016-002-gap-report`, `016-003-suite-review-tranche-1`) y **suite
completa verde atribuible** por `scripts/cdad-ci-gate.py` (commit `4c543721`, base `116ef8cf`,
1 989 passed, 0 failed, 5 skipped). Los tramos 2–5 de la revisión de la suite no forman parte de
ese epic; el tramo 2 está autorizado por
`docs/specs/016-003-suite-review-tranche-1/tranche-1/decision.md`. Detalle:
`docs/epics/epic-016-traceability-and-suite-review/closure.md`.

## Despliegue

- **019-003 desplegado en local el 2026-11-15, con autorización expresa del dueño** (publicar y
  desplegar están fuera del mandato delegado del epic 019; el dueño lo autorizó para esta feature).
  Origen: árbol local `1dc2e382`. `make staging` (12 archivos por runtime) y luego `./install.sh`:
  `Verify: PASS — 11 cdad agents present after install`, **340 archivos propios y 44 conflictos
  preservados** — los overlays `model:` del usuario y las copias locales de skills no se
  adoptaron (`PRESERVED — an overlay does not authorize adopting foreign bytes`), así que los
  modelos configurados siguen intactos. Observado en el borrador de cierre: los 17 archivos de
  `skills/` tocados por 019-003 están byte-idénticos en el árbol instalado y los agentes `cdad-*`
  de ambos runtimes llevan las obligaciones nuevas. **`./install.sh --check` sale rc=1**: el
  run de verificación (15:07) ya no reporta drift ni faltantes de agentes, solo drift del grupo de
  skills (rutas symlinkeadas de los runtimes y el árbol `.agents`); **la comprobación no está
  verde y no se declara verde**, y su causa exacta no quedó aislada. Consecuencia honesta: la
  instalación sirve el producto, pero el chequeo oficial sigue siendo un fallo abierto. Logs:
  `.cdad/orchestration/epic-019/local-deploy-{staging,dry-run,install,check,verified-check}.log`.
  Publicación: **no realizada**.

- **Al día con la publicación `cbeab5f0` (epic 016, 2026-11-04).** Instalado desde el árbol local
`b015f7b0` y publicado como un commit squash sobre `origin/main` (`666c37b8..cbeab5f0`, fast-forward,
exactamente 1 commit desde la base capturada; 98 archivos, +50 643/−5 326). El instalador dejó **11/11
agentes** y el árbol canónico de skills **byte-idéntico al repo** (incluye `cdad_contract_links.py`,
`cdad_suite_review.py` y las referencias nuevas); respaldo previo en
`<workspace>/archive/20261104-1339-cdad-pre-epic016`. `install.sh --check` y `scripts/validate-subagents.sh`
(F011) salen **rc=1** por los 16 caminos de skills que son symlinks a `~/.agents/skills` (artefacto del
entorno, no drift de contenido); `make validate` **182 PASS / 1 FAIL** por el mismo F011 preexistente, y ese
ejercicio no se declara gate verde. Publicación saneada: rutas locales e ids de sesión —incluidos los
truncados que ya estaban publicados en 43 archivos previos— quedaron como marcadores estables, y el escaneo
de patrones privados no encontró hallazgos. **Corrección posterior:** `cbeab5f0..39232b77` incorpora el fixture
versionado del store legado 003-007, que `.cdad/` ocultaba al export (un clon público fallaba 2 tests; verificado
22/22 verdes tras el fix). Queda como deuda que el `.gitignore` siga ignorando un fixture que debe publicarse.
Exclusión declarada del export (además del fixture ya corregido): los 5 borradores de Memory Bank de 010-004
bajo `docs/.cdad/memory-drafts/` —material de trabajo, nunca publicado—; el resto de la diferencia entre el árbol
local y el publicado son los marcadores de saneamiento (ids de sesión y rutas locales).

- **Al día con la publicación del epic 010.** `main` remoto = `a42f2a20` (squash,
  árbol idéntico al de `main` local), y la instalación soportada se re-sincronizó
  desde ese mismo árbol: **11 agentes por runtime** en ambos runtimes,
  `./install.sh --check` **PASS (417 grupos)** y `make validate` **183/0 + 68/0**.
  El único conflicto —el overlay `model:` de `config/opencode/agents/cdad-implementer.md`,
  cuyos bytes habían derivado fuera del overlay— se resolvió regenerando los
  bytes de staging y conservando el valor del usuario (respaldo en
  `.cdad/local/install-conflicts-20261031/`). La instalación previa (414 grupos,
  cierre de 008-004) queda como historia del mismo eje.
- **Al día con la publicación `46f17d29` (2026-11-01).** Desplegada desde el árbol publicado:
  **11 agentes por runtime**, `./install.sh --check` **PASS (396 grupos)**, `make validate`
  **183/0 + 68/0** y `scripts/validate-subagents.sh` **PASS**. Los dos fixes quedaron activos en los
  tres runtimes: `cdad_continuity.py` byte-idéntico al repo (011) y el manifiesto de propiedad sin
  entradas de `__pycache__` (012). Tres conflictos del overlay `model:` (`cdad-test-writer`,
  `cdad-test-writer-odoo`, `cdad-scribe-odoo`) eran **solo cosméticos** —OpenCode reformateó el
  `description` del frontmatter— y se resolvieron conservando el valor del usuario; respaldo en
  `<workspace>/archive/install-conflicts-20261101/`.

- **Por detrás de `main` local desde 013-001 (2026-11-02).** El producto de
  `013-001-criterion-coherence` (`ef56a39d..4adc1e46`) **no está en el árbol instalado**:
  verificado en este cierre, `autorización expresa` aparece **0 veces** en
  `stage-3-tdd.md` y en `packets/common.md` de **ambos** runtimes instalados
  (`~/.claude/skills/cdad-cycle/…` y `~/.config/opencode/skills/cdad-cycle/…`) contra
  **6** y **1** en el repo. Consecuencia honesta: los agentes instalados siguen
  aplicando la política **anterior** de evidencia (suite completa al cierre) y
  `cdad-spec-and-test` instalada conserva las contradicciones ya corregidas en el repo.
  **Redesplegar es decisión del dueño**; el instalador no se ejecutó en este cierre.
  Añadido: la **CLI instalada en HOME emite paquetes con instrucciones obsoletas**
  tras cambiar las fuentes (el `post-audit-002` de 013-001 se retiró por eso, `02f7ae49`),
  así que **hasta desplegar, los paquetes se preparan con `scripts/cdad_packet.py` del
  repo**.

- **También por detrás desde 013-002 (2026-11-02).** El producto de
  `013-002-live-inventory` (`54a667b9..dd5196df`: `docs/suite-maintenance.md`, inventario y
  mapa, `orchestrator.md`, `handoff-prompts.md`, `re-entry.md` y los 2 agentes derivados)
  **tampoco está en el árbol instalado**. Consecuencia honesta: los runtimes instalados no
  transmiten la regla de inventario vivo, y el orquestador instalado no lee
  `docs/suite-maintenance.md` en los re-entry de cambios de tests. **Redesplegar es decisión
  del dueño**; el instalador no se ejecutó en este cierre.

- **013-003 no agrega producto instalable.** El piloto cerró sin cambios de tests, mapa ni
  implementación (`1e1ad7e3..a978b376`: solo `docs/specs/013-003-redundancy-pilot/` y el estado),
  así que **no hay drift nuevo** que sincronizar; el desfase de la instalación sigue siendo el de
  013-001/013-002 y **redesplegar sigue siendo decisión del dueño**.

- **Histórico: por detrás hasta la publicación `46f17d29`.** (Ya resuelto por el despliegue de
  arriba; se conserva como registro.) La publicación y la re-sincronización
  registradas arriba son las del epic 010 (árbol de `a42f2a20`). Los dos productos posteriores
  —`87a16432` (el wedge de `begin` sobre paquete no publicado, 011) y `935328d8` (la exclusión de
  `__pycache__`/`.pyc` en el registro de propiedad, 012)— no están en el árbol instalado.
  Verificado: `./install.sh --check` reporta `DRIFT: differs` en
  `cdad-cycle/scripts/cdad_continuity.py` en los tres runtimes. Consecuencia honesta: en la
  instalación vigente, un `begin` v2 sobre un paquete no publicado sigue **sin** ese rechazo
  preventivo y el manifiesto de propiedad sigue **registrando** bytecode de caché. **Redesplegar es
  decisión del dueño**; el instalador no se ejecutó en este cierre.

## Done

- **019-003-contract-verification-strategy** (2026-11-15, epic 019 — orden **2/3**; **cerrada y
  desplegada en local con autorización expresa del dueño; no publicada**) — cada promesa declara
  su método de verificación **antes** de producir, y el ciclo enruta y cierra por ese método.
  **Producto:** `stage-2-specification.md` §"Verification strategy per promise" (propiedad, PCs,
  método `executable`/`contextual review`/`combined`, criterio de aceptación, evidencia esperada,
  límites; sin esquema nuevo) con la suficiencia en la revisión del borrador (PC-2: la exención
  registrada no es revisión ejecutada); plantilla de spec con la fila por promesa;
  `stage-3-tdd.md` §"Routing by verification method" (PC-3) y aceptación fijada antes de producir
  (PC-4); `stage-4-review.md` §"Closure evidence categories" (PC-5: dentro de límites declarados,
  fallida, faltante, contradictoria, no verificable — una limitación nunca asciende de categoría) y
  §"Semantic-only and mixed promises at review". Consumidores condicionados: `re-entry`,
  `handoff-prompts`, `state-detection`, `anti-patterns` (AP-5), `documentary-contracts`,
  `SKILL.md` del ciclo, `cdad-spec-and-test`, los cinco `sources/roles` afectados y los agentes
  generados de ambos runtimes. **Verificación:** nueve rondas independientes y ocho de corrección;
  `review-009` **sin bloqueos** (PC-1..PC-6; los dos hallazgos de `review-008` atendidos).
  Audit: verificadores examinados **conservados, sin tests nuevos** (protección adyacente, no
  oráculo semántico). Selección ejecutada: `pytest -q tests/test_cdad_generate.py
  tests/test_010_001_documentary_contracts.py tests/test_role_packet_render.py` → **38 passed,
  rc=0** (`c8fff61b`); `scripts/cdad-suite.py validate` → `status ok` (2068 nodeids, 248 módulos,
  31 entradas de mapa); distribución: **69 comparaciones, cero diferencias** (comparación propia
  del revisor contra la instalación aislada registrada). **Suite completa no realizada**
  (motivo: cambio acotado de instrucciones con sus superficies cubiertas por esos tres archivos;
  selección y límites arriba). **Límites declarados:** el revisor **no** acredita los 38 como
  corrida propia verde (su repetición terminó en timeout 143) y la igualdad de bytes no demuestra
  fidelidad semántica ni cumplimiento de agentes reales. **Despliegue local:** autorizado
  expresamente por el dueño (fuera del mandato delegado del epic); `install.sh` con
  `Verify: PASS — 11 cdad agents`, **44 conflictos iniciales resueltos posteriormente por instrucción expresa del dueño** (overlays `model:` del usuario y
  copias locales de skills); `install.sh --check` **sigue rc=1** por drift del grupo de skills —
  **no verde, no declarado verde**. **Deuda:** comprobación oficial aún sin resolver;
  `tests.log` sintetizado (sin salida completa de pytest) y sin verde reproducido; nota de
  exclusión del índice de ADR en `systemPatterns` desactualizada (ADR-037/038/039 también
  `Proposed`; FYI opcional de `review-009`, sin defecto material); `deferred-hardening` del spec
  conservado con su disposición en el `closure.md` (benchmark universal de conducta, oráculo
  semántico automatizado, limpieza y regresión exhaustiva), sin aplazar PC-1..PC-6. **Cierra
  deuda de 019-001:** la exención de revisión del borrador ya está en `stage-2-specification.md`
  y en el gate 2→3. **Siguiente:** `019-002-effective-discovery-instructions` (reanudar).

- **019-001-discovery-dialogue-contract** (2026-11-15, epic 019 — **orden 1/2**; **cerrada, no
  publicada ni desplegada**) — diseño operativo del diálogo de discovery entregado como
  **propuesta documental, no activación**: quién conversa, investiga, registra, desafía, redacta,
  evalúa readiness y aprueba, y qué debe preservar cada traspaso. **Producto:**
  `docs/specs/019-001-discovery-dialogue-contract/operating-design/` (`roles-and-dialogue`,
  `handoff-fidelity`, `readiness-and-approval`, `lightweight-paths`, `activation-map` R1–R12,
  `activation-handoff-019-002`, `acceptance-protocol-019-002`, `examples` B-01–B-26,
  `verification`, `README`). **Contrato:** `spec.md` sha256 `1e50141c…4853`, D1–D5 y
  PC-1..PC-12; checklist protegida derivada del contrato antes de producir el producto
  (`review-checklist.md`, sha256 `41161a34…a83f`). **Verificación:** por decisión directa del
  dueño, en una unidad puramente documental la **revisión semántica independiente ES la
  verificación** (sin RED/GREEN, sin test-writer); cuatro rondas —`review-001` 4 bloqueos,
  `review-002` 2, `review-003` 2, `review-004` **sin bloqueos** sobre `08e67baa`—. Selección
  ejecutada: `pytest tests/test_010_001… test_010_002… test_010_003…` → **48 passed**
  (controles documentales adyacentes, no oráculos de 019) y `python3 scripts/cdad-suite.py
  validate` → **rc=0** tras registrar el módulo de 018-001 (`86e64a29`; antes rc=1 con 1 módulo
  y 6 nodeids sin inventariar). **Suite completa no realizada** (unidad documental; la política
  la reserva para cierre de feature/epic). **Aceptación:** `acceptance-record.md`, bajo la
  delegación del epic, dentro del epic; deja registrado que la construcción precedió a la
  aceptación de D1–D5 (defecto del orquestador) y que una regla no pedida de delegación a nivel
  de epic fue rechazada por la revisión y retirada (`b0b7c8d9`). **Deuda:** nit de la tabla de
  eventos (`readiness-and-approval.md:35-45`); `stage-2-specification.md:47-50` omite la
  exención de revisión del borrador que admite `:71-74`; ADR-040 faltaba en el índice de
  `systemPatterns`; idle/done + coherencia de estado a 019-002; PC-11 (recorrido real) es
  protocolo, no observación. **`deferred-hardening`** del spec conservados con su disposición en
  el `closure.md` que materialice el orquestador (certificación cross-runtime exhaustiva,
  benchmarks de latencia/costo, prevención en runtime de lecturas/escrituras, limpieza no
  relacionada y rediseño amplio), sin aplazar PC-1..PC-12. **Siguiente:**
  `019-002-effective-discovery-instructions`.
- **018-001-orchestrator-start** (2026-11-13, epic 018 — **orden 1/1**; **cerrada, no publicada ni
  desplegada**) — entrada compacta del orquestador, ayudas CLI accionables, ejemplos conectados al
  procedimiento, patrón de captura de evidencia. **Producto:** `sources/roles/orchestrator.md` con
  entrada por `status` (legacy solo sin contrato); `cdad_packet.py` y `cdad_continuity.py` con ayuda
  de formatos; `orientation.md` con recorrido de captura completo; `orientation-examples.json` con
  `_procedures`. **Tests:** `tests/test_orchestrator_startup_usability.py` (6 pasan). **Revisión:**
  independiente sin bloqueantes. **Deferred-hardening:** control automático de lecturas, benchmarks
  estadísticos, ayudas exhaustivas, rediseño de historial, transporte externo completo.


- **017-001-suite-performance** (2026-11-08, epic 017 — **orden 1/1**; **cerrada, no publicada ni
  desplegada**) — la suite deja de ser una caja de ~70 minutos sin atribución: queda **instrumentada**,
  con **base reproducible**, atribución sin cifras ficticias y un **lote paralelo seguro y medido**.
  **Producto:** `close` con `pytest.xml` + `profile.json` (fases, operaciones, diagnóstico de integridad)
  sin cambiar selección, `rc`, skips ni canarios (comparación AST); `reconcile`/`entry-check` para
  reproducir la conciliación desde los crudos; y el subcomando `parallel` —partición **por archivo**,
  workers configurables (default 2, tope `nproc-1`), veredicto *fail-closed*. **Medición:** base T4 sobre
  `7426438b` **4994.27 s**, 2029 passed + 5 skipped, preparación **186.2 s (3.73 %)** y el **96.27 %**
  restante **desconocido**; auditoría de **76** invocaciones de `install.sh` con **0 de 76** preparación
  pura compartible (47 acción bajo prueba, 29 mixtas), así que la optimización serial quedó **sin costo
  reducible demostrado**; corrida final `--all` sobre `bf0e7483`, misma revisión y árbol limpio:
  **serial 4459 s → paralela 2593.15 s (−41.84 %**, objetivo ≥ 15 %) con **2059 nodeids sin una
  diferencia** y 2054 passed + 5 skipped en ambos; `reconcile` preparación **448.90 s**, resto
  **4002.51 s** desconocido, `R_pytest` 7.12 s, `R_exterior` 0.47 s; `family_verifiable: true`, **0
  huérfanos con 20 transitorios**, canario del checkout limpio (`incomplete: []`, 20 607 archivos),
  preparación duplicada **16.34 s** informada aparte; `validate` `ok`, 2059 nodeids; **22** verificadores
  en `tests/test_017_001_suite_parallel.py`. **Integración:** cuatro defectos reales del runner y cuatro
  huecos de integridad del veredicto, todos corregidos con test (veredicto por contenido, timeouts de
  liveness en convención, scratch de test fuera del checkout, fail-closed del veredicto). **Deuda:**
  carga del host y canario no instrumentados en la pierna serial de `close`; resto desconocido; el lote
  no es capacidad de CDAD todavía; huella ciega a modos y directorios vacíos; seis `deferred-hardening`
  conservados en el `closure.md` del epic; **par de `83674246` histórico y no acreditable**. **No
  publicada ni desplegada.** Detalle: `docs/specs/017-001-suite-performance/closure.md` y
  `docs/epics/epic-017-suite-performance/closure.md`.

- **016-002-gap-report** (2026-11-03, epic 016 — **orden 2/3**; **cerrada, no publicada ni desplegada**) — informe
  reproducible de huecos sobre contratos cerrados (`gap-report`): universo desde el estado con la fila actual por
  encima de sus copias históricas, obligaciones desde marcadores reales o índice legacy sin mezclarlos, «no indexado»
  distinto de «hueco», agrupación por promesa y exclusiones justificadas que no inflan la cobertura. 5 verificadores
  R-A..R-E (PC-1..PC-10), **5 passed** y 16 con 016-001; review independiente con 4 bloqueantes corregidos y verificados
  en sesión nueva. Suite completa de la feature no realizada. Detalle: `docs/specs/016-002-gap-report/closure.md`.

- **016-001-contract-test-link** (2026-11-03, epic 016 — **orden 1/3**; **cerrada, no publicada ni desplegada**) —
  forma mínima y verificable del vínculo test→contrato→promesa, separada del inventario (que clasifica) y del mapa de
  PC (que guarda genealogía): registro JSON por unidad validado por CLI autónoma (`validate`, 0/1/2, JSON determinista,
  sin escribir ni ejecutar tests), universo por marcadores reales `cdad:pc` con índice legacy por demanda, verificadores
  `kind: review` admitidos con motivo y referencia. 11 verificadores, **11 passed**; review con 2 bloqueantes corregidos
  y verificados. Suite completa de la feature no realizada. Detalle: `docs/specs/016-001-contract-test-link/closure.md`.

- **016-003-suite-review-tranche-1** (2026-11-04, epic 016 — **orden 3/3**; **cerrada, no publicada ni desplegada**) — **el primer tramo del 20 % de la suite quedó revisado con control estructural y revisión semántica independiente**: selección congelada y reproducible (revisión `120fa8b9`, **398 de 1 988 nodeids**, 36 módulos y 25 unidades de contrato), **398 filas auditadas** una por nodeid (**398 `Mantener`**, **0 candidatos**, 12 filas con incertidumbre declarada), costo medido en 22 sesiones y decisión autorizada de continuar el tramo 2 con cambios explícitos de método. **Validador con resolución legacy** (`--registry` por `contract.path`+`sha256`), nacida de un defecto real detectado a mitad del tramo —no resolvía las obligaciones de los contratos sin marcadores, 35 de 36 módulos—: RED `37af51dc`, fixture `34e628f4`, GREEN `81c6d0fd`. **Vínculos:** 25 unidades afectadas con registro validado y **26 registros del proyecto, todos rc 0**; el registro de la propia unidad valida con `--baseline` contra la colección viva (1 994 nodeids) y vincula los seis verificadores R-A..R-F a PC-1..PC-10. **Gate:** `cdad_suite_review.py validate` sobre el tramo real → `ok`, 398 filas, 0 candidatos, 0 errores; `cdad_contract_links.py validate` 26/26 rc 0; `pytest tests/test_016_003_suite_review_tranche_1.py` **6 passed** y **22 passed** con 016-001/016-002; `python3 scripts/cdad-suite.py validate` `ok` (1 994 nodeids, 238 módulos, 31 entradas). **Costo:** 17 actividades de auditoría, 31 comandos medidos y 3 bloques de preparación compartida; **7 081,8 s** de auditoría (17,79 s por test), **8 692,5 s** por unión de intervalos (suma cruda 8 782,3 s, solapamiento de 90,1 s declarado), **9 643,7 s** de reloj, **2 716 861 / 702 509** tokens de entrada/salida y **92 903 503** de lectura de caché; proyección del resto (1 590 nodeids) **29 986,6 s ≈ 8,3 h** como cota alta. **Review:** tres pasadas —`review.md` rechazado (H1 bloqueante, H2 mayor, H3–H5 menores) y `review-r2.md` rechazado (B1/B2 sobre el costo)— hasta `review-r3.md` **aprobado con observaciones**, con los seis cierres verificados contra los archivos y la aritmética al decimal. **Commits:** RED `39d54116`, GREEN `a2321a66`/`7568db1f`; defecto del validador RED `37af51dc`, fixture `34e628f4`, GREEN `81c6d0fd`; lotes `4a8cce87`, `b5cc2467`, `9cf0d6c9`, `3e283a39`, `70ce4865`+`45f99492`, `82264fcc`, `56faf334`, `310cb2ed`, `ab39889f`, `3dddebd5`, `04240f5f`, `5771cace`, `f92aaca1`; cierre del tramo `77717c1e`; fixes de la revisión `0b6046a9`, `6bdbb854`, `afbb4c2e`, `8805eaff`; POST-AUDIT `94c86e80`. **Deuda:** cero candidatos no acredita redundancia y deja el costo experimental sin calibrar (S1/S2/S3 registradas sin experimento); N3 (seis filas con citas que viven en un test hermano), N2 (`ses_orquestador_cierre` sin id de sesión, tokens «no disponibles»), O2 (si la lectura de caché entra en la noción de costo del dueño), proyección lineal sin descontar los cambios de método, tramo no aleatorio por construcción, **suite completa de la feature no realizada** y **siete `deferred-hardening`** conservados en `docs/specs/016-003-suite-review-tranche-1/closure.md`. **No publicada ni desplegada.**


- **013-003-redundancy-pilot** (2026-11-02, epic 013 — **orden 3/4**; **cerrada, no publicada ni
  desplegada**) — **el piloto no podó nada, y ese es el resultado**: el procedimiento de
  sustitución se aplicó sobre un lote real y concluyó **Mantener A, B y C** con evidencia
  contrastada. **La hipótesis del epic no se confirmó en este lote**: quedó demostrado el
  procedimiento y que **Mantener es resultado legítimo, no ahorro**. **Producto**
  (`1e1ad7e3..a978b376`, **4 archivos, +646/−9**, solo documentación y estado): **AUDIT**
  comparación PC-2 de los tres recorridos (A: `rc!=0` + paquete nombrado + bytes intactos; B: pin
  coherente + `receive` `passed`/`pending`; C: publicación custom válida), disposición única con
  obligación por test (A→INV-3/PD-4, B→INV-3/PD-4/PD-6, C→PD-4/PD-5) y **contribuciones distintas
  con solape en la conservación del pin y los bytes**; **delta de tests y de mapa vacíos con su
  razón** (`pc-map.json:446-475`, dos `VERIFY`, `target_nodeid` cadena) y verificador histórico de
  013-002 intacto. **Review:** **1 BLOCKING documental (F1, PC-5)** cerrado por nota de corrección
  del orquestador y **2 OPTIONAL** recogidos en `closure.md`; resultado Mantener sostenido.
  **Gate:** focal **3 passed** (inicial `06fe83ce`, 3.10s) y **3 passed in 2.80s** (`027064fb`),
  histórico 013-002 **2 passed in 0.06s**, `cdad-suite.py validate` **rc=0** en `027064fb`;
  **mutantes M1/M2/M3 en copia temporal del reviewer** (M1 tumba A y B; M2 solo A; M3 no
  discrimina; el intento sobre `semantic_status` aplicó 0 ocurrencias y no vale); **PC-5 «no
  realizado»** con **viabilidad por fixtures inconclusa** (`PACKET_CLI` → `REPO_ROOT/skills/...`,
  los fixtures no inyectan defecto); **suite completa no realizada** (sin autorización); **sin
  segunda revisión independiente** de la corrección. **Sin cambios en tests, mapa o
  implementación.** **Deuda:** viabilidad de mutación inconclusa, solape A/B sin evaluación
  contractual («sin despacho»), citas F3, INV-3/PD-4 de B tipificada solo como PD-6, hallazgos de
  uso para 013-004 (`suite-maintenance.md` solo cubre sustitución y no asigna quién registra
  `validate` en Mantener), abstenciones del reviewer sin cerrar, siete `deferred-hardening`
  conservados en `closure.md`, **despliegue pendiente (reserva del dueño)**. **No publicada ni
  desplegada.** Detalle en `docs/specs/013-003-redundancy-pilot/closure.md`.

- **013-002-live-inventory** (2026-11-02, epic 013 — **orden 2/4**; **cerrada, no publicada ni
  desplegada**) — **el inventario de la suite deja de mentir**: pasa a ser completo sobre la
  colección efectiva, separa clasificación de acreditación, entrega la semilla del lote piloto y
  hace visible la desactualización en el mantenimiento ordinario. **Producto**
  (`54a667b9..dd5196df`, **10 archivos, +1042/−14**; RED `54a667b9`): **A** (PC-1–PC-3)
  `validate` de **rc=1 (19 módulos, 163 nodeids)** a **rc=0** —**1949 nodeids, 232 módulos, 31
  registros**, 0 pendientes estructurales—, con los 20 módulos que faltaban, la referencia
  `test_opencode_read_map_and_steps.py` corregida y la deuda del helper aparte; **B** (PC-4)
  vocabulario asignación/obligación/acreditación/incertidumbre, `rc=0` no acredita semántica,
  legacy `eliminar` ≠ Retirar; **C** (PC-5–PC-6) mapa **+2 entradas** del par B1 con `task` por
  entrada, destino = test actual, diff **solo aditivo**, y procedimiento de sustitución en 5
  pasos con `read_scope` del mapa, identidad por contrato+id+variante y re-sustitución;
  **D** (PC-7–PC-8) `docs/suite-maintenance.md` nuevo (**228 líneas**) con `## Inventario vivo`,
  tabla de momentos (RED/properties/E2E/POST-AUDIT/GREEN no bloquean; **Review y cierre sí**),
  registro PC-3, contadores estáticos declarados y límites de `validate`, distribuido en
  orquestador, handoffs y re-entry y **2 agentes** regenerados por `make agents`. **7 focales**
  nuevos (A×2, B, C×2, D×2). **Review:** **4 bloqueantes cerrados** —B1 procedimiento de PC-6
  ausente, B2 comando de este proyecto incrustado en la norma distribuida, B3 sin registro de
  PC-3 y contadores sin identificar, B4 mixtos con una sola capacidad que ocultaba tests a
  `list --capability`— más O1/O2; O3/O4 a deuda. **Gate:** `validate` **rc=0** (1949/232/31),
  `--collect-only` **1949**, focales **7 passed**, `make agents` sin deriva, **7 de 9 mutaciones
  muertas**; **suite completa no realizada** (directiva del dueño); **sin segunda revisión
  independiente** —verificación del orquestador sobre los criterios del reviewer, declarada—.
  **Deuda:** O3 (los tests no detectan la inversión del gate a «bloquea en RED» ni la
  eliminación de los 2 `VERIFY` históricos; A1 no ejecuta `validate`), O4, correspondencia
  semántica de **16 de 21 asignaciones** no examinada a fondo, helper `_rf2_open_pause.py` con
  `VERIFY`/confianza baja, 3 `placeholder_targets` y ~30 `static_test_nodeids` históricos,
  abstenciones del reviewer sin cerrar, hallazgo de tooling de selectores (`root` a archivo y
  `docs=docs` vs referencias `contract` en `begin`), ocho `deferred-hardening` conservados en
  `closure.md`, **despliegue pendiente (reserva del dueño)**. **No publicada ni desplegada.**
  Detalle en `docs/specs/013-002-live-inventory/closure.md`.

- **013-001-criterion-coherence** (2026-11-02, epic 013 — **orden 1/4**; **cerrada, no
  publicada ni desplegada**) — **el criterio de los tests se vuelve uno solo y aplicable**:
  buscar la protección existente antes de añadir, declarar la contribución de cada test y
  poder sustituir redundancias sin perder obligaciones. **Producto** (`ef56a39d..4adc1e46`,
  **48 archivos, +952/−244**; RED `96ad443f`): **A** (PC-1–3) verificadores existentes por
  referencia recuperable + diferencia declarada por incorporación, sin cuotas por
  postcondición; **B** (PC-4–7) **disposición única** (Mantener/Extender/Sustituir/
  Consolidar/Añadir/Retirar) con mapeo a la plantilla, mapa de conservación PC-5 y
  **POST-AUDIT admitiendo sustitutos nuevos de comportamiento vigente** (verde +
  sensibilidad, sin RED, originales conservados); **C** (PC-8–9) selección por **promesa** en
  las cuatro rutas y `cdad-spec-and-test` corregida **sin retirar**; **D** (PC-10–11)
  **presupuesto declarado** que sustituye las cuotas rivales (100–1000 / mínimo 100 / 8–10);
  **E** (PC-12–14) hogar único `stage-3-tdd.md`, **suite completa sólo con autorización
  expresa**, instalación limpia de addon como dimensión distinta —sin autorización, **bloqueo
  y solicitud**, nunca omisión—, relación explícita con ADR-020 y ADR-039. **14 agentes**
  regenerados. **ADR-041** aceptado en la unidad (`b7125a47`) y en la tabla de decisiones
  vigentes. **Review:** dos rondas independientes, **6 bloqueantes** (B1–B6) y luego **3**
  (R1 instalación limpia omitible, R2 gates de cierre con suite verde, R3 AUDIT legacy
  prohibiendo Añadir), **cerradas**; el defecto fue **semántico** y los tests no lo detectaron
  (O1), carga que la spec asigna a la revisión. **Gate:** focal **30 passed en 7.01s**
  (013-001, G2, pd10, generate); **suite completa no realizada** (directiva del dueño); **sin
  tercera revisión independiente** —verificación del orquestador sobre los criterios del
  reviewer, declarada—. **Deuda:** O1–O7, tests `007_00*` sin agotar en la regresión del
  POST-AUDIT 2, siete `deferred-hardening` de la spec §8 conservados en `closure.md`,
  **despliegue pendiente (reserva del dueño)** y la **CLI de HOME emitiendo paquetes
  obsoletos** (hasta desplegar: preparar con la CLI del repo). **No publicada ni desplegada.**
  Detalle en `docs/specs/013-001-criterion-coherence/closure.md`.

- **012-installer-ignore-pycache** (2026-11-01) — el **registro de propiedad del instalador deja de
  incluir bytecode de Python**: Python regenera `__pycache__/*.pyc` en cada corrida y el manifiesto
  declaraba como propios archivos que no son contenido, así que `--check` reportaba drift o missing
  sin que nada hubiera cambiado (caso real: 3 `.pyc` propios, luego "missing", poda 375→372 al
  reinstalar). **Producto:** `install.sh` +29/−1 (`935328d8`) con `is_cache_artifact_path()` —forma de
  ruta, `__pycache__` como segmento y `.pyc`/`.pyo` como extensión, INV-1— aplicado en las **tres**
  fronteras (`sync_skill_to`, `check_skill_tree`, `count_tree_files`) más una rama de **poda** de
  registros con forma de caché en `artifacts` y `pending_removal`. **PC-1..PC-5** cada una con test
  (`887c057c`, 4 casos; `4241e337` endurece PC-4). **Review:** 1 bloqueante **cerrado** —el test de
  PC-4 era vacuo post-GREEN y se reforzó sembrando 4 registros stale en un manifiesto real— con
  **no vacuidad por mutación literal** (`pytest -k pc4`: **1 failed** sin la rama, **4 passed** con
  ella); 2 OPTIONAL a deuda. **Gate:** 41 passed en 503.83s (5 archivos); **suite completa no corrida**
  (no es gate, directiva del dueño). **Deuda:** F2 (coincidencia contra la ruta **absoluta** de origen
  → verde falso si el repo vive bajo `__pycache__`; remedio: ruta relativa a la skill), F3
  (`__pycache__/` vacío tras la poda), limpieza retroactiva de manifiestos instalados (no
  implementada por diseño: se poda al reinstalar) y suite completa. **No desplegada.**

- **011-begin-unpublished-packet-wedge** (2026-11-01) — **un `begin` v2 sobre un paquete no publicado
  se rechaza antes de escribir**: el orquestador, desde una ejecución v2 válida con continuidad sana,
  podía emitir un `begin` para un paquete todavía no preparado y quedar wedged. **Producto:**
  `skills/cdad-cycle/scripts/cdad_continuity.py` +17/−2 (`87a16432`): `_admit_packet` recibe el
  `exec_context` y, sólo si el **documento de ejecución** declara `schema_version == 2` (INV-1: nunca
  el rastro del `packet_id`), rechaza el `begin` nuevo sin `REQUEST.json` ni rastro con un diagnóstico
  que nombra el paquete, señala la ausencia y manda a `prepare`; no-v2 conserva la admisión legacy, la
  rama de publicación incompleta sigue aplicando y el replay se reconoce antes (INV-2 fail-closed).
  **Tests:** `fb743245` +129 (`test_011_begin_en_v2_sin_request_ni_rastro_se_rechaza_sin_efectos`,
  `test_011_tras_rechazo_prepare_begin_y_verify_begin_ok`), rojos **por aserción de contrato** antes
  del fix. **Review:** 0 bloqueantes, 2 OPTIONAL, 1 abstención; focal **116 passed**, barrido de 17
  archivos con `begin` **194 passed**. **Gate:** suite completa **no corrida** (no es gate, directiva
  del dueño). **Deuda:** F1 (`no_op == true` del replay de `begin` no fijado por test permanente; sólo
  sonda), F2 (PC-5 sin caso v2 explícito — deferred-hardening), seguimientos 2-5 (unicidad por clave +
  reanudación; recuperación, autoridad, reanchor), ejecuciones ya bloqueadas, y la discrepancia del
  audit sobre `_RecoveryProject` (v1 vs v2) que quedó sin corregir. **No desplegada.**

- **epic-010-documentary-specialization** (cerrado **2026-10-31**, **5/5**) — epic de
  **especialización documental**: CDAD produce documentación funcional verificable
  (relevamientos, procesos, historias de usuario) **sin mecanismo nuevo**. **Entregó:**
  contratos documentales compartidos con casa normativa única
  (`references/documentary-contracts.md`) y obligación por puntero en seis fuentes de rol,
  cinco bloques estáticos y 22 agentes de ambos runtimes (010-001); integración de roles
  por los **campos existentes**, sin agente, etapa, subfase, campo del estado ni selector
  nuevos, con aplicabilidad Odoo atada al producto o al diff real y destinatario coherente
  en dos niveles (010-002); ergonomía de despacho con contexto de ejecución declarado y
  `render --route C` que no retranscribe el cuerpo (010-004); fix de raíces
  relativas/absolutas validado por la vía instalable (010-000); y un piloto con evidencia
  **independiente** de detección —afirmación sin respaldo, contradicción omitida y
  referencia incorrecta, **3/3 coincidencias y cero omisiones**—, corrección y
  re-verificación del diff completo (010-003). **Criterios:** los nueve del plan cumplidos,
  con el mapa de `/integration.md` §1 (seis de ellos son **evidencia de proceso**, no
  materia de test); integración E3 con **26 nodos decisivos verdes** y **cero tests nuevos**
  (se inventarió la cobertura existente primero); suite de cierre **1926 passed, 5 skipped,
  rc=0**, canario delta 0. **Aceptación del piloto ejercida por mandato HITL, no aprobada
  directamente por el dueño.** **Deuda que se lleva:** I-6/R2, R-A, I-8, I-9, I-10, I-11,
  I-12, I-13, I-14, I-15, el límite del canario frente a otro gestor de agentes, la
  **deriva de la instalación global** (52 archivos; `--check` rc=1, publicar es decisión
  del dueño), el tamaño de la suite y la formalización de la directiva de selección por
  cobertura. Los `deferred-hardening` de las cinco specs quedan conservados en cada
  `closure.md`. **No implica publicar:** no hubo push; la publicación de 010-004 fue un
  acto separado del dueño y la instalación volvió a quedar por detrás. Detalle en
  `docs/epics/epic-010-documentary-specialization/closure.md` e `integration.md`.

- **010-003-documentary-pilot** (2026-10-31, epic 010 — **orden 4 del plan**;
  **aceptación funcional registrada por mandato HITL, no aprobada directamente por el
  dueño y NO publicada**) — un piloto recorrió el ciclo completo con un entregable
  documental trazable y evidencia **independiente** de detección de defectos. Contrato
  **v5** `f2dce9e0…d5e5` y plan **v6** `49ce6f81…2b04` pineados; producto
  `product/relevamiento.md` (`007af655ef926e98df26920792f48d4098136cfc1d2a347a0cc427da1ef40e0f`,
  corrección del candidato negativo contra `inventory-010-003-v1`: 14 citas, 10 anclas,
  10/10 artefactos fijados sin deriva). Commits: `cd2d57b3` (corpus, clave, muestras y
  verificador), `4c822805` (registro de preparación), `7fcca219` (producto, GREEN),
  `d2307c42` (informe del ensayo y contraste) y `6596e804` (corrección T7).
  **Detección acreditada:** el ensayo en sesión separada (`<session>`),
  **sin clave ni producto**, identificó **F-1/F-2/F-3 del ensayo (T5)** —afirmación como
  hecho sin respaldo, contradicción omitida y referencia existente que no sostiene— y el
  contraste dio **3/3 coincidencias y cero omisiones**, más tres extras no enumerados por la
  clave. **Corrección y re-verificación:** T6 encontró **el bloqueante F-1 de T6 (divergencia
  del inicio del plazo)**; T7 lo corrigió y **re-verificó todo el diff**
  (`product-review-002.md`), sin bloqueantes abiertos. **Medición:** 8 focales
  (`test_010_003_documentary_pilot.py`, `8 passed`), **40 regresiones** (11 de `010-001` +
  29 de `010-002`) y suite de cierre `--all` en intento 2: **1926 passed, 5 skipped, rc=0**,
  3878.91 s, **canario delta 0**; el intento 1 se interrumpió sin veredicto y se conserva como
  incidente. **Aceptación registrada bajo mandato HITL** (mandato del 2026-10-30, §1 y §3),
  **no** aprobación directa del dueño y **no** publicada: no hay push ni actualización de la
  instalación global. **Proceso:** **cinco vueltas de `plan-review`** (B-1..B-4 y O-1..O-8;
  BN-1 y NB-1..NB-6; BN-2 y O-9..O-12; BN-3 y O-13/O-14; y la quinta con veredicto aprobable
  sin bloqueantes), cada una con sus resoluciones registradas; D-1..D-6 son decisiones del
  **discovery**, no del `plan-review`. **Límites PC-15:** muestra **sembrada y sintética** con
  contrato que anuncia tres defectos y sus clases, así que se acredita **detección sobre un
  desafío declarado, no a ciegas**; no se demuestran detección infalible, conducta general de
  modelos ni **fidelidad de un documento de cliente**; la independencia es **contractual y de
  alcance, no aislamiento técnico**. **Deuda:** **I-15** (el request de T5 no citó los commits
  de fijación — no conformidad de forma declarada, la fijación existe y es comprobable), **I-14**
  (el test-writer no puede leer la norma que su bloque le manda leer) e **I-8** (lectura de la
  norma por `bash` en el AUDIT, declarada y decidida en
  `audit-reading-deviation-2026-10-31.md`); P-01 y P-02 **abiertos y declarados**; N-2/N-3
  aceptados como límite; `deferred-hardening` de la spec §7 (seis ítems) conservado y
  transcripto en `closure.md` §4 bis, sin aplazar ninguna promesa. El **epic 010 no cierra**
  con esta feature: falta la integración de las cinco y el cierre del epic. Detalle en
  `docs/specs/010-003-documentary-pilot/closure.md`, `structural-evidence.md`,
  `semantic-evidence.md` y `functional-acceptance.md`.

- **010-002-documentary-role-integration** (2026-10-31, epic 010 — **orden 3 del plan**;
  **aceptación funcional registrada por mandato HITL, no aprobada directamente por el
  dueño y NO publicada**) — un encargo documental encontró su procedimiento operativo en
  los **campos existentes** (`objective`, `expected_output`, `inputs`/`read_scope`,
  `write_scope`, `invariants`, `evidence_required`), **sin agente, campo del estado, etapa
  ni selector nuevos**, con el procedimiento en `references/handoff-prompts.md` y remisión
  a la casa normativa de `010-001`. **Aplicabilidad Odoo por rol y por producto/diff:** la
  frontera de addon (código, vistas, seguridad, datos, `__manifest__.py` y equivalentes
  funcionales; documentación del módulo como producto documental) delimita obligaciones
  sin cambiar clasificación de rutas ni permisos; la base es el contrato para architect y
  test-writer, el producto aprobado para implementer, y el **diff real** —que prevalece
  sobre la etiqueta— para reviewer y orquestador; un verificador documental no es test de
  addon y corre por el runner declarado, o el encargo declara el límite. **Destinatario
  coherente en dos niveles:** contraste estático agente↔rol sin consultar el stack, y
  contraste contextual rol/stack/agente solo al publicar (ordinario o
  `--replace-packet`) y al registrar un intento nuevo; el reemplazo **rederiva** el agente
  en vez de copiarlo; recepción, repetición idéntica y finalización del write-ahead no se
  reevalúan; vía nativa procedimental y guarda mecánica solo en el adaptador externo.
  **Esquema del request** con `agent`/`execution_context` y `dependentRequired`, que
  describe forma y no sustituye al validador contextual. PC-01..PC-13; INV-01..INV-08;
  commits `735d977c` (review-fix B1/B2) y `cc6dad54` (cuatro regresiones de cierre), sin
  ningún test editado. **Review de T8 con tres bloqueantes** —B1 guarda mecánica
  inexistente en la vía nativa, B2 batería de addon incondicional en los deltas de rol, B3
  registro incompleto de I-10— **cerrados con controles escritos antes de la corrección y
  re-verificados sin bloqueantes nuevos** (`review-002.md`). **Gate de cierre en dos
  intentos, ambos conservados:** el intento 1 (`35b81093`) dio **rc=1** —`4 failed, 1914
  passed, 5 skipped`, `canary_delta_lines: 18`— y encontró **cuatro regresiones
  estructurales en superficies compartidas** introducidas por la unidad (`005-006` PD-10,
  `006-002` PD-2b ×2, `F007`), corregidas en `cc6dad54`; el intento 2 (`d37227ea`) dio
  **rc=0**, **1923 nodeids**, `1918 passed, 0 failed, 5 skipped in 1:10:04`, `dirty 1`,
  `canary_delta_lines: 0`. Tests del feature: `tests/test_010_002_documentary_role_integration.py`
  (**29 tests**) y `tests/test_010_002_documentary_role_properties.py` (**7 tests**, semilla
  `20261031`), más cinco fixtures adaptados; `make agents` ×2 con hash idéntico
  (`7f9c2d65…`), 22 agentes, ninguno a mano. **Deuda:** los seis `deferred-hardening` de la
  spec §9; **I-10 nuevo** (la identidad del paquete no está pineada a sus fuentes de
  instrucción, acreditado con una excepción declarada a una guarda fail-closed, **no
  reutilizable**); **I-11/I-12** (localizadores frágiles de `005-006` y `006-002`); el
  canario no distingue otro gestor de agentes; I-8 e I-9 heredados; N1/N2/O4 de `010-001`
  y O2/O4 de esta unidad diferidos; **deriva de la instalación global** —los 22 agentes no
  llegan a los agentes instalados hasta que el dueño publique—; N7 aceptado fail-closed con
  tres salidas. Un verde estructural **no** acredita fidelidad semántica ni conducta de
  modelos: eso corresponde al piloto `010-003`. Detalle en
  `docs/specs/010-002-documentary-role-integration/closure.md` y
  `owner-acceptance-2026-10-31.md`.

- **010-001-documentary-contracts** (2026-10-31, epic 010 — **orden 2 del plan**;
  **aceptación funcional registrada por mandato HITL, no aprobada directamente por el
  dueño y NO publicada**) — criterios documentales compartidos para los encargos cuyo
  producto es un documento. **Casa normativa única:** `skills/cdad-cycle/references/documentary-contracts.md`
  (188 líneas, ocho secciones): cuatro categorías obligatorias como criterio y no como
  formato (evidencia, propuesta, contradicción, pendiente); localizador mínimo por tipo
  de fuente, con tratamiento de fuentes inaccesibles/mutables/insuficientes; clasificación
  de pendientes —bloquea el que impide verificar una postcondición y también el de
  impacto todavía desconocido—; las cuatro declaraciones de todo encargo documental;
  la regla «quien produce no modifica su oráculo»; las fronteras de los seis roles; y
  **dos registros** de cierre, con el límite explícito de que un verde estructural no
  acredita fidelidad. Las obligaciones viajan **por puntero breve** en las seis fuentes
  de rol, los cinco bloques estáticos de `packets/roles/` y los 22 agentes derivados de
  ambos runtimes (variantes Odoo incluidas); la alineación del contrato del implementer
  alcanzó también `SKILL.md` §2, `handoff-prompts.md` y `sub-agent-strategies.md`. PC-01..PC-16;
  commits `3344526e` (T3), `2a918b72` (T4) y `71c2a7e2` (review-fix). **Review
  independiente con dos bloqueantes** (B1: reglas de clasificación de pendientes
  ausentes, no detectadas por el verde de 11 tests; B2: contrato del implementer
  dividido entre superficies) **cerrados en la reverificación, sin bloqueantes nuevos**;
  quedan los nits N1/N2 y O4. **Gate de cierre en un solo intento:** `close --all` 1887
  nodeids sobre `6c5b5a8c`, **rc=0**, `1882 passed, 5 skipped in 4527.94s`, `dirty 1`,
  `canary_delta_lines=0`; los 5 skips son integraciones preexistentes por variables de
  entorno. Tests del feature: `tests/test_010_001_documentary_contracts.py`, **11 tests**
  (cuatro clases por promesa). Techo estático 3709/12000, sin elevar. **Deuda:** los
  cinco `deferred-hardening` de la spec §7 (parser universal, detección automática de
  contradicciones, protección por hash por insumo, formatos binarios y captura genérica,
  cobertura/rendimiento); N1/N2/O4 diferidos al piloto; I-8 (lectura de doctrina de
  subfase) sigue abierto; I-9 (dos copias del skill componen paquetes distintos, origen
  del paquete de review rechazado en fail-closed); **deriva de instalación declarada y
  no oculta** —`install.sh --check` 52 archivos en deriva y `make validate` rc=2 con F011
  como único FAIL—, que se resuelve publicando, y publicar es decisión del dueño. Sin
  ADR adoptado en la unidad (el borrador propuesto no se aprueba acá). Detalle en
  `docs/specs/010-001-documentary-contracts/closure.md` y
  `owner-acceptance-2026-10-31.md`.

- **010-004-packet-dispatch-ergonomics** (2026-10-31, epic 010 — **2/5**) — cierre local declarado; a la espera de aprobación del dueño y NO publicado. El encargo dejó de depender de retranscribir su cuerpo (`render --route C` emite solo declaración + identificación de 8 campos, sin instrucciones, objetivo, entradas, scopes ni cuerpo) y el rol dejó de inferir su contexto de ejecución (toda publicación nueva usa v2 y declara `.cdad/executions/<execution_id>/execution.json` en request y cabecera; la vía implícita v1 sin policy quedó cerrada). PC-01..PC-12; review independiente con 4 bloqueantes y reverificación T6 que los declara **B1–B4 cerrados**. Suite completa en un intento: `--all` 1876 nodeids sobre `daace667`, **rc=0**, `1871 passed, 5 skipped in 3668.03s`, `dirty 1`, `canary_delta_lines=0`; los 5 skips son integraciones preexistentes por variables de entorno. Tests del feature: 7 archivos, **22 tests**. `make validate` sigue 182 PASS / 1 FAIL (F011 preexistente y ambiental): la condición es «declarado», no PASS. Cuatro deudas conservadas: D-1/publicación (R1: cerrada en el repositorio, **no vigente en la instalación**; publicar es decisión del dueño), R-A (`--replace-packet`/`--resume-packet` no dan el diagnóstico de PC-07b), I-8 (el test-writer no puede leer sus `instruction_sources`) y R2 (clase I-6 abierta). Sin ADR nuevo. Detalle en `docs/specs/010-004-packet-dispatch-ergonomics/closure.md`. **Actualización 2026-10-31:** el dueño aprobó el cierre y el Memory Bank, y la instalación
  quedó publicada: `install.sh --check` rc=0 (414 grupos) y `make validate` 183+68 PASS / 0 FAIL con
  F011 en PASS; **D-1 resuelto** (hashes repo = instalado). Ver `closure.md` §10.

- **010-000-continuity-relative-root** (2026-10-29, epic 010 — **1/5**) — cierre
  local aprobado por <owner>. Raíces equivalentes aceptadas sin alterar evidencia
  portable ni debilitar controles. PC-01..PC-08; cinco deferred-hardening
  conservados. Review sin bloqueantes; seis opcionales diferidos. **1849 passed /
  5 skipped por composición**, incluidos 225 casos recuperados en 23 lotes rc=0;
  la corrida original conserva rc=1, no hubo corrida única verde. Instalación,
  `--check` y `make validate` aislados rc=0; global sigue en drift. Sanitización
  privada: 68 PASS / 0 FAIL. Deuda, desviaciones y límites en
  `docs/specs/010-000-continuity-relative-root/closure.md`. Sin ADR nuevo ni
  instalación global; publicación sujeta a revisión del historial saliente.

- **epic-009-installer-updates** (cerrado **2026-10-29 UTC**, **2/2**) — overlay de modelos y emisión V2 estática/derivada, con upgrade real verificado. Gate `1772563`: 1844 passed / 5 skipped, cero fallos; deuda consolidada en `docs/epics/epic-009-installer-updates/closure.md`. 009-002 aún no publicada ni instalada en HOME real.

- **009-002-opencode-v2-frontmatter** (cerrada **2026-10-29 UTC / 2026-10-28 UTC−03**) — generador y derivados en V2, permisos y orden conservados, Claude Code intacto; modelo/variante reconocidos en los 11 por OpenCode 2.2.0 real, upgrade preserva modelos. Review independiente sin bloqueantes. Gate sobre `1772563`: **1844 passed / 5 skipped / 0 failed**, limpio y atribuible; arena: `make validate` 68/68, `--check` PASS (414 grupos). Deuda y límites O1/O3 y overlay de variantes en `closure.md`. Sin push de este fix todavía.

- **009-001-installer-agent-overlay** (cerrada **2026-10-28**) — overlay de claves de usuario en agentes
  instalados: `scripts/agent-overlay.py` como única definición (`USER_OWNED_KEYS` como dato), wiring en
  `install.sh` (install, `--check`, ruta legacy, `--uninstall`), validador re-scopeado a texto instalable y
  12 tests. Cambiar o borrar el `model` del usuario ya no congela el agente ni rompe `--check`. Gate
  `1839 passed / 5 skipped`, superficie 397 nodeids, `dirty 0`, `4a5735d`.

- **epic-008-suite-coherence** (cerrado **2026-10-28**, **6/6**) — epic cerrado con seis features, cada una
  con su `closure.md` (el plan declaraba cinco; `008-006` se agregó por decisión del dueño). **Entregó:**
  aislamiento de HOME/XDG por test y cota de despacho con dueño (001); selector canónico por capacidad,
  inventario de 210 módulos, mapa de 29 obligaciones y `close` con evidencia que no se pisa (002); núcleo
  único de decisiones con 15 ramas retiradas (003); paquete obligatorio verificado en 5 fronteras e intake
  por marcador canónico (004); gate de CI de 5 pasos con verde **atribuible** (005); doctrina de tests por
  contrato en 7 hogares con verificador (006). **Criterios:** **suite estable** con tres corridas
  consecutivas del gate real sobre `443a43d` (1827 passed, 5 skipped, `green`, `attributable`, canario 0,
  `loadavg` 5.26–6.43; límite: el paso de superficie no aplicó por cambio sólo-documentación); **suite
  coherente** en trazabilidad, con la reducción literal sustituida por AJ6 (el piloto midió **+3.317 bytes /
  +81 LF**, publicado tal cual); un solo decisor con `SUSP-*` declaradas; paquete obligatorio (admite, no
  intercepta); test por contrato; **CI verde a nivel mecanismo, activación pendiente del dueño**; sin
  mecanismos duplicados nuevos, con dos excepciones declaradas. **Deuda:** F1 (cotas de reloj), `SUSP-LOCK`/
  `SUSP-APPROVAL`, `HOME-LEAK-DERIVED-AGENTS`, activación de CI, `make validate` fuera del gate. Detalle en
  `docs/epics/epic-008-suite-coherence/closure.md`. **No implica publicar.**

- **008-004-role-packet-enforcement** (2026-10-28, epic 008 — **4/6**) — cierra el hueco por el que una
  encomienda CDAD podía **despacharse y acreditarse sin un paquete verificable**. Las **fronteras
  invocables** (`begin`, `prepare --record-dispatch`, `cdad_dispatch dispatch` y `record`, `cdad_delegate`)
  validan el paquete publicado y lo comparan **byte a byte** con el render canónico de su request **antes**
  de observar, preparar staging, transmitir o cambiar estado. El **intake de los roles** identifica el
  marcador **exactamente una vez en cualquier posición** (el preámbulo del runtime es transparente y **no
  autoriza**), la **ruta A** compara el paquete recibido **completo** contra el render **completo** —no el
  encabezado, sin normalizar— y la **ruta C** exige bloque de identificación vinculado y una lectura de
  control-plane que **no amplía el scope de producto**; cero marcadores = legacy sin acreditación, y toda
  anomalía **rechaza sin fallback silencioso**. `begin` **rechaza** una referencia `contract` cubierta por el
  `write_scope` del propio paquete (PC-06), defecto que hizo fallar **cuatro `record` por P1** (contados por
  008-003) y, en esta unidad, un rechazo adicional por `state incoherent` al corregir la spec después del
  `begin`. **Contrato:** `spec.md`, 8 PCs con D1 (A principal, C respaldo explícito, B fuera), D2 (el marcador
  canónico como señal) y D3 (rechazo temprano de referencias en scope). **Evidencia:**
  `tests/test_008_004_packet_enforcement.py`, **25 casos** que **discriminan contra el código previo**;
  commits `4e991c8`, `f10aeaa` (RED: 11 rojos + 6 guardas), `126d68b` (GREEN), `41b90d6` (3 bloqueantes de
  admisión), `a2dec5b` (pruebas durables), `0760d54` (PC-08: intake + 20 copias), `f7f3510`/`d7cbb1f`
  (comparación íntegra de A y rechazos separados de C) y `a89cfb5` (review final); 664 regresiones focales
  verdes y `003-004`/`003-007` intactos. **Review de 4 rondas:** 3 bloqueantes de admisión + 2 del intake + 2
  de la comparación A/C; la 4.ª cierra sin bloqueantes nuevos y declara 2 excepciones (la ruta C no se
  ejecutó de forma nativa real; no inspeccionó una instalación nueva — el deploy posterior la cubrió).
  **Gate: NO verde, y se declara** — corrida A sobre `126d68b` + pruebas durables (pre-PC-08) **1808 passed,
  5 skipped, rc 0** (51:02); B y C sobre el commit final `d7cbb1f` **1805 y 1804 passed con 3 y 4 fallos**,
  rc 1, **todos cotas de reloj de pared** con el host cargado por agentes ajenos (load 5.4–6.9/8) y verdes en
  aislamiento → deuda **BLOCKING** del criterio del epic y **primer requisito de 008-005**. **Deuda:**
  `deferred-hardening` (fuzzing del parser, combinatoria de transportes, matriz de runtimes, interceptación
  nativa); transcripción manual de paquetes (el digest detectó dos transcripciones erróneas del orquestador →
  despachar los bytes del archivo, nunca re-tipearlos); `skips[].reason` vacío heredado de 008-002.
  **Siguiente:** `008-005-ci-gate`.

- **008-003-lifecycle-decision-model** (2026-10-28, epic 008 — **3/6**) — *backfill: la unidad se cerró sin
  entrada en el Memory Bank*. Identidad, propietario, autoridad, replay y conflicto se deciden en un **núcleo
  compartido** (`skills/cdad-cycle/scripts/cdad_lifecycle.py`: sin I/O, sin reloj, sin importar consumidores)
  y **15 ramas decisorias locales** desaparecen de los tres consumidores, incluidos los bordes programáticos.
  Review con 3 bloqueantes estructurales cerrados en `8b4f99b`. **Gate:** `close --all` → **1783 passed, 5
  skipped, rc 0**, canario 0, 58:44. **Declara:** `SUSP-IDENTITY` cerrada condicionada a esa evidencia,
  `SUSP-GUARD` parcial, `SUSP-LOCK` y `SUSP-APPROVAL` **no cierran**. Hallazgo de producto: el `begin` que
  acepta una referencia dentro del propio `write_scope` → 008-004.

- **008-006-contract-not-coverage** (2026-10-27, epic 008 — **6/6**) — *backfill: la unidad se cerró sin
  entrada en el Memory Bank*. La regla «test por contrato de usuario final, no por cobertura» deja de ser
  instrucción verbal: **siete hogares** editables (las fuentes de los seis roles y `stage-3-tdd.md`), las
  plantillas y los agentes generados de los dos runtimes, con un **verificador ejecutable**
  (`scripts/cdad-doctrine-check.py`, falla cerrado: quitar un hogar, un agente o reintroducir la cuota vieja
  da rc 1). **Gate:** **1774 passed, 5 skipped, rc 0**, 46:18. **Deuda declarada:** `HOME-LEAK-DERIVED-AGENTS`
  (el canario observó 6 líneas de delta en el HOME real durante la suite; mecanismo no identificado) y el
  `deferred-hardening` de su spec.

- **008-002-suite-by-capability** (2026-10-27, epic 008 — **2/6**) — la suite deja de agruparse por la
  historia que la creó y pasa a tener **selector canónico por capacidad y contrato**
  (`scripts/cdad-suite.py`: `validate`, `list`, `run`, `surface`, `measure`, `close`), **inventario
  versionado de 210 módulos** y **mapa acreditado obligación→test del piloto** (29 entradas, 17 nodeids).
  El cierre de una unidad deja de ser un script local: **`close` reserva un intento exclusivo y conserva su
  evidencia sin sobrescribirla** (`os.mkdir` sin reintento; `attempt.json` atómico `running` →
  `finished`/`interrupted`; `stdout`/`stderr` del hijo; canario con alcance; resumen de pytest
  **verificable** que neutraliza `PYTEST_ADDOPTS`/`addopts` y marca `verified: false` con diagnóstico si no
  puede parsear). **Contrato:** `spec.md` PC-1..PC-8 + AJ1–AJ7 (AJ6 = directiva del owner sobre tests por
  contrato; AJ7 = interfaz de `close`, que un test-writer reclamó con razón). **Gate:** `close --all` sobre
  `adc4240` → **1774 passed, 5 skipped, 0 failed, rc 0**, `verified: true`, **canario 0**, 52:02. Primer
  cierre del proyecto corrido por el mecanismo de cierre. **Review:** 2 bloqueantes + 1 MINOR en la ronda
  final, ambos reproducidos adversarialmente (resumen en ceros con `PYTEST_ADDOPTS='-qq'`; colisión de
  intento que no fallaba) y cerrados en `56ae3f9`/`adc4240`. **Medición (AJ6):** el piloto **creció +3.317
  bytes / +81 LF**; se publica así y no condicionó el cierre. **Deuda que deja:** transporte de paquetes
  roto (→ 008-004); `deferred-hardening` de la spec; `surface` no neutralizado frente a `PYTEST_ADDOPTS`
  (falla ruidoso); y dos hallazgos del scribe no bloqueantes — `suite-report.md` ausente pese a §4 y
  `skips[].reason` vacío en `attempt.json` — con destino 008-005. Detalle en `closure.md`.

- **008-001-home-xdg-isolation** (2026-10-27, epic 008 — **1/5**) — primera unidad de
  `epic-008-suite-coherence`: **cada test corre con HOME, XDG y temporales propios** (raíz exclusiva por
  test, nueve variables gestionadas, herencia por subprocess, restauración de entorno y
  `tempfile.tempdir` incluso con fallo) y el producto **resuelve el origen de agentes con el HOME
  vigente**, no con el capturado al importar: la suite deja de depender de la configuración personal del
  operador. **Contrato:** `docs/specs/008-001-home-xdg-isolation/spec.md` — PC-1..PC-6 con AJ1–AJ3, más
  **PC-7** (AJ4) y **PC-8** (AJ5), agregadas el 2026-10-27 a partir del gate; resultado, evidencia,
  límites y deuda en `closure.md` de la misma carpeta. **Producto (3 archivos):** `cdad_packet.py`
  (`Path.home()` deja de capturarse al importar; precedencia override → activación → HOME intacta),
  `cdad_delegate.py` (`ADAPTER_WAIT_GRACE_SECONDS = 5.0`: el wrapper espera al adaptador `cota + margen`
  y su diagnóstico nombra el límite efectivo; sin cota declarada, sin límite) y
  `cdad_delegate_opencode.py` (deadline **agregado** de preparación que no se renueva por operación,
  reserva del write-ahead, mínimo útil de espera `max(0.1, 0.2·budget)`, no despacho con agotamiento
  preparatorio y corrección de un `KeyError` latente en el corte de `mode: service`). **Tests:** fixture
  autouse por test y fixture de sesión en `tests/conftest.py` (aisla también `setUpClass` y fixtures de
  módulo; fija el `basetemp` de pytest), `tests/product_staging.py` (cachés de corrida fuera del `TMPDIR`
  por test) y adaptaciones en los módulos que nombra `closure.md` §«Cambios», sin cambios de aserciones
  salvo las cotas declaradas; **19 casos nuevos** (8 de aislamiento, 3 de PC-7, 6 de PC-8, 2 de oráculo de
  `run`); el fixture compartido `TEST_WAIT_TIMEOUT_SECONDS` sube de 2 a 5 s y las cotas instrumentales a
  5–10 s **sólo** donde la cota no era el sujeto (los cuatro tests donde la cota **es** el sujeto
  conservan sus aserciones y ganan la rama honesta de agotamiento preparatorio). **Evidencia:** RED
  `6a116bf`; GREEN/infra `5016b73`, `63ffef7`, `82250ee`, `c32c22a`, `02d3f9e`, `9a7d268`; PC-7 `81e0903`
  → `c2004eb`; PC-8 `49ce9ad` → `e9e27df` → `45d5d99` → `a519037`, más `23aa06f` y `e588b17` (cotas
  instrumentales y oráculo de `run` en 006-001/006-003). **Review de etapa 4** (sesiones distintas de las
  que escribieron): ronda estática con 2 bloqueantes **de evidencia** del gate y 1 vía de escape real
  (`setUpClass`/fixtures de módulo corrían antes del aislamiento) — cerrados en `gate.sh` y `9a7d268`,
  re-review sin bloqueantes; ronda PC-8 sin bloqueantes con 2 IMPORTANT cerrados; ronda de cotas sin
  bloqueantes con 1 IMPORTANT + 1 MINOR cerrados en `e588b17`. **Gate PC-6: tres corridas completas
  consecutivas sobre `944b2ef`, árbol limpio (`dirty=0`)** — **1741 passed, 5 skipped, rc=0** en las tres
  (45:19, 46:09, 57:15) y **canario con delta 0** en las tres (`.cdad/local/008-001/run-{1,2,3}.log`);
  los 5 skips son aceptaciones/integraciones **reales** opt-in, con su motivo en el log (`-rs`):
  ninguno sustituye un verde. **Historial del gate:** los intentos previos se **reiniciaron, nunca se
  promediaron** (run 1 con B1 de `test_006_001_reviewfix.py` → causa de PC-7; run 2 con 5 fallos de cotas
  de 2 s → causa de PC-8 y del barrido `23aa06f`/`944b2ef`); `gate.sh` escribe nombres fijos, así que sus
  logs fueron sobrescritos — defecto de la herramienta de evidencia, declarado y pasado a 008-002.
  **Límites declarados:** el aislamiento por entorno **no es una sandbox**; PC-4 acredita ausencia de
  **escrituras observadas** (no de lecturas); el canario cubre las rutas nombradas, no todo el HOME; tres
  corridas verdes son evidencia **acotada** de estabilidad. **Desplegado `b4fd046`** en la copia
  instalada. **Deuda:** techo propio de 2 s para «no esperar de más» (008-002), `DESPACHO-SIN-PAQUETE`
  (008-004), el gate debe preservar cada intento con nombre propio, `make validate` F011 **preexistente**.
  **Siguiente:** `008-002-suite-by-capability`.
- **epic-007-reliable-cycle-operation** (2026-10-23 → **cerrado 2026-10-26**) — epic **cerrado con 8/8** features, cada una con su `closure.md`: la **operación serial del ciclo deja de depender de diagnóstico externo y de prosa**. Entregado: entrada que declara situación, siguiente operación con su script y aprobación verificable (007-001); disposición y sucesor sin reconstrucción manual (007-002); continuidad exigida en los bordes con reparación explícita (007-003); `delivery` (`none | staged | received`) con tabla cerrada, donde ni `rc` ni `termination` acreditan recepción (007-004); recepción **real** entre proyectos con la versión adoptada (007-005); retiro con motivo y republicación de derivados (007-006); suspender y reanudar sin perder identidad ni repetir efectos (007-007); y la acción del cierre de recibo, que deja de prescribir re-despachar (007-008). **Criterios:** features cerradas individualmente **cumplido**; **recorrido feliz desde reposo** **observado con alcance declarado** (007-008: entrada en reposo → `open-unit` → `prepare` → `begin` → `verify-begin` → despacho → `record` verificado → `receive` → `checkpoint-receipt`, con los despachos de RED/GREEN/review **nativos y sin paquete**, desviación declarada en su cierre); **recorrido de fallo** **no observado como uso real** (mecanismo y contrato en 007-002/003/004, verificados en entorno controlado, sin ocurrir naturalmente en un consumidor); **señales** cumplido por contrato y ejercido (007-004 define la tabla; 007-005 consumió `staged` por su valor y rechazó un transporte por identidad sin acreditarlo), sin inventario completo de consumidores documentados; **precondición de la recepción** **cumplido** (`538ec57` desplegado con autorización del dueño, respaldo previo y `COHERENT` en el consumidor); **recepción real** **cumplido con desviación aceptada** (007-005: dos transportes, el primero rechazado por identidad sin registro ni efectos; declarado, aceptado y revocable); **sin mecanismos duplicados** **cumplido** (el manifiesto de evidencia es evidencia, no mecanismo). **Suite de cierre: 1721 passed, 5 skipped, 1 failed** (`test_006_001_t2_wait_recovery.py::TestPd7…`, aislado verde → `SUITE-CONTAMINATION`): **no se declara verde**. **Retrospectiva:** funcionó el **gate por superficie** (descubrió 29 tests de continuidad que los gates focales ocultaban, incluida una regresión real), las **rondas de review adversarial** (cerraron escapes reales en 007-004 y 007-006 antes del cierre), la **recepción real** como unidad de evidencia y la **suspensión**, que permitió cambiar de unidad sin excepciones de arranque; no funcionó que la **suite crezca por historia y no por capacidad** (≈134k líneas de tests contra ≈21k de producto, con contaminación por HOME/XDG no aislados), que los **despachos de rol se hicieran en varios casos sin paquete** (continuidad de esas subfases no registrada) y que una postcondición (**PC-03 de 007-005**) se escribiera sin ser observable, obligando a una **sustitución contractual**. **Deuda que pasa al epic siguiente:** `SUITE-CONTAMINATION` (auditoría por capacidad + aislamiento de entorno); `SUSP-GUARD`, `SUSP-LOCK`, `SUSP-APPROVAL`, `SUSP-IDENTITY`; **despachos sin paquete** (el ciclo debe exigir paquete por subfase de rol — hoy no lo verifica); y las heredadas DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, ausencia de CI. Detalle, criterios y límites en [closure.md](epics/epic-007-reliable-cycle-operation/closure.md).
- **007-008-receipt-next-action** (2026-10-26, epic 007) — octava y última unidad del plan del epic, y la que cierra el defecto que 007-005 observó en uso real (`REC-NEXT-ACTION-STALE`): **el cierre de recibo deja de heredar la acción previa al despacho**. Todo cierre **nuevo** escribe la acción canónica `recibo recibido mecánicamente; no repetir despacho/recepción; revisar el resultado sin presumir aprobación`, con independencia de la acción anterior, incluida su ausencia o `null`. **Contrato:** `spec.md` (PC-01..PC-06 + AJ1–AJ4); PC-01 parametriza cuatro variantes de acción previa (re-despacho, otro texto válido, `null` y **clave ausente**); PC-02 compara la **decisión mecánica completa** de AJ4, declarada de forma independiente en el test. **Producto (único cambio):** el valor de `next_action` en `_closing_body` (`af03944`, **+3/−1**, sin tocar consumidores); se conservan `goal`, `authority`, decisiones previas, incertidumbres, referencias, `budget`, `changes`, `evidence`, `receipt_checkpoint` y `prev` con sus reglas de construcción, y no cambian identidad, reconocimiento del replay, `semantic_status` ni la forma de `status`. **Sin migración de historia:** los cierres antiguos conservan bytes y digests y **siguen mostrando la acción obsoleta** — límite declarado. **Evidencia:** RED `fbadfdc` (17 casos, **15 en rojo** por la acción heredada; los dos restantes protegen la no migración y los contextos no recibidos), GREEN `af03944` (**115 focales verdes**: 007-008 + 007-003/004/007), oráculos endurecidos en `45e1749` (snapshots, `no_op`, identidad del replay) y `20a1762` (PC-02 completa), AJ4 contractual en `458138d`. **Review: 2 rondas** — ronda 1 **sin bloqueantes** con 2 mejoras opcionales; ronda 2 con ambas **cerradas** y sin hallazgos pendientes. **Suite completa: 1721 passed, 5 skipped, 1 failed** (`test_006_001_t2_wait_recovery.py::TestPd7…`, **pasa aislado** → `SUITE-CONTAMINATION`, no regresión): **la suite no se declara verde**. **Desplegado `20a1762`** en HOME con respaldo previo. **Recorrido feliz desde reposo (evidencia para el epic):** `next-unit`/`at-rest` → `open-unit` → `prepare` → `begin` (seq 1) → `verify-begin` → despacho → `record` verificado → `receive` → `checkpoint-receipt`; segunda vuelta hasta cabeza **seq 4**. **Desviación declarada:** RED, GREEN y review se despacharon con el subagente nativo **sin paquete renderizado**, así que esas subfases **no tienen registro de continuidad** (evidencia = commits y tests). **Deuda:** el literal canónico es contrato (cambiarlo requiere unidad propia); cierres históricos con acción obsoleta; `SUITE-CONTAMINATION` y heredadas (`SUSP-*`, DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, sin CI). **Siguiente:** ninguna unidad — **el epic 007 cierra 8/8**.
- **007-005-serial-reception** (2026-10-26, epic 007) — séptima y última unidad del plan del epic: **recepción serial real**, la primera vez que un paquete atraviesa **entre proyectos** el recorrido completo con la versión adoptada `538ec57`, sin editar estado a mano y sin repetir efectos. La unidad **no añade comportamiento al producto**: su resultado es **evidencia reproducible y una declaración explícita de límites**. **Contrato:** `spec.md` (PC-01..PC-08 + AJ1–AJ4), aprobada bajo HITL delegada, con **PC-03 enmendada** (`amendment-pc03.md`). **Recorrido observado:** entrada (`continuity-reconcile`/`execution-active`, autoridad `active`, versión `COHERENT`) → `prepare` (architect/draft, scope vacío, contrato por fallback con diagnóstico) → `begin` **N=1, seq 16** con digest del antecedente y pregunta diferencial → `verify-begin` válido → despacho **real** verificado (`parent`/`moment`/`project`) con `delivery=staged`, `model_reported` del almacén y `model_configured` nulo con procedencia explícita (CDAD no elige modelo) → `receive --continuity-attempt 1` → recibo **VALID** con `semantic_status=pending` → `checkpoint-receipt` **seq 17** enlazado por `prev` al 16 con el digest del recibo → transición de entrega registrada → `status` final `execution-active → resume`; `reconcile` **`received`**, **`repeat_effect=false`**. **Enmienda PC-03 (sustitución, no dispensa):** «`verify-begin` inmediatamente antes del despacho» **no es observable** en despacho entre proyectos (verificación y transporte en sesiones distintas; el producto no captura el intervalo de reloj); se sustituye por **identidad y adyacencia lógica** (seq/`body_sha256` del `begin` = predecesor inmediato del cierre, sin checkpoint intermedio; cadena 16 → 17, `body_sha256 dedb50df…`). Conserva identidad y adyacencia y **elimina la garantía temporal**: **el requisito original de inmediatez no se cumple y se declara no observado**; no se repitió el recorrido para fabricar la captura. Autorizada por la autoridad delegada el 2026-10-26. **Desviación aceptada:** el tramo se despachó **dos veces** — el primero desde la raíz de CDAD fue **rechazado por identidad** (`blocked`/`none`/`null`, **sin registrar el intento**), comportamiento contratado (INV-2: la sesión debe ser raíz del proyecto autorizado), y su sesión ejecutó el mismo encargo read-only; el segundo produjo la recepción válida. **Sin duplicación de efectos**, con **dos ejecuciones del mismo encargo**: sólo la recepción aceptada acredita entrega, el informe rechazado no se usa como evidencia, el rechazo se declara **fallo observado** y la aceptación es **revocable** por el dueño. **Review: 4 rondas** (`<session>`, `<session>`, `<session>`, `<session>`): **NO APTO → NO APTO → 1 bloqueante → APTO**. **Evidencia:** `evidence/manifest.json` con **31 entradas** (rutas por alias, digest, cobertura por PC, límite por entrada) y verificación privada en el consumidor **31/31 entradas, 8/8 postcondiciones, 7 documentos sin filtraciones, PASS**; la **resolución alias→ruta** y las **identidades de sesión** quedan privadas. **Suite completa (gate de cierre): 1705 passed, 5 skipped, 0 failed.** **Producto:** ninguno — el envoltorio privado `deleg.sh` se **retiró del recorrido de aceptación** (prepara y lanza, no integra `begin`/`verify-begin`/consumo de `delivery`, no acredita recepción) y queda declarado lanzador parcial. **Deuda:** **`REC-NEXT-ACTION-STALE` (nueva, observada)** — el cuerpo del checkpoint de recepción conserva el `next_action` previo aunque ya referencia el recibo; `resume` y `reconcile` protegen contra repetir el efecto, pero un lector del cuerpo puede re-despachar (no se repara acá, requiere decisión y alcance propios); límites del expediente: fallos de runtime/timeout/cuota, reparación y retiro **no observados**; informe **no aprobado** (`semantic_status=pending`); `reconcile` declara «historia anterior conservada, no demostrable»; heredadas `SUITE-CONTAMINATION`, `SUSP-GUARD`/`SUSP-LOCK`/`SUSP-APPROVAL`/`SUSP-IDENTITY`, DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, sin CI. **Siguiente:** el **cierre del epic** (no queda feature en cola) — el epic queda **7/7 y ABIERTO**: el **recorrido feliz desde reposo** no está observado y el de fallo no es uso real.
- **007-004-termination-not-success** (2026-10-26, epic 007) — cuarta unidad del plan del epic: **terminar no es tener éxito**. El sobre de delegación incorpora el campo obligatorio **`delivery` — `none | staged | received`** con vocabulario y tabla de combinaciones **exhaustiva y cerrada**: válidas `completed+staged` (ruta nativa `record`) y `completed+received` (llegada externa), más `blocked`/`transport-error`/`timeout`/`cancelled`/`unknown` **+ `none` + `null`**; todo lo demás es inválido, en particular `completed+none`, una terminación no completada con `staged`/`received`, `none` con referencia no nula, `staged`/`received` sin referencia o de tipo incorrecto, vocabulario desconocido, descriptor presentado como recibo (y al revés) y **una combinación estructuralmente válida pero incompatible con la ruta**. **`delivery_ref` sigue siendo una sola referencia**: ni recibo, ni registro, ni almacén nuevos, y `delivery` describe el artefacto existente sin reemplazar su validación. **Productores:** `record` con payload → `completed+staged` (descriptor, bytes conservados, sin recibo), `record` sin payload → `unknown+none`, `record` con correlación contradictoria → `blocked+none` **sin registrar el intento rechazado ni preparar entrega**; el adaptador OpenCode concluido con recibo → `completed+received` y, si falta la ruta del recibo, **falla cerrado como `transport-error`** en vez de emitir `completed+none`; `cdad_delegate.py` **retransmite los seis campos** sin registrar, recibir ni preparar otra entrega (sus fallos propios son `timeout+none` y `transport-error+none`) y `dispatch` retransmite el sobre externo validado. **La ruta externa rechaza `completed+staged`** aunque sea válido para `record` (el módulo del runtime es dueño de la recepción). **Contradicciones (§4.4):** nunca se retransmiten, no se corrigen en silencio hacia un éxito, no producen registro/recepción/materialización, se diagnostican como `transport-error+none+null` conservando las **identidades utilizables**, y **no se reparan borrando la referencia**. **Compatibilidad histórica acotada:** la **ausencia** de `delivery` es la única condición que la activa; el contexto conocido —nunca el nombre del archivo ni el sufijo `RESULT.json`— decide la interpretación, y en la llegada externa la referencia sólo se acepta si **ES** el recibo durable de *este* encargo y el verificador canónico del productor lo acepta (`cdad_result.durable_receipt_path` + `validate_receipt` importados, **ADR-036**); sin contexto demostrable no se prueban rutas alternativas. **Consumo con dueños únicos:** `references/cli-delegation.md` posee forma, vocabularios, tabla, histórico y significado de `rc`; `references/re-entry.md` posee el procedimiento por ruta (`none` no avanza; `staged` ejecuta `receive` existente y luego valida el recibo; `received` sólo valida, **sin otra recepción ni vuelta a staging**), más las obligaciones de continuidad de 007-003 antes de efectos posteriores y el **gate decidido por separado**; `sources/roles/orchestrator.md` y los dos adaptadores **remiten y no copian la tabla** (el menor O1 era exactamente esa duplicación, retirada con ambos derivados regenerados byte a byte), y la llegada **FINAL TEXT sin sobre** conserva su ruta. **`rc` conservado:** `0` cuando se produjo un sobre (aun bloqueado, timeout o rechazo de protocolo), errores previos sin sobre con su `rc` no cero, el `rc` interno del adaptador no sustituye un sobre válido, sin `--strict-exit`. **Orientación (007-001) y continuidad (007-003) intactas**, con N explícito por `validate-receipt --close-continuity --continuity-attempt N`. **Review: 3 rondas** (sesión `<session>`, `openai/gpt-6.1-sol`) — ronda 1 **NO APTO con 3 bloqueantes + 1 menor**: **B1** la compatibilidad histórica anunciaba `received` con sólo `is_file()` (un archivo observable no acredita recibo ni vinculación), **B2** una contradicción histórica se normalizaba como no-entrega válida borrando la referencia, **B3** los 50 casos no acreditaban las postcondiciones (PC-04/05/06/07/10/11/13/14/16) y **O1** duplicación parcial del procedimiento de consumo en la fuente del orquestador; ronda 2 los tres de producto **cerrados** (validación y vinculación con el verificador del productor, rechazo de toda referencia no nula en la rama histórica, O1 retirado) y **B3 parcialmente pendiente** (PC-05 sólo ejercía `blocked`/`transport-error` y su aserción era `termination != completed`); ronda 3 **APTO, 0 bloqueantes**, con los seis escenarios del productor OpenCode exigiendo terminación **exacta** (`blocked` ×2, `transport-error`, `timeout`, `cancelled`, `unknown`) y sobre con `rc 0`, `delivery=none` y `delivery_ref=null`. **Primera aplicación real de 007-007:** la unidad se **suspendió** el `2026-10-26T02:18` para trabajar 007-006 y se **reanudó explícitamente** a las `13:16` conservando identidad, binding y digests, **sin re-despachar ni repetir recepción**; el tramo final del review-fix se cerró después. **Evidencia:** 18 funciones (una por PC, parametrizadas) en `tests/test_007_004_termination_not_success.py`; reviewer **50 passed** focal (+**17** U1b) en ronda 1, **83 passed** en ronda 2, **6 passed** en ronda 3; `OUTPUT_KEYS` agrega **sólo** `delivery` y la comparación por igualdad de conjuntos **no se debilitó** (`930d1ba`). **La suite completa se estaba ejecutando al escribir esta entry: el gate de cierre lo declara el orquestador** (el reviewer se abstuvo de certificarla en las tres rondas). **Deuda:** el **relay explícito `completed+received` no revalida el recibo** (la validación es del consumidor; sólo la normalización histórica valida y vincula) — límite declarado, no defecto; `none` ni el `transport-error` de protocolo prueban ausencia de efectos; **regresiones agrupadas de 007-001/003/007 no certificadas** (agotaron límites de 120/300 s sin resumen) → consolidación de la suite; **`SUITE-CONTAMINATION` (media)** sigue abierta y es el escenario que expone la corrida de cierre; `review_status` del state sigue **heredado de 005-014** y `current_stage` dice `discovery` (observación para el orquestador); **desplegado en HOME** (`538ec57`, 2026-10-26): `delivery` existe en la copia instalada y la adopción del envoltorio local es materia de 007-005; heredadas `SUSP-GUARD`, `SUSP-LOCK`, `SUSP-APPROVAL`, `SUSP-IDENTITY`, DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, sin CI. **Siguiente:** `007-005-serial-reception` (recepción real; requiere versión adoptada) y el **despliegue**; el epic queda **6/7**.
- **007-006-withdraw-and-republish** (2026-10-26, epic 007) — sexta unidad del plan del epic: dos bloqueos independientes dejan de resolverse por rodeo. **`register-transition --transition withdraw --packet P --note "motivo"`** retira el paquete **activo `prepared`** cuya ausencia de despacho y efectos es verificable: exige identidad coherente entre estado, request y ejecución y motivo no vacío; etiqueta canónica `stage: "packet-withdrawal"` y `resolution: "withdrawn"` implícita; el terminal **reutiliza `failed`** y la distinción semántica vive en la entrada (`withdraw`/`withdrawn`), nunca en un estado nuevo ni como fallo de ejecución; sólo cambian `active_packet.status`, la entrada de `stage_history` y `last_updated`, con el paquete, el request, el contexto y los demás archivos **byte a byte** y el siguiente `prepare` libre sin reemplazo. **Rechaza todo efecto positivo o inconcluso** nombrando fuente y causa (despacho registrado o de identidad no establecible, cualquier archivo de resultado aunque no haya recibo válido, materialización aunque el registro sea ilegible, disposición o su selección no verificable, paquete distinto/no activo/no `prepared`, continuidad no verificable, motivo vacío), consumiendo el criterio conservador del reanclaje en lugar de un detector propio —**inconcluso nunca se lee como ausente**— y nombrando el efecto más avanzado; **ningún flag de otra clase se ignora** (21 campos rechazados antes del lock); **idempotencia por motivo** (repetición idéntica = éxito sin escrituras; motivo distinto = conflicto rc 1). **Continuidad del retiro (AJ2):** un `checkpoint` enlazado por `prev` que conserva objetivo, decisiones, referencias, `changes` y **`evidence` con su clasificación y antecedentes**, agrega la decisión de retiro y un `next_action` «no despachar», y **no crea `begin`, recibo ni `receipt_checkpoint`**; cabeza de otro paquete conservada byte a byte, sin cabeza no se fabrica cadena, cabeza ilegible o no demostrable bloquea. **`republish-agents --project-root ROOT`** republica derivados y manifiesto desde la instalación resuelta reutilizando `_build_derived_payloads` (permisos, temporales aceptados, procedencia, manifiesto, detección de modificación local, retiro de nombres administrados obsoletos), **sin preparar paquete** y sin tocar estado, paquetes, política ni continuidad (I5), sin reescritura si los bytes coinciden, con rechazo explícito sin fuentes instaladas o sin contexto v2/política aceptada verificables, y conservando **literalmente** el `model:` instalado, ausencia incluida (I6). **DRIFT:** `compact-view-v1` conserva su forma y `packet-prepared → validate-packet` incluso con `begin` vigente y DRIFT; **sólo** cuando la única pata divergente es `project` ofrece `republish-agents` como resolución, y tras un retiro el paquete terminal no se propone para despacho (`execution-active → resume`). **Guarda por unidad (AJ1):** el paquete de una **suspendida** se rechaza con **rc 1** y diagnóstico que nombra paquete y unidad, resuelto por la unidad **propietaria** del paquete y no por la activa, de modo que una unidad activa distinta no queda bloqueada. **Publicación transaccional:** el retiro publica en **una** transacción cuerpo del checkpoint + cabeza + estado (`plan_write` **calcula y no publica**; rollback que restaura lo reemplazado y retira sólo lo creado, con recuperación de transacción interrumpida) y `republish-agents` rechaza destinos incompatibles antes de escribir temporales y restaura los ya reemplazados ante fallo: ni un rechazo ni un error dejan conjunto parcial. **Review: 2 rondas** (sesión `<session>`) — ronda 1 **NO APTO** con 3 bloqueantes (generación parcial en la republicación; checkpoint de retiro fuera del rollback con cuerpo huérfano y PC-13 sin test; la guarda AJ1 miraba la unidad activa y devolvía rc 2 perdiendo la clasificación) → **APTO** en la ronda 2, con los tres cerrados y sus reproducciones repetidas por el reviewer. Evidencia: 15 funciones parametrizadas → **61 casos** (56 en ronda 1), regresión **31 passed**, `validate-state` **VALID**; **suite completa en ejecución: el gate de cierre lo declara el orquestador** (el reviewer se abstuvo de certificarla). **Deuda:** la cobertura de PC-13 comprueba ausencia de cambios **antes** del primer reemplazo y no el rollback sobrevenido (declarado por el reviewer, cuyo comentario del test es inexacto); el rollback sobrevenido está revisado por inspección, no certificado empíricamente; **caso 105 no resuelto como «caso real»** (AJ4: fixture genérica, el proyecto externo no se inspeccionó); **desplegado en HOME** (`538ec57`, 2026-10-26) con respaldo previo; heredadas `SUSP-*` (incluida `SUSP-LOCK`), `SUITE-CONTAMINATION`, DT-8/F011, DT-9 y `scope_validation: unknown`. **Siguiente:** `007-004-termination-not-success` (reanudar explícitamente; con la unidad suspendida el retiro de su paquete es estado protegido) y luego `007-005-serial-reception`; el epic queda **5/7**.
- **007-007-suspend-resume-units** (2026-10-25, epic 007) — séptima unidad del plan del epic (alta aprobada por el dueño el 2026-10-25): **una unidad se suspende en borde seguro, se trabaja otra y la primera se reanuda explícitamente** sin perder estado, identidad ni trazabilidad y sin repetir efectos. Producto: `suspend-unit --feature ID --reason TEXT` y `resume-unit --feature ID` en `cdad_packet.py` (`--feature` obligatorio; rc 2 con diagnóstico para entrada, coherencia, vigencia, seguridad o lock); campo aditivo `suspended_units` (`unit_state` + `resume_checks` + motivo y fecha; ausente = `{}`, mal formado = incoherencia) conservando valor **y presencia/ausencia** del inventario específico (feature, etapa, subfase, postcondiciones, auditoría, review, paquete, ejecución) y sin tocar historia global, epic, autoridad, política, aprobador, versión ni metadatos; borde seguro que examina los intentos pendientes de la ejecución y no sólo `active_packet.status` (`prepared` sin efectos, `dispatched` rechazado, terminal resoluble, señales ilegibles/discordantes rechazadas; RED recibido es borde válido); reanudación sobre vista candidata **sin publicar** (identidad/binding, epic y autoridad vigentes, política y versión, digests de `resume_checks`, aprobación y contrato pineado, cadena de continuidad) sin opción de omisión; checkpoints de suspensión y reanudación enlazados por `prev`, sin `begin` nuevo, sin recibo y sin ejecución nueva (sin cabeza no se fabrica cadena); **A2**: `prepare`, `register-transition`, `dispatch`/`record`, `begin`/`checkpoint`/`checkpoint-receipt`/`reanchor` y `receive` (replay durable y `--late`, antes del retorno temprano) resuelven la unidad desde su propia identidad y rechazan, mientras las lecturas y la validación de recibos existentes siguen disponibles; **A4**: `compact-view-v1` suma `suspended_units` y, sin activa con suspendidas coherentes, `situation: "units-suspended"` + `verb: "select-unit"` (instrucción, no verbo de CLI) + `next.alternatives` (`resume-unit`/`open-unit` sólo si es elegible); publicación transaccional bajo el lock con rollback y recuperación, y repetición sin escrituras. Contrato `docs/specs/007-007-suspend-resume-units/spec.md` (PC-01..PC-17 → 10 postcondiciones normativas por A5, INV-1..INV-8) + ajustes A1–A5. Review **4 rondas → APTO CON AJUSTES** (cerrados B3 borde seguro, B5 checkpoints con intento/contexto/next_action, B4 pins antes de suspender y ausencias exactas, B2 parcial byte-identidad ante fallo de publicación, I1 diagnóstico sin traceback y alternativas sólo elegibles, más dos regresiones de la ronda 3: suspender unidad sin paquete y estado gestionado faltante). Evidencia: 16 casos en `tests/test_007_007_suspend_resume_units.py`; gate por superficie **947 passed**; suite completa **1582 passed / 38 failed, todos del RED de 007-004** (esperados). **Excepción de arranque acotada**: despachos nativos sin `begin`/`record` ni recibo (evidencia = spec + commits). **Deuda (decisión MVP, no bloqueante):** gestión/standalone eludible retirando el registro canónico (no es frontera de seguridad ni habilita despacho); escritores de continuidad fuera del lock del proyecto (preexistente); sin re-verificación de aprobación ante historial borrado; identidad suministrada por el llamador; **contaminación entre tests en corridas grandes** (`test_005_009_t2_opencode_adapter*`, `test_006_001_t1b_service_mode*`: pasan aislados, fallan con vecinos) → auditoría por capacidad e aislamiento de HOME/XDG; **sin desplegar en HOME** (la versión adoptada es `6b3da4e`), y el despliegue termina la excepción de arranque. **Siguiente:** `007-006-withdraw-and-republish` tras suspender realmente 007-004 y abrirla por el ciclo.
- **007-003-continuity-at-edges** (2026-10-24, epic 007) — la continuidad se exige en los bordes: `verify-begin` rechaza transporte sin cabeza `begin` vigente y cadena demostrable; `checkpoint-receipt` cierra recepción de forma idempotente en las tres entradas; `prev` aditivo en el cuerpo; `changes`/`evidence` con `vigente|invalidada`. Flag obligatorio sólo con continuidad (`provenance.continuity: absent` si no). Review NO APTO (3 BLOCKING) → APTO. 10 casos, suite 1537 passed. Siguiente: `007-004-termination-not-success`.
- **007-002-dispatch-recovery** (2026-10-24, epic 007) — segunda feature: `reconcile` reconoce `disposed` con `signals.disposition` siempre presente (referencia verificable por índice y clave) y precedencia intacta; `prepare --replace-packet` reemplaza un `failed` dispuesto sin exigir deriva, conservando encargo y trazabilidad. Verificador canónico único importado del productor (ADR-036). Review: NO APTO (2 BLOCKING: payloads no canónicos aceptados; estado no decodificable abortaba `reconcile`) → APTO. 18 casos, 105 passed. Desvío declarado: el GREEN no tuvo paquete registrado. Deuda: corrección de disposiciones en el mismo sentido, diagnósticos sin formato estable, sin despliegue en HOME. Siguiente: `007-003-continuity-at-edges`.
- **007-001-unambiguous-entry** (2026-10-23, epic 007) — primera feature de `epic-007-reliable-cycle-operation`: la vista compacta nombra la situación, la siguiente operación y la aprobación aplicable. Evolución aditiva (`entry`, `next.route`, `next.source`, `authority.approval` intactos). Contrato `spec.md` sha256 `55f9723f…` (PC-01..PC-14), aprobado bajo HITL delegada; incluye la enmienda `record.index`. Producto: `situation`, `next.operation` `{verb,script,procedure,source}`, `authority.approval_reference` con tablas ordenadas C1–C3/D1/S1–S6/A1–A4, mapa verbo→script con dueño único, confinamiento del request, read-only y límite 16 KiB. Review: NO APTO (3 BLOCKING) → NO APTO (residual `null`) → **APTO**; 202 passed focales. Cierra AC-7.2/.5/.7 del epic-006. Deuda: `reason`/`unknowns` sin redacción estable; `status` no es transacción; índice derivado de `object`; suite completa no consta; copia instalada sin la feature. Siguiente: `007-002-dispatch-recovery`.
- **epic-006-opencode-concurrency** (2026-10-22) — epic cerrado: 6/6 features e integración hecha; AC-7 pendiente del owner (`docs/epics/epic-006-opencode-concurrency/closure.md`).
- **006-004-active-decisions-table** (2026-10-22, epic 006) — sexta feature de
  `epic-006-opencode-concurrency`: **la tabla de decisiones vigentes del proyecto** y, con ella, la
  **distribución de la decisión que gobierna el trabajo siguiente**. Una decisión aprobada viaja
  **en el encargo** del rol al que gobierna (campo opcional `current_decisions`, declarado con
  `prepare --current-decision <JSON>` repetible; la sección `## Current decisions` se emite **sólo
  con filas** y sin ellas el render es **byte-idéntico** dentro de una misma revisión), y con ella
  el **principio de general antes que específico** (enmienda 005) encuentra su **casa única** en
  `skills/cdad-cycle/references/design-principles.md` y llega al **architect** (considerar
  alternativas generales y específicas y explicar el criterio) y al **reviewer** (evaluar
  consecuencias reales, con el límite de que la falta de una abstracción no es por sí sola un
  defecto) como **deber de rol**, sin re-enunciar el texto. **Contrato:** `spec.md` sha256
  `ee88d426…` (PD-1..PD-13, INV-1..INV-16, DEC-1..DEC-16, L-1..L-7, D-1..D-6) + `plan.md`,
  aprobados el 2026-10-20 por el orquestador bajo la **HITL delegada del epic** tras
  `plan-review-001..004` (B-1..B-4 cerrados). **Producto (rango `86cb942..a815f9b`: 67 commits, 65
  archivos, +14801/−13; de ellos 21 de producto, +435/−4, y `tests/` 7 archivos nuevos, +5301/−0;
  último commit de producto `fc1179b`):** U1 la fila declarada, su **forma cerrada de seis claves**
  y el **tope de 32 fail-closed** (la fila debe **nombrar al rol del paquete**; una fila `obsoleto`
  **no es admisible** en un paquete; `file` debe existir; `roles` en vocabulario cerrado) → U2 la
  sección aditiva del render, entre `## Contract` y el bloque de plan-task → U3 el principio: una
  casa y las dos obligaciones (fuente del rol + bloque estático + agentes regenerados) → U4 la tabla
  y su **upkeep del orquestador** (`stage-5-merge.md` §5.4, **sin** tocar el exit gate), la
  **regla general del CAS por digest base** y la reconciliación por **re-despacho**
  (`re-entry.md`) → U5 la **siembra** de este repo: «Decisiones vigentes» como **primer H2** de
  `docs/systemPatterns.md` con 26 filas (25 `vigente`, 1 `obsoleto`; 8 `Proposed` excluidos) y el
  **ADR-034** materializado con estado aprobado → U7 el **validador permanente de invariantes
  duraderas**, que **no nombra ningún ADR** ni fija ningún conteo (aprobar un ADR nuevo o reemplazar
  cualquiera **no obliga a tocar los tests**) → U6 **recorrido de aceptación real** (proyecto
  descartable, **sin despliegue a HOME**; E1..E7 y V-5 **cumplen**, incluida la **cadena del CAS**
  completa: rechazo por conflicto → re-despacho sobre la base nueva → materialización que conserva
  la fila del orquestador) → **B-1** la **plantilla nace sin decisiones** (fila de ejemplo fuera de
  la tabla, en prosa: un proyecto sin ADR ya no queda bloqueado). **Review formal: 2 bloqueantes /
  3 opcionales / 1 abstención** — **B-1** cerrado por RED/GREEN (`4d71ccc` → `fc1179b`);
  **B-2** resuelto por el **orquestador**, que auditó el diff (una línea) y adoptó la corrección
  bajo su propia autoridad (el upkeep de la tabla es suyo, ADR-003), sin reescribir historia ni
  cambiar el oráculo. **Gates:** `make validate` **Assert PASS: 182 / Assert FAIL: 1** (el único
  FAIL es **F011**, deriva ambiental de la copia instalada, **DT-8** preexistente); **suite de
  cierre: no ejecutada** (la corre una vez quien cierra, política declarada en el paquete).
  **Despliegue: NO hay despliegue en HOME**, por orden del owner (hay una sesión activa en
  OpenCode que no se debe tocar) ⇒ la copia instalada no contiene la feature. **Deuda:** **O-1**
  (la pertenencia a `docs/adr/` se comprueba sólo por prefijo), **O-2** (el ADR-034 conserva marcas
  residuales de borrador), **O-3** (falta el bloque U3 pedido en el validador bash; los tests
  Python sí cubren la fuente única), **W-U6-1** (fidelidad del scribe: el CAS protege la
  concurrencia, no la fidelidad ⇒ la salida es revisar el diff antes de aprobar), **W-U6-2**
  (**a verificar**: el adaptador re-despachó un paquete que ya tenía entrega completa y recibo
  durable; causa no investigada), **W-U6-3** (el adaptador entrega una sola parte `role-report`,
  cuya raíz permitida es la carpeta de la spec ⇒ materializar hacia el Memory Bank exige un
  descriptor propio del orquestador), `scope_validation: unknown` (deuda heredada de 006-005: el
  caso de B-2 es una instancia más) y la deuda declarada de la spec (**L-1** compatibilidad entre
  revisiones, **L-3** completitud de la tabla, **L-4** verificación del `reference`, **L-5** exit
  gate de stage 5, **L-6** esquema del request, **L-7** el producto no verifica la base del CAS).
  **Pendientes de cierre:** suite completa y redespliegue en HOME. **El epic NO se cierra: 6/6**
  features hechas ⇒ no queda ninguna feature en cola; el siguiente trabajo es el **cierre del
  epic**, previa la suite de cierre y el redespliegue.
- **006-006-spec-plan-review** (2026-10-20, epic 006) — quinta feature de
  `epic-006-opencode-concurrency`: la **revisión independiente de un borrador de especificación antes del RED**,
  como capacidad de primera clase del recorrido y no como rodeo. La forma del objeto se **declara** en el
  encargo (`contract.object_kind`); la revisión entra en el **gate 2→3** (supervisado, con
  `docs/specs/<feature>/plan-review.md`); el dictamen **nombra el objeto y su digest** y se materializa en la
  carpeta de la **feature activa**; y la **exención** del owner se registra en la misma entrada de aprobación y
  entra en la identidad **sólo cuando se declara**. **Contrato:** `spec.md` sha256 `4d029a11…` (PD-1..PD-16,
  INV-1..INV-13, D-1..D-15, V-1..V-8) + `plan.md` sha256 `1abe9e7b…`, aprobados el 2026-10-20 por el
  orquestador bajo la **HITL delegada del epic** (el owner la mantuvo ese día), tras `plan-review-001..004`
  (B-1..B-4 cerrados) y con la **errata B-5** aceptada en la aprobación. **Producto (rango `7f39e24..HEAD`:
  59 commits, 46 archivos, +11745/−61; de ellos 14 de producto, +499/−53, y `tests/` 6 archivos nuevos,
  +5030/−0; último commit de producto `de629b8`):** U1 el objeto declarado en el contrato (`--object-kind`,
  `--spec-path`, `--spec-version`; los checks del plan **sólo** sobre el documento de forma `plan`; por omisión
  la forma es `plan` ⇒ el comportamiento vigente no cambia) → U5 la exención registrada e **incluida en la
  identidad de la transición, pero sólo cuando se declara** (bloque `exemption` condicional ⇒ sin exención el
  payload es byte-idéntico al vigente y **las identidades históricas se conservan**, sin enmienda de 005-012
  PD-11, 005-014 PD-23 ni 006-005 PD-19(b); el **replay histórico** se distingue del **intento de sustituir la
  aprobación vigente**, que se rechaza explícitamente) → U2 la fuente canónica de «qué se revisa» (el substage
  generalizado al objeto de especificación, la regla de rol sin plan-centrismo) → U3 el recorrido principal
  (subfase y exit gate de la etapa 2, criterio en el gate 2→3, re-entry del dictamen, **política de
  compatibilidad** declarada) → U4 el rol y los agentes generados (el reviewer declara la etapa 2, el artefacto
  `plan-review.md` y la revisión de borrador) → U6 **recorrido de aceptación real** (proyecto descartable;
  E1..E7 **cumplen**: spec sin plan, spec+plan con los dos digests fijados, borrador de **otra** feature con el
  dictamen en la carpeta de la feature activa, re-review por digest, el dictamen que **no** aprueba, el juicio
  semántico que declara el bloqueante, y el caso de compatibilidad entre revisiones) → **W-1** el arreglo del
  recorrido: `prepare --replace-packet` **reemplaza un paquete de borrador preparado** y recalcula los digests
  desde los bytes actuales (la ruta del contrato aprobado queda byte a byte idéntica). **Review formal: apta
  para cierre, 0 bloqueantes / 2 opcionales** (O-1 la selección de vigencia de la errata B-5 **no** está
  automatizada ⇒ deuda; O-2 la evidencia de aceptación tras W-1 **aplicado** en la misma ronda). **Gates:**
  `make validate` **168 PASS / 1 FAIL = F011** (deriva ambiental de la copia instalada, **DT-8** preexistente);
  **suite de cierre: 1404 passed, 5 skipped** (la corrió quien cierra). **Desplegado** en HOME por orden del owner (script de despliegue de la feature; la evidencia de
  U6 declara la copia desplegada desde HEAD `a276531`, U1–U5): **redesplegado al cierre en `86cb942`** (incluye W-1, verificado con el CLI desplegado). **Deuda:** **O-1** (automatizar el
  selector de vigencia B/C: verificado por separado con las transiciones reales, sin defecto observado), **W-2**
  (el adaptador termina con rc=0 aunque el resultado sea `blocked`; observación), la **deuda declarada de la
  spec** (nombre `draft-plan`/`plan-review`/`plan_version`/`plan-tasks`; ADR-013 O-C; ambientación del dictamen;
  exención como acto de autoridad, no firma; compatibilidad entre revisiones; identidad de la retirada) y la
  **deuda heredada de 006-005 sin cambios** (U6-2, O-2, D-U65-4, D-U65-5, O-2/O-3 de sus reviews, el límite de
  transporte del paquete nativo, DT-8 y el flake DT-9). **El epic NO se cierra: 5/6** — queda
  **006-004-active-decisions-table** (enmienda 003 + 005 ⇒ ADR-034), en el orden del owner
  (**006-005 → 006-006 → 006-004**). **Siguiente:** `006-004-active-decisions-table`.
- **006-005-native-path-parity** (2026-10-20, epic 006) — cuarta feature de
  `epic-006-opencode-concurrency`: la **paridad del camino nativo**. El orquestador deja de reconstruir el
  protocolo a mano: una **entrada operativa** (`cdad_dispatch.py`, verbos `dispatch`/`record`/`capabilities`/
  `migrate`) con **vía externa y vía nativa**, **un solo registro I8 por despacho**, **kind de la parte derivado
  de rol+subfase en las dos vías**, **temporal del test-writer escribible de verdad** y **camino mecánico a
  `failed`**. **Contrato:** `spec.md` sha256 `3a824be3…` (PD-1..PD-26, INV-1..INV-16, D-1..D-17) + `plan.md`
  sha256 `21d6954e…`, aprobados el 2026-10-18 bajo la **HITL delegada del epic** (PD-19, runtime explícito y
  modelo/credencial fuera de `runtimes.json`: decisiones del owner). **Producto (24 archivos, +2769/−435;
  `tests/` 32 archivos, +16451/−209; rango `43986e2..HEAD`, 194 commits, 122 archivos +30663/−654; último commit
  de producto `88491b2`):** U1a config por runtime + barrido de `--exec-config` + paso de migración acotado +
  plantilla de `runtimes.json` (RED `5dbc854`→GREEN `4052939`); U1b entrada única y **registro único** (la
  interfaz deja de registrar y relaya) (RED `27b85a4`+2 testfix→`3af53f1`); U1c **el agente viaja en el paquete**
  (rol+`stack` en `REQUEST.json`, render byte-idéntico) (RED `eab7e2f`+testfix→`e958a0c`); U2 módulo de runtime
  (credencial inyectada al cliente, kind derivado, `--capabilities`/`--observe`, correlación por la evidencia de
  su vía, fallo cerrado) (RED `9a260c4`→`eb677a9`); U3 temporal **autorizado y escribible** por el agente
  derivado, con la precedencia de las barreras probada (RED `0b38f07`→`a7f1bea`); U5 la disposición deja el
  paquete activo en `failed`, idempotente (RED `43ee3a0`→`0a260ab`); U7 la **fila del scribe** admite
  `role-report` (materializado dentro de `docs/specs/<feature>/`, **Memory Bank rechazado** nombrando la raíz
  permitida) (RED `ba95af5`→`a2139c5`); U4 mandato con una sola entrada + borde de adopción + agentes
  regenerados (RED `3d23ad6`+testfix→`014bf2d`). **Aceptación real (U6, proyecto descartable, layout anidado,
  coordinador fuera de la raíz):** E1..E5 **cumplen** — la externa con sólo paquete y `--runtime` deja **un**
  registro (el del módulo) con `model_reported` del store y `materialize` rc=0 con bytes idénticos; el informe
  del scribe se materializa en la carpeta de la spec y se **rechaza** hacia el Memory Bank; la nativa verifica
  por (parent, moment) y por (parent, moment, project); el auxiliar se **escribe con la herramienta del rol** en
  las dos vías y su test pasa; E4 deja camino mecánico a `failed`; **V-11** `stack: odoo` de punta a punta
  (`cdad-test-writer-odoo` en el paquete y en el store) — con `scope_validation: unknown` en ambas vías
  (**U6-2**, deuda). **Enmiendas del recorrido:** U6-1 `capabilities` no pasaba la sección al módulo
  (`ed64092`→`caaab97`); U6-3 la llave proyecto con **ancestro no evaluable** (`f6054ce`→`e7c39a5`); U6-4
  momento en ms y **selección del candidato** (`8fe0d8c`→`b06bd2f`); **U6-5 registro write-ahead** del intento
  externo con **compleción única** (decisión con dos reviews; `a0d96b5`+testfix→`471db74`); U6-6 paridad de
  `model_reported` (`12c29a7`→`ef88817`); **U6-7 retirada de la palanca `write: ask`** del generador y **U6-7b**
  los derivados no la heredan (`8506674`→`028cd79`, `14c2b3c`+testfix→`58af287`); **U6-8 versión por observación,
  no por config** (`c6e61aa`→`cca7e5d`). **Review formal: 3 bloqueantes / 2 opcionales** (B-1 la barrera del rol
  prevalece sobre la clasificación; B-2 normalización común del momento y el modelo; B-3 las instrucciones
  pedían un FINAL TEXT que la entrada no devuelve) y **dos rondas de review-fix** (RED `056c0f1`→GREEN
  `3ca6597`, testfix A-1 `e99bc5a`; RED `5306a28`→GREEN `88491b2`) con **re-review** (B-1 y B-2 cerrados, B-3
  parcial, **B-4** nuevo: la llave expuesta sin declaración vuelve a `unknown`) y **re-review focal 2 sin bloqueantes**
  (B-3 y B-4 cerrados; O-3 nit). **Gates:** `make validate` **168 PASS / 1 FAIL = F011** (deriva ambiental de la
  copia instalada, **DT-8** preexistente); **suite completa NO ejecutada** (PD-21: la corre quien cierra) ⇒
  **gate de cierre pendiente**. **Desplegado en el entorno de instalación** por orden del owner el fix U6-7 +
  U6-7b + U6-8 (`b69bbac`, Verify PASS; los agentes instalados ya no llevan la clave `write`); **los review-fix
  son posteriores ⇒ redespliegue pendiente** (espera orden del owner). **Deuda:** **U6-2** (ningún productor de
  `observed_changes` ⇒ el control mecánico de alcance nunca corre), **O-2** (coordinador fuera de la raíz ⇒ copia
  global de los agentes ⇒ el camino nativo no escribe; límite declarado), **D-U65-4** (sin write-ahead nativo;
  salida procedimental), **D-U65-5** (recuperar del store la salida del huérfano como entrega tardía),
  **O-2 de la review** (dos implementaciones de la derivación del kind + fallback del scribe ya innecesario),
  **O-3 de la re-review 2** (nit: longitud y no identidad de bytes), y el **límite de transporte del paquete
  nativo** (la cabecera JSON de `PACKET.md` supera 2000 caracteres y la herramienta de lectura del runtime la
  trunca). **El epic NO se cierra: 4/6** — quedan **006-006-spec-plan-review** y **006-004-active-decisions-table**,
  en el orden del owner (**006-005 → 006-006 → 006-004**). **Siguiente:** `006-006-spec-plan-review`.

- **006-003-installer-single-profile-delegation-config** (2026-10-18, epic 006) — tercera feature de
  `epic-006-opencode-concurrency`. El instalador y el generador quedan **sin perfiles y sin mapa de modelos**;
  la delegación externa toma el modelo de un **único archivo de configuración**; el instalador **retira sus
  propios obsoletos**; y la credencial del servidor se carga de un archivo con permisos verificados. **Contrato:**
  `spec.md` sha256 `c25ebf0e…` (PD-1..PD-8, INV-1..INV-7, D1..D8; **§8 A-1..A-4** del orquestador y **§9 A-5** del
  dueño) + `plan.md` con **A-6**, aprobados el 2026-10-18 bajo la **HITL delegada del epic** (A-5 lo aprobó
  **<owner>**). **Producto (41 archivos, +1163/−860; rango `2b43516..HEAD`, 111 archivos +12653/−1771):** U1 generador
  sin `--profile` y `scripts/cdad-models.sh` **retirado**; U2 instalador sin perfiles (`--basic` y
  `CDAD_MODEL_PROFILE` deprecados sin efecto; los demás flags **rechazados** con diagnóstico); U3 textos instalables
  sin perfiles ni modelos; U4 `delegation.json` v1 por destino y rol como **única fuente** del modelo externo (la
  clave `model` de la exec-config se ignora con aviso) + archivos de config del usuario **fuera del manifiesto**
  (A-3); U6 credencial desde archivo con permisos verificados sobre el fd abierto y diagnóstico 401/403
  autosuficiente sin el valor; U7 **retiro de obsoletos propios** (intactos por sha256; los modificados se preservan
  como CONFLICT) con la cuenta del `Verify` derivada del staging (A-6); U8 aceptación end-to-end en raíz redirigida.
  **Gates RED→GREEN:** U1 `d5b2ae0`→`afcd14f` (testfix `bb674b4`); U2 `f2c3540`→`44f1561`; U3 `54c6ac6`→`2b1b597`;
  U4 `5b91387`→`df90b41`; U5' `0629ae0`(+`113c777`)→`0230156`; U6 `e2eba98`→`797b935`; U7 `3a04ad1`→GREEN detenido
  `ef78451`→testfix `12a859b`→`516149b` (A-6); U8 `1bc7645`. **A-5 (dueño, a mitad de camino):** se retira la
  verificación de familia (`cdad_model_family.py` **no se construyó**; el GREEN `-005` quedó abandonado sin cambios);
  se conservan la observación I8 y los demás invariantes anti-sesgo. **Review formal:** **0 bloqueantes / 7 opcionales
  / 3 abstenciones**; review-fix de O-1/O-2/O-4/O-5 (`c57fc79`→`ef8d2f8`, con `c57fc79` declarando que O-5 **no era
  reproducible**), **re-review focal 1 con 1 BLOQUEANTE (B-1)** que **refutó** esa afirmación (el TSV del manifiesto
  leído con `read` de bash colapsa columnas vacías y retiraba sin comparar sha) y se corrigió con **remedio
  estructural** (veredicto `unverifiable` + registros **NUL-framed**; `26667b5`→`738a380`), y **re-review focal 2 con
  0 bloqueantes** (OPT-2 a deuda). **Suite de cierre:** `pytest tests/` sobre `8638d06` → **1177 passed, 5 skipped,
  0 failed**; `make validate` 168 PASS / 1 FAIL (= F011, **DT-8** preexistente) y **169/0** sobre la instalación de
  aceptación. **Deuda:** **O-3** (precedencia de `XDG_CONFIG_HOME` del host frente a la raíz redirigida: **decisión
  del dueño**), **O-6** (XDG relativo), **OPT-2** (comentario de symlinks en `install.sh`), **DT-8**, y la evidencia
  para **006-005** (abandonar un paquete despachado **no lo libera**: ningún comando lo lleva a `failed`). Decisión
  registrada en **ADR-033** (reemplaza ADR-007 y la parte de perfiles de ADR-008). **El epic NO se cierra: 3/6** — quedan **006-005-native-path-parity**, **006-004-active-decisions-table** y **006-006-spec-plan-review** (enmienda 006, aprobada); **redespliegue en HOME ordenado por el dueño el 2026-10-18**. **Siguiente:** `006-005-native-path-parity`.
- **006-002-delegation-by-layer** (2026-10-18, epic 006) — segunda feature de
  `epic-006-opencode-concurrency` y corrección de la **regla de delegación**: el texto instalable tenía el
  **mismo mecanismo de runtime en cinco lugares** y un consumidor real leyó la skill como si **mandara** el
  adaptador CLI dentro de su propio runtime (1.145 turnos, 6 compactaciones, ninguna sesión hija). Aplica el
  **principio de capas del dueño** (`skills` metodología neutral; `agentes` comportamiento por runtime;
  `scripts` dependientes del SO; **adaptadores sólo para otro runtime o uno sin delegación propia**) y el de
  `plan.md` §9 (**los modelos los fija la configuración, nunca el orquestador ni los scripts**). **Contrato:**
  `spec.md` (PD-1..PD-11, INV-1..INV-8, D-1..D-7) + `plan.md` (A-1, A-2) aprobados el 2026-10-17 bajo la HITL
  delegada del epic, con **enmiendas 001/002 del dueño** sobre `/tmp` (002 reemplaza a 001: el límite era de
  su servidor, no de la metodología). **Producto (16 archivos, +255/−435):** sección
  `<!-- cdad-section:delegation -->` en `sources/agents/adapters/{opencode,claude-code}.md` compuesta por
  `scripts/cdad-generate.py` (que **pierde el bloque hardcodeado** del orden) y regenerada en los dos
  orquestadores; §4 neutral; retiro de las **dos referencias por runtime** (su detalle histórico queda **no
  instalable** en `docs/evidence/runtime-delegation/`, byte-idéntico salvo el encabezado declarado);
  `cli-delegation.md` como **sólo contrato del adaptador**; `SKILL.md` §2 sin modelos (**F001 reformulado**);
  equivalencia de transporte en `references/re-entry.md`; las **4 reglas de contexto** en
  `sources/roles/orchestrator.md` (la 4ª = **rutas estables del workspace**; **ningún texto instalable nombra
  `/tmp`**). **Gates RED→GREEN por unidad:** U1 `a2db8f8` (9 failed / 1 passed) → `51ab88d`; U2 `4e17dcc` →
  `8cf2d75`; U3 `2665d55` → `5ad04e2` (**testfix** `20bb835`: el selector de evidencia pasó de **416** a **2**
  copias, sin cambiar aserciones); U4 `3c828ad` → `8c05755`; U5 `1125c53` → `8d4b302`; U6 `edc58ae` →
  `900fa58`; **arreglo de regresiones de U1** `7d13a6d` (A2 ruta `<skill-dir>`; P1 el recibo no reestata los
  pasos); enmiendas sobre `/tmp` `b9d9455`→`4c068ea` y `300a05c`→`a3b54e6`. **Aceptación real (U8):**
  worktree aislado con los agentes de `make staging PROFILE=basic` en `.opencode/agents/` del proyecto
  (**HOME sin tocar**); el orquestador (deepseek) despachó al reviewer por **`task` nativo** — una sesión hija
  `cdad-reviewer` (familia glm) `succeeded`, **56 comandos bash, ninguno** con el adaptador o un `run` del
  CLI—, escenificó el texto final en `.cdad/inbox` y `receive` cerró **`pending`**; el paquete pasó al repo
  principal byte-idéntico (intento `at-006-002-u8-001`). **Review formal:** **1 bloqueante / 4 opcionales /
  4 abstenciones** (**B-1**: alias de modelo de runtime y nombre del gateway de despliegue en
  `sub-agent-strategies.md:51`, que **escapaba al oráculo declarado**), cerrado por review-fix
  (`5c85d68` RED → `a25fc20` GREEN, 1 línea) con **re-review: B-1 CERRADO, 0 bloqueantes, 1 opcional nuevo
  (NF-1)**. **Gate de cierre:** suite **1119 passed, 5 skipped**, sin fallas; `make validate` **161 PASS /
  1 FAIL** (F011 = **DT-8**, drift preexistente de la instalación de HOME); `make staging PROFILE=basic &&
  make agents` determinista. **Deuda:** O-1..O-4, **NF-1**, `sub-agent-strategies.md:49-50`, el **despacho
  erróneo detenido** (registro sin recibo del intento `at-006-002-u6b-red-001`), **DT-8**, y que el
  consumidor **todavía prescribe el adaptador en su handoff** (fuera de alcance; lo actualiza su dueño).
  **El epic NO se cierra (2/4).** **Siguiente:** `006-003-installer-single-profile-delegation-config`.
- **006-001-opencode-concurrency-reliability** (2026-10-17, epic 006) — primera feature de
  `epic-006-opencode-concurrency` y corrección del **modo de ejecución del adaptador OpenCode** ante la
  **contención medida** del store compartido (dos despachos reales del implementer terminaron `failed` con
  `LockTimeoutError`/`database is locked`, ≈89 s y ≈487 s). Cierra la **fila 1** del plan del epic:
  **selección de ejecución explícita** (`server` | `service` | `standalone`), **preflight** de servidor y de
  servicio, **procedencia por intento** dentro del esquema I8 sin cambiarlo, **espera proporcional** (cero
  lecturas del store mientras el cliente vive) y **recuperación que conserva la correlación y no re-despacha**.
  Contrato **spec v2** (PD-1..PD-14, `dac418b9…`) y **plan v2** (`2726744…`), aprobados el 2026-10-16 bajo la
  HITL delegada del epic; **enmienda 001** (modo `service` configurado) aprobada por el dueño, con **INV-2
  reescrita** e **INV-10 nueva** (con el servicio vivo ningún camino abre un `standalone` ni re-despacha solo)
  y **D-11 (A)** ratificada (del registro del servicio se proyecta **solo** la clave `version`, sin red ni
  contraseña, fallando cerrado). **Producto:** `cdad_delegate_opencode.py` (**+1333/−124**; 2138 líneas
  finales), `cli-delegation.md` (+170/−19) y `assets/opencode-exec-config.example.json` (**nuevo**).
  **Gates:** RED→GREEN por unidad —T1 `91f7e98` (14 failed / 4 passed) → `4bc8934`+`a96c2d8` (focal 18);
  T1b `7ccedb4` (16 failed / 0 passed) → `b949849` (focal 16, regresiones 54); T2 `8447443` (8 failed /
  4 passed) → `ddba831` (focal 12; 93 passed ×3); T3 `5e5828a` (oráculo sensible **por mutación**) →
  `d0a7963` (focal 2; `make validate` 155 PASS / 1 FAIL, F011 preexistente)—; **review formal 3 bloqueantes /
  5 opcionales / 3 abstenciones** (reviewer de familia glm, **distinta** a la del implementer): **B1** (piso
  del cliente **sin tope** en la banda de cota media: el adaptador podía morir después de la cota de la
  interfaz y perder la correlación), **B2** (el intento previo **fallaba abierto** con el store ocupado o
  ilegible: segundo worker vivo del mismo paquete) y **B3** (sin focal de la espera ni del preflight en modo
  servicio) — los tres **corregidos** en el review-fix (`17a7ca1` RED → `161c9ff` GREEN, +79/−14, `tests/`
  intacto, intento 3 tras **dos intentos muertos por caída del proveedor**), con **re-review 5 de 5 cerrados,
  0 bloqueantes y 1 opcional nuevo a deuda (O5-RF)**; **suite de cierre 1 failed / 1079 passed / 5 skipped**
  (la falla es una **instancia de DT-9**: margen de la cota de 2 s del fixture bajo carga; aislada **5/5
  verde** a ≈2,08 s). **Recorridos reales (PD-6):** contra el servicio vivo → **`blocked` en 1,3 s por el gate
  de versión** (2.0.22 vs cliente 2.0.27; sin fallback, sin tokens); con el servicio detenido →
  `require:false` **`completed` 33,9 s con fallback declarado** y `require:true` **`blocked` 1,1 s**; **la
  concurrencia real en `mode: server` contra el servidor único queda pendiente de una credencial del dueño** ⇒
  **PD-6 = BLOQUEO declarado** y **AC-7 pendiente del dueño**. **Desplegada en HOME el 2026-10-17** por orden
  del dueño con **perfil `basic`** (`install.sh --check` PASS, 391 grupos; el primer intento, con el staging
  por defecto, se corrigió con `make staging PROFILE=basic`); `install.sh` rc=1 por un **CONFLICT preservado**
  del agente reviewer del dueño y por **DT-8** (`__pycache__` en el staging); **el despliegue es anterior al
  review-fix ⇒ redespliegue pendiente de la orden del dueño**. **Deuda:** PD-6 (BLOQUEO), AC-7 (dueño),
  DT-3/DT-6/DT-7/DT-8/DT-9, los opcionales **O3–O5** de la review y **O5-RF** de la re-review, y **dos deudas
  del CLI**: `receive` finaliza el recibo con un `kind` que la tabla cerrada de `artifact-policy.json` rechaza
  (**dos veces** en esta feature) y **no hay vía CLI para fallar un paquete despachado** (la disposición solo
  admite `abandoned|superseded`). Decisión propuesta para registro en **ADR-031**. **El epic NO se cierra:**
  siguen en cola **006-002-delegation-by-layer**, **006-003-installer-single-profile-delegation-config** y
  **006-004-active-decisions-table** (las tres enmiendas al plan aprobadas por el dueño el 2026-10-17).
  **Siguiente:** `006-002-delegation-by-layer`, que se abre al cerrar 006-001.
- **epic-005-real-operation** (cerrado 2026-10-14, 14 features) — «Operación real y medición de
  contexto»: las **14 filas del plan en `done`** (005-001, 005-005, 005-006, 005-008, 005-009, 005-010,
  005-002, 005-003, 005-007, 005-004, 005-011, 005-013, 005-012, 005-014), cada una con su cierre en
  `docs/specs/005-*/closure.md`. Entregó: aprobación de contrato por rol y reemplazo de paquete;
  coherencia de adopción; arranque guiado con una instrucción breve; capacidades de rutas para un
  consumidor con tests anidados; delegación externa entre CLI (interfaz común + adaptador OpenCode
  real); medición de contexto opcional y read-only (**no enganchada en ningún gate**); orientación
  acotada por la vista `status`; planificación progresiva y `open-unit`; roles CDAD en Claude Code por
  el mecanismo nativo; entrada común por `status`; contrato de unidad como proyección generada; registro
  de transiciones con identidad por contenido y cierre que comprueba antes de aplicar; y replay de
  cierre como no-op. **Versión de referencia:** producto del repo `d3b9ccd`, instalación de HOME
  `29a4805` (`install.sh --check` PASS), con **cero diferencias de producto**
  (`git diff --name-only 29a4805..d3b9ccd` = solo `docs/epics/epic-005-real-operation/execution.md`);
  último commit de producto `a4028af`. **Criterios del epic:** 1 ✅; 2 ✅ en la parte verificable, con
  límites declarados (RD-a; D6 de 005-002; MIX-V6V7 de 003-007); 3 ✅ como las secciones citadas
  (005-003 §9; 005-007 §7; 005-011 AC-6/AC-7), sin documento consolidado aparte; 4 ✅ (suite de cierre
  del orquestador en worktree fijado al commit de cierre); **5 ❌ no ejecutado** (aceptación conjunta del
  consumidor, del dueño del consumidor). El cierre **no implica publicar** (historial nuevo). Ver
  [closure.md](epics/epic-005-real-operation/closure.md).

- **005-014-closure-replay** (2026-10-14, epic 005) — decimocuarta unidad de epic-005 y **unidad correctiva
  pequeña** sobre el uso previsto de 005-012. Cierra la **fila 14** del plan del epic: **repetir un cierre ya
  aplicado no falla ni sugiere abrir la unidad**. **Defecto medido:** con la feature cerrada `active_feature`
  es `null` (`cdad_packet.py:5460-5462`) y el guard de feature nula (`:5062-5065`, mensaje que sugiere
  `open-unit`) corre **antes** de la búsqueda idempotente por `transition_key` (PD-11, `:5310-5324`); el
  análogo ya declarado (`late-delivery`, `--feature` en `:5061`) fija la forma del arreglo. **Producto:**
  (T1) `cdad_packet.py` (+134/−13: `_resolve_closure_feature` con **tres fuentes** de resolución —`--feature`
  → `active_feature` → `state.execution.feature_id`—, `_transition_noop_message` y la rama `closure` con el
  no-op por identidad **antes** de PD-8/`--closure-path`/autoridad en la rama de feature cerrada, más
  PD-24/PD-25/PD-27); (T2) gate de aceptación. **Gates:** RED `8a969d3` (**4 rojos por aserción**, 0 por
  import/colección) → GREEN `a4028af` (**focal 4 passed**; cuatro módulos de 005-012 **47 passed**; `tests/`
  intacto); **contrato enmendado antes del GREEN** (**enmienda 001**, spec v2 sha256 `5c23caa2…`,
  re-aprobada): el RED expuso una **contradicción interna** del v1 (PD-22 sin la ejecución ligada ⇒ la orden
  verbatim no resolvía la feature y el no-op de PD-23 era inalcanzable); la v2 agrega la tercera fuente
  (PD-22), PD-27 (sin feature activa **nunca** se aplica un cierre) y PD-24 contra la feature resuelta, y suma
  E-6. **Aceptación T2 APROBADA:** AC-1/AC-3 (repetición idéntica → rc=0, no-op que nombra la entrada, state
  byte a byte igual, 1 entrada de cierre, `validate-state` rc=0 `VALID: idle`) y AC-2 (otro payload → rc=2
  `state incoherent`, nombra feature+`done`, sin `open-unit`, sin efectos), con el **CLI real** sobre proyecto
  descartable. **Review formal única:** **0 bloqueantes / 4 opcionales / 3 abstenciones** (reviewer de familia
  distinta; reprodujo focal, regresión y aceptación, y corrió 5 sondas adversariales propias fail-closed); los
  **4 opcionales** (O-1..O-4, Nit/FYI) **a deuda** por el criterio vigente 2026-10-12. **Suite de cierre una
  vez** en worktree aparte fijado a `2de9747`: **1028 passed / 4 skipped, sin fallos** (incluye los 4 focales
  nuevos); `make validate` **155 PASS / 1 FAIL** (F011 preexistente). **Deuda:** spec §6 **E-1..E-6** (E-1
  `gate` ignora `--feature` y E-2 replay tras cambio de feature activa, priorizadas; E-3; E-4; E-5; E-6
  cobertura declarada) + review O-1..O-4. Contrato: `spec.md` `5c23caa2…` (v2, enmienda 001). Decisión
  propuesta para registro en **ADR-030**. **El epic NO se cierra:** quedan el **gate de saneamiento antes de
  publicar** (dueño, worktree aparte) y el **despliegue** (decide el dueño); **14/14** unidades del epic, sin
  ninguna en cola.

- **005-012-transition-registration** (2026-10-14, epic 005) — decimotercera feature de epic-005. Cierra la **fila 12** del plan del epic: **una operación del CLI que registra la decisión explícita del orquestador sobre una transición** —recepción de una entrega, aprobación de un gate, avance de etapa, cierre de feature, entrega tardía y **disposición de un despacho sin recibo**—, **comprueba sus requisitos mecánicos** y la aplica **sin edición manual del state**, con **recibir que nunca aprueba**, **repetición que no duplica efectos** y **el juicio en el orquestador**. **Producto:** (T1) `cdad_packet.py` (+312: subcomando `register-transition` con el escritor único existente, forma aditiva del registro, marcador `evidence missing`, **digests derivados** por el CLI y la **identidad por contenido** con su payload canónico; clases `delivery` y `advance`); (T2) `cdad_packet.py` (+152/−4: clase `gate`, pin de contrato y plan verificado contra los bytes, **autoridad en tres casos** —delegación vigente / sin delegación / sin epic— sin bloquear al dueño); (T5) `cdad_packet.py` (+62/−2: **vigencia estructural** de la aprobación, `supersedes` en la entrada nueva y lector aditivo); (T3) `cdad_packet.py` (+269/−2: `closure` que **comprueba entregas requeridas y aprobación vigente ANTES de aplicar**, falla cerrado **nombrando** y ofrece las dos salidas; más la clase `disposition`, que registra sólo la traza y **no** fabrica un `completed`); (T4) `cdad_result.py` + `cdad_packet.py` (+130/−7: `receive --late` que **reusa** la máquina de recibos invirtiendo **sólo** la precondición de vigencia, y la clase `late-delivery`); (T6) `cdad_packet.py` (+72: `prepare --new-execution` rechaza el **contexto abierto y sin uso**, cerrando la deuda que 005-013 le dejó a esta unidad); (T7) `re-entry.md` paso 4 y `project-execution.md` (sección nueva contigua a las operativas §5-§8) **nombran la operación por referencia**, sin re-declarar ninguna regla. **Gates:** RED→GREEN por ficha (T1 15 rojos por aserción → **15 verdes**; T2 14 → **14**; T5 5 → **5**; T3 8 rojos → GREEN con **bloqueo declarado 7/8** —el rojo era el **fixture** del test, no el producto— → testfix que toca **sólo** la precondición (`016405f`) → **8 verdes**; T4 7 → **7**; T6 3 → **3**; T7 docs-only con comprobaciones observables), regresiones declaradas **56/33/42/20/25/42** verdes y `git diff -- tests/` **vacío** en cada GREEN; **review formal única 2 bloqueantes / 7 opcionales / 3 abstenciones** —**B1** (la autoridad de PD-6 no se aplicaba a `closure`: un cierre bajo delegación revocada o vencida prosperaba) **corregido ya** con RED primero (`724ca3c`), **B2** (la identidad **tragaba** invocaciones distintas como no-op rc=0 afirmativo) **corregido con enmienda del contrato** (draft-003: PD-10 con los insumos con efecto) + RED/GREEN (`64a32d3`), **B3** (la reaprobación tras una enmienda obligaba al registro manual, porque `--supersedes` sólo cita entradas con clave y las aprobaciones a mano son **keyless**) **corregido con enmienda del contrato** (draft-004: la vigencia la decide **el pin que nombra los bytes actuales**, el criterio que el cierre ya usaba) + RED/GREEN (`ffb7abd`); **O1..O4** corregidos en las enmiendas, **O5/O6/O7** a deuda (D-13..D-15)—; **T8 (gate de aceptación) APROBADO y repetido sobre el commit final**: AC-1..AC-4 con el **CLI real del repo** sobre **proyectos descartables en `<tmp>`** (AC-1: **8 invocaciones todas rc=0**, **7 entradas** de la operación, digests **derivados**, **cero** ediciones manuales del state; AC-2 entrega tardía sin reabrir ni aprobar; AC-3 no-op byte-idéntico / entrada nueva / excluyente rc=2; AC-4 rechazo que **nombra** + disposición que **destraba** el cierre); **suite de cierre una vez** en worktree fijado a **`6fd515d`**: **1024 passed / 4 skipped, sin fallos**; `make validate` **155 PASS / 1 FAIL** (F011 preexistente). **El dato de la unidad:** de las **30 entradas** de su tramo, **24 las registró la operación nueva** (20 `delivery` + 4 `gate`) y **6** fueron manuales con motivo declarado (el discovery, las cuatro aprobaciones `specification` y el RED de T1); la operación **no pudo** registrar la reaprobación de la enmienda B2 —respondió `state incoherent` nombrando `transition_key None`—, que es **el defecto B3 medido**, y la reaprobación de B3 se registró a mano porque **el arreglo todavía no estaba implementado** (declarada como **última por esa causa**). **Deuda:** `D-1..D-16` de la spec §7 (D-9 **retirada**; nuevas D-12..D-16) consolidada en `debt.md` con condición de cierre, más las abstenciones y opcionales de la review, el **commit del heartbeat externo** `da3612a` que escribió el state fuera del ciclo y **los dos digests escritos mal a mano y corregidos** (evidencia de por qué existe la unidad), y el **despliegue pendiente** de **005-013 y 005-012** (la operación no existe en la versión instalada). Contrato: `spec.md` `9e34750f…`; `plan.md` `9abfb894…`. Decisión propuesta para registro en **ADR-029**. **Siguiente:** ninguna unidad en cola (**13/13**); el epic **no se cierra** acá: quedan el **gate de saneamiento antes de publicar** (`execution.md:65-73`), el **despliegue** (dueño) y la decisión del dueño; el proyecto queda **en reposo**.

- **005-013-unit-contract** (2026-10-14, epic 005) — duodécima feature de epic-005. Cierra la **fila 13** del
  plan del epic: **el hash identifica el contrato que recibió el agente y deja de bloquear globalmente la
  planificación del proyecto.** El **contrato de una unidad** pasa a ser una **proyección GENERADA del plan**
  (objetivo/alcance/aceptación de la unidad + las secciones compartidas que le aplican + su aprobación y versión
  de origen), **publicada una vez** junto al paquete y **pineada por su digest**; el sha del plan queda como
  **procedencia**. La unidad se localiza **estructuralmente** (la única fila de una tabla del plan que contiene
  el id de la feature como token completo, con el encabezado de esa tabla) y, sin localización sin ambigüedad,
  hay **fallback declarado** al plan completo (`approved-epic-plan`), informado en el diagnóstico y en `status`.
  Las consecuencias por tipo de cambio: `current` (sin efecto) / `impact` (journal durable e **idempotente**;
  decide el orquestador) / `impeded` (**sólo** por autorización retirada, rc=2, con la salida nombrada). La
  **recepción y el resume** validan contra la proyección **registrada**, no contra el plan vivo. **Producto:**
  (T1) `cdad_packet.py` (+397/−15: localizador estructural, fallback, anclas por declaración del producto,
  publicación/pin, kind `approved-unit-contract`, `validate_request` con los dos pares) + `epic-plan-template.md`
  (+11: la declaración de anclas legible por máquina); (T2) `cdad_packet.py` (+430/−20: `validate-unit-contract`
  con línea base por parte, journal `.impact.json` idempotente, salida del impedimento y bloque `unit_contract`
  de `status` **de solo lectura**); (T3) `project-execution.md` (+21: la autoridad del architect nombra por
  referencia el contrato de unidad, su origen y la salida del impedimento, sin duplicar el mecanismo);
  (T4) gate de aceptación. **Gates:** RED→GREEN por ficha (T1 **14 RED por aserción + 1 control** → **15 verdes**,
  `9785423`/`021a491`; T2 **15 RED** → **15 verdes**, `c61db34`/`da3ced5`; T3 docs-only con comprobaciones
  observables, `b3cb88c`), **regresiones declaradas 77, 59 y 21 verdes** por ficha; **review formal única
  1 bloqueante / 5 opcionales / 1 abstención** — **B1** (`prepare` con `--out-dir` custom reescribía una
  proyección ya publicada y rompía el pin del paquete viejo, INV-3/PD-4; reproducido por el reviewer con la
  medición `2237d30d… → cec98be9…`) **corregido ya** como **escritura create-only** (`4bf688c` RED con 3 casos
  nuevos / `f41025f` GREEN, **focal T1 18 verdes**), **O1** (errata declarada en `t1-green.md`) corregido, y
  **O2..O5** a deuda; la **abstención** (AC-9/T4) se resolvió corriendo T4; **gate T4 APROBADO**: prueba decisiva
  con el **CLI real** sobre proyectos descartables en `<tmp>` en las **tres formas de plan** (este epic, la
  plantilla del producto y un fixture sintético anónimo con la celda como enlace), AC-1..AC-9 verificados en las
  tres (`current` al agregar una unidad independiente con `receive` rc=0; `impact` al cambio relevante; `impeded`
  sólo por autorización retirada con su salida); **suite de cierre una vez** en worktree fijado a **`7ab16ba`**:
  **960 passed / 4 skipped, sin fallos**; `make validate` **155 PASS / 1 FAIL** (F011 preexistente).
  **Deuda:** `review.md` O2..O5 (copia inerte de la declaración de anclas en cada plan; lectura del activo
  instalado, conservadora hoy; límite de bytes de la vista con el bloque `unit_contract`; `mtime` como
  aproximación de la fecha de publicación) + spec §8 D-1..D-3 (oráculos vigilados; reconciliación de un paquete
  `dispatched`, territorio de 005-012; juicio de «restricción de aplicación inmediata») + el **acotamiento de la
  fila 13 (b)** (cambiar una restricción da `impact` y lo decide el orquestador: el CLI no juzga la inmediatez sin
  una marca estructural) + **datos para 005-012** (la ejecución huérfana `exec-005-013-unit-contract-001`; los
  registros del state hechos con scripts del orquestador) + el **despliegue pendiente** (el comportamiento nuevo
  no existe en la versión instalada; O3 se resuelve con el despliegue). Contrato: `spec.md` `4369822e…`;
  `plan.md` `89d5d8cf…`. Decisión propuesta para registro en **ADR-028**. **Siguiente:** `005-012-transition-registration`,
  en orden `005-013 → 005-012` (ninguna abierta); el epic-005 sigue en `features-loop` (**12/13**).
- **005-011-common-entry** (2026-10-14, epic 005) — undécima feature de epic-005. Cierra la **fila 11** del plan
  del epic: **una sesión nueva entra al proceso por una ruta breve y COMÚN —la vista `status`— antes de leer el
  state o explorar**, en los dos runtimes; la vista **nombra la pata que diverge y su resolución verificada**; y
  con un paquete `prepared` nombra la **acción natural (despacharlo)**. **Sin documento nuevo y sin segunda
  copia:** la regla se **referencia** (`orientation.md` §1 + `project-start.md` §11). **Producto:** (T1) raíz
  relativa consistente en `cdad_packet.py` (cwd + `is_dir()`, como `cdad_result.py`; se retiran el rechazo
  especial de `status` y el diagnóstico **C4** de 005-003; se corrigen `orientation.md` §3 y
  `project-execution.md:49`; **los dos oráculos declarados** de PD-3 actualizados —uno reemplazado, el otro con
  el fixture de fallo corregido y su oráculo de captura conservado—); (T2) **entrada común por `status`** en el
  Step 1 de `skills/cdad-cycle/SKILL.md` y `skills/cdad-epic/SKILL.md`, `state-detection.md` a ampliación
  condicional con gatillo e `orientation.md` indexado; (T2b) la **misma entrada en el prompt del agente
  orquestador** (`sources/roles/orchestrator.md` + derivados regenerados con `make agents` idempotente;
  `resume` como paso siguiente, solo con ejecución activa, rama «start from rest» conservada); (T3) en la vista,
  la **pata que diverge leída** del chequeo con su resolución **solo** si es `project` (ausencia ≠
  incoherencia) y la ruta de `prepared` = **despacharlo** con `--replace-packet` condicional, sin cambiar
  `entry`. **Gates:** RED→GREEN por tarea (T1 `00dd36e`/`4ea82ea`/`53413b3`, T2 `13c68b9`, T2b `68044cb`,
  T3 `1c207d9`/`860a611`); **review formal única 0 bloqueantes / 5 opcionales / 2 abstenciones** (focales T1
  5/5 y T3 5/5, oráculos de 005-003 21 passed, guardas de texto 61 passed; los tres GREEN sin tocar `tests/`;
  falsificación del oráculo contra el CLI pre-fix en worktree), con **OP-1 y OP-2 corregidos antes del
  despliegue** (`362ce3a`; guardas 72 passed); **gate T4 APROBADO con AC-6 parcial declarado** — AC-7
  CUMPLIDO (`status` como primera acción; primer `Agent` de la llamada 23 a la **14**; salida previa de 105 mil
  a **54 mil car., −49 %**) y AC-6 CUMPLIDO EN PARTE Y DECLARADO ASÍ (skill en la llamada 1 y `status` en la
  **3** en vez de la 21; despacho de la llamada 71 a la **59, −17 %**; el state completo se lee en la llamada 2
  por costumbre, 53 mil car.), con la causa identificada (en OpenCode la entrada real es el prompt del agente,
  no la skill) y su corrección T2b; **suite de cierre una vez** en worktree fijado a **`8ec574d`**:
  **927 passed / 4 skipped, sin fallos**; `make validate` **155 PASS / 1 FAIL** (F011 preexistente).
  **Deuda:** `debt.md` OP-3..OP-5 + **RD-a** (agentes derivados viejos tras un despliegue) + **RD-b**
  (compactación del state), con condición de cierre; spec §8 D-1..D-3; F011 preexistente. Contrato: `spec.md`
  `a6d05d9d…` (con la enmienda 4). Decisión registrada en **ADR-027**. **Siguiente:** `005-013-unit-contract`,
  en orden `005-013 → 005-012` (ninguna abierta); el epic-005 sigue en `features-loop` (**11/13**).

- **005-004-claude-code-roles** (2026-10-13, epic 005) — décima feature de epic-005. Cierra la **fila 10** del
  plan del epic: **roles CDAD activos en Claude Code para este proyecto** por el **mecanismo nativo** (`Agent`
  con `subagent_type: cdad-<rol>`, subagentes `cdad-*` instalados) y **un ciclo corto real despachado desde una
  sesión nueva de Claude Code con la versión instalada al empezar**, con recepción CDAD (I8 `runtime: claude-code`
  → rol nativo → `receive` → `reconcile`). **Sin infraestructura nueva:** reusa paquete, I8, `receive`,
  `materialize`, `reconcile` y la vista compacta. **Producto (T1..T4 + focales):** (T1) la herramienta de despacho
  declarada pasa a ser la real (`Agent`) en el generador, el adaptador fuente y los derivados, con aserción nueva
  del validador del repo (`Task` queda solo del lado OpenCode); (T2) se corrige el enunciado falso del instalador
  (no hay `strip`: despliega los bytes staged sin transformarlos y la ausencia de `model:` bajo `basic` la produce
  el generador) y se declara la procedencia de modelo bajo `basic` con la exención **explícita** de
  reviewer≠implementer (por referencia a ADR-007); (T3) **pata Claude Code aditiva** del chequeo de versión
  (participa solo si la instalación CC es detectable; no altera los cuatro veredictos/`rc`; marca faltante =
  `unknown` con causa; cierra D-3 de 005-007 en su parte de comprobación); (T4) **mapa de hooks declarado una vez**
  en su dueño y consumidor corregido por referencia, con un focal que **ejecuta el guard** con cargas PreToolUse
  sintéticas (rol desconocido fail-open, roles sin hooks, paridad del frontmatter con `CC_GUARDS`).
  **Gates:** RED→GREEN por tarea (T1 `34703b6`/`cc6e5a5`, T2 `0964694`/`96786de`, T3 `4828c0c`/`b05c5c1`,
  T4 `0cdec77`/`65a0de9`); focales **29 passed** en la corrida del reviewer; **gate de T5 paso a APROBADO**
  (`t5-acceptance.md`: recorrido real, I8 `runtime: claude-code`, `Agent cdad-reviewer` sin fallback, recibo
  durable `semantic_status: pending` `VALID`, `reconcile: received`, transición del state por el escritor único) y
  **paso b BLOQUEADO** hasta el despliegue del dueño; **suite completa una vez** en worktree fijado a `c8ab21f`
  **915 passed / 2 failed / 4 skipped** —una **regresión real de T4** corregida en `5d6f667` y un error de perfil
  del lanzador—, verificación en `5d6f667` **55 passed** y `make validate` **155 PASS / 1 FAIL** (F011
  preexistente); el resto de la suite por equivalencia (`re-entry.md`). **Review formal única:** **0 bloqueantes /
  3 opcionales / 2 abstenciones** (reviewer de familia distinta a la del implementer); los 2 FAIL del validador
  son **preexistentes con delta 0** probados en un árbol pre-feature. **BLOQUEO declarado (dueño):** el paso b de
  PD-6 y los cuatro cruces reservados (confiar la carpeta del proyecto, copias/despliegue en HOME, emitir
  activación de proyecto CC, activar versiones en el repo real), **no ejecutados**; **cuatro desconocidos
  conservados `unknown` con causa** (PD-8). **Deuda:** `debt.md` RD-1..RD-6 + las fricciones F-3/F-5/F-7 de T5 +
  la deuda de proceso de `closure-suite.md`; preexistente F011 (D-6 de la spec). Contrato: `spec.md` `5e11f2ef…`;
  `plan.md` `953e4ba5…`. Decisión registrada en **ADR-026**. **Siguiente:** `005-011-common-entry`, en orden
  `005-011 → 005-013 → 005-012` (ninguna abierta); el epic-005 sigue en `features-loop` (10/13).

- **005-007-progressive-planning** (2026-10-13, epic 005) — novena feature de epic-005. Transforma un
  objetivo amplio en **el próximo trabajo ejecutable con contexto suficiente**: **planificación
  progresiva** (objetivo y dependencias completos; detalle solo de la próxima tanda) con un **marcador
  cerrado `detail`** (`"next"`/`"planned"`) cuya regla vive en un solo hogar
  (`references/stage-2-specification.md`) y su formato en `planning-contract-draft.md` §4.1 (por
  referencia); **reconciliación del validador** (`cdad_packet.py` `_check_plan_validation_plan`,
  fail-closed y checks mecánicos preservados); **`open-unit`** (subcomando nuevo que abre la primera
  `queued` sin editar el state a mano; ruta `next-unit` de `status`); **materialización legítima del
  informe del architect** (`cdad_result.py` + `artifact-policy.json` admiten el kind `role-report` de la
  interfaz); **detección de despacho por el medidor** (`cdad_context_meter.py` reconoce la invocación
  real de `cdad_delegate.py`, excluye menciones/ayuda); **plantillas** (spec desde el recorrido de uso
  sin «Line coverage ≥ X%»; `feature-plan-template.md` nuevo con ficha + `plan-tasks`); **tamaño de
  unidad por costo total** (cuatro condiciones cualitativas, sin números) y **vínculo reintentos↔unidad**
  en `re-entry.md`. **Gates:** RED→GREEN por unidad (T1..T7), **7 oráculos, 37 passed**; suite completa
  en worktree fijado a `a5cd0c8` **4 failed / 871 passed / 9 skipped / 6 errors** **idénticos al base
  `99e2f2e`**; `make validate` **141 PASS / 2 FAIL** (F011 preexistente). **Review formal única:**
  **2 blocking / 4 optional / 2 abstenciones** (reviewer de familia distinta); **B1** (la tarea `planned`
  sin `depends_on`) y **B2** (falso negativo del medidor ante prefijos de envoltura) **corregidos ya**
  (`282c70a`, `a86278e`); optional y abstenciones a deuda. **BLOQUEO declarado:** la medición de uso con
  la **versión desplegada** (PD-11/AC-7) es acción del dueño → no verde. **Incidente declarado:** el RED
  de review-fix agotó la cota sin entrega (sin efectos) y se reintentó. **Tres defectos de oráculo**
  (T2 fixture, T5 helper, bandera no nombrada) detectados por el gate; el implementer no commiteó GREEN
  no validado. Commits (rango `99e2f2e..92ddd06`): spec+plan `e1b792a`, T1 `7ff19c1`, T2 `09567cd`
  (testfix `7d683c9`), T3 `54eeed6`, T4 `512d913`, T5 `8ac41d6` (testfix `c8e766d`), T6 `594da73`,
  T7 `a59101d`, T8 `c328180`, review `98b3b6a`, review-fix `2cd13a6`/`a86278e`/`e3375e4`/`282c70a`.
  Contrato: `spec.md` `54877103…`; `plan.md` `1f636260…`. **Deuda:** `debt.md` D-1..D-8 (D-1 medición
  desplegada = BLOQUEO del dueño). **Siguiente:** `005-004-claude-code-roles`; el epic-005 sigue en
  `features-loop` (9/10).
- **005-003-orientation-reduction** (2026-10-12, epic 005) — octava feature de epic-005. Entrega
  **orientación acotada al primer despacho legítimo** sobre el proceso de delegación, con contexto
  chico y sin reconstruir preventivamente la historia ni el CLI. **Producto (5 + 5 de tests):**
  subcomando **read-only** `status` en `skills/cdad-cycle/scripts/cdad_packet.py` (`compact-view-v1`:
  proyección determinista del estado operativo, **sin** `stage_history`, límite **16.384 B con fallo
  cerrado** sin proyección parcial, `entry` como mapa explícito, asimetría de raíz relativa
  diagnosticada en la salida); referencia operativa `references/orientation.md`; asset canónico de
  **ejemplos ejecutables** `assets/orientation-examples.json`; `references/project-start.md` §11 (la
  vista primero, ampliar con motivo); bloque aditivo de **resumen del conjunto** (`set-summary-v1`)
  en `scripts/cdad_context_meter.py` + regla del documento multiplexado **R4** y cierre de **D11** en
  `references/context-meter.md`; inventario de capacidades efectivas `references/capabilities.md`;
  y el **contrato aplicable del encargo** (`packet-contract-v1`, T6: `--plan-task` aditivo, sección de
  validación derivada del bloque canónico `plan-tasks` del plan aprobado, referencias al contrato,
  política única de suite en `packets/common.md`, cierre con commit). Tests
  `tests/test_005_003_t{1,2,3,4,6}_*.py` (11/10/9/6/7) + corrección de D11-3 en
  `tests/test_005_002_t4_acceptance.py`. **Gates:** RED/GREEN por tarea (focales 43 passed en la
  corrida del reviewer); **gate de aceptación de la feature PARCIAL, con bloqueo declarado** —
  precondiciones **D11 y R4 cerradas en T3** (entregables de la feature), uso real observado sobre el
  proyecto real (vista `status` = **1.679 B**, claves declaradas, sin historial, `version=UNKNOWN`
  con causa, estado intacto), **pero la aceptación con una sesión real nueva (A1/A2/A6/A9) queda
  PENDIENTE del despliegue** (reservado al dueño, prohibido en el tramo); **suite completa: no
  corrida aún** (se corre una sola vez al cierre, por quien cierra). **Review formal única:** **0
  blocking / 6 optional / 7 abstenciones**, reviewer de **familia distinta** a la del implementer
  (sondas propias: límite que no crece con el historial; registro neutral byte-idéntico sin
  `--set-summary`; resumen con cobertura → `unknown` con causa). **Deuda:** F1 y F4 **corregidos**
  (reconciliación del plan a la spec; referencia hasheada); F2 **propuesto al dueño** (calificador de
  «trabajo pendiente» no implementable con las fuentes declaradas); F3/F4-bis/F5/F6/F7 **a deuda** con
  condición de cierre verificable. Commits (rango `009902b..HEAD`): T1 `2bdf314`/`2bc159a`, T2
  `350aa58`/`5e628de2`(testfix)/`1810370`, T3 `8b5673d`/`48d47f7`, T4 `afd7fd4`/`b6e567b`, T6
  `d805876`/`d45e627`. Contrato: `spec.md` `d630fdf9…`; fila 8 del plan del epic enmendada y aprobada
  (`b22bc687…`). **Siguiente:** `005-007-progressive-planning`, luego `005-004-claude-code-roles`;
  el epic-005 sigue en `features-loop` (8/10).

- **005-002-session-context-meter** (2026-10-11, epic 005) — séptima feature de epic-005. Entrega un
  **formato de medición neutral respecto del runtime y opcional para la metodología** (observado/
  estimado/desconocido) y su **primer adaptador**: un lector de **solo lectura** de las sesiones de
  OpenCode (tokens, lecturas, llamadas de herramienta y primer `resume`, por sesión y por rol).
  **Producto (4 archivos + 4 de tests):** adaptador canónico
  `skills/cdad-cycle/scripts/cdad_context_meter.py` (lector SQLite `?mode=ro`; detección de esquema
  por columnas/tabla requeridas; **fallo cerrado** con diagnóstico que nombra el faltante y sin
  números; hitos separados; corte con borde fijado; tres magnitudes; anotación de aplicación
  referenciada; privacidad), wrapper fino `scripts/cdad_context_meter.py`,
  `assets/context-meter.schema.json` (contrato `context-meter-v1`) y `references/context-meter.md`
  (procedimiento + **límite normativo de 16384 bytes**; **no enganchado en gates**); tests
  `tests/test_005_002_t{1,2,3,4}_*.py`. **Decisiones D1–D12** (registro neutral en asset+reference
  sin gate; adaptador canónico + wrapper; fallo cerrado por columnas; corte con borde fijado; hitos
  separados; tres magnitudes; desconocido ≠ cero; informe de aplicación referenciado; privacidad;
  RO/stdlib/JSON único/determinista; superficie de invocación mínima; claves requeridas y regla de
  cubos). **Review formal única:** **0 blocking · 10 optional · 0 abstenciones**, reviewer de familia
  distinta a la del implementer; los 10 hallazgos → `debt.md` (D1 = `time_relative: 0.0` fabricado).
  **Gates:** RED/GREEN por tarea (T1 7→7; T2 5→12; T3 5/2→19; T4 3/2→22+2 skip); **gate de
  integración real verde** (dos muestras + S-BOOT-04 sobre la base real en solo lectura; store
  intacto); **suite completa 787 passed / 4 skipped** (exit 0, 939,85 s) en un worktree fijado a
  `b1a8add`; `make validate` **142 PASS / 1 FAIL** (F011: drift de las copias instaladas en HOME —
  desviación declarada; resolverla exige **desplegar**, reservado al dueño). Commits (rango
  `7be52d4..HEAD`): `dc6b454`/`eac25ac` (T1), `c192c2d`/`b153cb3` (T2), `9cc1c40`/`fd58199` (T3),
  `2884f67` (T4 RED), `49d27ad` (corrección de tests: defecto detectado por el gate de integración),
  `1dc4e9c` (PD-14 en el reference), `c50d8f3` (cierre), `b1a8add` (review). Contrato: `spec.md`
  `a70f6d50…`; `plan.md` `d373fc4f…`. **Deuda:** los 10 opcionales (D1 primero) + V6/PD-14 (`unknown`
  con causa) + V3/V4/V11 abiertos o declarados; sin CI; sin despliegue ni push (del dueño).
  **Siguiente:** `005-003` (consume este instrumento), luego `005-007` y `005-004`; el epic-005 sigue
  en `features-loop`.

- **005-010-real-opencode-delegation** (2026-10-11, epic 005) — sexta feature de epic-005 y
  **continuación correctiva de 005-009**. El adaptador OpenCode de la delegación externa **completa
  un recorrido real**: contra el runtime instalado, 005-009 era inoperable (bloqueaba el despacho
  por exigir `mode: all`; esperaba una señal durable —un JSON— que solo escribía el binario falso
  del fixture; leía la base real como JSON y lanzaba `UnicodeDecodeError` no capturado; no usaba
  `--standalone`/`--session`/`--auto`). **Producto:** `cdad_delegate_opencode.py` **+477/−139**
  (lector del **store de sesiones SQLite en solo lectura** + correlación por `--session <id>`
  elegido; clasificación por `idle_outcome`; modo de carga por la versión instalada —`mode: subagent`
  es entry no interactiva— + identidad desde la fila durable; invocación con `--standalone`/`--server`/
  `--auto`; `PWD` del destino = raíz del proyecto; I8 con `model_reported`/`session` desde la fila
  durable). **Referencias:** `cli-delegation.md` (+51/−10) y `opencode-delegation.md` (+44/−17;
  tabla de modelos obsoleta → puntero a la única tabla). **Sin cambios:** la interfaz común
  `cdad_delegate.py`, `cdad-generate.py` y `sources/agents/adapters/opencode.md` (INV-2;
  `git diff` = 0 bytes). **Doble de test:** SQLite real chico con el esquema observado (reemplaza
  `sessions.json`) + variantes; migrada la fixture de 005-009. Tests nuevos
  `tests/test_005_010_t{1,2,3,4}_*.py` + `test_005_010_reviewfix.py`. **Decisiones D1–D10**
  (ver **ADR-023, enmienda 2026-10-11**): señal durable real (SQLite `mode=ro`) correlacionada por
  `--session`; fallo cerrado por esquema; `mode: subagent` es entry soportada y la barrera es la
  identidad desde la fila durable (sin fallback); invocación soportada; clasificación por
  `idle_outcome`; observación I8 desde la fila; doble fiel; integración opcional; aceptación PD-10
  en dos pasos; documentación sin valores del VPS. **Review formal única** OK: **1 BLOCKING** (R1:
  `TimeoutExpired` del destino → `transport-error` con hecho material falso; corregido a `timeout`)
  + 6 OPTIONAL; corregidos R1–R4, a deuda R5–R7. **Gate:** focales **19** (1 skip = T4 por diseño)
  + regresión 005-009 **15** (1 skip); suite completa de cierre del orquestador **763 passed / 2 skipped** en un worktree fijado a
  `3e556a8` con el staging por defecto (los commits posteriores solo tocan la prueba de integración,
  omitida por defecto); integración real habilitada **1 passed**; `make validate` **141 PASS / 2 FAIL**
  **preexistentes** (F011, A3), fuera del diff; sin CI. **Aceptación PD-9(a)/PD-10:** recorrido
  real Claude → `cdad_delegate.py` → OpenCode → `receive` → re-entry desde una **instalación
  aislada** de `3c9d3ee` sobre un proyecto temporal (`termination: completed`, recibo `pending`,
  `reconcile: received`, re-entry `VALID`; `evidence/pd10-acceptance.md`). Commits (base `06d0e98`):
  T1 `bfaa338`/`86fedb1`/`ae600eb`, T2 `846f079`/`e268726`/`e6479b5`, T3 `9c467d6`/`15d9f14`,
  T4 `8b4b518`, PWD `fff8b04`/`3c9d3ee`, aceptación `ea4b915`, review `707456e`, review-fix
  `b783044`/`3e556a8`, T4 testfix `890ece2`/`bc056d7`, registro de la integración `49229be`. Contrato: `spec.md`
  `baf195a3…891b`; `plan.md` `4a0d5b2a…9e72`. **Deuda:** R5–R7 (memoria no acotada con `fetchall`;
  numeración del docstring; encoding del URI SQLite) y **paso b de PD-9/PD-10** (confirmación desde
  la instalación global tras el despliegue del dueño). **Siguiente:** `005-002-session-context-meter`
  (pausada, discovery intacto; subetapa `draft`) — **antes de preparar su paquete, registrar la
  aprobación de la versión actual del plan del epic** (pin `996dd7e0…` ≠ `fbb0770b…`); luego
  `005-003`, `005-007` y `005-004`.

- **005-009-cli-delegation** (2026-10-11, epic 005) — quinta feature de epic-005. Un agente
  autorizado puede **encargar un paquete CDAD ya preparado a una sesión de rol en OTRO CLI** y
  recibir su entrega por el flujo CDAD existente, con proyecto, rol, configuración, entrega y
  re-entry verificables. **Producto:** interfaz común `skills/cdad-cycle/scripts/cdad_delegate.py`
  (+298) con **un adaptador por destino** resuelto por convención de módulo (`cdad_delegate_<id>.py`;
  agregar un destino **no** edita la interfaz) + primer adaptador `cdad_delegate_opencode.py` (+589)
  + wrapper `scripts/cdad_delegate.py` (+11) + referencia `references/cli-delegation.md` (+142);
  **reutiliza** `prepare`/I8/ledger/`receive`/`reconcile` y **no crea otro state**. Reconciliación
  del SPAWN GUARD (`SKILL.md`, `sources/roles/orchestrator.md`, `references/claude-code-delegation.md`
  y los 2 orquestadores generados). **Decisiones D1–D10** (ver ADR-023): adaptador por convención;
  reutilizar sin otro state; I8 con configurado/observado/`unknown`; **entrega ≠ gate**; fail-closed
  del modo de carga sin fallback genérico; espera sobre señal durable; configuración portable sin
  valores del VPS; reconciliación del SPAWN GUARD; recorrido real como gate de integración; frontera
  explícita. **Review formal única** OK (0 bloqueantes; 5 opcionales a deuda). **Gate:** focales
  **33 passed / 1 skipped** (skip = PD-10 declarado); suite completa **734 passed / 1 skipped**;
  `make validate` **141 PASS / 2 FAIL** (F011 —**cerrada por el despliegue**— y A3, preexistentes);
  sin CI. Commits (base `9f11b4f`): `1d5c946`, `896637b`, `b483c05`, `6fc958d`/`8f6b812`,
  `d413c0c`/`15c8dab`, `29c8480`; review `1a111ab`/`6f4d5db`; despliegue `a47ed17`. Evidencia:
  `spec.md`/`plan.md`, `discovery.md`, `review.md`, `closure.md`, `tests/test_005_009_t{1,2,3,4}_*.py`.
  **Despliegue:** sucesora `6f4d5db` (perfil `basic`, tres bases; 0 conflictos; 11/11 agentes;
  COHERENT). **Deuda:** 5 opcionales (cota de espera ausente; A3 por prosa del fixture; presupuesto
  ≤ reserva; «no polling loop» vs sondeo acotado; `--packet-id` sin validar en el adaptador);
  `install.sh --check` sensible a `__pycache__`. **Siguiente:** `005-002-session-context-meter`
  (pausada, discovery intacto; subetapa `draft`), luego `005-003`, `005-007` y `005-004`.
- **005-008-project-path-capabilities** (2026-10-10, epic 005) — cuarta feature de epic-005. Alinea las
  **capacidades mediadas por ruta** de los agentes con el **clasificador único** para un proyecto con
  **tests anidados dentro de la implementación** (caso real: Perl/Webmin, implementación
  `webmin-module/module/` y tests en `webmin-module/module/t/`). **Producto:**
  `skills/cdad-cycle/scripts/cdad_packet.py` **+19/−2** (3 hunks): (D1) `_test_patterns` incluye
  `test_files`; (D2) la rama `read` del test-writer reabre el **árbol de tests declarado** después del
  deny de implementación y **antes** de `private` (findLast); (PD-10b) `_validate_policy_document`
  **nombra** el campo extra/faltante conservando el fail-closed. **Sin cambios** en el clasificador, el
  guard CC, el esquema del manifiesto ni la publicación atómica. **Decisiones D1–D7** (fuente única de
  patrones; orden deny→allow→private; sin convenciones globales `**/t/**`/`**/*.t`; comandos del proyecto
  en su lugar canónico, nunca en la política; aceptación por comportamiento observable + recorrido
  instalado; T1 único cambio de producto; frontera explícita). **Review formal única** PASS (0
  bloqueantes; O-1/O-2/O-3 a deuda). **Gate:** suite completa **700 passed / 1 failed preexistente**,
  focales **16/16**, `make validate` **141 PASS / 2 FAIL F011 preexistentes**; sin CI. Commits: T1 RED
  `17d5f9c`, T1 GREEN `17e6184`, T2 RED `aff3a20`, T2 GREEN `8500bf4`, T3 `54fb376`, review `7928650`.
  Evidencia: `spec.md`/`plan.md`, `discovery.md`, `review.md`, `closure.md`,
  `tests/test_005_008_t{1,2,3}_*.py`. **Deuda:** O-1 (VERIFY 1/3/5/6 del dueño y aceptación conjunta con
  005-009), O-2 (errata de superficie de T2), O-3 (`build/staging` local en rojo); F011/A3 preexistentes.
  **Siguiente:** `005-009-cli-delegation` (orden 5; depende de 005-008 para la aceptación conjunta del
  consumidor).
- **005-006-guided-project-start** (2026-10-10, epic 005) — tercera feature de epic-005. Cerrada el 2026-10-10 (ciclo técnico completo; desplegada por instrucción del dueño; la corrida R2 de sesión nueva queda como verificación del dueño).
  Cierra la fricción del arranque: **una instrucción breve basta para una primera
  delegación útil**. Entrega: **procedimiento corto de arranque**
  (`skills/cdad-cycle/references/project-start.md`, referencia nueva) + **entrada
  *boot-at-rest* en el intake** (`sources/roles/orchestrator.md`; agentes regenerados
  byte-parity), cableado con el **CLI instalado** (`$CDAD_INSTALL_ROOT/…`), **dueño
  canónico** del reconocimiento por objeto (PD-13) y **responsable de sincronizar
  `epic_features`** = coordinador de epic (PD-12; escritor único del state = orquestador).
  `README.md` gana una sección corta de arranque guiado. **Sin código de producto nuevo:**
  `cdad_packet.py`/`prepare` **no** cambian (lock de T3). Tareas T1–T5 + review-fix **F1**
  (`SKILL.md:278` → ruta del CLI instalado). **Review formal única**
  `approved-with-conditions` (0 bloqueantes; F2/F3/F5 a deuda; **F4 = condiciones de cierre
  del dueño**). **Gate:** suite completa **680 passed / 0 failed**, focales 31,
  `make validate` **141 PASS / 2 FAIL F011 preexistentes**; sin CI. **Condición abierta
  (dueño):** activación de la versión → `install.sh --check` rc=0, y corrida **R2 real** →
  cierra **VERIFY 5** (PD-16). Commits de producto: T1 `421ddf2`, T2 `4d96905`, T3 `8dd8c09`,
  T4 `fe8d742`, F1 `19d561e`; tests `0c7d951`/`91eaaaf`/`b2740a0`/`485503f`/`3c4b2be`/
  `2b69074`/`934527f`. Evidencia: `spec.md`/`plan.md`, `discovery.md`, `review.md`,
  `tests/test_005_006_t{1..5}_*.py`. **Deuda:** F2/F3/F5; F011/A3 preexistentes.
  **Siguiente:** `005-002-session-context-meter` (por prioridad; depende de la activación de
  la versión nueva, decisión del dueño).
- **005-005-adoption-coherence** (2026-10-09, epic 005) — segunda feature de epic-005,
  continuación correctiva de 005-001. Cierra tres incoherencias y deja verificable la
  procedencia de la instalación. **T1:** el reemplazo (`--replace-packet`) valida el
  **encargo resultante completo** (conservado + corregido) con diagnóstico
  campo/motivo/opción; un `input` conservado inexistente → `rc=2` sin efectos; el
  **camino normal no suma restricciones** (PD-5/INV-4, test focal). **T2:** una sola
  **política de evidencia** (dueño canónico `stage-3-tdd.md` §«Test evidence policy»:
  regresión proporcional; suite completa al cierre; reutilización equivalente con dueño
  en `re-entry.md`; la metodología define la evidencia y **el proyecto declara los
  comandos**), consumidores que remiten sin copiar (13 archivos); **PD-17 de 005-001
  enmendada** con fecha. **T3:** procedencia de la instalación (**variable > registro de
  activación > global**; contradicción **diagnosticada** nombrando `.cdad/activation.json`
  y las versiones; `source_version` en el manifiesto); `review.md` de 005-001 normalizada
  (PD-27→PD-20) y rutas personales fuera del epic-005 (originales en `.cdad/local/`).
  **T4 (cierre):** el instalador declara su versión (`version.txt` en la raíz +
  `source_version` en el manifiesto) y **test de integración en raíz aislada**
  (`prepare` → `--replace-packet` → despacho con el CLI instalado, sin HOME). **Review
  formal única:** `changes-approved` sin bloqueantes (5 opcionales O1..O5; 5
  abstenciones). **Gate:** suite completa **649 passed**, focales/regresiones OK,
  `make validate` **141 PASS / 2 FAIL F011 preexistentes**; sin CI. Commits: T1 `65e887f`,
  T2 `4b990bb`, T3a `6f7363c`, T3b `b4ce4d9`/`1f1cc63`, T4 `9e5215f`; tests `dc66cb2`,
  `3d9e854`, `fd1aaa3`, `012ccac`, `eda293c`. Evidencia: `spec.md`/`plan.md`,
  `discovery.md`, `review.md`, `dispatch-ledger.md`. **Deuda:** O1..O5 y el VERIFY D7
  abierto. **Siguiente:** 005-002 (depende de la adopción de esta versión, decisión del
  dueño).

- **005-001-idle-and-v7-bootstrap** (2026-10-09, epic 005) — primera feature de epic-005.
  Corrige la **circularidad I2** del arranque: el CLI deja de tratar la spec como
  precondición para producir la spec. Entregado: (b) **aprobación de contrato por rol** —
  el **architect** se habilita con la aprobación del **plan del epic** (`epic_history`
  `stage: "epic-plan"`, sin pin, D2); **test-writer/implementer/reviewer** exigen la
  aprobación de la **spec concreta** pineada por `contract_path` + `contract_sha256` (D3);
  (c) **reemplazo** de un paquete preparado y no despachado cuyo contrato cambió
  (`--replace-packet --reason`; obsolescencia verificable PD-8; un `dispatched` sigue
  exigiendo reconciliación; conserva el anterior byte a byte y deja `.superseded.json`);
  (d) **marcadores distinguibles** `approval pending`/`packet obsolete`/`state incoherent`
  con la acción siguiente; (e) `validate-state` acepta el **reposo legítimo** (`VALID: idle`)
  y rechaza el incoherente. **Enmienda T-CORR** (2026-10-09, instruida por el dueño): C1 el
  pin **nombra** el contrato (PD-18/INV-8); C2 el reemplazo **conserva y corrige** el encargo
  (PD-19..PD-24/INV-7: opciones `--input/--read-scope/--write-scope/--invariant/`
  `--expected-output/--evidence`, centinela `-`, pisos obligatorios del rol, mismas
  validaciones, argv mezclado, traza `conserved_fields`/`changed_fields`). **Tareas:** T1–T4
  + T-CORR. **Prueba decisiva PD-17** verde end-to-end. **Review formal única**
  (`review.md`, `changes-required`): 1 bloqueante **B1** (la sección «Reemplazo» de
  `project-execution.md`, declarada por el plan, nunca escrita) **cerrado** con `9468027`
  (+75/−1) y su familia `1faef04` (índice de `SKILL.md`); 6 opcionales B2..B7 a `debt.md`.
  **Gate de cierre:** suite completa **629 passed** (3 segmentos), focales 30 passed,
  `make validate` **141 PASS / 2 FAIL F011 preexistentes**; sin CI. **Versión:** v7
  `ce09ed0`; el primer `prepare` del epic publicó los agentes de proyecto v7 (11/11 hashes).
  Commits: T1 `c885f02`, T2 `0e77e49`, T3 `11e1454`, T-CORR `bfe8edb`, T4 `70df141`; tests
  `e49a1ce`/`7941007`/`66b880a`/`d7355b7`/`3b5c5ec`/`bd65cd6`/`ec8bd48`; spec/plan `71520dd`.
  Evidencia: `spec.md`/`plan.md`, `review.md`, `debt.md`, `dispatch-ledger.md`,
  `handoff-architect-001.md`. **Deuda:** B3 (media, **decisión del dueño**: la raíz v7 viva
  quedó fuera de sync para `cdad_packet.py`) y B2/B4..B7. **Siguiente:** 005-002.

- **epic-003-context-efficiency** (cerrado 2026-10-08) — como **fase de infraestructura del MVP**
  con enmienda (criterio 2 reemplazado por modelos por rol; 5 y 6 con límites declarados).
  Aprobado por el dueño el 2026-10-08; la enmienda se actualizó después con los resultados de
  003-007. Siete features cerradas. Suite de cierre 599 passed en `350a93c`. Ver
  [closure.md](epics/epic-003-context-efficiency/closure.md) y
  [closure-amendment-draft.md](epics/epic-003-context-efficiency/closure-amendment-draft.md).
- **003-007-living-continuity** (2026-10-08, epic 003) — continuidad que **tolera
  documentos vivos**: dos clases de referencia **declaradas por el escritor** (nunca por
  ruta) — `contract` (spec/plan aprobados, `docs/cdad-policy.json`, state con proyección de
  autoridad, aprobaciones) que **bloquea** (`rc≠0`), y `living` (ledgers, `debt.md`, Memory
  Bank, adoption/continuity ledgers, borradores de cierre/enmienda) que solo **informa**
  (`state: changed|missing`, `current_sha256`) y **no** bloquea. Resuelve **T4-REF** y
  **T4-CKPT** (checkpoint de límite con la clave del head → **append** `seq+1`, no
  split-brain; `record` en el body; `begin` divergente sigue cerrado). `fields` proyecta la
  autoridad del state (fallo cerrado al escribir sobre no-JSON o proyección vacía); legado
  pre-003-007 por **comparación** (`legacy: true`, no bloquea). Reconciliación de la regla de
  encargo (unidad despachable) y clases del "Continuity wiring" en `sources/roles/orchestrator.md`
  (agentes regenerados). **Uso real (T3, P9):** v6 bloqueaba por vivos, v7 reanuda los stores
  de 003-004/006/007; bloqueos `contract`/autoridad verificados en copia; rotación real sin
  escrituras. **Sonda 2:** un orquestador regenerado invoca `resume`/`reconcile` sin que se le
  nombren (18 lecturas de orientación antes de `resume`; sin escrituras). **Gate de cierre:**
  66 passed + validadores 141/2 (F011+A3 preexistentes); suite **599 passed** en `1f5fdac`.
  Commits: `b1e56e9` (T1), `f466ed9` (T2), `1f5fdac` (T4), `42f9904` (review-fix F-1),
  `ce09ed0` (cierre T4). **Versión:** la nueva se instaló en raíz aislada y se invocó por
  ruta explícita; **el repo sigue en v6 (`abcd4d3`), la activación de la v7 es decisión del
  dueño.** Evidencia: `spec.md`/`plan.md`, `dispatch-ledger.md`, `continuity-ledger.md`,
  `debt.md`, `evidence/t3/`, `evidence/discovery-probe-2.md`. Deuda: ver "Queued".
- **003-006-runtime-adoption** (2026-10-08, epic 003) — cablea, activa y comprueba las
  herramientas del epic: enlaza la continuidad en `skills/cdad-cycle/SKILL.md`; entrega el
  generador de activación **por proyecto** `scripts/cdad-activate.py`
  (+ `references/runtime-adoption.md` + `.gitignore`) — determinista, no-clobber y con
  contención de ruta (`realpath` estricto bajo `project_root`), **nunca escribe las
  configuraciones del HOME real**; adopta `receive` en el flujo de despacho (staging →
  `receive` → receipt → transición única de state; `receive` no aprueba, single-writer =
  orquestador) y `begin`/`checkpoint`/`reconcile`/`resume` en el ciclo (`trigger` advisory,
  `classify` fuera). Re-adopción **v5** (`d958672`, cierre T1–T3) y **v6** (`abcd4d3`,
  +RU-1/RU-2), con verificación de consumidor; **v6 instalada pero con activación pendiente
  del dueño** (el clasificador de permisos la denegó). **Uso real (T4):** RU-1 (el hook de
  Claude Code resolvía el clasificador desde HOME → fail-closed, defecto de integración
  real no visto por fixtures → fix `5c09770`) y RU-2 (un rechazo dejaba cuerpo huérfano y
  bloqueaba `reconcile` para siempre → rechazo todo-o-nada `abcd4d3`); `receive` real con
  `reconcile = received`, idempotente byte a byte; rotación 3 correcta en sesión nueva
  (`resume` sin re-preguntar). **Límites declarados:** Claude Code = mezcla de versiones
  (skills de usuario ganan a las de proyecto; hooks no corren sin confianza de carpeta;
  mitigación con `--setting-sources project,local`); Codex = catálogo ambiguo (usa la copia
  de proyecto, verificado por contenido; sin adaptador); **T4-REF (deuda alta):** la
  reanudación falla cerrada si cambia cualquier referencia del checkpoint. **Gate:** 567
  passed (926 s) en `abcd4d3`; validadores 141 PASS / 2 FAIL preexistentes (F011 drift de
  HOME, A3 → ANON-1); sin CI. Commits: `a0f2335` (T1), `04ba3d8`/`7ccea01` (T2),
  `d958672` (T3), `5c09770` (RU-1), `abcd4d3` (RU-2); spec/plan `2c36773`. Evidencia:
  [adoption-ledger.md](specs/003-006-runtime-adoption/adoption-ledger.md),
  `dispatch-ledger.md`, `debt.md`, `docs/runtime-adopted-version.md`,
  [closure-amendment-draft.md](epics/epic-003-context-efficiency/closure-amendment-draft.md).
  Deuda: ver "Queued".

- **003-004-context-continuity** (2026-10-07, epic 003) — CLI determinista **read-only**
  `skills/cdad-cycle/scripts/cdad_continuity.py` (+ wrapper + `continuity-checkpoint`/
  `active-record` schemas): `begin`/`checkpoint` **write-ahead** (escriben solo bajo
  `.cdad/executions/<id>/continuity/**`; `begin` idempotente: cuerpo idéntico al head →
  no-op rc 0), `reconcile` (write-ahead/posterior sobre receipts/journal 002, dispatch I8
  y state; `dispatched-unknown` ≠ fracaso ≠ repetir), `resume` (proyección de memoria
  activa on-demand, `--role`, `--max-bytes` default 16 KiB, falla cerrado sin truncar) y
  `trigger` (señal; `unknown` sin contador y límite, nunca un límite fabricado). Tres
  contratos con nombre: `continuity-checkpoint-v1`, `reconcile-v1`, `trigger-v1`. **El CLI
  nunca escribe `docs/.cdad-state.json`** (single-writer = orquestador) y `continuity`
  **consume** el receipt 002 como oráculo, no materializa. T1–T3 con review-fix (T1
  familia B1/B2/O2; T2 A/B/C/D/E1), T4 = adopción real. **Uso real honesto:** RU-1
  (defecto de integración real que los fixtures no detectaron → review-fix `0005128`),
  RU-1b (idempotencia real: `no_op: true`) y RU-2 (rotación real T3→cierre: reconstrucción
  sin preguntar al usuario; `reconcile` = `dispatched-unknown`, P2/P3 demostradas).
  **Gate:** 523 passed (786 s) en worktree fijado a `6110e07`, stdin cerrado; `validate-consistency.sh` 142 PASS / 1 FAIL (F011 `validate-subagents.sh`, preexistente: `install.sh --check` contra copias instaladas; `validate-odoo-specialization.sh` PASS en árbol limpio); validadores con los 2
  FAIL preexistentes (F011). Commits de producto: `9705aec`/`209643f` (T1),
  `02bc021`/`00dd557` (T2), `6c03533` (T3), `0005128` (RU-1), `6110e07` (evidencia T4). Evidencia:
  `continuity-ledger.md`, `debt.md`, `dispatch-ledger.md`. Deuda: ver "Queued".
- **003-003-progress-guards** (2026-10-07, epic 003) — guard **determinista read-only**
  `skills/cdad-cycle/scripts/cdad_guard.py` (+ wrapper + `guard-trace`/`guard-event`
  schemas): `classify` (repetición sin progreso P1 y polling P2/P7 sobre `trace-v1`),
  `preflight` **consultivo** (P3/D6/O2; enmienda del dueño: salir de la raíz habilitado
  por defecto, `deny` solo explícito, `unknown` sin destino resoluble),
  `record`/`budget` **durables** bajo `.cdad/executions/<id>/guards/**` (P4, create-
  exclusive) y **escalado con tabla cerrada evento→acción** (P5/D5). El juicio queda en
  el orquestador; nunca escribe `docs/.cdad-state.json` ni repite efectos (reconcilia
  receipts de 002). T1–T3 con review-fix (T1 familia de 3 bloqueantes; T2 F1 5 puntos;
  T3 F1/F2/F3), T4 `approved` (0 bloqueantes; 4 mutaciones eliminadas). **T5 — uso real
  honesto:** el guard **no** detectó los C1/C2 reales (los detectó el orquestador); 2
  falsas alarmas por digest de progreso de **grano grueso** (conjunto de rutas). El
  dueño corrigió (2026-10-07): C1/C2 = **artefactos del despacho con `opencode run`**,
  no del entorno nativo → **G2 retirada**, **G1 a media**; las falsas alarmas siguen
  siendo deuda media. Versión operativa **`939f501`** (raíz aislada
  `<home>/.cache/cdad-adopted-939f501`). Evidencia: suite de cierre **487 passed** (1442 s, worktree fijado) en `87d91b2`, focales T4 12/12;
  `guards-ledger.md`, `guards-incidents-observed.md`, `debt.md`, `evidence/t5/`,
  `dispatch-ledger.md`. Deuda: ver "Queued". Referencia de aplicabilidad: `skills/cdad-cycle/references/progress-guards.md`.

- **epic-004-single-source-planning** (cerrado 2026-10-05, 3 features) — sus tres
  features `004-001` (2026-09-29), `004-002-project-execution-bootstrap`
  (2026-10-03) y `004-003-planning-procedures` (2026-10-05) cerradas; cierre e
  integración en
  [closure.md](epics/epic-004-single-source-planning/closure.md) con las
  excepciones E1–E4 registradas (validadores con 2 FAIL preexistentes; gate de CI
  resuelto como inexistente; paso 8 de recepción derivado a 003-002). Garantías de
  003-001/003-005 preservadas; **epic-003 no se cierra acá**.
- **003-002-artifact-tools** (2026-10-06, epic 003) — CLI de recepción,
  materialización y evidencia sobre el runtime de paquetes v2. Entregado:
  `receive`/`validate-receipt` (persistencia atómica e idempotente de bytes
  originales; una finalización por execution/packet; retry byte a byte),
  `materialize` (política de artefactos: raíz permitida por `artifact_kind`, target
  exacto declarado en la autorización; create-only/CAS; journal; `approval_effect`
  siempre `false`) y `run-python-unittest`/`validate-run-evidence` (solo
  `python3 -m unittest`; snapshots before/after; `valid-current` exige exit 0,
  tests>0, alguno no skipped, cero failures/errors/runner exceptions, árbol no
  mutado y contract vigente). **Recibo mecánico que nunca aprueba**
  (`semantic_status` siempre `pending`); **un solo escritor del state: el
  orquestador**; protocolo de materialización en `references/re-entry.md`. T1–T4
  cerradas con review-fix en las cuatro (T1/T2 1 ronda; T3 3 rondas hasta el
  remedio de **clase fail-closed**; T4 1 ronda), incluida la calibración de la
  review del dueño. **Primer uso real del flujo en este repo**
  (`receive`+`materialize`, bytes idénticos, idempotente) + smoke desde el producto
  instalado en raíz aislada. Evidencia: suite **439 passed** (`d7ffbcc`);
  `review-t1..t4*.md`, `supervision-record.md`, `dispatch-ledger.md`. Deuda: ver
  "Queued".
- **004-003-planning-procedures** (2026-10-05, epic 004) — planificación y
  revisión de planes como procedimientos de roles existentes. Entregado:
  contract-kind `draft-plan` de primera clase que **no aprueba** (guard de forja
  `approved-*`+`plan_version`; emisión con sha/versión, sin marca de aprobación);
  subfase `plan-review` del reviewer con pairing bidireccional
  `draft-plan`⇔`plan-review` (solo reviewer) y fuente de rol generalizada; checks
  mecánicos de plan (productor/consumidor, ciclo, contrato incompatible,
  paralelismo inválido) en `prepare`; plan de validación por unidad obligatorio
  (`planning-contract-draft.md` §4.1, referenciado por `stage-2-specification.md`);
  regla de equivalencia/re-entry dueña única en `references/re-entry.md` (G1–G3).
  **T1–T5 y T7 cerradas; T6 condicional** (F4 fuera del camino feliz,
  `test_roots:["tests"]` → deuda para el primer consumidor Go). **Brecha D8
  cerrada:** primer paquete v2 del architect (`approved-epic-plan`) + replan de
  003-002 (F1/F2 aplicados; F3–F6 abiertos al dueño de 003-002). **AC-7 eximido
  por decisión del dueño** (`make validate` 141 PASS / 2 FAIL preexistentes:
  F011-A drift de mirrors `$HOME`, F011-B A3). Evidencia: suite completa **364
  passed** en `287f6c7`; instalación aislada `install.sh --check` PASS (303
  grupos); 35/35 tests mapeados a postcondición (`test-audit.md`);
  `closure.md`, `supervision-record.md`, `dispatch-ledger.md`. Modelos:
  architect/implementer/scribe `mofgw/deepseek-v4.1-flash`; test-writer/reviewer
  `mofgw/glm-5.3-flash` (familia ≠ implementer). Deuda consolidada en
  `closure.md` (T1 F3–F5, T2 O1–O3, T4 F-C/F-E, T5 F4–F6, O-A…O-H, T7→003-002
  F3–F6, F011-A/B); **límite declarado:** PD-5/PD-6 sin enforcement ejecutable.
- **004-002-project-execution-bootstrap** (2026-10-02, epic 004) — cerrada el 2026-10-03 (segunda mirada de Codex: 6 hallazgos registrados como deuda en `specs/004-002-project-execution-bootstrap/debt-second-look.md`; F4, alta: tests co-ubicados); paquetes v2,
  política por proyecto, agentes derivados por proyecto y guard dinámico. Lo
  construido: `docs/cdad-policy.json` como única política editable
  (`schema_version`/`path_policy`/`temporary_roots`; ningún rol la edita —
  spec.md:47,61); modos de `prepare` `--propose-policy`/ordinario/
  `--resume-packet`/`--reconcile-policy`/`--record-dispatch` (spec.md:33-41,
  plan.md I1–I11); contexto v2 durable en
  `.cdad/executions/<id>/execution.json` e intentos en `dispatches/<attempt>.json`
  (spec.md:48-51) con identidad independiente de runtime/modelo/sesión (PD-4);
  agentes OpenCode `.opencode/agents/` derivados + manifiesto (I9) y guard
  Claude Code que carga la política del proyecto (I10); `path_policy.private_paths`
  (P-1); regla general de límites (L-1) en los 22 prompts generados; corte C que
  congela 69 paquetes v1 y publica la ejecución v2
  `exec-004-002-project-execution-bootstrap-001` (cut-c.md:6-13,96-115). Walkthrough
  real PD-13 en `t7-live-walk.md` (C1 lectura y C2 en sesión Claude Code 2.1.285,
  §2–§5). **Decisiones del dueño:** D1–D6 (owner-decisions-2026-09-29.md) — solo
  hacia adelante, sin migración (D2); registro por intento con unknown=null (D3);
  architect standalone legacy (D4); agentes locales OpenCode + guard dinámico (D5);
  recorrido real de la propia feature (D6). Política materializada tal cual la
  propuesta (owner-decision-policy-2026-10-01.md); instalación aislada para el
  corte, sin tocar `~/.claude`/`~/.config/opencode`. P-1/R5 (owner-decision-p1-2026-10-02.md):
  `private_paths: ["tests/.sensitive-patterns.local"]`, política aceptada
  `9ffb7d16…`; R5 (~252 ms/llamada vs 32 ms legacy, N=20, `discovery-001`)
  **aceptado sin caché**. **Limitaciones declaradas:** W-2 grep/glob en OpenCode se
  evalúan por el patrón de búsqueda, no por ruta (t7-live-walk.md §3; guía §7:136-137);
  W-3 `edit`/`write` no acotados en vivo en OpenCode 2.0.16 (guía §7:133-136;
  supervision-record.md:239); en Claude Code el guard media solo implementer y
  test-writer — architect/reviewer/scribe quedan por instrucción + auditoría
  (guía §1:33-34; t7-live-walk.md §6); `Grep` sobre carpeta padre, glob best-effort
  y bash sin acotar (guía §1:35-38). **Evidencia:** T1 suite 163 (`2ca91f9`), T2 199
  (`6cea734`), T3/T4 261 (`903a3c4`), T5/T6 284 (`28324af`), W-2 307 (`0477be6`),
  L-1 310 (`717e6a7`), P-1 329 (`9c92350`); reviews T1–T5 + review-014 del conjunto
  (supervision-record.md). Último commit de producto/postura honesta: `c596e7a`
  (F-SET-3, guía coherente con W-3). Deuda: ver "(4) pendientes".
- **004-001-canonical-runtime-artifacts** (2026-09-29, epic 004) — los 22
  agentes pasan a salidas declaradas del generador determinista
  (`scripts/cdad-generate.py`, fuentes canónicas en `sources/`, staging +
  manifest) y el instalador despliega solo desde staging (PD-18) con
  propiedad de archivos (PD-6/7/8). Política bash derivada de la fuente
  canónica (PD-1) con listas FORBIDDEN retiradas por decisión del dueño
  (`80f9b90`) y assertions de garantía con trazabilidad (PD-10). Baseline
  PD-13 pre-generación y techo del bloque estático parametrizado (PD-19).
  Recorrido de capacidad vivo: 5 roles, 39 llamadas, 0 denegaciones — por el
  camino legacy; el ciclo con paquetes se verifica en 004-002. Evidencia:
  criterios 1–7 (1–3 reproducidos por el orquestador) en
  `docs/specs/004-001-canonical-runtime-artifacts/closure.md`; suite 132
  passed tras `5e12c0f`; PD-17 T1–T7 (T4/T5 consolidados) en
  `epics/epic-004-single-source-planning/c0-dispatch-record.md`; reviews 1–7
  más la externa GPT sin bloqueantes abiertos.
- **opencode-read-map-and-steps** (ciclo liviano, 2026-09-29) — corrige el mapa
  `read` del test-writer OpenCode (catch-all deny inyectado por el generador: 0
  lecturas exitosas de 36) y declara el techo `steps: 300` una sola vez en la
  fuente del adaptador. RED/GREEN por roles OpenCode (GLM), review independiente
  de Claude sin bloqueantes; instalado y probado en vivo antes/después. Incidentes,
  desviaciones y follow-ups: `docs/specs/opencode-read-map-and-steps-2026-09-29/evidence/results.md`.
- **003-005-claude-code-packets** (2026-09-18, epic 003) — `cdad_packet.py
  prepare` más el camino de paquete en los agentes de Claude Code. pytest
  52/52, 3 validadores PASS en raíz aislada, review-2 APROBADO-COMENTARIOS.
  Commits: 72a7e82..f6396f1 (+ cierre).

- **003-001-role-packets** (2026-09-18, epic 003) — paquetes canónicos por
  rol/subfase con `cdad_packet.py`, schemas, métricas y entrypoints
  instalados. Guard de solapamiento del instalador cerrado también para la
  invocación por symlink. Evidencia: pytest 33/33, 3 validadores PASS en raíz
  aislada, review-4 APROBADO-COMENTARIOS. Commits finales: da48f3c, 641f3b8.

- **cdad-010-opencode-permissions** (2026-09-13) — delegación a sub-agentes
  cdad-* reparada en OpenCode: 10 agentes task-ables vía `permission.write:
  ask` anidada (palanca de clasificación, no evaluable en runtime — regla de
  vigilancia en systemPatterns), bloques autocontenidos catch-all-first
  (findLast), cero `ask` en runtime, allowlists bash por rol con pares
  `X*`/`rtk X*` (ADR-009) derivadas del stack por generador + install.sh
  (P5), `"find *": allow` eliminado (backdoor -delete/-exec), globs de
  lectura de tests colocados completos (16), política de enforcement del
  dueño + definición operativa de "vector directo y evidente" en
  systemPatterns. Evidencia: run-checks 217/0, 3 validadores PASS, probes
  G1-G16 con output pegado, cero ask/permission=write en logs. Review
  APROBADO-COMENTARIOS. Commits: b352bf6..a1d37a7. Bucket de hardening
  pendiente: matching de compuestos (premisa corregida N1), find * global del
  usuario (N4), solape de globs de dominio Odoo.

- **fix-path-guard-colocated-tests** (2026-09-04, sin ciclo formal — ver
  nota de proceso en activeContext.md) — `scripts/claude-code-path-guard.sh`
  reconoce tests colocados (Go `*_test.go`, JS/TS `*.test.{js,ts,mjs,cjs}` /
  `*.spec.{ts,js}`, Python `test_*.py`) además de `tests/**`. Fix de un
  proyecto cliente sincronizado a la canónica, más el lado inverso no
  reportado:
  implementer/implementer-odoo ahora bloquean edición de tests colocados
  (gate anti-trampa). Factorizado en `TEST_FILE_GLOBS` + `is_test_file()`.
  Verificado 19/19. Commit: `0fd023f`.
- **epic-002-cdad-audit-fixes** (2026-09-02) — 12 features corrigiendo los
  11 bloqueantes + 10 medios de `findings/audit-consistencia-2026-09-02.md`
  (auditoría de consistencia de toda la metodología, agentes y skills).
  HITL delegado por <owner> ("actuá como hitl, tomá las mejores decisiones").
  Highlights: bash allowlist calibrada en test-writer/implementer (fuga que
  esquivaba el path-scoping, calibrada para no perder capacidad legítima
  por pedido explícito del dueño); guard anti-bias extendido a
  cdad_model_claude (premium tenía reviewer==implementer=opus); taxonomía
  del reviewer unificada (4/4 en addyosmani); orquestador Claude Code
  reparado (mecanismo de delegación + resolución de stack); contrato de
  veredicto (Bucket/Abstenciones) llevado a los 4 agentes reviewer;
  contradicción property tests resuelta + disciplina "RED verifica
  requerimiento, no maximiza cobertura"; `tests/validate-consistency.sh`
  nuevo (124 asserts) verificando todo lo anterior; cierre retroactivo de
  epic-001-superpowers-gaps (nunca había tenido closure.md formal). Detalle
  completo: `docs/epics/epic-002-cdad-audit-fixes/plan.md` y `closure.md`.
- **cdad-009-parallel-dispatch** (2026-09-02) — § "Despacho paralelo" en
  stage-3 (árbol, precondición cdad-008, owned/do-not-touch, integración
  final del orquestador, state file solo orquestador, wave dispatch default)
  + subsección en sub-agent-strategies. RED 9/9, GREEN 15/15 (H1 bug de
  oráculo ERE corregido), review aprobado. Cierra el conjunto
  superpowers-gaps (cdad-004..009). Commits: 401e9d5, 59eb932.
- **cdad-008-granular-planning** (2026-09-02) — "Planning de features
  complejas" en stage-2 (tamaño de tarea, Consumes/Produces, plan=contrato
  no implementación) + architect produce plan.md + AP-19. RED 12/12, GREEN
  17/17, review aprobado. Commits: 8db3286, 2413253.
- **cdad-007-systematic-debugging** (2026-09-02) — stage-debugging.md (ley de
  causa raíz, loop rojo = RED, hipótesis rankeadas, 3+ fixes → ADR) + AP-18 +
  enlaces en SKILL/stage-3/stage-5. RED 16/16, GREEN 23/23, review aprobado.
  Commits: cfe5948, 9a70295.
- **cdad-006-git-safety-close** (2026-09-02) — §5.6 "Cierre de la branch
  (git safety)" en stage-5-merge: entorno+guard submodule, base confirmada,
  menú fijo, discard literal, provenance; AP-17. RED 13/13+guard, GREEN
  19/19, review aprobado (H1 cita §5.6 fixeado). Commits: baba7cf, 0824503,
  be88880.
- **cdad-005-receiving-feedback** (2026-09-02) — protocolo anti-sicofantía
  (reference receiving-feedback.md + transmisor íntegro en stage-4/handoff +
  AP-16 + reconsideración del reviewer con steelman/reversals). RED 22/23,
  GREEN 23/23, suite 121/121, cdad-004 10/10, review aprobado 0 bloqueantes.
  Commits: b626929 (spec+RED), 4e8aa6f (GREEN), 6398cc9 (review).
- **cdad-004-lint-gate** (2026-09-02) — `make lint` (pre-commit-vauxoo) como
  4º target del contrato odoo-make-env + evidencia obligatoria en review.
  Commits: 586a244 (spec+RED), 46d71e2 (GREEN), 3020a09 (fix test stale),
  ef08084 (fixes review), bbccdc9 (review.md).
- **cdad-003-odoo** (2026-08-28) — especialización Odoo de CDAD (ver
  docs/specs/cdad-003-odoo/). Previa al bootstrap de este Memory Bank.

## Queued

- **epic-006 — cola y pendientes del dueño:** **006-003-installer-single-profile-delegation-config**
  (instalador siempre `basic` y sin mapa de modelos —reemplaza ADR-007—, plantilla de config de delegación y
  credencial del servidor, y verificación de familias del reviewer) y **006-004-active-decisions-table**
  (sección «Decisiones vigentes» del Memory Bank). **Redespliegue en HOME pendiente de la orden del dueño**
  (lo instalado es `6978709`, 006-001 completo redesplegado el 2026-10-17, y **no** incluye 006-002); **AC-7** (recepción real del
  consumidor y declaración de `mode: "service"` en sus configs) (PD-6 de 006-001 en `mode: server` quedó resuelto después de su cierre: 3 despachos concurrentes `completed`, `execution.md`).
- CI del repo (GitHub Actions) — deuda de bootstrap.
- Dogfood pendiente: make lint (H3 cdad-004), §5.6 con worktree real,
  receiving-feedback con bloqueantes reales, stage-debugging con bug real,
  despacho paralelo con 2+ dominios disjuntos.
- **Primer consumidor Go/co-ubicado:** F4 (scopes del test-writer derivados solo
  de `test_roots`) — T6 de 004-003 quedó condicional.
- **003-002 — deuda priorizada:** clasificar `README.md` en la política (brecha,
  decisión del dueño; el front-door no descubre `scripts/cdad_result.py`);
  ejercitar `observation_status=unknown` y el CAS de Memory Bank (el primer uso
  fue create-only); whitelist de `argv` más estricta de lo necesario (`--locals`,
  `-c`); O1–O3 de T2/T3 y R4/R6 de T1.
- **003-004 — deuda priorizada:** T3-O1 (perfil 200k extrapolado a cualquier límite
  entero; falta nombrar el perfil o documentar la regla) y T3-O2 (enteros sin sentido
  producen señal definitiva; deberían dar `unknown`); V1/V3 (tokens por paso vs
  acumulados y límite observable no verificados → `trigger` casi siempre `unknown`);
  rollback/replay de un head viejo y tamper autoconsistente no detectables (sin firma ni
  contraste de `seq`); **RU-2a (media):** adoptar `cdad_result receive` en el flujo de
  despacho (hoy `reconcile` solo puede dar `dispatched-unknown`); **RU-2b (baja):** el
  checkpoint no incluye HEAD ni timestamp de emisión; T3-N1..N7 y T2 nits; F011/A3
  preexistentes (ajenos a la feature).
- **003-003 — deuda priorizada:** G1 (media) lector por runtime (OpenCode primero) (lanzamientos desacoplados ⇒ `unknown`; señal de fin de sesión sin entrega;
  digest de progreso por contenido); calibración de severidad del preflight/`read_scope`
  con uso real (decisión del dueño); T1 F1 (traceback no-UTF-8, fail-closed); T1
  F2/O2/O3a-c, T2 O-A/O-C/O-D, T3 O3/O4 + `budget` con id absoluto, T4 O1–O3/N1–N3;
  2 FAIL preexistentes de validadores (ajenos a la feature).

- **003-006 — deuda priorizada:** ~~T4-REF (alta)~~ y ~~T4-CKPT (media)~~ **resueltas en
  003-007** (clases `contract`/`living`; append de checkpoint); ANON-1 (media, rutas absolutas
  locales en `docs/runtime-adopted-version.md` + A3 preexistente); T2-O1/O2/O3/TOCTOU,
  T3-O1/O3/O4, RU1-H4/H5, RU2-F4/F6, T1-F2, T2-SCOPE.
- **003-007 — deuda priorizada:** **MIX-V6V7 (media)** la v6 leyendo un checkpoint v7 con
  `fields` digiere el archivo completo y falla cerrado (usar una sola versión del CLI por
  ejecución; documentar en la adopción de la v7); **R2-STAGE (media)** las aprobaciones que
  solo constan en `stage_history` no entran en ningún digest; **POLICY-CLASS (media)** clases
  por defecto en la política, bloqueado por el esquema estricto de `docs/cdad-policy.json`;
  **T2-R1 (baja)** un `begin` idéntico tras un append de su clave da `rc≠0` en lugar de
  no-op; **CKPT-FORK (baja)** forks de checkpoint mismo-key no detectados; **T1-N1/N2/N3,
  T2-N1, T4-F2, FLAKY-002-T3 (bajas)**; F011/A3 preexistentes (ajenos a la feature).
- **epic-003 — decisiones del dueño** (`closure-amendment-draft.md`): (1) cerrar con la
  enmienda: aprobado y **aplicado** el 2026-10-08. (2) La v6 (`abcd4d3`) fue
  **activada por el dueño** el 2026-10-08 (`cdad-activate.py`; agentes v6 publicados por el
  `prepare` de 003-007). Queda pendiente activar la versión de cierre de 003-007, decisión
  del dueño. (3) Claude Code: confianza de carpeta (`~/.claude.json`) y retiro o
  actualización de las copias viejas de HOME. (4) Prioridad de la deuda: lector de
  sesiones, medición de contexto, CI, ANON-1.

## Blocked

_(ninguna)_

---

## Queued

- **007-007 — deuda priorizada:** **SUSP-GUARD (baja)** la clasificación gestionado/standalone de la
  continuidad se elude retirando además el registro canónico — no es frontera de seguridad y no
  permite despacho; **SUSP-LOCK (baja, preexistente)** los escritores de continuidad no comparten el
  lock del proyecto, así que la publicación transaccional de suspensión/reanudación no cubre la
  cabeza; **SUSP-APPROVAL (baja)** no se re-verifica la aprobación si el historial se borra a mano;
  **SUSP-IDENTITY (media)** la identidad de la unidad la suministra el llamador y puede eludir la
  guarda manipulando los insumos (B1 de la ronda 1); **SUITE-CONTAMINATION (media)** tests que pasan
  en aislamiento y fallan en corridas grandes por HOME/XDG no aislados → **el aislamiento se cerró en
  008-001** (tres corridas completas verdes); la **auditoría por capacidad** es 008-002.
**REC-NEXT-ACTION-STALE (media)** — **resuelta en 007-008**: todo cierre **nuevo** de recibo escribe
  la acción canónica y no hereda la orden de re-despacho; los cierres históricos conservan la acción
  vieja por decisión explícita (no se migra historia).
  **DESPACHO-SIN-PAQUETE (media, del epic 007)** — varias subfases de rol (RED, GREEN, review) se
  despacharon con el subagente nativo sin `prepare`/`begin`/`record`/`receive`, así que su continuidad
  no quedó registrada; la evidencia fueron commits y tests. El ciclo **no lo verifica hoy**: exigirlo es
  trabajo del epic siguiente. Heredadas sin cambios: DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, CI ausente.

Última actualización: 2026-10-27 (008-002)

- 2026-10-27 — **008-001-home-xdg-isolation cerrada (epic 008, 1/5)**: cada test corre con HOME, XDG y temporales propios, sus subprocess los heredan, y el producto resuelve el origen de agentes con el HOME vigente. **Gate PC-6: tres corridas completas consecutivas verdes sobre `944b2ef`** (árbol limpio, `dirty=0`): **1741 passed, 5 skipped, rc=0** y **canario delta 0** en las tres (`.cdad/local/008-001/run-{1,2,3}.log`); los 5 skips son aceptaciones reales opt-in con motivo en el log. El gate expuso y dejó corregidos **dos defectos reales de la cota de despacho**, no de la suite: **PC-7** (el wrapper mataba al adaptador justo en la cota que el adaptador administra; ahora espera `cota + 5.0 s` y nombra el límite efectivo) y **PC-8** (el adaptador despachaba con `0.0 s` de espera si el preflight consumía el presupuesto; ahora el deadline de preparación es agregado, reserva presupuesto para el cliente y no despacha con agotamiento preparatorio). **Producto:** `cdad_packet.py`, `cdad_delegate.py`, `cdad_delegate_opencode.py`; **tests:** fixture autouse + fixture de sesión en `tests/conftest.py`, `tests/product_staging.py` y **19 casos nuevos**. **Desplegado `b4fd046`** (los tres scripts byte-idénticos por `sha256`; los agentes conservan su `model:`). **Límites:** el aislamiento no es una sandbox y PC-4 no observa lecturas. **Deuda:** techo de 2 s (008-002), `DESPACHO-SIN-PAQUETE` (008-004), el gate debe preservar intentos, F011 preexistente. **Siguiente:** `008-002-suite-by-capability`.

- 2026-10-26 — **epic-007-reliable-cycle-operation CERRADO (8/8)**: la operación serial del ciclo deja de depender de diagnóstico externo y de prosa (entrada con situación y próxima operación, recuperación de intentos, continuidad en los bordes, `delivery` declarado, recepción real entre proyectos, retiro y republicación, suspender/reanudar, y acción del cierre de recibo). **Criterios:** 8/8 features cerradas; **recorrido feliz desde reposo observado con alcance declarado** (007-008, con los despachos de RED/GREEN/review nativos sin paquete); **recorrido de fallo no observado como uso real** (mecanismo y contrato verificados en entorno controlado); señales cumplidas por contrato y ejercidas; precondición de la recepción cumplida (`538ec57` con autorización y `COHERENT`); recepción real con **desviación aceptada** (dos transportes, el primero rechazado por identidad sin efectos); sin mecanismos duplicados. **Suite: 1721 passed, 5 skipped, 1 failed** (`TestPd7…`, aislado verde → `SUITE-CONTAMINATION`): **no se declara verde**. **Deuda al epic siguiente:** auditoría de la suite por capacidad y aislamiento HOME/XDG, `SUSP-*`, despachos sin paquete, DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, sin CI. Detalle en `docs/epics/epic-007-reliable-cycle-operation/closure.md`.

- 2026-10-26 — 007-008-receipt-next-action cerrada (epic 007, **8/8**): el cierre de recibo deja de heredar la acción previa al despacho y escribe la acción canónica (`recibo recibido mecánicamente; no repetir despacho/recepción; revisar el resultado sin presumir aprobación`), con independencia de la acción anterior, incluida su ausencia o `null`. **Único cambio de producto:** `+3/−1` en `_closing_body` (`af03944`); se conservan contexto, decisiones, `receipt_checkpoint` y `prev`, y no cambian identidad, replay, `semantic_status` ni la forma de `status`. **Sin migración de historia** (los cierres viejos siguen mostrando la acción obsoleta). Evidencia: RED `fbadfdc` (17 casos, 15 en rojo), 115 focales verdes, oráculos endurecidos `45e1749`/`20a1762`, AJ4 `458138d`; review 2 rondas (1 sin bloqueantes, 2 cerradas). **Suite: 1721 passed, 5 skipped, 1 failed** aislado verde (`SUITE-CONTAMINATION`) — **no se declara verde**. Desplegado `20a1762`. **Recorrido feliz desde reposo observado** (entrada, despacho packetizado de discovery/spec, cabeza seq 4), con **desviación declarada**: RED/GREEN/review nativos sin paquete. **Cierra `REC-NEXT-ACTION-STALE`.**

- 2026-10-26 — 007-005-serial-reception cerrada (epic 007, **7/7**): recepción real entre proyectos con `538ec57` (entrada → prepare → begin N=1 → verify-begin → despacho verificado → `delivery=staged` → receive → recibo VALID `pending` → checkpoint-receipt → resume; `reconcile` `received`, `repeat_effect=false`), **sin cambio de producto** y con **evidencia manifiesta** (31 entradas, 8/8 PC, verificación privada PASS, resolución e identidades privadas). **PC-03 sustituida** por encadenamiento (identidad + adyacencia lógica; la inmediatez temporal **no se cumple y se declara no observada**), **desviación aceptada** de dos transportes (el primero rechazado por identidad, sin registro ni efectos). Review 4 rondas (NO APTO → NO APTO → 1 bloqueante → APTO). Deuda nueva `REC-NEXT-ACTION-STALE`. Suite completa: **1705 passed, 5 skipped, 0 failed**. El **epic-007 NO se cierra**: el recorrido feliz desde reposo no está observado y el de fallo no es uso real.

- 2026-10-26 — 007-004-termination-not-success cerrada (epic 007, cuarta unidad): **el sobre declara
  qué entrega existe** —`delivery: none | staged | received`, con tabla cerrada y `delivery_ref`
  única— y ni `rc` ni `termination` acreditan recepción, cierre de continuidad ni aprobación. La
  **ruta externa** sólo acredita `received` (rechaza `completed+staged`), las **contradicciones** se
  diagnostican como `transport-error+none+null` sin normalizarse borrando la referencia, y la
  **compatibilidad histórica** se activa únicamente por ausencia del campo, se decide por contexto y,
  en la llegada externa, **valida y vincula con el localizador y el verificador del productor**
  (ADR-036) en vez de aceptar un archivo observable. Dueños: forma y vocabulario en
  `cli-delegation.md`, consumo por ruta en `re-entry.md`; fuentes y adaptadores remiten. Review **3
  rondas → 0 bloqueantes** (B1 histórico sin validar, B2 contradicción normalizada, B3
  postcondiciones de PC-05 sin acreditar; O1 duplicación retirada). Evidencia: 18 funciones (PC-01..PC-18),
  50/83/6 passed por ronda; **suite completa en ejecución: gate del orquestador**. **Primera aplicación
  real de 007-007:** suspensión (`02:18`) y reanudación explícita (`13:16`) de la unidad sin perder
  identidad ni repetir efectos. Deuda: relay explícito sin revalidar el recibo (límite declarado),
  `SUITE-CONTAMINATION`, `SUSP-LOCK` y heredadas, sin despliegue en HOME. **epic-007: 6/7.**
  **Siguiente:** 007-005-serial-reception + despliegue.

- 2026-10-17 — 006-001-opencode-concurrency-reliability cerrada (epic 006, primera feature): **el modo de
  ejecución de la delegación OpenCode pasa a ser explícito y verificable** —`server` | `service` |
  `standalone`—, con preflight de servidor y de servicio, **procedencia por intento** en el I8 sin cambiar el
  esquema, **espera proporcional** (cero lecturas con el cliente vivo) y **recuperación que conserva la
  correlación y no re-despacha**; con el servicio vivo **ningún** camino abre un `standalone` (INV-10) y la
  versión del servicio se comprueba por una **proyección de una sola clave** del registro (D-11: sin red, sin
  contraseña, sin URL, fallando cerrado). Gates: RED→GREEN por unidad (T1 14/4 → focal 18; T1b 16 → focal 16;
  T2 8/4 → focal 12; T3 probado por mutación → focal 2) y **review formal 3 bloqueantes / 5 opcionales /
  3 abstenciones** con los tres bloqueantes **corregidos** en review-fix (`17a7ca1` / `161c9ff`) y **re-review
  5 de 5 cerrados, 0 bloqueantes**; **suite de cierre 1 failed / 1079 passed / 5 skipped**, la falla una
  instancia de **DT-9** (cota de 2 s del fixture bajo carga; aislada verde 5/5). **PD-6 en BLOQUEO declarado**
  (concurrencia real en `mode: server`: falta la credencial del dueño) y **AC-7 pendiente del dueño**; la
  **eliminación de la contención no se demuestra**. **Desplegada en HOME el 2026-10-17** con perfil `basic`
  (`install.sh --check` PASS, 391 grupos), con **redespliegue pendiente** tras el review-fix. Deuda:
  DT-3/DT-6/DT-7/DT-8/DT-9, O3–O5 y O5-RF, más la deuda del CLI `receive`/`kind` (dos veces) y la falta de una
  vía para **fallar** un paquete despachado. Decisión propuesta en **ADR-031**. **epic-006 sigue abierto**
  (`features-loop`): **1/4 en `done`**, con **006-002, 006-003 y 006-004 en cola**. **Siguiente:**
  `006-002-delegation-by-layer` (se abre al cerrar 006-001).

- 2026-10-14 — **epic-005-real-operation cerrado** (14/14 unidades, cada una con su cierre y su
  evidencia): «Operación real y medición de contexto». **Versión de referencia:** producto del repo
  `d3b9ccd` e instalación de HOME `29a4805` (`install.sh --check` PASS, desplegada por el dueño el
  2026-10-14), con cero diferencias de producto (`git diff --name-only 29a4805..d3b9ccd` = solo
  `docs/epics/epic-005-real-operation/execution.md`); el servidor de OpenCode no se reinició y los
  derivados del repo siguen en `DRIFT` (pierna `project`) hasta el próximo `prepare` (deuda RD-a).
  **Criterios:** 1 ✅; 2 ✅ en la parte verificable, con límites declarados (RD-a; D6 de 005-002;
  MIX-V6V7 de 003-007); 3 ✅ como las secciones citadas (005-003 §9; 005-007 §7; 005-011 AC-6/AC-7), sin
  documento consolidado aparte; 4 ✅ (suite de cierre del orquestador en worktree fijado al commit de
  cierre); **5 ❌ no ejecutado** (aceptación conjunta del consumidor: arrastra la **R2 real de 005-006** y
  los **VERIFY 1/5/6 de 005-008**). El cierre **no implica publicar**: el saneamiento de contenido está
  hecho (`a367b8c`, `29a4805`), la decisión del dueño es publicar con **historial nuevo** y el historial
  privado se conserva para la trazabilidad de la evidencia. **Prioridades de la planificación siguiente:**
  adopción de versión entre ciclos (RD-a); state operativo compacto con historia recuperable (RD-b); y
  reducción proporcional de instrucciones y preparación, medida en desarrollos reales y separando la
  coordinación del desarrollo (incluye un recorrido liviano para tareas simples). La **HITL delegada
  vence al cerrar el epic y no se hereda**. Ver
  [closure.md](epics/epic-005-real-operation/closure.md).

- 2026-10-14 — 005-012-transition-registration cerrada (epic 005, 13.ª y **última** feature): **una operación del
  CLI que registra la decisión explícita del orquestador sobre una transición** —entrega, gate, avance, cierre,
  entrega tardía y **disposición de un despacho sin recibo**— con la evidencia referenciada exigida, los digests
  **derivados** por el CLI, la **identidad por contenido** (payload canónico con los insumos con efecto), la
  **vigencia estructural** por el pin que **nombra los bytes actuales** y un **cierre que comprueba antes de
  aplicar** y tiene salida cuando el despacho no vuelve. Sin edición manual del state: de las **30 entradas** del
  tramo, **24 las registró la operación** y las manuales quedaron declaradas. Gates: RED→GREEN por ficha (T1 15,
  T2 14, T5 5, T3 8 —con **bloqueo declarado 7/8** por un defecto del **fixture**, resuelto por testfix sin tocar
  aserciones—, T4 7, T6 3; T7 docs-only) y regresiones declaradas verdes; **review formal única 2 bloqueantes /
  7 opcionales / 3 abstenciones**, con **B1** (PD-6 no aplicada a `closure`), **B2** (identidad que tragaba
  invocaciones distintas) y **B3** (reaprobación tras enmienda obligada al registro manual) **corregidos ya** —
  B2 y B3 con **enmienda del contrato** primero y RED antes del GREEN—; **T8 APROBADO** (AC-1..AC-4 con el CLI real
  sobre proyectos descartables, AC-1 con **8 invocaciones rc=0** y **7 entradas** sin edición manual) y **repetido
  sobre el commit final**; suite de cierre **1024 passed / 4 skipped** en worktree fijado a `6fd515d` (`make
  validate` 155 PASS / 1 FAIL, F011 preexistente). Deuda `D-1..D-16` (D-9 retirada) consolidada en `debt.md` +
  opcionales/abstenciones de la review + el heartbeat externo `da3612a` + los dos digests escritos a mano y
  corregidos + el **despliegue pendiente de 005-013 y 005-012**. Decisión en **ADR-029**.
  **epic-005-real-operation sigue abierto** (`features-loop`): **13/13** unidades cerradas, **ninguna en cola**;
  quedan el **gate de saneamiento antes de publicar**, el **despliegue** (dueño) y la decisión del dueño; el
  proyecto queda **en reposo**.
- 2026-10-14 — 005-013-unit-contract cerrada (epic 005, 12.ª feature): **el contrato de una unidad es una
  proyección generada del plan, pineada por digest**, con **fallback declarado** al plan completo cuando la
  unidad no se localiza sin ambigüedad; la unidad se localiza **estructuralmente** y las anclas se declaran en
  el activo del producto. Las consecuencias se clasifican por **identidad y clase de parte** (nunca por prosa):
  `current` / `impact` (journal durable idempotente; decide el orquestador) / `impeded` (**sólo** por
  autorización retirada, con la salida nombrada); la **recepción y el resume** validan contra la proyección
  **registrada**, no contra el plan vivo. Gates: focales T1 **14 RED por aserción → 15 verdes** (luego 18 con el
  review-fix de B1) y T2 **15 RED → 15 verdes**; regresiones declaradas **77, 59 y 21 verdes**; review formal
  única **1 bloqueante / 5 opcionales / 1 abstención** — **B1** (reescritura silenciosa de una proyección
  publicada por colisión de `--out-dir`) **corregido ya** como escritura create-only (focal T1 18 verdes),
  **O1** corregido como errata, **O2..O5** a deuda, abstención resuelta corriendo T4; gate T4 **aprobado** con la
  prueba decisiva del CLI real en las **tres formas de plan**; suite de cierre **960 passed / 4 skipped** en
  worktree fijado a `7ab16ba`; `make validate` 155 PASS / 1 FAIL (F011 preexistente). Deuda `review.md` O2..O5
  + spec §8 D-1..D-3 + acotamiento de la fila 13 (b) + datos para 005-012 + despliegue pendiente. Decisión
  propuesta en **ADR-028**. **epic-005-real-operation sigue abierto** (`features-loop`): **12/13** unidades
  cerradas; resta **005-012**. **Siguiente:** `005-012-transition-registration`, en orden `005-013 → 005-012`.
- 2026-10-14 — 005-011-common-entry cerrada (epic 005, 11.ª feature): **la entrada al proceso es la vista
  compacta `status`**, antes de leer el state o explorar, en las dos skills y en el **prompt del agente
  orquestador** (T2b, tras medir que en OpenCode la entrada real es el prompt, no la skill); la **raíz relativa**
  se unifica en `cdad_packet.py` (el diagnóstico C4 de 005-003 queda superseded, con sus dos oráculos
  declarados); y la vista **nombra la pata que diverge** con su resolución solo si es la verificada, y con un
  paquete `prepared` nombra **despacharlo**. Gate T4 **aprobado con AC-6 parcial declarado**: AC-7 CUMPLIDO
  (primer `Agent` 23 → **14**; salida previa 105 mil → 54 mil car., −49 %) y AC-6 CUMPLIDO EN PARTE (skill en la
  llamada 1, `status` en la 3 en vez de la 21, despacho 71 → **59**, −17 %; la lectura del state completo en la
  llamada 2 queda como brecha con causa identificada). Review formal única **0 bloqueantes / 5 opcionales /
  2 abstenciones**, con **OP-1 y OP-2 corregidos** antes del despliegue (`362ce3a`). Suite de cierre **927
  passed / 4 skipped** en worktree fijado a `8ec574d`; `make validate` 155 PASS / 1 FAIL (F011 preexistente).
  Deuda `debt.md` OP-3..OP-5 + **RD-a** (derivados viejos tras un despliegue) + **RD-b** (compactar el state),
  con condición de cierre. Decisión en **ADR-027**. **epic-005-real-operation sigue abierto** (`features-loop`):
  **11/13** unidades cerradas; restan 005-013 y 005-012. **Siguiente:** `005-013-unit-contract`, en orden
  `005-013 → 005-012`.

- 2026-10-13 — 005-004-claude-code-roles cerrada (epic 005, 10.ª feature): **roles CDAD activos en Claude Code**
  por el mecanismo nativo (`Agent`/`subagent_type: cdad-<rol>`) y **un ciclo corto real** despachado desde una
  sesión nueva de Claude Code con la versión instalada al empezar, con recepción CDAD (I8 `runtime: claude-code`,
  recibo durable `pending`, `reconcile: received`). Producto: herramienta de despacho declarada como la real
  (`Agent`; el lado OpenCode conserva `Task`), enunciado del instalador corregido (sin `strip`; la causa es el
  perfil de generación) con procedencia de modelo bajo `basic` y exención explícita de la invariante, **pata
  Claude Code aditiva** del chequeo de versión, y **mapa de hooks declarado una vez** con verificación del guard
  sin sesión viva. Gate de T5: **paso a APROBADO**, **paso b BLOQUEADO** hasta el despliegue del dueño. Suite de
  cierre **915 passed / 2 failed / 4 skipped** en worktree fijado a `c8ab21f` (una regresión real de T4 corregida
  en `5d6f667`; el otro fallo, error de perfil del lanzador); `make validate` 155 PASS / 1 FAIL (F011
  preexistente). Review formal única **0 bloqueantes / 3 opcionales / 2 abstenciones**. Deuda `debt.md`
  RD-1..RD-6 + F-3/F-5/F-7 + proceso de la suite; preexistente F011 (D-6). Decisión en **ADR-026**.
  **epic-005-real-operation sigue abierto** (`features-loop`): **10/13** unidades cerradas; restan 005-011,
  005-013 y 005-012. **Siguiente:** `005-011-common-entry`, en orden `005-011 → 005-013 → 005-012`.

- 2026-10-13 — 005-007-progressive-planning cerrada (epic 005, 9.ª feature): **planificación progresiva**
  con marcador cerrado `detail` (`"next"`/`"planned"`) y regla de fuente única, reconciliación del
  validador (fail-closed + checks mecánicos intactos), **`open-unit`** (abre la unidad sin editar el
  state), **materialización legítima del informe del architect** (`role-report`), **detección de despacho
  por el medidor** (invocación real de `cdad_delegate.py`), **plantillas** (spec desde el recorrido de
  uso; `feature-plan-template.md`), **tamaño de unidad por costo total** y **vínculo reintentos↔unidad**.
  Gate: 7 oráculos **37 passed**; suite completa en worktree fijado a `a5cd0c8` **4 failed / 871 passed /
  9 skipped / 6 errors** idénticos al base `99e2f2e`; `make validate` **141 PASS / 2 FAIL** (F011
  preexistente). Review formal única **2 blocking / 4 optional / 2 abstenciones** (familia distinta a la
  del implementer); **B1 y B2 corregidos ya** (`282c70a`, `a86278e`); optional y abstenciones a deuda
  (`debt.md` D-1..D-8). **BLOQUEO declarado:** la medición de uso con la **versión desplegada** queda del
  dueño; en la traza real el medidor dio `first_dispatch: absent` por falso negativo de invocación
  envuelta. Incidente del RED de review-fix (timeout, sin entrega, reintentado). **epic-005-real-operation
  sigue abierto** (features-loop): 9/10 features cerradas; resta 005-004. **Siguiente:**
  005-004-claude-code-roles.

- 2026-10-12 — 005-003-orientation-reduction cerrada (epic 005, 8.ª feature): **orientación acotada
  al primer despacho legítimo** — vista compacta `status` (proyección read-only del estado, sin
  historial, límite 16.384 B fail-closed), selección de entrada explícita, interfaz operativa con
  ejemplos que se ejecutan, disposición de versión/medidor (medidor ausente = ausencia), resumen del
  conjunto (`set-summary-v1`) con la regla R4, y el **contrato aplicable del encargo**
  (`packet-contract-v1`, aditivo). **Gate de aceptación PARCIAL con bloqueo declarado:** D11 y R4
  cerrados en T3; **la aceptación de uso real (A1/A2/A6/A9) queda pendiente del despliegue** (del
  dueño). Review formal única **0 blocking / 6 optional / 7 abstenciones**; F1/F4 corregidos, F2
  propuesto al dueño, resto a deuda. **Suite completa: no corrida aún** (una sola vez, al cierre, por
  quien cierra). **epic-005-real-operation sigue abierto** (features-loop): 8/10 features cerradas;
  restantes 005-007 y 005-004. **Siguiente:** 005-007-progressive-planning.

- 2026-10-11 — 005-002-session-context-meter cerrada (epic 005, 7.ª feature): **formato de medición
  neutral del runtime, opcional y no enganchado en gates**, con **primer adaptador OpenCode
  read-only** (registro neutral `context-meter-v1` + wrapper fino + asset + reference; observado/
  estimado/desconocido; desconocido ≠ cero; el medidor **nunca aprueba**). Review formal única **0
  blocking / 10 optional** (familia distinta a la del implementer) → `debt.md` (D1 =
  `time_relative: 0.0` fabricado). Gate: RED/GREEN por tarea, **integración real verde** (dos
  muestras + S-BOOT-04 sobre la base real en solo lectura), **suite completa 787 passed / 4 skipped**
  (worktree fijado a `b1a8add`), `make validate` 142 PASS / 1 FAIL (F011, drift de HOME; resolverlo
  exige desplegar, del dueño). El gate de integración destapó un defecto de pinneación
  (`total_output` = `max_output`) corregido en el test-writer (`49d27ad`). **epic-005-real-operation
  sigue abierto** (features-loop): 7/10 features cerradas (005-001, 005-002, 005-005, 005-006,
  005-008, 005-009, 005-010); restantes 005-003, 005-007, 005-004. **Siguiente:** 005-003 (consume el
  instrumento).

- 2026-10-10 — 005-006-guided-project-start cerrada y desplegada (epic 005, 3.ª feature): **una
  instrucción breve basta** — procedimiento corto de arranque
  (`references/project-start.md`) + entrada *boot-at-rest* en el intake; CLI instalado
  (`$CDAD_INSTALL_ROOT/…`); dueño canónico del reconocimiento por objeto; responsable de
  `epic_features` = coordinador de epic. Sin cambios en `cdad_packet.py`. Review formal única
  `approved-with-conditions` (0 bloqueantes; F1 cerrado como review-fix). Gate: suite completa
  **680 passed**, `make validate` 141 PASS / 2 FAIL F011 preexistentes. **Condición del
  dueño:** activación + **R2 real** (cierra VERIFY 5). **epic-005-real-operation sigue
  abierto** (features-loop): 3/7 features cerradas (005-001, 005-005, 005-006); siguientes
  005-002, 005-003, 005-007, 005-004. **Siguiente:** 005-002-session-context-meter (depende
  de la activación de la versión nueva).

- 2026-10-09 — 005-005-adoption-coherence cerrada (epic 005, 2.ª feature): el reemplazo
  valida el **encargo resultante completo** (conservado + corregido) sin sumar restricciones
  al camino normal (PD-5/INV-4); **una sola política de evidencia** con dueño canónico
  (`stage-3-tdd.md` §«Test evidence policy») y consumidores que remiten (13 archivos);
  **procedencia de la instalación** (variable > registro de activación > global) con
  contradicción diagnosticada y `source_version` en el manifiesto; el instalador declara su
  versión (`version.txt`); PD-17 de 005-001 enmendada con fecha; `review.md` de 005-001
  normalizada (PD-27→PD-20) y rutas personales fuera del epic-005. **Cierre (T4):** test de
  integración en raíz aislada (`prepare` → `--replace-packet` → despacho, sin HOME).
  **Review formal única:** `changes-approved` sin bloqueantes (O1..O5). Gate: suite completa
  **649 passed**, `make validate` 141 PASS / 2 FAIL F011 preexistentes. **Siguiente:**
  005-002-session-context-meter (depende de la adopción de esta versión, decisión del dueño).

- 2026-10-09 — 005-001-idle-and-v7-bootstrap cerrada (epic 005): aprobación de contrato por
  rol (architect por el plan del epic; test-writer/implementer/reviewer por la spec pineada
  `contract_path`+`contract_sha256`), reemplazo de paquete preparado y no despachado
  (`--replace-packet`, obsolescencia verificable, conserva el anterior, `.superseded.json`),
  marcadores `approval pending`/`packet obsolete`/`state incoherent`, y reposo legítimo en
  `validate-state` (`VALID: idle`). Enmienda T-CORR (C1 pin que nombra el contrato;
  C2 conservación y corrección del encargo). Prueba decisiva PD-17 verde. Review formal única:
  B1 (sección «Reemplazo» de `project-execution.md`) cerrado con `9468027` + familia `1faef04`;
  B2..B7 a deuda. Gate: suite completa 629 passed, focales 30, `make validate` 141 PASS / 2 FAIL
  F011 preexistentes; v7 `ce09ed0`. **Siguiente: 005-002-session-context-meter** (B3: la raíz v7
  viva quedó fuera de sync para `cdad_packet.py` — re-sincronizar, decisión del dueño).
- 2026-10-08 — **epic-003 cerrado** como fase de infraestructura con enmienda (aprobación del
  dueño). Suite de cierre 599 passed en `350a93c`. Pendiente del dueño: activar la v7, Claude Code
  (confianza y copias de HOME) y la deuda del próximo epic.
- 2026-10-08 — 003-007-living-continuity cerrada (epic 003): continuidad que tolera
  documentos vivos — clases de referencia `contract`/`living` **declaradas por el escritor**
  (`contract` bloquea, `living` informa con `state`/`current_sha256`), legado por comparación,
  `checkpoint`≠`begin` (`record` en el body, append de eslabón). Resuelve T4-REF y T4-CKPT.
  Uso real: T3 (v6 bloqueaba por vivos, v7 reanuda los tres stores; bloqueos `contract`/
  autoridad en copia; rotación sin escrituras) y sonda 2 (`resume`/`reconcile` descubiertos
  sin indicación, 18 lecturas previas). Gate de cierre 66 passed + validadores 141/2
  (F011+A3 preexistentes); suite 599 passed en `1f5fdac`. La versión nueva está instalada en
  raíz aislada; **el repo sigue en v6, la activación de la v7 es decisión del dueño**. Última
  feature del epic; **siguiente: `closure.md` de 003-007 y cierre/integración de epic-003
  (decisión del dueño)**.

- 2026-10-08 — 003-006-runtime-adoption cerrada (epic 003): activación **por proyecto**
  hacia raíz aislada (`cdad-activate.py`; determinista, no-clobber, contención de ruta;
  nunca HOME), `receive` y continuidad en el ciclo, re-adopción v5 (`d958672`) y v6
  (`abcd4d3`). Uso real: RU-1 (hook CC resolvía el clasificador desde HOME → fail-closed →
  `5c09770`) y RU-2 (rechazo dejaba cuerpo huérfano → todo-o-nada `abcd4d3`); `reconcile =
  received` idempotente; rotación correcta. Límites: Claude Code (mezcla de versiones,
  hooks sin confianza), Codex (catálogo ambiguo), T4-REF (alta). Suite 567 passed (926 s)
  en `abcd4d3`; validadores 141/2 preexistentes; sin CI. **v6 con activación pendiente del
  dueño.** Última feature del epic; **siguiente: cierre/integración de epic-003 (decisión
  del dueño)**.

- 2026-10-07 — 003-004-context-continuity cerrada (epic 003): CLI read-only
  `cdad_continuity.py` (write-ahead/idempotente, `reconcile` como oráculo, `resume`
  on-demand, `trigger` como señal); nunca escribe el state (single-writer = orquestador).
  T1–T3 con review-fix, T4 con uso real (RU-1 defecto de integración real → fix `0005128`;
  RU-1b `no_op: true`; RU-2 rotación en frío, P2/P3). Gate 523 passed (786 s) en worktree fijado a `6110e07`, stdin cerrado; `validate-consistency.sh` 142 PASS / 1 FAIL (F011 `validate-subagents.sh`, preexistente: `install.sh --check` contra copias instaladas; `validate-odoo-specialization.sh` PASS en árbol limpio); validadores con los
  2 FAIL preexistentes. Última feature del epic; **siguiente: cierre/integración de
  epic-003 (decisión del dueño)**.
- 2026-10-07 — 003-003-progress-guards cerrada (epic 003): guard determinista
  read-only (`classify`/`preflight` consultivo/`record`/`budget` durables/escalado con
  tabla cerrada); el juicio en el orquestador; nunca escribe el state. T1–T4 con
  review-fix y T4 aprobada (0 bloqueantes, 4 mutaciones). Uso real honesto: no detectó
  los C1/C2 reales; 2 falsas alarmas por progreso de grano grueso; corrección del
  dueño → C1/C2 artefactos del despacho con `opencode run`, G2 retirada, G1 a media.
  Versión operativa `939f501`; suite de cierre 487 passed (`87d91b2`); sin CI. Siguiente:
  003-004-context-continuity (epic 003).


- 2026-10-06 — 003-002-artifact-tools cerrada (epic 003, reactivado): CLI de
  recepción/materialización/evidencia con recibo mecánico que nunca aprueba; T1–T4
  con review-fix (T3 en 3 rondas hasta el remedio de clase fail-closed); primer uso
  real del flujo (bytes idénticos, idempotente) + smoke instalado; un solo escritor
  del state (orquestador). Suite 439 passed (`d7ffbcc`); validadores 141 PASS / 2
  FAIL preexistentes (F011-A drift de HOME, F011-B A3); sin CI. epic-004 cerrado
  (2026-10-05).

- 2026-10-05 — 004-003 cerrada: T1–T5 y T7 cerradas, T6 condicional; brecha D8
  cerrada (primer paquete v2 del architect); AC-7 eximido por decisión del dueño
  (141 PASS / 2 FAIL preexistentes). Suite 364 passed en `287f6c7`; instalación
  aislada PASS (303 grupos). Memory Bank aprobado por <owner>. Siguiente: cierre de
  epic-004.

- 2026-09-29 — 004-001 T6 cerrado: GREEN (09d675e, GLM vía OpenCode orquestado por Claude) + review-7 (approved-with-amendment) + enmienda del oráculo stale de 003-001 (00da41d). Suite 98/98. Sigue T7 (asserts de garantía PD-10 + recorrido de capacidad PD-11) y cierre de 004-001.
- 2026-09-29 — 004-001 T7 cerrado: PD-10 (33bf757, c9f1448), PD-11/12 estático (881830e) + recorrido vivo de 5 roles con 0 denegaciones (evidence/t7-live-walk.md). Suite 120/120. T1–T7 completos; pendiente el cierre de la feature (criterios de aceptación, Memory Bank).
- 2026-09-29 — 004-001 cerrada: criterios 1–7 en ✅ (closure.md),
  suite 132 passed tras `5e12c0f`, PD-17 T1–T7 completo en
  c0-dispatch-record.md. Merge y Memory Bank aprobados por <owner>. Siguiente: 004-002 (recorrido CDAD con paquetes).
