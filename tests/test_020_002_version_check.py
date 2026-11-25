"""Installation-view checks for 020-002 PC-3..PC-6.

Each test protects a distinct observable promise; without it the user could
mistake missing, foreign or conflicting installation evidence for coherence.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CHECKER = REPO / "skills/cdad-cycle/scripts/cdad-version-check.py"
VERSION = "a1a1a1a1"
OTHER = "b2b2b2b2"


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8")


def fixture(base):
    home = base / "home"
    home.mkdir(parents=True)
    xdg = base / "xdg"
    xdg.mkdir()
    project = base / "project"
    project.mkdir()
    cli_root = base / "cli"
    checker = cli_root / ".config/opencode/skills/cdad-cycle/scripts/cdad-version-check.py"
    checker.parent.mkdir(parents=True)
    shutil.copyfile(CHECKER, checker)
    shutil.copyfile(CHECKER.with_name("cdad_layout.py"), checker.with_name("cdad_layout.py"))
    write(cli_root / "version.txt", VERSION)
    env = {k: v for k, v in os.environ.items() if not k.startswith("CDAD_")}
    env.update(HOME=str(home), XDG_CONFIG_HOME=str(xdg), PYTHONDONTWRITEBYTECODE="1")
    return home, xdg, project, checker, env


def agent(root, name="cdad-test-writer", content="same"):
    write(root / (name + ".md"), content)


def snapshot(base):
    files = {}
    for p in base.rglob("*"):
        if p.is_file():
            try:
                content = p.read_bytes()
            except PermissionError:
                content = None
            files[str(p.relative_to(base))] = (p.stat().st_mtime_ns, content)
    return files


def check(base, checker, project, env, *args):
    before = snapshot(base)
    result = subprocess.run(
        [sys.executable, str(checker), "--project-root", str(project), *args],
        env=env, capture_output=True, text=True, timeout=30,
    )
    assert snapshot(base) == before, "PC-6: checker must not write"
    return result


def expect(result, verdict, code):
    assert result.returncode == code and verdict in result.stdout, (
        f"PC-3..5: expected {verdict}/{code}, got {result.returncode}: "
        f"{result.stdout} {result.stderr}"
    )


def test_effective_agent_view_follows_prepare_sources(tmp_path):
    """PC-3/4: without this test the checked view can differ from prepare's."""
    home, xdg, project, checker, env = fixture(tmp_path)
    h = home / ".config/opencode/agents"
    x = xdg / "opencode/agents"
    agent(h)
    agent(x)
    write(home / "version.txt", OTHER)
    write(x / "version.txt", VERSION)
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)
    explicit = home / "chosen"
    agent(explicit, "cdad-architect")
    write(explicit / "version.txt", VERSION)
    env["CDAD_OPENCODE_AGENTS_DIR"] = "~/chosen"
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)
    env.pop("CDAD_OPENCODE_AGENTS_DIR")
    env["XDG_CONFIG_HOME"] = "relative"
    write(home / "version.txt", VERSION)
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)
    # XDG and HOME are aliases of the same physical directory.
    alias = tmp_path / "alias"
    alias.mkdir()
    (alias / "opencode").symlink_to(home / ".config/opencode", target_is_directory=True)
    env["XDG_CONFIG_HOME"] = str(alias)
    result = check(tmp_path, checker, project, env)
    expect(result, "COHERENT", 0)
    assert "conflict" not in result.stdout.lower()

    # An activation's adopted root is not an OpenCode source fallback.
    from test_003_006_t2_activation import make_adopted_root, run_activate
    adopted = make_adopted_root(tmp_path / "adoption")
    agent(adopted / ".config/opencode/agents")
    write(adopted / "version.txt", VERSION)
    activated = run_activate(project, adopted, home=home)
    assert activated.returncode == 0, activated.stderr
    shutil.rmtree(home / ".config/opencode/agents")
    env["XDG_CONFIG_HOME"] = str(xdg)
    shutil.rmtree(x)
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)


