#!/usr/bin/env python3
"""Generador de activación CDAD por proyecto (contrato T2, spec 003-006 §2.2).

Emite, bajo ``--project-root``, los archivos de activación git-ignorados de cada
runtime (OpenCode, Claude Code, Codex) apuntando a la raíz aislada adoptada
``--adopted-root``. El conjunto de artefactos es el que declara el
``.cdad-install-manifest.json`` de la raíz adoptada (identidad de versión, R-4):
es determinista, aplica no-clobber con propiedad (R-5) y nunca escribe en las
configuraciones del HOME real.

stdlib solamente.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

# 020-001: the project layout declaration is resolved by its single owner
# (`skills/cdad-cycle/scripts/cdad_layout.py`), never re-derived here.
_SCRIPT_DIR = Path(__file__).resolve().parent
_RESOLVER_DIR = _SCRIPT_DIR.parent / "skills" / "cdad-cycle" / "scripts"
if _RESOLVER_DIR.is_dir() and str(_RESOLVER_DIR) not in sys.path:
    sys.path.insert(0, str(_RESOLVER_DIR))
try:
    import cdad_layout  # noqa: E402
except ImportError:  # pragma: no cover - the resolver always travels with the repo
    cdad_layout = None


def _load_renderer():
    """The OpenCode renderer (020-001 U2), loaded from THIS checkout's
    `skills/cdad-cycle/scripts/` only (U4/P1). ``None`` when it cannot be
    imported: the caller then fails closed before any write."""
    path = _RESOLVER_DIR / "cdad_opencode_config.py"
    name = "cdad_opencode_config"
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            return None
        module = importlib.util.module_from_spec(spec)
        # Registered before execution: dataclasses resolves the module by name.
        sys.modules[name] = module
        spec.loader.exec_module(module)
    except (OSError, ImportError, SyntaxError):
        sys.modules.pop(name, None)
        return None
    return module


opencode_config = _load_renderer()

RUNTIMES = ("opencode", "claude-code", "codex")

MANIFEST_NAME = ".cdad-install-manifest.json"
REGISTRY_NAME = "activation.json"
OPENCODE_CONFIG_REL = ".opencode/opencode.jsonc"
OPENCODE_SKILLS_REL = ".config/opencode/skills"
CLAUDE_SKILLS_REL = ".claude/skills"
CODEX_SKILLS_REL = ".agents/skills"
GUARD_SOURCE_REL = ".claude/cdad-scripts/path-guard.sh"
PACKET_CLI_REL = ".claude/skills/cdad-cycle/scripts/cdad_packet.py"
HOOK_TILDE = "~/.claude/cdad-scripts/path-guard.sh"
# D15: activation owns only these top-level keys of the OpenCode config; the
# `agents` entries belong to prepare and are never touched here.
PROJECTION_KEYS = ("$schema", "skills")
PROJECTION_MARKER = "managed-keys-v1"
CONFIG_CONFLICT = "destino en conflicto: " + OPENCODE_CONFIG_REL


class ActivationError(Exception):
    """Error de contrato: se reporta y no se escribe nada."""


def registry_rel(project_root: str) -> str:
    """`<operational_dir>/activation.json` del proyecto declarado (020-001)."""
    if cdad_layout is None:
        raise ActivationError(
            "falta el resolvedor de layout (skills/cdad-cycle/scripts/cdad_layout.py): "
            "no se puede localizar el registro de activación del proyecto")
    try:
        operational = cdad_layout.operational_dir(project_root)
    except cdad_layout.LayoutError as exc:
        raise ActivationError(str(exc)) from exc
    return os.path.join(operational, REGISTRY_NAME)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def rel_posix(root: str, path: str) -> str:
    return os.path.relpath(path, root).replace(os.sep, "/")


def path_escape_conflict(project_root: str, path: str) -> str | None:
    """Conflicto B-1 o ``None``: contención de ruta antes de escribir/podar.

    Resuelve con ``realpath`` el directorio contenedor de ``path`` (todos los
    componentes intermedios, incluidos symlinks). Si no queda estrictamente bajo
    ``realpath(project_root)``, hay un componente symlink que escapa de R y no
    se escribe ni se poda nada a través de él.
    """
    root = os.path.realpath(project_root)
    parent = os.path.realpath(os.path.dirname(path))
    if parent == root or parent.startswith(root + os.sep):
        return None
    return (
        f"contención de ruta (B-1): {rel_posix(project_root, path)} resuelve "
        f"fuera de --project-root ({parent})"
    )


def require_file(path: str) -> None:
    if not os.path.isfile(path):
        raise ActivationError(f"falta el archivo requerido en la raíz adoptada: {path}")


def declared(artifacts: dict, prefix: str) -> list[str]:
    """Entradas del manifest bajo ``prefix`` (relativas a la raíz adoptada)."""
    return sorted(rel for rel in artifacts if rel.startswith(prefix))


def skill_names(artifacts: dict, prefix: str) -> list[str]:
    """Nombres de skill declarados por el manifest bajo ``prefix``."""
    names = set()
    for rel in artifacts:
        if not rel.startswith(prefix):
            continue
        rest = rel[len(prefix):]
        if "/" in rest:
            names.add(rest.split("/", 1)[0])
    return sorted(names)


def opencode_managed(adopted_root: str) -> dict:
    """The top-level keys activation renders into the OpenCode config."""
    skills_dir = os.path.join(adopted_root, OPENCODE_SKILLS_REL.replace("/", os.sep))
    return {"$schema": "https://opencode.ai/config.json", "skills": [skills_dir]}


def canonical_json_bytes(value: object) -> bytes:
    """Same serialisation as the renderer's records: indent=2, sorted, newline."""
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def projection_of(document: dict) -> dict:
    """The managed keys present in an OpenCode config document."""
    return {key: document[key] for key in PROJECTION_KEYS if key in document}


