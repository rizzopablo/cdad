#!/usr/bin/env python3
"""cdad-version-check.py — ONE version check for a CDAD installation.

Answers a single question: do the **agents** the runtime loads, the **CLI**
running this script and the **Claude Code** agents (when present) come from the
same version? (020-002: the retired project leg is no longer compared.)

- **agents** — the OpenCode agents the runtime loads, resolved exactly as
  `prepare` resolves them (`cdad_packet.py _opencode_agents_sources`): the
  directory in `CDAD_OPENCODE_AGENTS_DIR` alone when it is set and non-empty;
  otherwise the absolute `$XDG_CONFIG_HOME/opencode/agents` (a relative value is
  ignored) followed by `$HOME/.config/opencode/agents`, deduplicated by realpath
  so XDG wins a repeated id. Only a source that supplies at least one winning
  `cdad-*.md` id contributes its marker. A repeated id whose bytes differ across
  the sources is a **conflict**, reported with the id and both roots, even when
  the markers agree. Identical copies are not conflicts.
- **CLI** — the `version.txt` marker at the installation root of the skill that
  hosts this script. An unmarked checkout is `UNKNOWN`, never a borrowed marker.
- **Claude Code** (declared, additive) — the `version.txt` marker at the
  installation root behind the Claude Code agents. The root comes from the
  project's activation registry when it exists and declares one; otherwise from
  the runtime's global Claude Code agents directory. It takes part in the verdict
  only when a Claude Code installation is detectable. The registry is located
  only through the layout resolver (`cdad_layout.py`) beside this script: a copy
  installed without that resolver cannot detect the registry, so it never guesses
  where the registry lives and uses the global directory alone.

Every marker is read **at the installation root of its own tree, and only
there**: the search never walks up across an installation boundary (F2).

It prints exactly one of three verdicts, each with its own exit code; **only
`COHERENT` is "ok"**:

| verdict | rc | meaning |
|---|---|---|
| `COHERENT` | 0 | the compared legs share one version and no agent conflicts |
| `DRIFT` | 1 | a known inconsistency: versions differ or an agent conflicts |
| `UNKNOWN` | 3 | required evidence is absent: a marker, or any CDAD agent |

Usage errors exit 2. A consumer that inspects `$?` must treat **any non-zero**
code as "version not verified as coherent" (F6).

Stdout contract (read by `cdad_packet.py status`): `agents:`, `CLI:` and
`claude-code:` lines carry `leg: value`, with a parenthesized placeholder for
absent evidence; `missing:`, `empty:` and `conflict:` lines name the absent
roots and the conflicting ids with both roots; a final `verdict:` line.

What it verifies: version coherence of the agents, the CLI and Claude Code.
What it does NOT verify: it does not run the suite, does not validate the
policy, and does not re-read the skill text a running session already loaded.
Read-only: it writes nothing.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

try:
    import cdad_layout  # noqa: E402
except ImportError:  # a copy installed without the skill's resolver module
    cdad_layout = None

_LAYOUT_ERRORS = cdad_layout.LayoutError if cdad_layout is not None else ()

AGENTS_ENV = "CDAD_OPENCODE_AGENTS_DIR"
AGENT_GLOB = "cdad-*.md"
VERSION_MARKER = "version.txt"

# Installation layouts of the installer (install.sh): the agents land at
# `<root>/.config/opencode/agents`; the skill tree at
# `<root>/.config/opencode/skills/cdad-cycle/`, `<root>/.agents/skills/cdad-cycle/`
# or `<root>/.claude/skills/cdad-cycle/`. The root is the boundary the marker
# search must not cross.
OPENCODE_AGENTS_SUBDIR = (".config", "opencode", "agents")
SKILL_TREE_SUFFIX = ("cdad-cycle", "scripts")

# The Claude Code leg (PD-3, additive): the agents land at `<root>/.claude/agents`
# (install.sh) and the project may declare the adopted root in the activation
# registry that `cdad-activate.py` writes.
CLAUDE_AGENTS_SUBDIR = (".claude", "agents")
ACTIVATION_REGISTRY_NAME = "activation.json"

NO_MARKER = "(no version.txt found)"

EXIT_COHERENT = 0
EXIT_DRIFT = 1
EXIT_USAGE = 2
EXIT_UNKNOWN = 3


def _read_version_marker(directory: Path) -> str | None:
    marker = directory / VERSION_MARKER
    try:
        text = marker.read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return text or None


def _agents_installation_root(source_dir: Path) -> Path:
    """Installation root behind an OpenCode agents directory (PD-14).

    The installer lays the agents out at `<root>/.config/opencode/agents`, so
    the root is `parents[2]`; any other layout has no boundary to cross and the
    marker, if any, sits next to it.
    """
    parts = source_dir.parts
    if len(parts) >= 3 and parts[-3:] == OPENCODE_AGENTS_SUBDIR:
        return source_dir.parents[2]
    return source_dir


def _skill_installation_root(script: Path) -> Path | None:
    """Installation root of the tree that hosts this script, or None when the
    script does not live in a recognizable `skills/cdad-cycle/scripts` layout.

    The installer places the skill at `<root>/.config/opencode/skills/cdad-cycle/`,
    `<root>/.agents/skills/cdad-cycle/` or `<root>/.claude/skills/cdad-cycle/`.
    The root is the directory that CONTAINS the skills container — the boundary
    the marker search must not cross. A development checkout maps to its repo
    root, which declares no `version.txt`, so the CLI version is `UNKNOWN`
    there, never the global installation's marker (F2).
    """
    resolved = script.resolve()
    if resolved.parent.parts[-2:] != SKILL_TREE_SUFFIX:
        return None
    skills_dir = resolved.parents[2]  # file -> scripts -> cdad-cycle -> skills
    container = skills_dir.parent
    if container.name == "opencode" and container.parent.name == ".config":
        return skills_dir.parents[2]  # <root>/.config/opencode/skills -> <root>
    if container.name in {".agents", ".claude"}:
        return skills_dir.parents[1]  # <root>/.agents|.claude/skills -> <root>
    return container  # dev checkout / extra dir: the dir that contains `skills`


def _opencode_agent_sources() -> list[Path]:
    """The agents directories the runtime loads, in precedence order.

    Mirrors `cdad_packet.py _opencode_agents_sources` (the view `prepare` reads):
    `CDAD_OPENCODE_AGENTS_DIR` alone when set and non-empty, used as given;
    otherwise the absolute, non-empty `$XDG_CONFIG_HOME/opencode/agents` then the
    HOME agents directory. Duplicates by realpath keep the earlier entry, so XDG
    wins a repeated id. The adopted root is never an agents source.
    """
    raw = os.environ.get(AGENTS_ENV)
    if raw:
        return [Path(raw).expanduser()]
    candidates: list[Path] = []
    xdg = os.environ.get("XDG_CONFIG_HOME", "")
    if xdg and os.path.isabs(xdg):
        candidates.append(Path(xdg).joinpath("opencode", "agents"))
    candidates.append(Path.home().joinpath(*OPENCODE_AGENTS_SUBDIR))
    unique: list[Path] = []
    seen: set[str] = set()
    for candidate in candidates:
        key = os.path.realpath(candidate)
        if key not in seen:
            seen.add(key)
            unique.append(candidate)
    return unique


def _scan_agents(sources: list[Path]) -> tuple[dict[str, list[tuple[Path, bytes]]], list[Path]]:
    """Every copy of each CDAD agent, per id, in precedence order.

    A source that is not a directory supplies nothing. Returns the copies and the
    agent files that could not be read (unknown evidence, never coherence).
    """
    copies: dict[str, list[tuple[Path, bytes]]] = {}
    unreadable: list[Path] = []
    for source in sources:
        if not source.is_dir():
            continue
        for path in sorted(source.glob(AGENT_GLOB)):
            if not path.is_file():
                continue
            try:
                data = path.read_bytes()
            except OSError:
                unreadable.append(path)
                continue
            copies.setdefault(path.name, []).append((source, data))
    return copies, unreadable


def _agent_conflicts(copies: dict[str, list[tuple[Path, bytes]]]) -> list[tuple[str, Path, Path]]:
    """Ids whose copies differ in bytes: (agent file, winning root, other root)."""
    conflicts: list[tuple[str, Path, Path]] = []
    for name in sorted(copies):
        (winner, winner_bytes), *others = copies[name]
        for source, data in others:
            if data != winner_bytes:
                conflicts.append((name, winner, source))
    return conflicts


def _contributing_sources(copies: dict[str, list[tuple[Path, bytes]]]) -> list[Path]:
    """Sources that supply at least one winning id, in precedence order."""
    contributing: list[Path] = []
    for name in sorted(copies):
        winner = copies[name][0][0]
        if winner not in contributing:
            contributing.append(winner)
    return contributing


def _activation_registry_path(project_root: Path) -> Path | None:
    """The activation registry under the DECLARED operational directory (020-001).

    None when this copy of the checker does not carry the layout resolver
    (`cdad_layout.py`). The registry is then not detectable and is never guessed
    under a default directory; the caller falls back to the global Claude Code
    agents directory.
    """
    if cdad_layout is None:
        return None
    return project_root / cdad_layout.operational_dir(project_root) / ACTIVATION_REGISTRY_NAME


def _claude_code_installation_root(project_root: Path) -> Path | None:
    """Installation root behind the Claude Code agents, or None when no Claude
    Code installation is detectable (PD-3).

    The root is resolved from the project's activation registry when it exists
    and declares a Claude Code installation (`adopted_root`, the registry
    `cdad-activate.py` writes) and otherwise from the runtime's global Claude
    Code agents directory (`<home>/.claude/agents`). A Claude Code installation is
    "detectable" when its agents directory (`<root>/.claude/agents`) exists. It
    reads only the marker of that root: it never walks up across an installation
    boundary (F2).
    """
    # The path is resolved outside the try: an invalid layout declaration raises
    # LayoutError (a ValueError) and must surface, never fall back silently.
    registry = _activation_registry_path(project_root)
    try:
        document = (json.loads(registry.read_text(encoding="utf-8"))
                    if registry is not None else None)
    except (OSError, ValueError):
        document = None
    if isinstance(document, dict):
        adopted = document.get("adopted_root")
        if isinstance(adopted, str) and adopted.strip():
            root = Path(adopted).expanduser()
            if root.joinpath(*CLAUDE_AGENTS_SUBDIR).is_dir():
                return root
    agents_dir = Path.home().joinpath(*CLAUDE_AGENTS_SUBDIR)
    if not agents_dir.is_dir():
        return None
    return agents_dir.parents[1]  # <root>/.claude/agents -> <root>


def _claude_code_version(root: Path) -> str | None:
    """Marker of a Claude Code installation root (PD-3).

    Reads the marker at the installation root; if absent, the copy next to the
    agents directory (`<root>/.claude/agents/version.txt`).
    """
    return (_read_version_marker(root)
            or _read_version_marker(root.joinpath(*CLAUDE_AGENTS_SUBDIR)))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cdad-version-check.py", description=__doc__.splitlines()[0])
    parser.add_argument("--project-root", default=".", help="project root (default: current directory)")
    args = parser.parse_args(argv)

    project_root = Path(args.project_root).expanduser()
    if not project_root.is_dir():
        print(f"ERROR: --project-root is not an existing directory: {project_root}", file=sys.stderr)
        return EXIT_USAGE

    sources = _opencode_agent_sources()
    copies, unreadable = _scan_agents(sources)
    conflicts = _agent_conflicts(copies)

    # Named evidence, one line each: `missing:`, `empty:` and `conflict:` lines.
    evidence: list[str] = []
    for path in unreadable:
        evidence.append(f"missing: agent file {path} is unreadable")
    agent_markers: list[str] = []
    agents_missing = False
    for source in _contributing_sources(copies):
        root = _agents_installation_root(Path(os.path.realpath(source)))
        marker = _read_version_marker(root)
        if marker is None:
            agents_missing = True
            evidence.append(f"missing: agents {source} (no readable version.txt at {root})")
        else:
            agent_markers.append(marker)
    for name, first, other in conflicts:
        evidence.append(f"conflict: {Path(name).stem} differs between {first} and {other}")
    if not copies:
        searched = ", ".join(str(source) for source in sources)
        evidence.append(f"empty: no CDAD agent found in {searched}")

    if not copies:
        agents_value = "(no CDAD agents found)"
    elif agents_missing:
        agents_value = NO_MARKER
    elif unreadable:
        names = ", ".join(path.name for path in unreadable)
        agents_value = f"(unreadable agent file: {names})"
    else:
        agents_value = ", ".join(sorted(set(agent_markers)))

    cli_root = _skill_installation_root(Path(__file__))
    cli_version = _read_version_marker(cli_root) if cli_root else None
    if cli_version is None:
        where = (f"(no readable version.txt at {cli_root})" if cli_root
                 else "(this script is outside a recognizable installation layout)")
        evidence.append(f"missing: CLI {where}")

    try:
        cc_root = _claude_code_installation_root(project_root)
    except _LAYOUT_ERRORS as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        print("verdict: UNKNOWN (the project layout could not be resolved; version NOT verified)")
        return EXIT_UNKNOWN
    cc_version = _claude_code_version(cc_root) if cc_root is not None else None
    if cc_root is not None and cc_version is None:
        evidence.append(f"missing: claude-code (no readable version.txt at {cc_root})")

    print("CDAD version check — agents / CLI / Claude Code")
    print(f"  agents:  {agents_value}")
    print(f"  CLI:     {cli_version or NO_MARKER}")
    if cc_root is None:
        print("  claude-code: (not detected: no Claude Code agents installation)")
    else:
        print(f"  claude-code: {cc_version or NO_MARKER}")
    for line in evidence:
        print(line)

    legs = "agents, CLI and Claude Code" if cc_root is not None else "agents and CLI"
    if not copies or agents_missing or unreadable or cli_version is None or (
            cc_root is not None and cc_version is None):
        print("verdict: UNKNOWN (installation version evidence is absent; version NOT verified)")
        return EXIT_UNKNOWN
    compared = set(agent_markers) | {cli_version}
    if cc_root is not None:
        compared.add(cc_version)
    if not conflicts and len(compared) == 1:
        print(f"verdict: COHERENT ({legs} are the same version)")
        return EXIT_COHERENT
    if conflicts:
        print("verdict: DRIFT (the agents installations disagree on the same agent; see the conflict lines)")
    else:
        print(f"verdict: DRIFT ({legs} are NOT the same version)")
    return EXIT_DRIFT


if __name__ == "__main__":
    raise SystemExit(main())
