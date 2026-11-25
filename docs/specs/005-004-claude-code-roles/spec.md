# Spec draft — 005-004-claude-code-roles

**Feature ID:** `005-004-claude-code-roles` · **Epic:** `epic-005-real-operation` · **Etapa:** 2 (specification), subetapa `draft`. **Estado: DRAFT — SIN APROBAR.** Lo aprueba, **junto con el plan y en una sola acción**, el **orquestador OpenCode** bajo la **HITL delegada del epic-005** (`docs/epics/epic-005-real-operation/execution.md`), o el **dueño**; el **architect no aprueba su propia propuesta** (anti-sesgo, `sources/roles/architect.md`; ADR-003: el architect entrega TEXTO FINAL y el orquestador lo materializa). **Este texto no lleva marca de aprobación.**

**Contrato vigente:** `docs/epics/epic-005-real-operation/plan.md`, **fila 10** (`:43`), sha256 `b22bc687e327c8524ab55f44ae8df65b06076bcc628e373b5e274a54906bec16`, más la sección «Ajuste de los ciclos pendientes» (`:77-78`, 005-004) y el encargo del paquete de draft (`005-004-claude-code-roles-architect-draft-001`).

**Insumos:** el informe de discovery ya recibido, materializado y verificado (`docs/specs/005-004-claude-code-roles/discovery.md`, secciones (a)-(g)). **El discovery no se repite:** se resuelve por referencia. Los cuatro VERIFY abiertos del discovery §1.6 y las decisiones D-i..D-iv del §(e) se resuelven o se conservan en §6 y §10.

**Anonimización (regla del dueño, obligatoria):** todo dato de instalación se escribe con `<home>`, `<repo>`, `<tmp>` y `<ses-…>`; no hay rutas absolutas del dueño ni ids crudos de sesión en documentos versionados (el mapa real vive en `.cdad/local/`, fuera de git). La exposición del discovery §3 **no se repite**.

**Frescura del insumo (verificada):** el producto instalado al empezar es la versión declarada por el marcador de la instalación (`9d89a4b…`); `git diff --name-only 9d89a4b HEAD` **no** toca ningún archivo fuera de `docs/` (**0** rutas de producto) ⇒ el discovery, observado con el mismo producto, sigue vigente; el árbol avanzó sólo en documentos.

---

## 1. Descripción funcional

La feature cierra la fila 10 del plan del epic: **que los roles CDAD estén activos en Claude Code para este proyecto** y que un **ciclo corto real**, despachado desde Claude Code con la versión instalada al empezar, se **reciba por el flujo CDAD** — sin tocar HOME salvo decisión del dueño.

El **recorrido de uso** (del discovery §(b), R1–R7, con las precisiones que este contrato fija):

1. **Petición (una frase).** El dueño pide, en una sesión de Claude Code: «usá CDAD en este proyecto para una unidad corta».
2. **Orientación.** El coordinador (la sesión de Claude Code) arranca con la **vista compacta** instalada — `cdad_packet.py status --project-root <repo>` (`skills/cdad-cycle/references/project-start.md:213-230`) — sin reconstruir el CLI ni leer el state entero.
3. **Versión.** Comprueba la versión de lo que va a usar y **declara el veredicto**. Aquí está la pieza que hoy falta: el comprobador tiene patas **project/agents/CLI**, pero la pata «agents» resuelve el manifiesto derivado de **OpenCode** (`skills/cdad-cycle/scripts/cdad-version-check.py:74-84,110-123`) ⇒ **no existe pata para los agentes de Claude Code** (discovery §3.2). El dueño de la spec pide cerrarla (PD-3).
4. **Registro del despacho.** Registra el intento con `runtime: claude-code` por `prepare --record-dispatch` (ledger I8) con `model_configured`/`model_reported` y `provenance` (`skills/cdad-cycle/references/cli-delegation.md:105-106`).
5. **Rol en Claude Code.** Invoca el rol como **subagente nativo** `cdad-<role>` con la herramienta de despacho real (PD-1). El trabajo del rol corre **en Claude Code**, con los agentes instalados.
6. **Recepción CDAD.** Persiste el texto final del subagente como parte (`role-report`) y llama `cdad_result.py receive`; el recibo durable queda con `semantic_status: "pending"` (`skills/cdad-cycle/scripts/cdad_result.py:528-575`).
7. **Re-entry.** `reconcile`, verificación contra el contrato y decisión del gate: el **coordinador es el escritor único** del state.

El resultado es **comportamiento observable sobre ese recorrido**, no un porcentaje de cobertura ni una cifra de ahorro. Lo que no se puede observar se conserva `unknown` **con causa** (PD-8).

Además de ejecutar el recorrido, la feature **reconcilia tres enunciados del propio producto que hoy no son ciertos** y que un coordinador de Claude Code leería como fuente:

- la **herramienta de despacho** declarada por la fuente del adaptador y por los derivados (`Task`) no es la que usan los transcripts reales (`Agent`) (discovery §1.6, incoherencia 1) → PD-1;
- el adaptador afirma que «the installer STRIPS the model field at install time» y **el instalador no quita nada** (copia los bytes staged con `cp -p`; `install.sh --help`: «the installer transforms nothing»): la diferencia de tamaño observada proviene del **perfil de generación** (discovery §1.6, incoherencia 2) → PD-2;
- bajo el perfil vigente `basic` no hay modelo por rol y la invariante reviewer≠implementer **no** la garantiza el instalador, pero la exención vive sólo en el guard y en un ADR (discovery §1.5) → PD-5.

---

## 2. Contrato (interfaces y afirmaciones verificables)

