# ADR-017 — Activación por proyecto hacia una raíz aislada adoptada (nunca las configuraciones del HOME real)

* Estado: **aceptado** (2026-10-08, orquestador bajo delegación HITL de epic-003; borrador del scribe)
* Fecha: 2026-10-08
* Decisores: dueño (<owner>); orquestador bajo delegación HITL de epic-003
* Confianza: **Media**

## Contexto y enunciado del problema

Varias features de epic-003 (`prepare`/`receive`, `cdad_guard`, `cdad_continuity`) existen
y están probadas, pero cada runtime (OpenCode, Claude Code, Codex) cargaba **versiones
distintas** de skills/agentes y las copias globales de HOME derivan (F011). Hacía falta un
mecanismo soportado para que un runtime cargue una **versión operativa concreta** dentro de
un proyecto, sin escribir las configuraciones del HOME real (I1) y sin duplicados que
puedan divergir.

## Impulsores de la decisión

- Una sola versión operativa por runtime, verificable (I2) e identificable por manifest.
- Cero escrituras en `~/.claude`, `~/.agents`, `~/.config/opencode`.
- Determinismo, no-clobber y seguridad de ruta (nada fuera de la raíz del proyecto).

## Opciones consideradas

1. **Instalar CDAD globalmente en HOME** (estado de facto). Rechazada: deriva entre copias,
   F011, y la regla vigente que prohíbe instalar CDAD en HOME real.
2. **Copiar las skills dentro del repo.** Rechazada: `install.sh` rechaza un destino dentro
   del repo fuente (L2) y las copias pueden divergir.
3. **Raíz aislada versionada + activación de proyecto que apunta a ella** (elegida).

## Decisión

La versión operativa se instala en **una raíz aislada versionada** bajo `~/.cache`
(`cdad-adopted-<rev>`), se registra con verificación de consumidor, y los runtimes la
cargan mediante **archivos de activación por proyecto, git-ignorados**, generados por
`scripts/cdad-activate.py` (`--project-root/--adopted-root/--runtime/--dry-run`):
determinista, `--dry-run` sin efectos, **no-clobber** (destino divergente → error) y
**contención de ruta** (`realpath` estricto bajo la raíz del proyecto). El hook de Claude
Code se emite con `CDAD_PACKET_CLI` fijado a la raíz adoptada (RU-1). La activación **no**
se commitea; activar y apuntar a una versión nueva es **decisión del dueño**.

## Consecuencias

- **Positivas:** una sola fuente de la versión operativa; identidad verificable; ninguna
  escritura en HOME; adopción reproducible y auditable; `receive`/continuidad cableados.
- **Negativas / límites declarados:** los archivos de activación no se versionan (producto =
  generador + procedimiento + tests); **Claude Code** mezcla versiones (skills de usuario
  ganan) y sus hooks requieren confianza de carpeta (mitigación `--setting-sources
  project,local`); **Codex** presenta catálogo ambiguo y no tiene adaptador de agentes;
  **T4-REF** bloquea la reanudación si cambia una referencia a documento vivo; sin CI.

## Alternativas y trabajo futuro

Endurecimiento a deuda: referenciar solo artefactos inmutables o `path@sha` en los
checkpoints (T4-REF); semántica de la clave del checkpoint de límite (T4-CKPT); lector de
sesiones por runtime (`classify`); medición de contexto; CI; anonimización de rutas
absolutas (ANON-1).

## Enlaces

- Spec/plan: `docs/specs/003-006-runtime-adoption/{spec,plan}.md`
- Evidencia: `docs/specs/003-006-runtime-adoption/adoption-ledger.md`, `dispatch-ledger.md`,
  `debt.md`
- ADR relacionados: ADR-002 (repo fuente + `install.sh`), ADR-008 (Claude Code como segundo
  runtime), ADR-012 (política de límites por proyecto), ADR-014 (recepción/materialización/
  aprobación), ADR-016 (continuidad)
- Enmienda de cierre pendiente: `docs/epics/epic-003-context-efficiency/closure-amendment-draft.md`

## Enmienda 020-001 (2026-11-22) — OpenCode deja de cargar agentes de la raíz adoptada

Medido en la feature `020-001-project-permissions-in-config` (D17 y la enmienda
D11): para **OpenCode**, la raíz adoptada sigue aportando `skills`, pero los
**agentes** ya no salen de ella ni de copias del proyecto. `prepare` publica sólo
`agents.<id>.permissions` en `.opencode/opencode.jsonc`; el cuerpo, modo y modelo
son los del agente instalado que el runtime carga — `CDAD_OPENCODE_AGENTS_DIR`
cuando se declara, si no la unión `$XDG_CONFIG_HOME/opencode/agents` +
`$HOME/.config/opencode/agents` (XDG gana para un mismo id). Un agente declarado
sin archivo instalado se rechaza (F1) en vez de crear un agente allow-all.

Claude Code **no** cambia: conserva su hook, su guard y sus copias
`.claude/agents/*.md`, y la activación hacia la raíz aislada sigue siendo su
ruta. La parte de esta ADR que describe la carga de agentes desde la raíz
adoptada aplica, desde 020-001, sólo a Claude Code.


## Enmienda 020-002 (2026-11-22) — el comprobador de versión consulta la vista instalada

Medido en `020-002-retire-derived-pins-and-migrate` (PC-3..PC-6): la enmienda D11
de 020-001 rige también para el comprobador de versión. `cdad-version-check.py`
resuelve los agentes como `prepare` —variable explícita, si no
`$XDG_CONFIG_HOME/opencode/agents` (absoluto y no vacío; gana un id repetido) y
`$HOME/.config/opencode/agents`, deduplicado por ruta resuelta— y compara los
marcadores de las raíces que ganan al menos un id. La raíz adoptada sigue
aportando `skills` y **no** es origen de agentes para OpenCode; el lado Claude
Code conserva su excepción y su frontera. La pata `project` del veredicto se
retira con ellos.
