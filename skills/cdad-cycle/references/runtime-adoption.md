# Adopción de CDAD por proyecto (`runtime-adoption`)

Procedimiento corto para cablear las herramientas CDAD en un proyecto sin tocar
las configuraciones del HOME real. Complementa la spec 003-006 §2.2. Los
contratos de cada comando viven en `references/continuity.md`,
`references/progress-guards.md` y `references/re-entry.md`; esta referencia solo
describe la activación.

## Comando

```sh
python3 scripts/cdad-activate.py \
  --project-root <project-root> \
  --adopted-root <adopted-root> \
  [--runtime opencode|claude-code|codex]... [--dry-run]
```

Sin `--runtime` se activan los tres. `<adopted-root>` es una raíz aislada
producida por `install.sh`; debe contener `.cdad-install-manifest.json`.

## Qué emite por runtime (siempre bajo `<project-root>`, git-ignorado)

- **opencode:** `.opencode/opencode.jsonc` con `skills` →
  `<adopted-root>/.config/opencode/skills`. Los agentes de `.opencode/agents/`
  los publica `prepare`; la activación no los toca.
- **claude-code:** `.claude/agents/<n>.md` copiados desde
  `<adopted-root>/.claude/agents/` con el `command:` del hook reescrito
  determinísticamente de `~/.claude/cdad-scripts/path-guard.sh <rol>` a
  `CDAD_PACKET_CLI=<adopted-root>/.claude/skills/cdad-cycle/scripts/cdad_packet.py <adopted-root>/.claude/cdad-scripts/path-guard.sh <rol>`
  (RU-1: el guard recibe el clasificador de la raíz adoptada vía
  `CDAD_PACKET_CLI` y deja de resolverlo desde `$HOME`), y
  `.claude/skills/<s>` como enlace simbólico a
  `<adopted-root>/.claude/skills/<s>`. **No** se emite `settings.json`.
- **codex:** `.agents/skills/<s>` como enlace simbólico a
  `<adopted-root>/.agents/skills/<s>`.

Registro: `.cdad-execution/activation.json` con `adopted_root`, el sha256 del manifest de
`<adopted-root>` y, por cada ruta emitida, su sha256 (archivo) o su destino
(enlace). Orden determinista.

## Procedencia de los agentes de OpenCode (005-005 PD-12..PD-14; 020-002)

Los agentes que OpenCode carga salen de la **instalación**, no de una copia en el
proyecto. Su origen se resuelve en este orden: (1) `CDAD_OPENCODE_AGENTS_DIR`, solo si
está definido y no vacío; (2) si no, `$XDG_CONFIG_HOME/opencode/agents` (un valor
relativo se ignora) seguido de `$HOME/.config/opencode/agents`, con las rutas reales
duplicadas colapsadas y gana XDG ante un id repetido. La raíz adoptada registrada en
`.cdad-execution/activation.json` **no** es una fuente de OpenCode. `prepare` usa esa
misma resolución para sus permisos, y `cdad-version-check.py` compara los marcadores
de las raíces que aportan agentes (`orientation.md` §4). `prepare` no escribe agentes
ni manifiesto en `.opencode/agents/`: publica los permisos en
`.opencode/opencode.jsonc`. El check es de solo lectura y no verifica lo que una
sesión ya iniciada cargó en memoria. La versión cargada por una sesión se conserva como
evidencia histórica **no instalable** bajo `docs/` (006-002 PD-9: esa referencia por
runtime salió del árbol instalable).

## Re-apuntar a otra raíz adoptada

Ejecutar de nuevo con el nuevo `--adopted-root`: los destinos propios se
reemplazan y las rutas propias que ya no se emiten se quitan. Un destino ajeno
que difiera de lo que se emitiría es un **conflicto**: el comando falla (rc≠0)
sin escribir nada y el mensaje nombra la ruta; `--dry-run` lo muestra sin
escribir.

## Garantías y límites

- Determinista: mismo `(project_root, adopted_root)` → bytes y enlaces idénticos.
- **Nunca** escribe en `~/.claude`, `~/.agents` ni `~/.config/opencode`: solo bajo
  `<project-root>`. La raíz adoptada versionada bajo `~/.cache` la escribe la
  re-adopción, no este comando.
- Identidad de versión (R-4): cada archivo fuente consumido de `<adopted-root>` se
  compara con el sha256 de su entrada en `.cdad-install-manifest.json`; si falta
  la entrada o el sha difiere, falla (rc≠0) y no escribe nada.
- No-clobber con propiedad (R-5): un destino existente se reemplaza solo si lo
  emitió el generador (está en `.cdad-execution/activation.json` y su contenido coincide
  con lo registrado); cualquier otro destino divergente es conflicto
  (todo o nada).
- Contención de ruta (B-1): antes de escribir o podar, el directorio contenedor
  de cada destino (componentes intermedios incluidos) se resuelve con
  `realpath` y debe quedar bajo `realpath(<project-root>)`; un symlink que
  escape de R es conflicto nombrado (rc≠0, todo o nada).
- Python stdlib solamente.

## 020-001 amendment (2026-11-22)

For OpenCode, activation no longer carries agents: the adopted root supplies
`skills`, and the agents come from the installed view (`CDAD_OPENCODE_AGENTS_DIR`,
else `$XDG_CONFIG_HOME` + `$HOME`, XDG first). `prepare` writes only the
`agents.<id>.permissions` block into `.opencode/opencode.jsonc` plus its render
record, and refuses an id with no installed file. Claude Code keeps its hook,
guard and `.claude/agents` copies.