| Superficie | Comportamiento contratado |
|---|---|
| **Declaración de la herramienta de despacho** (adaptador fuente + generador + agentes derivados) | La herramienta de despacho de subagentes que declaran los agentes de Claude Code es la **real observada** (`Agent`, con `subagent_type: cdad-<role>`). Se declara **una vez** en el generador y el adaptador la enuncia; los derivados la llevan. El lado OpenCode conserva su nombre. |
| **Enunciados del adaptador sobre el instalador** (`sources/agents/adapters/claude-code.md`) | El instalador **despliega los bytes staged sin transformarlos**; la diferencia de tamaño que se observó proviene del **perfil de generación** (`basic` ⇒ línea `model:` ausente generada así), no de un `strip`. No queda ninguna afirmación de `strip` en el producto. |
| **Procedencia de modelo bajo `basic`** (adaptador + registro I8) | Bajo `basic` no hay modelo por rol: el modelo del despacho se **declara por llamada** cuando importa (par de revisión) y el despacho registra `model_configured`/`model_reported` con `provenance`; la invariante reviewer≠implementer **no** se presenta como garantizada por el instalador (exención **explícita**, por referencia). |
| **Chequeo de versión** (`skills/cdad-cycle/scripts/cdad-version-check.py`) | Incorpora una **pata Claude Code declarada y aditiva**: lee el marcador de la raíz de instalación detrás de los agentes CC, **participa en el veredicto sólo cuando una instalación CC es detectable**, nunca cruza una frontera de instalación, y **no altera** los cuatro veredictos ni el `rc` existentes. |
| **Mapa de hooks de CC** (adaptador + generador) y su **verificación** | El mapa (qué rol lleva hooks, qué `matcher`, qué modo del guard y qué raíz resuelve el comando) se declara en su dueño y los consumidores lo **referencian**; las **decisiones** del guard para cada rol se pueden **ejecutar sin una sesión CC viva** con cargas PreToolUse sintéticas. |
| **Recorrido real corto** (gate) | Una sesión de Claude Code despacha un ciclo corto con la versión instalada al empezar y **recepción CDAD** (I8 `runtime: claude-code` → rol nativo → `receive` → `reconcile`), declarando fricciones y desconocidos. |
| **Sin infraestructura nueva** | No hay adaptador CC, activación CC, state/ledger nuevo, scheduler ni UI: se **reusan** paquete, I8, `receive`, `materialize`, `reconcile` y la vista compacta. |

---

## 3. Postcondiciones (numeradas y verificables)

**PD-1 (herramienta de despacho real: `Agent`, y cómo se verifica).** Los agentes de Claude Code declaran como herramienta de despacho de subagentes la **observada en ejecuciones reales**: `Agent` (con `subagent_type: cdad-<role>`), no `Task`. La declaración vive **una vez** en el generador de agentes y el adaptador la enuncia; los agentes derivados la llevan (salida declarada de `scripts/cdad-generate.py`, `Makefile:1-6`). El lado **OpenCode conserva** su nombre (`skills/cdad-cycle/references/opencode-delegation.md`). Verificable: (i) el derivado `agents/claude-code/cdad-orchestrator.md` declara `Agent`; (ii) ninguna salida CC declara `Task` como herramienta de despacho (aserción del validador del repo, `tests/validate-consistency.sh`) — **hoy la línea `tools:` del orchestrator es la única no asertada**: `tests/test_packet_prepare.py:675-688,819-835` fija exactamente las líneas de los **10** agentes con/sin guard y el orchestrator queda fuera de ese conjunto, así que la aserción nueva lo cubre; (iii) el adaptador, `skills/cdad-cycle/references/claude-code-delegation.md:7-26` y `SKILL.md:500-501` nombran la **misma** herramienta; (iv) `make agents` es **idempotente** (la segunda corrida no cambia bytes) y los `tools:` de los 10 agentes con/sin guard **siguen exactamente** como hoy. *(Hoy el derivado declara `Task`: `agents/claude-code/cdad-orchestrator.md:4`; los transcripts reales usan `Agent` — discovery §1.6 y §4. Es **corrección de texto y de verificación**, no de arquitectura, como fija el encargo.)*

**PD-2 (afirmación del instalador corregida: no hay `strip`, la causa es el perfil).** Ningún documento versionado afirma que el instalador **quite o recorte** el campo `model:`. El adaptador enuncia el **mecanismo real**, consistente con el propio instalador: los agentes se despliegan **copia de los bytes staged** (`install.sh:742-796`, `cp -p`) y el instalador **no transforma** el contenido (`install.sh:388-396`: «The staged bytes already carry the generation-time profile (`model:` line) … the installer transforms nothing»); la observación de origen («los instalados son más chicos por la línea `model`») es cierta y su causa es el **perfil de generación**: `cdad_model_claude` devuelve vacío bajo `basic` (`scripts/cdad-models.sh:112-115`) y el generador **omite** la línea cuando el modelo es vacío (`scripts/cdad-generate.py:489-510`). Verificable: (i) **barrido**: la afirmación `strip` no existe en `sources/`, `skills/` ni `install.sh` (la ocurrencia actual vive en `sources/agents/adapters/claude-code.md:15-17` y en el comentario del generador `scripts/cdad-generate.py:443-446`); (ii) un **focal instala en una raíz aislada** (`CDAD_INSTALL_ROOT`, **nunca** HOME) y comprueba que los bytes desplegados de los agentes CC **son** los bytes staged (sin transformación), con control positivo de perfil que produce `model:` (la línea viaja) y control del caso `basic` (la omite el **generador**); (iii) la autoridad del modelo esperado por perfil sigue siendo `scripts/validate-subagents.sh` y `scripts/cdad-models.sh` (**se referencian, no se copian**).

**PD-3 (pata Claude Code del chequeo de versión, aditiva y declarada).** `cdad-version-check.py` incorpora una **pata CC**: informa la versión de la **raíz de instalación detrás de los agentes de Claude Code**, resuelta desde el **registro de activación** del runtime cuando existe y, si no, desde el directorio global de agentes CC del runtime (patrón del propio archivo, `cdad-version-check.py:74-84`). Reglas: (a) la pata **participa en el veredicto sólo cuando una instalación CC es detectable**; (b) cuando **no** lo es, imprime una línea declarada de ausencia y los **cuatro veredictos y sus `rc` no cambian** (regresión); (c) **nunca** cruza una frontera de instalación (comportamiento F2 ya documentado, `:16-19`) ni lee el manifiesto derivado de OpenCode para inferir el lado CC; (d) una marca faltante es `unknown` **con causa**, nunca `0` ni una versión prestada. Verificable: focal con **fixtures de raíz** (con y sin agentes CC); regresión: sin agentes CC, veredicto y `rc` idénticos a hoy con la línea nueva declarada. *(Cierra, además, la deuda **D-3 de 005-007** —«ruta del CLI en Claude Code», `docs/specs/005-007-progressive-planning/spec.md:147,180`— en su parte de comprobación: la ruta del CLI es el árbol de skill instalado, `discovery.md:99-103`.)*