def projection_sha(projection: dict) -> str:
    return sha256_bytes(canonical_json_bytes(projection))


def build_plan(adopted_root: str, runtimes: list[str], artifacts: dict):
    """Devuelve ``(emissions, source_rels)``.

    ``emissions``: [{"rel", "kind": "file"|"symlink", "content"|"target"}].
    ``source_rels``: entradas del manifest que se consumen (verificadas en R-4).
    El plan deriva del manifest: la raíz adoptada define su versión ahí.
    """
    emissions: list[dict] = []
    source_rels: list[str] = []

    def add_source(rel: str) -> None:
        source_rels.append(rel)

    if "opencode" in runtimes:
        # The config file itself is not a whole-file emission: its managed keys
        # go through config_step (see opencode_managed).
        prefix = OPENCODE_SKILLS_REL + "/"
        for rel in declared(artifacts, prefix):
            add_source(rel)

    if "claude-code" in runtimes:
        agents_prefix = ".claude/agents/"
        for rel in declared(artifacts, agents_prefix):
            name = rel[len(agents_prefix):]
            if "/" in name or not name.endswith(".md"):
                continue
            add_source(rel)
            with open(os.path.join(adopted_root, rel), "rb") as fh:
                text = fh.read().decode("utf-8")
            # RU-1 (t4-ru1-decision.md): el hook fija CDAD_PACKET_CLI al
            # clasificador de la raíz adoptada antes del guard, de modo que
            # path-guard.sh no lo resuelva desde HOME.
            guard = os.path.join(adopted_root, GUARD_SOURCE_REL)
            packet_cli = os.path.join(adopted_root, PACKET_CLI_REL)
            rewritten = text.replace(
                HOOK_TILDE, f"CDAD_PACKET_CLI={packet_cli} {guard}"
            )
            emissions.append(
                {"rel": rel, "kind": "file", "content": rewritten.encode("utf-8")}
            )

        if GUARD_SOURCE_REL not in artifacts:
            raise ActivationError(
                f"identidad de versión: falta la entrada {GUARD_SOURCE_REL!r} "
                f"en {MANIFEST_NAME}"
            )
        add_source(GUARD_SOURCE_REL)

        prefix = CLAUDE_SKILLS_REL + "/"
        for name in skill_names(artifacts, prefix):
            for rel in declared(artifacts, prefix + name + "/"):
                add_source(rel)
            emissions.append(
                {
                    "rel": CLAUDE_SKILLS_REL + "/" + name,
                    "kind": "symlink",
                    "target": os.path.join(
                        adopted_root, CLAUDE_SKILLS_REL.replace("/", os.sep), name
                    ),
                }
            )

    if "codex" in runtimes:
        prefix = CODEX_SKILLS_REL + "/"
        for name in skill_names(artifacts, prefix):
            for rel in declared(artifacts, prefix + name + "/"):
                add_source(rel)
            emissions.append(
                {
                    "rel": CODEX_SKILLS_REL + "/" + name,
                    "kind": "symlink",
                    "target": os.path.join(
                        adopted_root, CODEX_SKILLS_REL.replace("/", os.sep), name
                    ),
                }
            )

    return emissions, list(dict.fromkeys(source_rels))