def test_empty_or_unmarked_effective_view_is_unknown_with_named_sources(tmp_path):
    """PC-3/4/5: without this test absent evidence can appear coherent."""
    home, xdg, project, checker, env = fixture(tmp_path)
    h = home / ".config/opencode/agents"
    x = xdg / "opencode/agents"
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)
    assert str(h) in result.stdout and str(x) in result.stdout
    agent(h)
    agent(x, "cdad-architect")
    write(home / "version.txt", VERSION)
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)
    assert str(x) in result.stdout
    marker = x / "version.txt"
    write(marker, VERSION)
    marker.chmod(0)
    try:
        try:
            marker.read_bytes()
        except PermissionError:
            result = check(tmp_path, checker, project, env)
            expect(result, "UNKNOWN", 3)
            assert str(x) in result.stdout
    finally:
        marker.chmod(0o600)
    write(x / "version.txt", "")
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)
    assert str(x) in result.stdout


def test_conflicting_duplicate_agents_report_all_ids_and_roots(tmp_path):
    """PC-4/5: without this test equal markers can hide incompatible agents."""
    home, xdg, project, checker, env = fixture(tmp_path)
    h = home / ".config/opencode/agents"
    x = xdg / "opencode/agents"
    for name in ("cdad-architect", "cdad-reviewer"):
        agent(h, name, "home")
        agent(x, name, "xdg")
    agent(h, "cdad-implementer")
    agent(x, "cdad-implementer")
    write(home / "version.txt", VERSION)
    write(x / "version.txt", VERSION)
    result = check(tmp_path, checker, project, env)
    expect(result, "DRIFT", 1)
    for value in ("cdad-architect", "cdad-reviewer", str(h), str(x)):
        assert value in result.stdout, f"PC-4: missing conflict evidence {value}: {result.stdout}"
    (x / "version.txt").unlink()
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)
    assert "cdad-architect" in result.stdout and "cdad-reviewer" in result.stdout


def test_agent_markers_respect_installation_boundaries(tmp_path):
    """PC-4/5: without this test an ancestor can lend an unrelated marker."""
    home, xdg, project, checker, env = fixture(tmp_path)
    source = tmp_path / "outer" / "custom"
    agent(source)
    write(source.parent / "version.txt", VERSION)
    env["CDAD_OPENCODE_AGENTS_DIR"] = str(source)
    result = check(tmp_path, checker, project, env)
    expect(result, "UNKNOWN", 3)
    assert str(source) in result.stdout
    write(source / "version.txt", VERSION)
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)
    installed = tmp_path / "installed"
    source = installed / ".config/opencode/agents"
    agent(source)
    write(tmp_path / "version.txt", VERSION)
    write(source / "version.txt", OTHER)
    env["CDAD_OPENCODE_AGENTS_DIR"] = str(source)
    expect(check(tmp_path, checker, project, env), "UNKNOWN", 3)
    write(installed / "version.txt", VERSION)
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)


def test_retired_checker_interfaces_cannot_override_installation_evidence(tmp_path):
    """PC-3/5: without this test a stale pin or override can mislead users."""
    home, xdg, project, checker, env = fixture(tmp_path)
    source = home / ".config/opencode/agents"
    agent(source)
    write(home / "version.txt", VERSION)
    expect(check(tmp_path, checker, project, env), "COHERENT", 0)
    write(project / ".opencode/agents/.cdad-derived.json", json.dumps({
        "schema_version": 1, "source_version": OTHER, "source_dir": str(source), "agents": {}
    }))
    result = check(tmp_path, checker, project, env)
    expect(result, "COHERENT", 0)
    assert "project:" not in result.stdout.lower()
    result = check(tmp_path, checker, project, env, "--install-root", str(home))
    assert result.returncode == 2 and "usage:" in result.stderr.lower(), result.stderr


