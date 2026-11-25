# Project Brief

## Propósito del proyecto

CDAD (Contract-Driven AI Development): metodología + framework de agentes para
desarrollar software con IA bajo disciplina de contratos — spec aprobado, TDD
anti-trampa con sesiones aisladas por rol, review two-layer y Memory Bank.
Para equipos (humanos + agentes) que quieren calidad verificable, no teatro.

## Stack técnico

- **Formato**: markdown (skills + agents frontmatter opencode) + bash + Python 3 (stdlib).
- **CLI canónicos del ciclo** (familia `skills/cdad-cycle/scripts/`, con wrapper fino en
  `scripts/`): paquetes/estado (`cdad_packet.py`), recepción/materialización/evidencia
  (`cdad_result.py`), continuidad (`cdad_continuity.py`), guards (`cdad_guard.py`),
  medición de contexto (`cdad_context_meter.py`), versión (`cdad-version-check.py`),
  renderer de la config de OpenCode (`cdad_opencode_config.py`, dueño único del bloque `agents`);
  generador/activación en `scripts/` (`cdad-generate.py`, `cdad-activate.py`).
- **Instalación**: `install.sh` (copia a `~/.config/opencode/` y `~/.agents/`,
  flags `--check/--force/--uninstall`); agentes generados desde `sources/` a staging
  (nunca editados a mano) e instalados solo desde staging.
- **Tooling de tests**: suite **pytest** (Python) por feature (`tests/test_<feature>_t*.py`,
  RED/GREEN por tarea) + validadores **bash** de consistencia (`tests/validate-*.sh`,
  `make validate`); checks por feature en `docs/specs/<id>/VALIDATION.md`.
- **Lint / type check**: para proyectos Odoo gestionados con CDAD:
  `make lint` (pre-commit-vauxoo) + `make test*` (contrato odoo-make-env).
- **CI**: pendiente (deuda registrada; la suite local hace de gate, ver progress).

## Despacho de encargos y frontera con la instalación

- **El paquete es un artefacto publicado, no un mensaje.** Un encargo CDAD se
  prepara con `cdad_packet.py prepare` y queda en `.cdad/packets/<packet_id>/`
  (`REQUEST.json` + `PACKET.md` canónico). El rol lo admite por una de dos rutas
  exclusivas: **ruta A** (paquete inline completo, comparado byte a byte contra el
  render) o **ruta C** (bloque de identificación + lectura del paquete publicado).
- **Ruta C es la vía de despacho sin retranscribir el cuerpo.** `render --route C`
  emite solo la declaración y un bloque JSON con `project_root`, `packet_id`,
  `execution_id`, `execution_context`, `request`, `packet` y `contract`; no reproduce
  instrucciones, objetivo, entradas, scopes ni cuerpo. Exige el request **publicado**
  en su ubicación canónica, contexto v2 canónico y el `PACKET.md` completo verificado
  contra el render antes de emitir. No modifica archivos ni estado. Base: `010-004`
  (`docs/specs/010-004-packet-dispatch-ergonomics/spec.md` §4.2, PC-01/PC-02).
- **El contexto de ejecución se declara, no se infiere.** Toda publicación nueva
  declara `execution_context` con la forma exacta
  `.cdad/executions/<execution_id>/execution.json` en `REQUEST.json` y en la cabecera
  de `PACKET.md`; toda preparación nueva —ordinaria, sucesora o de recuperación que
  publique generación nueva— usa ejecución **v2**, incluso al continuar un proyecto
  viejo. Los requests históricos v1 se reconocen, validan y reemiten por sus vías
  explícitas; ninguno de esos usos habilita preparación nueva v1.
- **El destinatario del encargo se comprueba en dos niveles, en momentos distintos**
  (`010-002` D3, PC-06..PC-08). **Estático** agente↔rol en la validación compartida:
  `cdad-<role>` exacto o prefijo completo `cdad-<role>-` con sufijo no vacío; un agente de
  otro rol no valida ni produce render válido, y el contraste **no** consulta el stack ni
  acredita que la variante esté publicada. **Contextual** rol/stack/agente solo al publicar
  un request nuevo —ordinario o `prepare --replace-packet`— y al registrar un **intento
  nuevo** de despacho con agente declarado. Toda publicación nueva deriva el agente del rol
  y del stack vigente; el reemplazo **rederiva** y deja de copiar el del predecesor (cubre
  predecesor histórico sin agente y stack cambiado, sin reescribir bytes históricos). La
  recepción de un paquete ya despachado, la repetición idempotente de un registro idéntico
  y la finalización válida del write-ahead **no** se reevalúan contra el stack vigente; un
  intento nuevo con agente declarado sí. `execution_context` exige `agent`, y `agent` sigue
  excluido del render.