**PD-4 (hooks de CC: mapa declarado una vez y decisiones verificables sin sesión viva).** El **mapa por rol** (qué roles llevan hooks, sus `matcher`, el modo del guard y la raíz que resuelve el comando del hook) se declara **una sola vez** en su dueño —el adaptador fuente `sources/agents/adapters/claude-code.md:18-25,28-43` y el generador (`scripts/cdad-generate.py:458-486`)— y el consumidor `skills/cdad-cycle/references/claude-code-delegation.md:41-61` lo **referencia** (hoy describe globs **legacy** `src/**`/`lib/**` mientras el guard v2 clasifica con la política del proyecto, acota `Grep`/`Glob` y **falla cerrado** sin clasificador: `scripts/claude-code-path-guard.sh:50-70,134-138,176-230`). Las **decisiones** del guard para cada rol se **ejecutan sin una sesión CC viva**, alimentando cargas PreToolUse sintéticas con `CLAUDE_PROJECT_DIR` apuntando a un proyecto fixture (`scripts/claude-code-path-guard.sh:50-53`; patrón ya existente en `tests/test_005_008_t1_nested_tests.py`): implementer `Edit` sobre test → bloquea (`rc 2`); test-writer `Read`/`Grep`/`Glob` sobre implementación → bloquea; test-writer `Edit` fuera de tests → bloquea; `Grep`/`Glob` del test-writer sin `path` acotado → bloquea; roles sin hooks → sin barrera de ruta; rol desconocido → **fail-open** (`:431-434`). **Declarado explícitamente:** esto verifica las **decisiones del guard**, **no** que Claude Code honre `exit 2` ni que los hooks del frontmatter se apliquen a los subagentes nativos (VERIFY conservados, PD-8). No se habilita ningún hook `Bash` (retirado por decisión del dueño 2026-09-29; verificado por `tests/validate-consistency.sh:195-203`).
**Enmienda de la revisión (2026-10-13). Sin repetir evidencia:**
- **Ya cubierto, solo se referencia:** las decisiones del guard contra implementación y tests ya están cubiertas por `tests/test_004_002_t5_runtime.py`, los casos `pd8_i10_c2_*` (lectura de implementación, `Grep`/`Glob` acotados y sin acotar, edición de tests por el implementer, política inválida, CLI no encontrable), y por `tests/test_005_008_t1_nested_tests.py`.
- **Lo que agrega el focal nuevo:**
  - el rol desconocido con fail-open;
  - los roles sin hooks;
  - que el frontmatter de hooks de los agentes de Claude Code generados (`matcher`, modo y comando) coincida con el mapa declarado en su dueño.
- Además, el consumidor se corrige por referencia.

**PD-5 (procedencia de modelo y versión bajo el perfil vigente).** Bajo el perfil **`basic`** los agentes CC **no** llevan `model:` (tres evidencias independientes: marcador de perfil, `profile` del manifiesto de propiedad y los propios agentes) y, por tanto, **el instalador no garantiza la invariante reviewer≠implementer**; el guard anti-sesgo **exime `basic`** de forma explícita (`scripts/validate-subagents.sh:212-213,247-257`; trade-off en ADR-007). La feature **declara, en los dueños y no en una copia nueva**: (a) que el modelo de un despacho crítico se **declara por llamada** (parámetro `model` de la herramienta de despacho; mecanismo **observado** en los transcripts reales, discovery §1.5/§4); (b) que la exención es **explícita y visible** (nunca silenciosa); (c) que el despacho registra `model_configured`/`model_reported` con `provenance`, y `null`/`unknown` **con causa** cuando no se observó. Verificable: el enunciado del adaptador; la exención sigue enunciada en su fuente; y los registros I8 del recorrido (PD-6) declaran los campos de modelo con procedencia, con el modelo declarado de la revisión **distinto** del de la implementación, o la ausencia declarada como `unknown` **con causa** (nunca presentada como invariante satisfecha).

**PD-6 (recorrido real corto despachado desde Claude Code, con recepción CDAD).** Un **ciclo corto real** corre de punta a punta con la versión instalada al empezar:
- el coordinador corre desde un **directorio ya confiable** y pasa `--project-root <repo>` explícito (proyecto independiente del cwd del coordinador; **no** se cambia la confianza de carpeta de este proyecto);
- orienta con la **vista compacta** (`status`) y comprueba la versión (**con** la pata CC de PD-3), registrando el veredicto;
- registra el intento por `prepare --record-dispatch` (I8) con `runtime: claude-code` y procedencia de modelo;
- invoca el rol como **subagente nativo** `cdad-<role>` con la herramienta de PD-1, declarando el modelo en el despacho crítico de revisión;
- persiste la entrega como parte `role-report` y la recibe con `cdad_result.py receive` → **recibo durable** con `semantic_status: "pending"`;
- re-entra (`cdad_continuity.py reconcile`), verifica contra el contrato y decide el gate; el coordinador es el **escritor único** del state.
- **Evidencia:** `.cdad/executions/<exec>/dispatches/<attempt>.json` (I8 con `runtime: claude-code`), `receipt.json`, la transición del state y las filas del transcript que exponen la señal durable (tipos de subagente y `message.model`; el contrato del adaptador exige identidad **sin** fallback a un agente genérico, `cli-delegation.md:95-99`).
- **Declarado:** `completed`/recibo **no** aprueban el gate (el recibo queda `pending`); el recorrido **no** se presenta como repetible sin asistencia si hubo fricciones (se registran); una sesión separada **no** es un sandbox (`cli-delegation.md:172-183`).
- **Enmienda de la revisión (2026-10-13). Coordinador y versión:**
  - **Quién coordina (segunda enmienda, 2026-10-13):** una sesión **nueva** de Claude Code, sin el contexto de la conversación del orquestador Claude, lanzada con una instrucción breve («usá CDAD en este proyecto para una unidad corta»), con las skills y los agentes instalados, desde el directorio confiable y con `--project-root`. El orquestador Claude la lanza, mide su transcript y revisa la evidencia; **no coordina**. Si el coordinador ya conoce el recorrido, el ciclo prueba que las piezas encajan, no que un usuario de CDAD en Claude Code llegue al resultado. El orquestador OpenCode no puede coordinarlo: solo una sesión de Claude Code invoca subagentes nativos.
  - **Paso a (gate de cierre).** El ciclo usa la versión instalada al empezar: CLI y agentes de Claude Code de la instalación global. Lo que T1–T4 cambian todavía no está instalado. Por eso la pata Claude Code de PD-3 se ejecuta desde el artefacto del repo, en el commit de cierre, contra la instalación, y se declara así. Es el mismo criterio que el medidor de 005-003.
  - **Paso b (después del despliegue que decida el dueño).** Una confirmación corta con el CLI instalado: el veredicto de versión con la pata Claude Code y el orchestrator de Claude Code declarando `Agent`. No es gate de cierre, igual que el paso b de PD-10 de 005-009.

