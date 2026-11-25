"""020-002 PC-1: retirement of the independent republication interface."""

import subprocess
import sys
from pathlib import Path

from _020_001_support import CLI, load_config, make_project, prepare_ok, source_copy


def test_republish_interface_is_rejected_without_writes(tmp_path: Path) -> None:
    """PC-1: without this test, users could invoke a retired project writer."""
    project = make_project(tmp_path)

    def snapshot():
        paths = [project.root, *sorted(project.root.rglob("*"))]
        return {
            str(path.relative_to(project.root)): (
                path.lstat().st_mtime_ns,
                path.read_bytes() if path.is_file() else None,
            )
            for path in paths
        }

    help_result = subprocess.run(
        [sys.executable, str(CLI), "--help"],
        capture_output=True, text=True, stdin=subprocess.DEVNULL,
    )
    assert help_result.returncode == 0
    before = snapshot()
    result = subprocess.run(
        [sys.executable, str(CLI), "republish-agents", "--project-root",
         str(project.root)],
        capture_output=True, text=True, stdin=subprocess.DEVNULL,
    )
    after = snapshot()
    assert "republish-agents" not in help_result.stdout, (
        "PC-1: the retired verb remains in CLI help"
    )
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert "invalid choice" in result.stderr
    assert after == before, "PC-1: rejected invocation changed the project tree"


def test_rendered_agents_keep_explicit_local_agent_edit_deny(tmp_path: Path) -> None:
    """PC-7: without this test users could lose the local-agent authoring barrier."""
    project = make_project(tmp_path)
    prepare_ok(project, source=source_copy(tmp_path))
    agents = load_config(project)["agents"]
    rule = {"action": "edit", "resource": ".opencode/agents/**", "effect": "deny"}
    for name in (
        "cdad-test-writer", "cdad-test-writer-odoo",
        "cdad-implementer", "cdad-implementer-odoo", "cdad-orchestrator",
    ):
        assert rule in agents[name]["permissions"], name