- **Mecánico y procedimental se atribuyen donde existen.** Una variante requerida y no
  publicada es **deber procedimental** del orquestador en la vía nativa (comprobar
  publicación, detener y reportar, nunca sustituir en silencio); el rechazo mecánico antes
  de lanzar pertenece **solo** al adaptador externo.
- **El esquema del request describe forma, no autoridad.** `packet-request.schema.json`
  declara `agent` y `execution_context`, conserva el conjunto cerrado y exige la
  dependencia `execution_context` → `agent`. No sustituye las comprobaciones del CLI sobre
  coherencia de rol, rutas, archivos, estado, autoridad, hashes ni momento de publicación.
- **Frontera con la instalación (R1).** La unidad `010-004` queda **cerrada en el
  repositorio y NO vigente en la instalación**: el despacho real usa la toolchain del
  repo (`skills/cdad-cycle/scripts/…` y sus envoltorios `scripts/`) hasta que el dueño
  decida publicar. La copia instalada conserva el comportamiento anterior (sin
  `--route`, esquema cerrado que desconoce el campo, preparación v1 implícita sin
  policy). Publicar es decisión del dueño, no del orquestador. Detalle y hashes
  medidos en `docs/specs/010-004-packet-dispatch-ergonomics/closure.md` §7. **Publicada el 2026-10-31** con aprobación del dueño: `install.sh --check` rc=0 y hashes
  repo = instalado; ver `closure.md` §10.

## Agentes de proyecto — permisos en la config, cuerpos desde la instalación (020-001)

- **El proyecto de OpenCode declara solo permisos.** `prepare` publica en
  `.opencode/opencode.jsonc` las entradas `agents.<id>.permissions`, calculadas desde
  `docs/cdad-policy.json`, más el registro operacional
  `<operational_dir>/opencode-agents.json` (sha256 del JSON canónico por id). No hay
  copias `.md` de agentes ni manifiesto derivado, y no se guarda versión, commit ni
  modelo: el cuerpo, la descripción, el modo y el modelo los aporta el agente
  instalado que el runtime carga. La activación sigue escribiendo `$schema` y
  `skills`, y llama al mismo renderer.
- **La fuente de agentes es la vista instalada del runtime, no la raíz adoptada.**
  Resuelve en este orden: `CDAD_OPENCODE_AGENTS_DIR` cuando se declara (usada tal
  cual, tras expandir `~`); si no, la vista global del runtime — la unión de
  `$XDG_CONFIG_HOME/opencode/agents` (si es ruta absoluta no vacía) y
  `$HOME/.config/opencode/agents`, deduplicada por `realpath`, donde XDG gana para
  un mismo id (medido en opencode v2.3.0). La raíz adoptada aporta solo `skills`.
  Un proyecto activado contra una raíz aislada, sin variable, prepara contra la
  vista global.
- **La paridad se prueba, no se inspecciona.** El oráculo compara 11 roles × seis
  acciones × el conjunto de rutas congelado, con las reglas líderes del runtime en
  ambos lados; la única diferencia admitida es el `deny` de edición sobre
  `.opencode/opencode.jsonc` (PC-7). Las reglas líderes son una constante congelada,
  atada a la versión del runtime: si el runtime cambia, se re-verifica.
- **Falla cerrado, con la causa nombrada.** F1–F7 rechazan sin escribir ni cambiar
  mtime: agente instalado ausente (una entrada sin cuerpo crearía un agente
  *allow-all*), edición manual de una entrada propia, archivo no parseable como JSON
  estricto, entrada huérfana, paridad no garantizada, declaración que nombra el
  directorio de agentes de la raíz adoptada, y ausencia de fuente con copias propias
  pendientes. La paridad asume el default medido `allow`: un catch-all instalado de
  cualquier efecto sobre `read`/`grep`/`glob` se rechaza (`edit` queda exento).
- **Una declaración, no una prueba.** `CDAD_OPENCODE_AGENTS_DIR` es una declaración
  del operador que el renderer no puede contrastar contra lo que el runtime carga;
  se confía en ella con tres cotas: todo id declarado se valida ahí (F1), la paridad
  se prueba contra ese conjunto, y F6 rechaza el único destino que el producto sabe
  equivocado (el directorio de agentes de la raíz adoptada). Los tests la usan para
  apuntar a copias aisladas.
- **El retiro viaja en la misma transacción que la escritura.** En el `prepare` se
  retiran las copias propias intactas y el manifiesto; una copia propia modificada
  hace fallar la corrida; los archivos ajenos quedan; el manifiesto se borra último y
  el directorio solo si queda vacío. Antes del punto de commit, un fallo restaura los
  bytes y los archivos movidos.