**PD-7 (frontera de HOME y cruces del dueño declarados).** El recorrido y su verificación **no escriben** en HOME: no cambian `<home>/.claude*`, `<home>/.agents`, `<home>/.config/opencode` ni la confianza de carpeta (`<home>/.claude.json`). Verificable: (i) el diff del repo contiene **sólo** los artefactos declarados por la feature; (ii) las huellas de la instalación (marcador de versión, manifiesto de propiedad, agentes, skills y el guard instalado) quedan **sin cambios** (comparación de bytes antes/después); (iii) los cruces reservados —**confiar la carpeta de este proyecto**, **copias viejas/despliegue en HOME**, **emisión de activación de proyecto para CC**, **activar versiones en el repo real**— se declaran **BLOQUEO con responsable (dueño)** y **no** se ejecutan.

**PD-8 (lo no observable se conserva, con causa).** Quedan `unknown` **con causa**, nunca `0` ni una cifra sustituida ni un ahorro prometido: (i) si Claude Code honra `exit 2` de un hook en modo no interactivo; (ii) si los hooks declarados en el frontmatter se aplican a los subagentes nativos; (iii) qué modelo hereda un subagente sin `model:` (el ajuste de sesión declara un modelo; la herencia no se probó); (iv) la medición de contexto **por rol del lado CC** con el instrumento entregado (el medidor de 005-002 lee el store de OpenCode: **no hay adaptador CC**; los transcripts JSONL de CC tienen la materia prima, pero **no** hay adaptador). La atención humana, el costo facturado y la ventana real siguen no observables (heredado de `docs/specs/005-007-progressive-planning/discovery.md:409-410`).

**PD-9 (fuente única: la spec no agrega una segunda copia de una regla existente).** Cada regla con dueño se **referencia**: el contrato de roles (`sources/roles/*.md`), la política única de evidencia de tests (005-005 PD-8, `docs/specs/005-005-adoption-coherence/spec.md:151-171`), la orientación y la vista compacta (005-003), la planificación progresiva y el tamaño de unidad (005-007, `docs/specs/005-007-progressive-planning/spec.md:42-46`), la interfaz de delegación y su vocabulario de terminación (005-009/005-010, `cli-delegation.md:25-73`), el mapa de modelos (`scripts/cdad-models.sh`, única fuente), la exención anti-sesgo (`scripts/validate-subagents.sh`, ADR-007) y la resolución de raíces del guard (`skills/cdad-cycle/references/runtime-adoption.md:21-39,64-80`). **Ninguna** se re-enuncia como texto normativo nuevo; los contratos de 005-005/005-009/005-010 **no** se reabren.

**PD-10 (registro de transiciones: determinación explícita y deuda con condición de cierre).** El **registro automático de transiciones** (recepción, avance de etapa, cierre de feature) **no** entra en esta feature. **Determinación explícita** (lo que el encargo exige): el recorrido de Claude Code **sí** pasa por `receive`/`materialize` usando la **interfaz entregada** —la tabla cerrada ya admite el `role-report` del architect (`skills/cdad-cycle/assets/artifact-policy.json`; `cdad_result.py:632-656`) y el recibo exige el paquete activo en `dispatched` (`cdad_result.py:528-532`), que produce `prepare --record-dispatch`—, **pero la preparación de la parte y del descriptor de recepción es manual hoy** (evidencia: `.cdad/local/receive-005-003.sh`, que copia el texto final al buzón y escribe el descriptor con `source.kind: staged-file` a mano). Por tanto: la recepción del recorrido **no es de intervención cero**, y **no se incluye ninguna pieza mínima** de esa operación, con fundamento: (1) el contrato entregado ya admite la entrega de CC (parte `role-report` + recibo `pending`); (2) la automatización pertenece a la unidad correctiva 005-012 (fila 12 del plan del epic, enmienda del 2026-10-13) y el alcance del encargo la excluye; (3) incluirla aquí crearía un **segundo productor** del camino de recepción/registro. **Condición de cierre de la deuda** (spec §8 D-2): la unidad correctiva entrega un camino de preparación/registro que elimina el descriptor escrito a mano, verificado con un ciclo real cuya recepción sea de **intervención cero**.

**PD-11 (aceptación proporcional; las reservas del dueño son BLOQUEO, no verde).** La aceptación declara, por cada afirmación, **productor del insumo**, **actor evaluador** y **evidencia** (reusa la receta proporcional del discovery §(f), sin duplicarla). Se evidencian dentro de la feature: el contrato (los focales de T1..T4) y la integración (el recorrido de PD-6). Son **BLOQUEO con responsable (dueño)**, nunca verde por proximidad: confiar la carpeta de este proyecto, copias/despliegue en HOME, emitir la activación de proyecto CC y activar versiones en el repo real. Si falta cuenta/cuota para la corrida real, **BLOQUEO declarado** (heredado de `005-007/discovery.md:350-352`), no verde.

---

## 4. Invariantes verificables

- **INV-1 (autoridad y anti-sesgo).** El architect **no** aprueba su propuesta (esta spec sale **sin** marca de aprobación); la aprobación y la revisión independiente se conservan; la **familia/modelo** del reviewer ≠ la del implementer **donde el despacho la declara** (PD-5); el test-writer **nunca** ve la implementación, garantizado por el guard (verificado en PD-4) y no por convención.
- **INV-2 (fuente única).** Una fuente editable por regla; los consumidores **referencian**; `agents/` es **salida declarada** de `scripts/cdad-generate.py` (`Makefile:1-6`) y **no** se edita a mano (PD-9).
- **INV-3 (fail-closed y ausencia ≠ coherencia).** Sin clasificador de política, el guard CC **bloquea sin fallback** (`claude-code-path-guard.sh:134-138`); sin instalación CC detectable, la pata CC **no** aporta un veredicto favorable (PD-3); una marca de versión faltante es `unknown` con causa, nunca un valor fabricado (PD-8).
- **INV-4 (compatibilidad).** Sin agentes CC, los cuatro veredictos/`rc` del comprobador **no cambian**; los derivados CC cambian **sólo** en los campos declarados (la línea de herramientas) y `make agents` es idempotente; un paquete sin los campos nuevos se emite **byte-idéntico** (extensión aditiva y declarada, patrón de 005-003 T6/005-007).
- **INV-5 (sin valores del host y sin escrituras en HOME).** Sin rutas absolutas del dueño, sin ids crudos de sesión, sin rutas de HOME en producto ni en documentos versionados; el mapa real en `.cdad/local/`; **sin** desplegar, **sin** tocar HOME, **sin** `git push`, **sin** escribir la base real de sesiones.
- **INV-6 (desconocido conservado).** Lo no observable queda `unknown` **con causa**, nunca `0` ni un subtotal presentado como total (regla de 005-002, PD-8).
- **INV-7 (sin cambio de versión en silencio).** La pata CC **nombra** la raíz/versión cuando difieren y nunca presta una versión de otra instalación (PD-3; patrón de 005-005 PD-13).
- **INV-8 (honestidad de alcance).** Una sesión o CLI separado **no** es sandbox; una delegación **no** amplía autoridad ni alcance; el **worker no escribe** el state; el recibo `pending` **no** aprueba un gate (`cli-delegation.md:172-183`).