def test_status_preserves_evidence_without_inventing_a_culprit(tmp_path):
    """PC-4/6: without this test status can lose evidence or invent a culprit."""
    from test_004_002_t2_bootstrap import build_project

    home, xdg, project, checker, env = fixture(tmp_path)
    build_project(project)
    install = tmp_path / "status-install"
    shutil.copytree(REPO / "skills", install / "skills", symlinks=True)
    write(install / "version.txt", VERSION)
    cli = install / "skills/cdad-cycle/scripts/cdad_packet.py"
    h = home / ".config/opencode/agents"
    x = xdg / "opencode/agents"
    agent(h, "cdad-reviewer", "home")
    agent(x, "cdad-reviewer", "xdg")
    write(home / "version.txt", VERSION)
    write(x / "version.txt", VERSION)
    before = snapshot(tmp_path)
    result = subprocess.run(
        [sys.executable, str(cli), "status", "--project-root", str(project)],
        env=env, capture_output=True, text=True, timeout=60,
    )
    assert snapshot(tmp_path) == before, "PC-6: status must not write"
    assert result.returncode == 0, f"PC-6: status must produce JSON: {result.stderr}"
    try:
        version = json.loads(result.stdout)["version"]
    except (ValueError, KeyError) as exc:
        raise AssertionError(f"PC-6: missing status version: {result.stdout}") from exc
    assert version["verdict"] == "DRIFT" and version["verified"] is False, version
    cause = json.dumps(version.get("cause", ""))
    assert all(s in cause for s in ("cdad-reviewer", str(h), str(x))), version
    assert "agents" in version.get("divergent_legs", []), version
    text = json.dumps(version).lower()
    assert "republish-agents" not in text and "prepare" not in text, version
    # PC-6: without this assertion a missing marker can obscure a known conflict.
    (x / "version.txt").unlink()
    result = subprocess.run(
        [sys.executable, str(cli), "status", "--project-root", str(project)],
        env=env, capture_output=True, text=True, timeout=60,
    )
    assert result.returncode == 0, result.stderr
    unknown = json.loads(result.stdout)["version"]
    assert unknown["verdict"] == "UNKNOWN" and unknown["verified"] is False, unknown
    cause = json.dumps(unknown.get("cause", "")).lower()
    assert "conflict:" in cause and "missing:" in cause, unknown
    assert "absence, not incoherence" not in cause, unknown
    write(x / "version.txt", VERSION)
    # No CLI marker: a disagreement is evidence, not evidence of a culprit.
    (install / "version.txt").unlink()
    agent(x, "cdad-reviewer", "home")
    write(home / "version.txt", OTHER)
    agent(home / ".claude/agents")
    before = snapshot(tmp_path)
    result = subprocess.run(
        [sys.executable, str(cli), "status", "--project-root", str(project)],
        env=env, capture_output=True, text=True, timeout=60,
    )
    assert snapshot(tmp_path) == before
    assert result.returncode == 0, result.stderr
    version = json.loads(result.stdout)["version"]
    assert version["verdict"] == "UNKNOWN" and version["verified"] is False, version
    assert not version.get("divergent_legs"), version


def test_cc_installation_root_prefers_activation_registry(tmp_path):
    """PC-5: without this test the global CC install can hide the adopted root."""
    home, xdg, project, checker, env = fixture(tmp_path)
    source = home / ".config/opencode/agents"
    agent(source)
    write(home / "version.txt", VERSION)
    agent(home / ".claude/agents")
    from test_003_006_t2_activation import make_adopted_root, run_activate
    adopted = make_adopted_root(tmp_path / "adopted")
    write(adopted / "version.txt", OTHER)
    activated = run_activate(project, adopted, home=home)
    assert activated.returncode == 0, activated.stderr
    registry = json.loads((project / ".cdad-execution/activation.json").read_text())
    assert registry["adopted_root"] == str(adopted)
    result = check(tmp_path, checker, project, env)
    expect(result, "DRIFT", 1)
    assert OTHER in result.stdout, result.stdout