- **El despacho exige el cuerpo instalado.** El adaptador de OpenCode acepta un
  agente cuya entrada propia y/o cuyo `<id>.md` instalado exista en la fuente
  resuelta, y rechaza nombrando el agente cuando falta el archivo instalado: la
  entrada propia declara las reglas, nunca sustituye el cuerpo. No hay fallback a un
  agente genérico, y la ausencia de `.opencode/agents/` ya no bloquea.
- **Claude Code queda fuera (D17).** Conserva sus copias `.claude/agents/*.md`, su
  guard y su procedencia de raíz adoptada; ADR-017 sigue vigente para Claude Code y
  quedó enmendada solo para OpenCode.
- **Límites aceptados.** Un proyecto con `stack` no vacío necesita la variante
  `cdad-<rol>-<stack>` instalada, o declarar el directorio; el registro del render es
  operacional, así que un clon sin él conserva las entradas propias y se niega (F2)
  hasta retirarlas o restaurar el registro; la coincidencia de marcadores de versión
  **no** demuestra qué cargó una sesión abierta.
- **El verificador de versión compara la vista efectiva, en tres patas (020-002).**
  `republish-agents` ya no existe (el parser lo rechaza con rc=2 y `--help` no lo
  lista) y no hay alias ni stub: `prepare` es el único escritor del bloque `agents`.
  El chequeo resuelve los agentes **igual que `prepare`** —`CDAD_OPENCODE_AGENTS_DIR`
  sola cuando está declarada, si no XDG y luego HOME, deduplicadas por `realpath` con
  XDG ganando un id repetido; la raíz adoptada no es fuente— y compara las patas
  `agents`, `CLI` y `claude-code`: `COHERENT` 0, `DRIFT` 1, `UNKNOWN` 3 (uso 2). La
  pata `project`, `NO-PROJECT-AGENTS`, `rc=4` y `--install-root` se retiraron sin
  sustituto. Ausencia y conflicto son causas distintas y ambas se nombran: un
  marcador faltante da `UNKNOWN` aunque exista un conflicto (las líneas de conflicto
  se imprimen igual), y un mismo id con bytes distintos da `DRIFT` nombrando el id y
  las dos raíces aunque los marcadores coincidan. `status` informa `verdict`,
  `verified` y `cause`, con `divergent_legs` sostenidas por evidencia, y **no ofrece
  reparación**. Read-only. Normativo en
  `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md` (PC-1..PC-13).

## Producto documental — norma única y frontera de escritura

- **Una sola casa normativa.** Los criterios para encargos cuyo producto es un documento
  (relevamiento, mapa de proceso, historia de usuario) viven en
  `skills/cdad-cycle/references/documentary-contracts.md`, localizable desde la tabla de
  referencias de `skills/cdad-cycle/SKILL.md`. Los consumidores —las seis fuentes de rol,
  los cinco bloques estáticos de `skills/cdad-cycle/packets/roles/` y los agentes
  derivados de ambos runtimes— declaran su obligación en sus propias palabras y nombran
  el archivo; nadie reproduce sus frases normativas. Base: `010-001`, PC-13/PC-14.
- **Cuatro categorías, no un formato.** Evidencia, propuesta, contradicción y pendiente
  son distinciones obligatorias y localizables; no se exigen secciones vacías ni
  instancias ficticias. Toda afirmación factual identifica la fuente que la sostiene y
  dónde examinarla, con un **localizador mínimo por tipo de fuente** (archivo del repo,
  insumo recibido, mensaje o decisión, minuta, fuente mutable).
- **Pendientes clasificados por su efecto sobre el contrato.** Bloquea el pendiente que
  impide verificar una postcondición o un criterio de aceptación, y también el de
  impacto todavía desconocido. El productor no rebaja una obligación a «no bloqueante»
  por decisión unilateral: si hay que renunciar a una promesa, cambia el contrato por el
  procedimiento de aprobación vigente.
- **Frontera producto autorizado / fuentes / verificadores.** Todo encargo documental
  declara fuentes autorizadas, producto editable por rutas, verificadores e insumos de
  aceptación protegidos, evidencia esperada y límites de verificación. Compartir la
  clasificación `docs` **no** vuelve editable un archivo. Rige **«quien produce no
  modifica su oráculo»**, para código y para documento.
- **Dos registros en el cierre.** Control automático/estructural (qué se ejecutó,
  resultado, alcance, límites) y revisión semántica independiente (qué se contrastó,
  hallazgos, abstenciones). La presencia de secciones, etiquetas, archivos o referencias
  resolubles **no** demuestra fidelidad, suficiencia ni verdad semántica; un recibo de
  transporte o la aceptación estructural de un paquete tampoco acreditan revisión
  semántica. La aceptación funcional es del usuario/dueño que aprueba.