---

## 5. Criterios de aceptación medibles

La aceptación es **comportamiento observable sobre el recorrido de §1**, no un porcentaje de cobertura.

1. **AC-1 (herramienta de despacho).** El derivado `agents/claude-code/cdad-orchestrator.md` declara `Agent`; el validador del repo **falla** si algún agente CC declara `Task` como herramienta de despacho; el adaptador, el reference de delegación y `SKILL.md` nombran la misma herramienta; `make agents` no cambia bytes en una segunda corrida. *(Regresión: el lado OpenCode sigue declarando su nombre.)*
2. **AC-2 (enunciado del instalador).** El barrido no encuentra ninguna afirmación de `strip`/«quit the model field»; el adaptador enuncia el mecanismo real y coincide con `install.sh --help`; el focal de **raíz aislada** demuestra que los bytes desplegados son los staged (sin transformación) con control positivo de `model:` y el caso `basic` explicado por el perfil; `scripts/validate-subagents.sh` sigue verde.
3. **AC-3 (pata CC del chequeo de versión).** Con una instalación CC detectable, el comprobador informa la versión del lado CC y participa en el veredicto; **sin** `.claude/agents`, veredicto y `rc` son **idénticos** a hoy con la línea nueva declarada; una marca faltante produce `unknown` **con causa** (no `0`), y nunca se lee el manifiesto de OpenCode para inferir el lado CC.
4. **AC-4 (hooks verificables sin sesión viva).** El focal **ejecuta** el guard con cargas sintéticas y reproduce las decisiones por rol de PD-4 (bloqueo/`rc 2` y permisos), con el caso de rol desconocido **fail-open**; el mapa del consumidor ya no describe los globs legacy y **referencia** al dueño; no se habilita ningún hook `Bash`.
5. **AC-5 (procedencia de modelo/versión bajo `basic`).** El enunciado del adaptador declara la ausencia de modelo por rol, la no-garantía de la invariante y la exención **explícita** por referencia; los agentes CC instalados siguen **sin** `model:` bajo `basic` (regresión); en un perfil que sí fija modelos, `scripts/validate-subagents.sh` exige reviewer y implementer distintos (por referencia, sin copia).
6. **AC-6 (recorrido real corto).** La evidencia del recorrido existe y es coherente: I8 con `runtime: claude-code` y procedencia de modelo; recibo durable `semantic_status: "pending"`; transición del state por el coordinador (escritor único); el veredicto de versión se registró **con** la pata CC; las fricciones (incluida la preparación manual del descriptor) están declaradas.
7. **AC-7 (frontera de HOME y reservas).** Las huellas de la instalación quedan sin cambios; el diff del repo se acota a los artefactos declarados; los cuatro cruces del dueño están declarados **BLOQUEO** y no ejecutados.
8. **AC-8 (desconocidos y cierre).** Los cuatro desconocidos de PD-8 se conservan `unknown` con causa, sin cifras ni ahorros inventados; **suite completa una vez** por quien cierra en un worktree fijado al commit de cierre; `make validate` sin fallos nuevos; commits de cada rol; sin `--no-verify`, sin push, sin desplegar.

---

## 6. Decisiones (con fundamento)