def verify_identity(adopted_root: str, source_rels: list[str], artifacts: dict) -> None:
    for rel in source_rels:
        src = os.path.join(adopted_root, rel.replace("/", os.sep))
        if not os.path.isfile(src):
            raise ActivationError(
                f"identidad de versión: falta el archivo {rel!r} en la raíz adoptada"
            )
        record = artifacts.get(rel)
        if not isinstance(record, dict) or not record.get("sha256"):
            raise ActivationError(
                f"identidad de versión: falta la entrada {rel!r} en {MANIFEST_NAME}"
            )
        actual = sha256_file(src)
        if actual != record["sha256"]:
            raise ActivationError(
                f"identidad de versión: sha256 divergente para {rel!r} "
                f"(manifest {record['sha256']}, actual {actual})"
            )


def load_prior_paths(project_root: str) -> dict:
    path = os.path.join(project_root, registry_rel(project_root))
    if not os.path.isfile(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (ValueError, OSError):
        return {}
    if not isinstance(data, dict) or not isinstance(data.get("paths"), dict):
        return {}
    return data["paths"]


def detect_conflict(project_root: str, emission: dict, prior: dict):
    """Mensaje de conflicto o ``None`` si la ruta es escribible (R-5)."""
    dest = os.path.join(project_root, emission["rel"])
    if not os.path.lexists(dest):
        return None
    record = prior.get(emission["rel"])

    if os.path.islink(dest):
        target = os.readlink(dest)
        if emission["kind"] == "symlink" and target == emission["target"]:
            return None
        if (
            isinstance(record, dict)
            and record.get("kind") == "symlink"
            and record.get("target") == target
        ):
            return None
    elif os.path.isfile(dest) and emission["kind"] == "file":
        with open(dest, "rb") as fh:
            if fh.read() == emission["content"]:
                return None
        if (
            isinstance(record, dict)
            and record.get("kind") == "file"
            and record.get("sha256") == sha256_file(dest)
        ):
            return None

    return (
        f"destino en conflicto: {emission['rel']} "
        "(existe y difiere de lo que se emitiría)"
    )


def prune_candidates(project_root: str, prior: dict, planned_rels: set[str]) -> list[str]:
    """Rutas propias registradas que ya no se emiten y siguen intactas."""
    out: list[str] = []
    for rel in sorted(prior):
        if rel in planned_rels:
            continue
        record = prior[rel]
        dest = os.path.join(project_root, rel)
        if not isinstance(record, dict) or not os.path.lexists(dest):
            continue
        if (
            record.get("kind") == "symlink"
            and os.path.islink(dest)
            and os.readlink(dest) == record.get("target")
        ):
            out.append(dest)
        elif (
            record.get("kind") == "file"
            and os.path.isfile(dest)
            and not os.path.islink(dest)
            and record.get("sha256") == sha256_file(dest)
        ):
            out.append(dest)
    return out


def config_step(project_root: str, planned: dict | None, prior: dict):
    """Plan activation's managed-keys step on `.opencode/opencode.jsonc` (D15).

    ``planned`` is the managed dict when OpenCode is a runtime, ``None`` when it
    is retired. Writes nothing. Returns ``(action, conflict)``:

    - action ``None`` (nothing to do), ``("write", data, record)`` or
      ``("delete", None, None)``; ``record`` is the registry entry (``None``
      when retired: the file is then no longer in the registry);
    - conflict a message, or ``None``.

    Conflicts are checked on the managed-keys projection only, so the
    agents entries written by prepare never make activation refuse.
    """
    dest = os.path.join(project_root, OPENCODE_CONFIG_REL)
    record = prior.get(OPENCODE_CONFIG_REL)
    recorded = isinstance(record, dict) and record.get("kind") == "file"
    if planned is None and not recorded:
        return None, None
    exists = os.path.lexists(dest)
    if exists and (os.path.islink(dest) or not os.path.isfile(dest)):
        if planned is None:
            return None, None
        return None, f"{CONFIG_CONFLICT} (existe y no es un archivo regular)"
    if not exists and planned is None:
        return None, None
    raw = None
    if exists:
        with open(dest, "rb") as fh:
            raw = fh.read()

    try:
        if planned is not None:
            rendered = opencode_config.render(raw, None, {}, (), managed=planned)
        else:
            rendered = opencode_config.render(
                raw, None, {}, (), managed_remove=PROJECTION_KEYS)
    except opencode_config.OpenCodeConfigError as exc:
        if planned is None:
            return None, None
        return None, f"{CONFIG_CONFLICT} ({exc})"

    document = json.loads(raw) if raw is not None else {}
    current = projection_of(document)
    vouched = bool(
        raw is not None
        and recorded
        and (
            (record.get("projection") == PROJECTION_MARKER
             and record.get("sha256") == projection_sha(current))
            or (record.get("projection") is None
                and record.get("sha256") == sha256_bytes(raw))
        )
    )

    if planned is not None:
        if current and current != planned and not vouched:
            return None, (
                f"{CONFIG_CONFLICT} (las claves gestionadas ($schema, skills) "
                "difieren de lo que se emitiría y no coinciden con el registro)"
            )
        data = rendered.config if rendered.config is not None else raw
        entry = {
            "kind": "file",
            "projection": PROJECTION_MARKER,
            "sha256": projection_sha(planned),
        }
        return ("write", data, entry), None

    if not vouched or rendered.config is None:
        return None, None
    if json.loads(rendered.config) == {}:
        return ("delete", None, None), None
    return ("write", rendered.config, None), None


def write_emission(project_root: str, emission: dict) -> None:
    dest = os.path.join(project_root, emission["rel"])
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if os.path.lexists(dest):
        os.unlink(dest)
    if emission["kind"] == "file":
        with open(dest, "wb") as fh:
            fh.write(emission["content"])
    else:
        os.symlink(emission["target"], dest)


def build_registry(adopted_root: str, manifest_sha: str, emissions: list[dict],
                   config_entry: dict | None = None) -> bytes:
    paths: dict = {}
    for emission in emissions:
        if emission["kind"] == "file":
            paths[emission["rel"]] = {
                "kind": "file",
                "sha256": sha256_bytes(emission["content"]),
            }
        else:
            paths[emission["rel"]] = {
                "kind": "symlink",
                "target": emission["target"],
            }
    if config_entry is not None:
        paths[OPENCODE_CONFIG_REL] = config_entry
    payload = {
        "adopted_root": adopted_root,
        "manifest_sha256": manifest_sha,
        "paths": paths,
    }
    return (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8")


def write_registry(project_root: str, content: bytes) -> None:
    dest = os.path.join(project_root, registry_rel(project_root))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(content)
    os.replace(tmp, dest)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Genera la activación CDAD por proyecto apuntando a la raíz adoptada."
    )
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--adopted-root", required=True)
    parser.add_argument("--runtime", action="append", choices=RUNTIMES, default=[])
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    # O-4: resolver las raíces a realpath en la validación de argumentos, de
    # modo que ortografías relativa/absoluta/vía-symlink produzcan bytes
    # idénticos (P2) y que la contención B-1 compare contra la raíz real.
    project_root = os.path.realpath(args.project_root)
    adopted_root = os.path.realpath(args.adopted_root)
    runtimes = list(dict.fromkeys(args.runtime)) or list(RUNTIMES)

    try:
        # U4/P1: the renderer must come from this checkout; without it nothing
        # is planned, checked or written.
        if opencode_config is None:
            raise ActivationError(
                "falta el módulo de render cdad_opencode_config.py en "
                "skills/cdad-cycle/scripts/ de esta copia: no se escribió nada"
            )
        if not os.path.isdir(project_root):
            raise ActivationError(f"--project-root no es un directorio: {project_root}")
        if not os.path.isdir(adopted_root):
            raise ActivationError(f"--adopted-root no es un directorio: {adopted_root}")
        manifest_path = os.path.join(adopted_root, MANIFEST_NAME)
        require_file(manifest_path)
        with open(manifest_path, "rb") as fh:
            manifest_raw = fh.read()
        manifest_sha = sha256_bytes(manifest_raw)
        manifest = json.loads(manifest_raw.decode("utf-8"))
        artifacts = manifest.get("artifacts")
        if not isinstance(artifacts, dict):
            raise ActivationError(
                f"manifest inválido: falta el mapa 'artifacts' en {MANIFEST_NAME}"
            )

        emissions, sources = build_plan(adopted_root, runtimes, artifacts)
        verify_identity(adopted_root, sources, artifacts)
    except ActivationError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    managed = opencode_managed(adopted_root) if "opencode" in runtimes else None
    prior = load_prior_paths(project_root)
    planned_rels = {emission["rel"] for emission in emissions}

    # B-1: la contención se comprueba antes de cualquier escritura o poda. Un
    # componente symlink que salga de R es conflicto nombrado y aborta todo.
    conflicts: list[str] = []
    for emission in emissions:
        dest = os.path.join(project_root, emission["rel"])
        escape = path_escape_conflict(project_root, dest)
        if escape is not None:
            conflicts.append(escape)
            continue
        message = detect_conflict(project_root, emission, prior)
        if message is not None:
            conflicts.append(message)

    # The config file has its own step (managed keys only); it is never
    # pruned as a whole file by the generic path below.
    config_action = None
    config_escape = path_escape_conflict(
        project_root, os.path.join(project_root, OPENCODE_CONFIG_REL)
    )
    if config_escape is not None:
        conflicts.append(config_escape)
    else:
        config_action, config_message = config_step(project_root, managed, prior)
        if config_message is not None:
            conflicts.append(config_message)

    prunes = prune_candidates(project_root, prior, planned_rels | {OPENCODE_CONFIG_REL})
    for path in prunes:
        escape = path_escape_conflict(project_root, path)
        if escape is not None:
            conflicts.append(escape)

    registry_escape = path_escape_conflict(
        project_root, os.path.join(project_root, registry_rel(project_root))
    )
    if registry_escape is not None:
        conflicts.append(registry_escape)

    if args.dry_run:
        for emission in emissions:
            print(f"would write {emission['rel']}")
        if config_action is not None:
            verb = "remove" if config_action[0] == "delete" else "write"
            print(f"would {verb} {OPENCODE_CONFIG_REL}")
        for path in prunes:
            print(f"would remove {rel_posix(project_root, path)}")
        for message in sorted(conflicts):
            print(f"conflict {message}", file=sys.stderr)
        return 1 if conflicts else 0

    if conflicts:
        for message in sorted(conflicts):
            print(f"error: {message}", file=sys.stderr)
        print("error: no se escribió nada (todo o nada)", file=sys.stderr)
        return 1

    for emission in emissions:
        write_emission(project_root, emission)
    config_entry = None
    if config_action is not None:
        action, data, entry = config_action
        config_path = Path(project_root) / OPENCODE_CONFIG_REL
        if action == "write":
            opencode_config.write_changed(config_path, data)
            config_entry = entry
        else:
            os.unlink(config_path)
    for path in prunes:
        os.unlink(path)
    write_registry(
        project_root,
        build_registry(adopted_root, manifest_sha, emissions, config_entry),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