- **El perfil documental es una especialización por contrato, no una identidad**
  (`010-002` D1, PC-01..PC-03). Un encargo documental se declara con los campos que ya
  existen: objetivo y promesas en el contrato/`objective`, producto en `expected_output`,
  fuentes en `inputs`/`read_scope`, producto editable en `write_scope`, separación y
  verificadores en `invariants` y alcances, comprobaciones y límites en
  `evidence_required`. **No** hay agente, rol, etapa, subfase, campo del estado ni selector
  documental nuevos, y `stack` sigue significando dominio. El **procedimiento operativo** de
  preparación y aceptación vive en `skills/cdad-cycle/references/handoff-prompts.md`
  (`## Documentary engagement — operating procedure`) y remite a la norma, sin repetirla.
  La producción documental exige alcance editable explícito; los defaults de rol no se
  amplían.
- **Aplicabilidad Odoo por rol y por producto o diff real** (`010-002` D2, PC-04/PC-05).
  Las obligaciones de addon rigen cuando el encargo modifica o verifica el addon; un
  producto exclusivamente documental conserva el conocimiento funcional de dominio y **no**
  exige una batería de addon que no modifica. La frontera de addon —código, vistas,
  controladores, asistentes, seguridad, datos, estáticos, `__manifest__.py` y equivalentes
  funcionales— tiene casa única en `skills/odoo-expert/SKILL.md`; la documentación del
  módulo es producto documental salvo declaración en contrario. La base de decisión es por
  rol: contrato para architect y test-writer, producto aprobado para implementer, y
  **diff real** —que prevalece sobre la etiqueta— para reviewer y orquestador. Un addon
  oculto bajo etiqueta documental se informa y bloquea su aceptación como documental puro.
  La frontera **no** cambia la clasificación de rutas ni los permisos.
- **Un verificador documental no es un test de addon.** No exige `TransactionCase` ni
  `@tagged`; corre por el runner declarado del proyecto y, si ese runner no lo cubre, el
  encargo declara el límite de evidencia sin comandos crudos ni permisos nuevos.
- **Límite de vigencia.** La norma está en el repositorio; la instalación global no la
  distribuye todavía (`install.sh --check` en deriva, `010-001/closure.md` §5). Hasta que
  el dueño decida publicar, la obligación llega **por el paquete** y no por el agente
  instalado, y el despacho real usa la toolchain del repo.

## Stakeholders y roles

- **Aprobador de specs / dueño**: el dueño del repo (humano, HITL).
- **Orquestador de referencia**: `cdad-orchestrator` (agente); en epic-005 la HITL está
  delegada al orquestador OpenCode (`docs/epics/epic-005-real-operation/execution.md`).
- **Runtimes soportados**: OpenCode (nativo, ADR-008 para Claude Code), Zed.

## Restricciones conocidas

- Español rioplatense (vos) en toda la documentación.
- En OpenCode: TODOS los roles cdad son task-ables y se delegan vía `task`
  (palanca `write: ask`, cdad-010/ADR-009; el canal `delegate` está muerto en
  deploys con default global sin crédito). En otros runtimes, Agent/handoff
  manual.
- Los modelos por rol viven en el frontmatter de `agents/*.md` (perfiles
  optimus/economical/premium via install.sh).
- La admisión del rol es **documental**: las guardas verifican tokens estables y su
  supervivencia en los derivados, no la conducta de un modelo ni los bytes que recibió
  una sesión nativa. Toda afirmación de cumplimiento se lee con ese límite (R3).

## Scope general

Cubre: ciclo de 5 etapas, roles especializados (+variantes Odoo), epic
coordinado, bootstrap de Memory Bank, ejecución por proyecto v2 (política
única + permisos de agente en la config, cuerpos desde la instalación; Claude Code con agentes derivados + guard), continuidad, medición de contexto,
orientación acotada del orquestador, despacho de encargos por paquete
publicado (rutas A y C), los contratos documentales compartidos (categorías,
localizadores, pendientes y frontera producto/fuentes/verificadores) y la
especialización documental por contrato (procedimiento operativo, aplicabilidad Odoo
por rol y diff, coherencia del destinatario y esquema del request). Fuera de scope: runtimes específicos de
CI, adaptadores privados de entornos Odoo (viven en repos privados),
conectores o interceptores nativos de transporte, y certificación automática
de fidelidad semántica.

## Recursos externos

- Repo: https://github.com/rizzopablo/cdad
- Referencia de skills externos: obra/superpowers (comparación documentada en
  el epic superpowers-gaps)

---

Última actualización: 2026-11-22