- **D-1 (cuerpo de la feature: enfoque B del discovery).** Roles CDAD **activos en Claude Code** por el mecanismo **nativo** (`Agent`/`subagent_type: cdad-<role>`, subagentes `cdad-*` **instalados**) más el mínimo de verificación y un ciclo corto real; se **reusan** paquete, I8, `receive`, `materialize` y `reconcile`. *Fundamento:* es lo que responde a la letra de la fila 10 («despachado **desde** Claude Code», «roles activos **en** Claude Code **para este proyecto**») y lo que el discovery §(c)/(d) eligió; ya hay 11 agentes instalados y 6 llamadas nativas históricas. *Alternativas descartadas:* enfoque A (adaptador CC) y enfoque C (artefactos de proyecto CC) → D-10 y D-9.
- **D-2 (la herramienta de despacho real es `Agent`).** Se corrige la declaración a `Agent` en el generador, la fuente del adaptador y los derivados; el lado OpenCode conserva su nombre. *Fundamento:* los transcripts reales usan `Agent` con `subagent_type` (discovery §1.6/§4) y el reference y `SKILL.md` ya dicen `Agent`; el derivado es el outlier. **VERIFY abierto, no bloqueante:** si CC aceptara además `Task` como alias, declarar la real **no** quita capacidad. Es **corrección de texto y verificación, no de arquitectura** (encargo).
- **D-3 (la afirmación del instalador se corrige, no el instalador).** Se elimina la afirmación de `strip` y se enuncia el mecanismo real (despliegue de bytes staged sin transformación; la causa de la diferencia es el **perfil de generación**), con **verificación en raíz aislada**. *Fundamento:* el instalador **no** transforma (`install.sh:388-396,742-796`) y el generador produce la ausencia de la línea vía `cdad_model_claude` vacío; **no se arregla lo que no está roto** ni se toca `install.sh`.
- **D-4 (pata CC del chequeo de versión: aditiva y declarada).** Se extiende `cdad-version-check.py` con una pata que lee la raíz de instalación **detrás de los agentes CC** y **participa sólo si es detectable**; los cuatro veredictos/`rc` existentes no cambian. *Fundamento:* hoy la pata «agents» es la de **OpenCode** (discovery §3.2) y el único camino de verificación CC es `install.sh --check`, que **hoy da `rc 1`** mezclando el perfil local del staging no versionado con la versión (verificado: 342 `OK`, drift en los 11 agentes CC + 11 OpenCode + los árboles de skill). Una pata propia permite comprobar la versión del lado CC **sin** confundir perfil con versión y **sin** reabrir 005-005.
- **D-5 (mapa de hooks: declarado una vez; verificado ejecutando el guard).** El mapa vive en el adaptador + el generador; el consumidor lo referencia; la **verificación** es ejecutable **sin sesión viva** alimentando el guard con cargas sintéticas. *Fundamento:* el guard es un programa autónomo que lee JSON por `stdin` y exporta sus decisiones por `rc`; el patrón de prueba ya existe (`tests/test_005_008_t1_nested_tests.py`). Cierra el VERIFY (iv) del discovery §1.6 **en su parte de mapa**, conservando el resto (PD-8).
- **D-6 (procedencia de modelo: declarar por despacho + exención explícita).** Bajo `basic`, el modelo del despacho crítico se declara por llamada y el despacho lo registra con procedencia; la exención de la invariante es explícita. *Fundamento:* el instalador **no** la garantiza bajo `basic` (`scripts/cdad-models.sh:112-115`; `scripts/validate-subagents.sh:212-213,247-257`) y no se puede dejar implícito (encargo). **Resuelve D-ii del discovery §(e).**
- **D-7 (D-i — el ciclo corre desde un directorio ya confiable con `--project-root`).** Para el recorrido **no** se pide confiar la carpeta de este proyecto: se corre desde un directorio ya confiable pasando `--project-root <repo>`, que es la práctica **observada** en este epic (las sesiones CC del epic corrieron desde el directorio padre, confiable). La confianza de carpeta de **este** proyecto queda **declarada y reservada al dueño** (BLOQUEO). *Fundamento:* `plan.md:43,131`, `execution.md:19-23`; el contrato ya exige `--project-root` explícito (`cli-delegation.md:34`).
- **D-8 (D-iii — no se emite la activación de proyecto para CC por defecto).** `cdad-activate.py --runtime claude-code` **existe** (`scripts/cdad-activate.py:22,126`) pero **no** se ejecuta: emite copias de proyecto y `.cdad/activation.json` bajo el proyecto, y «copias viejas» es **reserva del dueño**; además la guía vigente pide no introducir activación sólo para resolver derivados (`runtime-adoption.md:64-80`; `docs/runtime-adopted-version.md:40-45`). Queda como **decisión del dueño** (BLOQUEO si se pide). *Fundamento:* `execution.md:19-23`; discovery §3.3.
- **D-9 (D-iv — el adaptador Claude Code se registra como incremento nombrado, fuera de esta feature).** No entra (no es necesario para el resultado de la fila 10 y su señal durable/fin de corrida no están verificados). Se registra con sus deltas concretos: señal durable candidata (transcript JSONL) **no verificada en el hecho de fin** ⇒ debe **fallar cerrado**; **identidad del rol** a verificar sin fallback; `--session-id` exige **UUID**; transporte por `stdin` en modo no interactivo **no verificado**; hooks en modo no interactivo **no verificados**; `--permission-mode` y `--dangerously-skip-permissions` **no son sandbox**. *Fundamento:* discovery §2.2/§(c); `cli-delegation.md:93-110,172-183`.
- **D-10 (el registro de transiciones es deuda de la unidad correctiva).** Ver PD-10: se declara **explícitamente** que el recorrido **no** pasa por `receive`/`materialize` sin intervención manual (el descriptor se escribe a mano hoy), que **no** se incluye pieza mínima, y la deuda de la unidad 005-012 (fila 12 del plan del epic) se nombra con **condición de cierre**.
- **D-11 (alcance del enunciado: mínimo, sin plataforma).** Quedan **fuera** el adaptador CC, la activación CC, el registro de transiciones, la medición de contexto del lado CC, la WebUI, CI, sandbox, scheduler, UI nueva y cualquier reescritura de los contratos de 005-005/005-009/005-010/005-001/005-003 (`plan.md:25-28`; `execution.md:19-23`). *Fundamento:* el ajuste del dueño del 2026-10-11 pide conservar el ciclo real y su alcance, teniendo presentes capacidades efectivas, y **no** convertirlo en una integración de WebUI (`plan.md:77-78`).
- **D-12 (fuente única).** PD-9: ninguna regla con dueño se copia; **sin** archivo/asset nuevo salvo lo estrictamente necesario (`project-start.md` §10 se actualiza **por referencia**). *Fundamento:* invariante de fuente única (`docs/specs/004-003-planning-procedures/spec.md:55`; 005-007 PD-12).

---

## 7. Alcance y fuera de alcance

**Dentro.**
1. **PD-1** — herramienta de despacho real (`Agent`) declarada una vez; corrección del generador, del adaptador y de los derivados; aserción del validador.
2. **PD-2** — corrección del enunciado del instalador (sin `strip`) con verificación en raíz aislada.
3. **PD-3** — pata CC (aditiva) del chequeo de versión.
4. **PD-4** — mapa de hooks declarado una vez + verificación ejecutable del guard sin sesión viva.
5. **PD-5** — procedencia de modelo/versión bajo `basic` declarada explícitamente (por despacho + exención visible).
6. **PD-6** — recorrido real corto en Claude Code con recepción CDAD (gate).
7. **PD-7/PD-11** — declaración de la frontera de HOME y de los cruces del dueño como BLOQUEO.

**Fuera.**
- El **adaptador Claude Code** (enfoque A) y su señal durable/fin de corrida (incremento nombrado, D-9).
- **Emitir activación de proyecto para CC** (D-8), **confiar la carpeta de este proyecto** (D-7), **copias/despliegue en HOME**, **activar versiones en el repo real** (reservas del dueño).
- El **registro automático de transiciones** —recepción/avance/cierre— (PD-10/D-10).
- **Medir contexto del lado CC** con el instrumento entregado (PD-8; no hay adaptador CC del medidor).
- WebUI, CI, sandbox, scheduler, plataforma de jobs, UI nueva, comparaciones entre modelos, `git push` (`plan.md:25-28`; `execution.md:19-23`).
- Reescribir los contratos de **005-005**, **005-009/005-010**, **005-001** o **005-003**: esta feature los **referencia** o los **extiende de forma aditiva y declarada**.
- Documentar la instalación CC en el `README.md` (hoy no menciona Claude Code): **no** entra; se registra como deuda (§8 D-5).

---

