#!/usr/bin/env python3
"""Shared project fixtures for 020-001 RED (helper, NOT a test module).

No implementation source is read: every project is a temporary synthetic
repository built by the suite's public fixtures and every observation is an
output of the public CLI (`scripts/cdad_packet.py`, `scripts/cdad-activate.py`)
or of the published project tree.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from tests.product_staging import REPO_ROOT
from tests.test_packet_prepare import PrepareProject

CLI = REPO_ROOT / "scripts" / "cdad_packet.py"
ACTIVATE = REPO_ROOT / "scripts" / "cdad-activate.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
INSTALLED = FIXTURES / "installed-agents"
VARIANTS = FIXTURES / "variants"
POLICY_REL = "docs/cdad-policy.json"
CONFIG_REL = ".opencode/opencode.jsonc"
RECORD_REL = ".cdad-execution/opencode-agents.json"
OPERATIONAL = ".cdad-execution"

# Roles whose `_derived_maps` is non-empty under the product policy (measured
# through the public publication and frozen in the derived baseline): the
# readers resolve to empty maps (D3) and therefore get no entry.
ENTRY_ROLES = (
    "cdad-implementer",
    "cdad-implementer-odoo",
    "cdad-orchestrator",
    "cdad-test-writer",
    "cdad-test-writer-odoo",
)
# Roles with empty maps under the product policy (D3): no entry, no catch-all.
RULE_LESS_ROLES = (
    "cdad-architect",
    "cdad-architect-odoo",
    "cdad-reviewer",
    "cdad-reviewer-odoo",
    "cdad-scribe",
    "cdad-scribe-odoo",
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def make_project(tmp_path: Path, role: str = "test-writer",
                 substage: str = "red") -> PrepareProject:
    """A valid packet project (declaration, policy, state and execution)."""
    root = Path(tmp_path).resolve() / "project"
    root.mkdir(parents=True, exist_ok=True)
    return PrepareProject(root, role, substage)


def source_copy(tmp_path: Path, name: str = "agents-source") -> Path:
    """A private copy of the 11 captured installed agents (never HOME)."""
    dest = Path(tmp_path).resolve() / name
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for agent in sorted(INSTALLED.glob("cdad-*.md")):
        shutil.copy2(agent, dest / agent.name)
    return dest


def variant_source(tmp_path: Path, variant: str,
                   name: str | None = None) -> Path:
    """The base source with one variant overlaid under its base agent name."""
    doc = json.loads((VARIANTS / "VARIANT-MANIFEST.json").read_text())
    meta = doc["variants"][variant]
    dest = source_copy(tmp_path, name or f"agents-{variant}")
    shutil.copy2(VARIANTS / f"{variant}.md", dest / meta["overlay_as"])
    return dest


def prepare_env(source: Path | None = None, home: Path | None = None,
                extra: dict | None = None) -> dict:
    env = dict(os.environ)
    env.pop("CDAD_OPENCODE_AGENTS_DIR", None)
    if source is not None:
        env["CDAD_OPENCODE_AGENTS_DIR"] = str(source)
    if home is not None:
        env["HOME"] = str(home)
        env.pop("XDG_CONFIG_HOME", None)
    if extra:
        for key, value in extra.items():
            if value is None:
                env.pop(key, None)
            else:
                env[key] = value
    return env


def run_prepare(project: PrepareProject, *extra: str,
                source: Path | None = None, home: Path | None = None,
                env_extra: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CLI), "prepare", *project.args(*extra)],
        cwd=str(REPO_ROOT),
        env=prepare_env(source, home, env_extra),
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )


def prepare_ok(project: PrepareProject, *extra: str,
               source: Path | None = None, home: Path | None = None,
               env_extra: dict | None = None) -> subprocess.CompletedProcess:
    result = run_prepare(project, *extra, source=source, home=home,
                         env_extra=env_extra)
    if result.returncode != 0:
        raise AssertionError(
            "fixture precondition: prepare failed; the approved contract "
            "requires a legitimate preparation to succeed (PC-4/PC-16):\n"
            f"rc={result.returncode}\nstdout: {result.stdout}\n"
            f"stderr: {result.stderr}"
        )
    return result


def run_packet(*args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=str(REPO_ROOT),
        env=env or dict(os.environ),
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )


def config_path(project) -> Path:
    root = project if isinstance(project, (str, os.PathLike)) else project.root
    return Path(root) / CONFIG_REL


def record_path(project) -> Path:
    root = project if isinstance(project, (str, os.PathLike)) else project.root
    return Path(root) / RECORD_REL


def load_config(project) -> dict:
    """The published config, with a contract-shaped failure when it is missing."""
    path = config_path(project)
    if not path.is_file():
        raise AssertionError(
            "PC-1/PC-4: `.opencode/opencode.jsonc` was not written by prepare. "
            "The approved contract makes the config the only project artifact "
            "for OpenCode permissions (D1/D4); without it the project keeps "
            "the retired agent copies or no permissions at all."
        )
    return json.loads(path.read_text(encoding="utf-8"))


def load_record(project) -> dict:
    path = record_path(project)
    if not path.is_file():
        raise AssertionError(
            "PC-1: the render record `<operational_dir>/opencode-agents.json` "
            "was not written; the approved contract requires it to hold "
            "`{\"schema\": 1, \"entries\": {...}}` (spec §2)"
        )
    return json.loads(path.read_text(encoding="utf-8"))


def policy_doc(project) -> dict:
    return json.loads((Path(project.root) / POLICY_REL).read_text(encoding="utf-8"))


def write_policy(project, doc: dict) -> str:
    """Materialise an owner policy and rebind the execution context to it.

    Called BEFORE the canonical execution context is materialised by
    `PrepareProject.args()`, so the binding and the state agree with the
    policy bytes the renderer reads.
    """
    import base64

    raw = (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")
    path = Path(project.root) / POLICY_REL
    path.write_bytes(raw)
    digest = sha256_bytes(raw)
    snapshot = base64.b64encode(raw).decode("ascii")
    execution = project.fixture.execution
    execution["execution"]["policy_sha256"] = digest
    execution["path_policy"] = doc["path_policy"]
    execution["policy"] = {
        "path": POLICY_REL,
        "schema_version": doc.get("schema_version", 1),
        "sha256": digest,
        "snapshot": snapshot,
    }
    execution["policy_history"] = [{"sha256": digest, "snapshot": snapshot}]
    canonical = (
        Path(project.root) / OPERATIONAL / "executions"
        / execution["execution"]["id"] / "execution.json"
    )
    if canonical.is_file():
        canonical.write_text(
            json.dumps(execution, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    state = json.loads(project.state_path.read_text(encoding="utf-8"))
    if not isinstance(state.get("execution"), dict):
        state["execution"] = dict(execution["execution"])
    state["execution"]["policy_sha256"] = digest
    project.state_path.write_text(json.dumps(state), encoding="utf-8")
    return digest


def tree_snapshot(root) -> dict[str, tuple[bytes, int] | None]:
    """rel path -> (bytes, mtime_ns) for files, None for directories."""
    root = Path(root)
    out: dict[str, tuple[bytes, int] | None] = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            out[rel] = (b"->" + os.readlink(path).encode(), path.lstat().st_mtime_ns)
        elif path.is_file():
            stat = path.stat()
            out[rel] = (path.read_bytes(), stat.st_mtime_ns)
        elif path.is_dir():
            out[rel] = None
    return out


def home_with_agents(home: Path, overlay: dict[str, Path] | None = None) -> Path:
    """Seed a HOME whose global agents directory holds the frozen 11 agents."""
    agents = Path(home) / ".config/opencode/agents"
    agents.mkdir(parents=True, exist_ok=True)
    for agent in sorted(INSTALLED.glob("cdad-*.md")):
        shutil.copy2(agent, agents / agent.name)
    for name, src in (overlay or {}).items():
        shutil.copy2(src, agents / name)
    return agents


def append_agent_rule(base: Path, dest: Path, rule: str) -> Path:
    """Copy `base` to `dest` and append one permission entry to its block."""
    text = base.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.rstrip("\n") == "permissions:")
    index = start + 1
    while index < len(lines) and (lines[index].startswith("  ") or not lines[index].strip()):
        index += 1
    lines.insert(index, rule)
    dest.write_text("".join(lines), encoding="utf-8")
    return dest


def distinctive_agent(source: Path, target: Path, extra_resource: str) -> Path:
    """Copy one agent adding a benign, valid `read` deny used as a fingerprint."""
    rule = f"  - action: read\n    resource: {extra_resource}\n    effect: deny\n"
    return append_agent_rule(source, target, rule)


def make_adopted_root(base: Path, *, agents_note: str = "isolated") -> Path:
    """Synthetic adopted root (activation manifest) including OpenCode agents.

    Wraps the existing 003-006 activation fixture (public behaviour: a
    manifest with the sha of every emitted artifact) and adds the runtime's
    agents directory the contract names (`<root>/.config/opencode/agents`).
    The agents are VALID (no catch-all): they only differ from HOME's, so
    PC-16 can prove which directory the block came from.
    """
    from tests.test_003_006_t2_activation import make_adopted_root as _make

    root = _make(base)
    agents_dir = root / ".config/opencode/agents"
    agents_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = root / ".cdad-install-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for agent in sorted(INSTALLED.glob("cdad-*.md")):
        marker = f"docs/{agents_note}-only.md"
        target = agents_dir / agent.name
        distinctive_agent(agent, target, marker)
        manifest["artifacts"][
            f".config/opencode/agents/{agent.name}"
        ] = {"sha256": sha256_bytes(target.read_bytes()),
             "source": f"sources/agents/{agent.name}"}
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return root


def run_activate(project_root, adopted_root, *, home: Path | None = None,
                 extra: tuple[str, ...] = ()) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    if home is not None:
        env["HOME"] = str(home)
    return subprocess.run(
        [sys.executable, str(ACTIVATE),
         "--project-root", str(project_root),
         "--adopted-root", str(adopted_root),
         *extra],
        cwd=str(REPO_ROOT),
        env=env,
        capture_output=True,
        text=True,
        stdin=subprocess.DEVNULL,
    )


def entry_roles_with_entries(config: dict) -> list[str]:
    return sorted(agent for agent in config.get("agents", {}) if agent.startswith("cdad-"))