## 8. Deuda declarada (con condición de cierre)

- **D-1 — Despliegue de CC con una versión nueva y limpieza de las copias viejas de HOME.** Reserva del dueño. *Cierre:* decisión del dueño + `install.sh --check` sin drift atribuible a perfil/versión. Mientras tanto: **BLOQUEO**.
- **D-2 — Registro automático de transiciones (recepción/avance/cierre).** Fuera de esta feature (PD-10/D-10); la recepción del recorrido usa el descriptor escrito a mano. *Cierre:* la unidad 005-012 (fila 12 del plan del epic) entrega el camino de preparación/registro que elimina el descriptor manual, verificado con un ciclo real de recepción de **intervención cero** (fila 12 del plan del epic).
- **D-3 — Adaptador Claude Code (enfoque A) + su adaptador del medidor.** Incremento nombrado (D-9), con sus deltas: señal durable/fin de corrida **a verificar y fallar cerrado**; identidad del rol **sin** fallback; `--session-id` **UUID**; transporte `stdin` en `-p` **a verificar**; hooks en `-p` **a verificar**. *Cierre:* un ciclo correctivo dedicado con su contrato, sobre la interfaz común de 005-009/005-010 (`cli-delegation.md:75-110`).
- **D-4 — Medición de contexto por rol del lado CC.** Fuera de esta feature: el medidor de 005-002 lee el store de OpenCode y no hay adaptador CC (PD-8). *Cierre:* un adaptador del medidor para los transcripts JSONL de CC, con su contrato (`docs/specs/005-002-session-context-meter/spec.md:271-280`).
- **D-5 — `README.md` sin la instalación de Claude Code.** Fuera de alcance (el encargo no lo enumera). *Cierre:* la unidad documental que corresponda, o decisión del dueño; mientras tanto se cita como ausencia declarada, no como coherencia.
- **D-6 — Deuda heredada de `install.sh --check` (`__pycache__` + perfil del staging local no versionado).** Se **cita**, no se reabre: hoy `rc 1` con 342 `OK` y drift explicado (perfil local del staging y `__pycache__` de los árboles de skill). *Cierre:* por su unidad/owner. Nota: la pata CC (PD-3) **no** depende de `--check` para el veredicto de versión.
- **D-7 — VERIFY conservados del discovery §1.6** (exit 2 en `-p`, hooks en subagentes nativos, herencia de modelo). Se conservan citados como desconocidos con causa (PD-8). *Cierre:* una corrida controlada con evidencia cuando exista presupuesto/cuenta, o el incremento D-3.

---

## 9. Referencias (contrato y reglas reusadas)

- **Contrato (fila 10):** `docs/epics/epic-005-real-operation/plan.md:43`; ajuste 005-004 `:77-78`; alcance/fuera del epic `:22,25-28`; criterios del epic `:87-108`; operación `:116-123`; autoridad `:125-131`.
- **Insumo principal:** `docs/specs/005-004-claude-code-roles/discovery.md` — §1 (`:27-152`), §2 (`:154-248`), §3 (`:251-327`), §4 (`:330-356`), §5 (`:359-381`), §6 (`:384-391`), recorrido §(b) (`:395-418`), enfoques §(c) (`:421-433`), propuesta §(d) (`:437-457`), plan §(e) (`:461-509`), aceptación §(f) (`:513-528`), seguimiento §(g) (`:532-544`).
- **Reservas del dueño y criterio de review:** `docs/epics/epic-005-real-operation/execution.md:19-23,48-56,65-75`.
- **Adaptador CC:** `sources/agents/adapters/claude-code.md:9-26` (frontmatter; `Task` en `:13-14`; `strip` en `:15-17`), `:28-43` (permisos), `:45-50` (`Agent`).
- **Generador:** `scripts/cdad-generate.py:443-455` (comentario `strip` `:443-446`; `cc_tools` `:448-455`), `:458-486` (`CC_GUARDS`/`cc_hooks`), `:489-510` (`cc_frontmatter`).
- **Instalador:** `install.sh:45,51-53` (raíz y destinos), `:74` (conteo CC), `:388-396` («transforms nothing»), `:696-700` (staging→destino), `:742-796` (`cp -p`), `:1037-1078` (skills y guard), `:1259-1300` (`check_agent_file`, compara ignorando `model:`), `:1422+`/`:1469` (`check_installed_staging`).
- **Modelos y anti-sesgo:** `scripts/cdad-models.sh:32-39,107-115` (`basic` ⇒ vacío); `scripts/validate-subagents.sh:202-217,234-263` (anti-sesgo y **exención de `basic`**).
- **Guard CC:** `scripts/claude-code-path-guard.sh:16-28` (v2), `:50-53` (`CLAUDE_PROJECT_DIR`), `:57-70,201-230` (modos por clase), `:134-138` (sin clasificador ⇒ bloquea), `:325-434` (legacy + fail-open `:431-434`).
- **Chequeo de versión:** `skills/cdad-cycle/scripts/cdad-version-check.py:1-34` (contrato y veredictos), `:47-56` (layouts), `:74-84` (raíz de los agentes), `:87-108` (raíz de la skill), `:110-123` (proyecto), `:125-168` (`main`).
- **Recepción y materialización:** `skills/cdad-cycle/scripts/cdad_result.py:215-290` (descriptor y partes), `:528-532` (exige `dispatched`), `:561-575` (recibo `pending`), `:632-656` (tabla rol/subfase), `:795-894` (`materialize`); asset `skills/cdad-cycle/assets/artifact-policy.json` (`role-report`).
- **Validador de planes (formato del plan):** `skills/cdad-cycle/scripts/cdad_packet.py:2883-2952` (parseo fail-closed), `:2954-3070` (checks mecánicos), `:3072-3148` (plan de validación por tarea y marcador `detail`), `:3156` (`PLAN_RELPATH_TEMPLATE`), `:3204-3260` (secciones del paquete por tarea).
- **Interfaz de delegación:** `skills/cdad-cycle/references/cli-delegation.md:25-63` (entrada/salida), `:65-73` (vocabulario), `:81-110` (contrato del adaptador y primer adaptador), `:147-158` (configuración), `:172-183` (límites honestos).
- **Delegación nativa en CC:** `skills/cdad-cycle/references/claude-code-delegation.md:7-26` (mecanismo y tabla), `:28-39` (estado en sesiones frescas), `:41-61` (hooks), `:63-69` (profundidad), `:83-92` (verificación); `skills/cdad-cycle/SKILL.md:500-501`.
- **Adopción por proyecto y raíces:** `skills/cdad-cycle/references/runtime-adoption.md:21-39` (emisiones, hook reescrito), `:64-80` (garantías y límites); `scripts/cdad-activate.py:22,126` (`claude-code`).
- **Orientación y arranque:** `skills/cdad-cycle/references/project-start.md:184-211` (un solo chequeo de versión), `:213-230` (vista compacta); `skills/cdad-cycle/references/orientation.md` §1.
- **Planificación progresiva y tamaño de unidad:** `docs/specs/005-007-progressive-planning/spec.md:42-46` (PD-1/PD-3), `:147,180` (**D-3**, que esta feature cierra en su parte de comprobación); `docs/specs/005-007-progressive-planning/plan.md` (formato del bloque).
- **Política única de evidencia:** `docs/specs/005-005-adoption-coherence/spec.md:151-171` (PD-8/PD-9), reusada **por referencia**; equivalencia de evidencia `skills/cdad-cycle/references/re-entry.md:67-79`.
- **Salidas declaradas y validadores:** `Makefile:1-6,12-20`; `tests/validate-consistency.sh:195-203` (CC sin matcher `Bash`); `tests/test_packet_prepare.py:675-688,819-835` (líneas `tools:` de los 10 agentes CC con/sin guard, que el orchestrator no cubre).
- **Autoridad y anti-sesgo:** `sources/roles/architect.md`; ADR-003 (materialización); ADR-007 (perfil `basic`); ADR-008 (límite de familia en CC).

---

## 10. VERIFY: resueltos y conservados

| # | VERIFY del discovery §1.6 / decisión D-i..D-iv | Disposición en esta spec |
|---|---|---|
| 1 | Que CC honre `exit 2` de un hook en modo no interactivo | **CONSERVADO** `unknown` con causa (PD-8); la verificación del guard (PD-4) **no** lo afirma. |
| 2 | Que los hooks del frontmatter se apliquen a los subagentes nativos | **CONSERVADO** `unknown` con causa (PD-8); el recorrido declara la evidencia disponible sin extrapolar. |
| 3 | Qué modelo hereda un subagente sin `model:` | **CONSERVADO** `unknown` con causa (PD-8); se resuelve el riesgo **declarando el modelo por despacho** (PD-5/D-6). |
| 4 | Si el «mapa de qué carga una sesión CC» se puede cerrar sin sesión viva | **RESUELTO en su parte de mapa y hooks**: el mapa se declara una vez (PD-4) y las decisiones del guard se ejecutan sin sesión viva; el **resto** del mapa (aplicación efectiva en CC) se conserva `unknown` (PD-8). |
| D-i | ¿Directorio ya confiable con `--project-root` o pedir confiar la carpeta? | **RESUELTO**: D-7 (correr desde directorio confiable con `--project-root`; la confianza de carpeta queda reservada al dueño, BLOQUEO). |
| D-ii | ¿Modelo por rol por despacho o exención explícita de la invariante? | **RESUELTO**: PD-5/D-6 (declarar por despacho **y** exención explícita; nunca implícito). |
| D-iii | ¿Se emite la activación de proyecto para CC? | **RESUELTO como decisión del dueño, por defecto NO**: D-8 (BLOQUEO si se pide). |
| D-iv | ¿El adaptador CC se registra como incremento nombrado? | **RESUELTO**: D-9/§8 D-3 (incremento nombrado con deltas concretos, fuera de la feature). |

---

## 11. Aprobación

**Estado: APROBADA.** El **architect** no aprueba su propia propuesta (anti-sesgo: entregó esta spec como DRAFT). La **aprobó el orquestador OpenCode** el **2026-10-13** bajo la **HITL delegada del epic-005** (`docs/epics/epic-005-real-operation/execution.md`), **junto con el `plan.md` y en una sola acción**. La cabecera «DRAFT — SIN APROBAR» del rol se conserva como registro de la entrega; el estado vigente es el de esta sección. Rige el **criterio de review vigente del 2026-10-12** (`docs/epics/epic-005-real-operation/execution.md:48-56`). El **orquestador Claude revisa** antes de la etapa 3: en este tramo **no se arranca TDD**.

**Meta de aceptación de la feature (fijada en el contrato, no re-enunciada aquí):** el resultado es el **recorrido real corto despachado desde Claude Code** con la versión instalada al empezar, con **recepción CDAD** — fijado por **PD-6** (orientación por la vista compacta, veredicto de versión con la pata CC de PD-3, registro I8 con `runtime: claude-code` y procedencia de modelo, invocación de un subagente nativo `cdad-<rol>`, recibo durable `semantic_status: pending`, re-entry por el **escritor único** del state), evidenciado por **AC-6**, con **PD-11** (aceptación proporcional; los cuatro cruces del dueño son **BLOQUEO**, nunca verde por proximidad) y **PD-8** (lo no observable se conserva `unknown` con causa). **Sin cifras de ahorro prometidas.** Su gate de cierre es el de T5 (plan §6).

La firma de la aprobación y sus hashes están registrados en `docs/.cdad-state.json` (`stage_history`, `stage: specification`, con `contract_path`/`contract_sha256` y `plan_path`/`plan_sha256`).

Status: Approved by orchestrator OpenCode (epic-005 delegated HITL) on 2026-10-13


## Enmienda 020-002 (2026-11-22) — la pata CC se conserva; los veredictos pasan a tres

Aprobada en `020-002-retire-derived-pins-and-migrate` §3. **PD-3 se conserva
entero**: la pata Claude Code es declarada y aditiva, participa en el veredicto
sólo cuando una instalación CC es detectable, nunca cruza una frontera de
instalación y una marca faltante es `unknown` **con causa**, nunca `0` ni una
versión prestada.

Dos cláusulas se precisan: (a) el conjunto de patas es de tres —agents,
CLI, claude-code—, de modo que «los cuatro veredictos y sus `rc` no cambian»
pasa a **tres**, porque `NO-PROJECT-AGENTS` y `rc=4` se retiran con la pata
`project` (020-002 PC-5); (b) la resolución de la raíz de instalación CC
—registro de activación cuando existe y, si no, la instalación global
detectable— **no cambia**: ya estaba escrita en PD-3 y es la que el comprobador
aplica. Se confirma, no se supersede. La frontera
`F2` y la prohibición de leer el manifiesto derivado de OpenCode para inferir el
lado CC siguen vigentes tal como están escritas.
