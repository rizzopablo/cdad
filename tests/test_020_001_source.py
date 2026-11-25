#!/usr/bin/env python3
"""020-001 — source resolution, F1/F5/F6/F7 and PC-16 (U3).

Contract: spec.md §2 "Installed-agent source (D11, amended by D17)" and
"Fail-closed cases" (F1, F5, F6, F7); §3 PC-8 and PC-16; audit §5.5 and
AG-3/AG-11.

The installed source is always a private copy of the frozen fixtures; the
real HOME is never read by these tests (they pass an explicit HOME when the
case needs the global directory). Every assertion is an observable: rc, the
named cause in the message, and the project tree.

Test -> postcondition trace:

  test_f1_missing_packet_agent_refused_named ....... PC-8/F1 (AG-3)
  test_f1_missing_declared_id_refused_named ....... PC-8/F1
  test_f5_installed_catchall_each_action_effect ... PC-8/F5 (D6 2nd am.)
  test_f5_action_star_after_first_owned ........... PC-8/F5
  test_f5_rule_less_role_with_installed_grep ...... PC-8/F5 (D8)
  test_f6_declared_adopted_root_agents_dir_refused  PC-8/F6 (D11 amended)
  test_pc16_activated_isolated_root_uses_global .... PC-16 (AG-11)
  test_f7_no_source_with_copies_refused ........... PC-8/F7 (D9)
  test_f7_no_source_no_copies_warns_rc0 ........... PC-8/F7 (D9/T-8)
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _020_001_support import (
    ENTRY_ROLES,
    INSTALLED,
    config_path,
    distinctive_agent,
    entry_roles_with_entries,
    home_with_agents,
    load_config,
    make_adopted_root,
    make_project,
    record_path,
    run_activate,
    run_prepare,
    sha256_bytes,
    source_copy,
    tree_snapshot,
    variant_source,
)

DERIVED_DIR = ".opencode/agents"


class SourceCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="cdad-020-001-source-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)

    def project(self, name: str = "project"):
        return make_project(self.tmp / name)

    def assert_refused(self, result, *needles: str) -> None:
        self.assertNotEqual(
            result.returncode,
            0,
            "PC-8: the case must refuse; got rc=0.\n"
            f"stdout: {result.stdout}\nstderr: {result.stderr}",
        )
        combined = result.stdout + result.stderr
        for needle in needles:
            with self.subTest(needle=needle):
                self.assertIn(
                    needle,
                    combined,
                    f"PC-8/AG-3: the refusal must name {needle!r}; got: {combined!r}",
                )


class TestF1(SourceCase):
    def test_f1_missing_packet_agent_refused_named(self) -> None:
        """PC-8/F1: the packet agent absent from the source refuses, named.

        The probe showed such an entry would create an allow-all primary
        agent; the refusal writes nothing.
        """
        project = self.project()
        source = source_copy(self.tmp / "f1-packet")
        (source / "cdad-test-writer.md").unlink()
        _ = project.execution_path
        before = tree_snapshot(project.root)
        result = run_prepare(project, source=source)
        self.assert_refused(result, "cdad-test-writer")
        self.assertEqual(
            before, tree_snapshot(project.root),
            "PC-8/F1: the refusal writes nothing (bytes and mtimes unchanged)",
        )
        self.assertFalse(config_path(project).exists())
        self.assertFalse(record_path(project).exists())

    def test_f1_missing_declared_id_refused_named(self) -> None:
        """PC-8/F1: any id that would be declared must exist in the source."""
        project = self.project()
        source = source_copy(self.tmp / "f1-declared")
        (source / "cdad-implementer.md").unlink()
        result = run_prepare(project, source=source)
        self.assert_refused(result, "cdad-implementer")
        self.assertFalse(config_path(project).exists())
        self.assertFalse(record_path(project).exists())


class TestF2(SourceCase):
    def test_f2_owned_entry_without_record_names_missing_record(self) -> None:
        """PC-8/F2: without this test users get a false cause for a missing record."""
        project = self.project("f2-no-record")
        source = source_copy(self.tmp / "f2-source")
        first = run_prepare(project, source=source)
        self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
        config = load_config(project)
        config["agents"]["cdad-test-writer"]["unexpected"] = "edited"
        config_path(project).write_text(json.dumps(config), encoding="utf-8")
        record_path(project).unlink()
        before = tree_snapshot(project.root)
        result = run_prepare(project, source=source)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(before, tree_snapshot(project.root), "F2: refusal preserves bytes and mtimes")
        message = (result.stdout + result.stderr).lower()
        self.assertRegex(message, r"(missing|no|absent).{0,40}(render )?record|record.{0,40}(missing|absent|not found)",
                         "F2: refusal must name the missing render record: " + message)
        self.assertNotIn("differs from the recorded hash", message)


class TestF5(SourceCase):
    CATCHALL_VARIANTS = [
        ("catchall-read-allow", "cdad-test-writer.md", "read"),
        ("catchall-read-ask", "cdad-test-writer.md", "read"),
        ("catchall-read-deny", "cdad-test-writer.md", "read"),
        ("catchall-grep-allow", "cdad-test-writer.md", "grep"),
        ("catchall-grep-ask", "cdad-test-writer.md", "grep"),
        ("catchall-grep-deny", "cdad-test-writer.md", "grep"),
        ("catchall-glob-allow", "cdad-test-writer-odoo.md", "glob"),
        ("catchall-glob-ask", "cdad-test-writer-odoo.md", "glob"),
        ("catchall-glob-deny", "cdad-test-writer-odoo.md", "glob"),
    ]

    def test_f5_installed_catchall_each_action_effect(self) -> None:
        """PC-8/F5: a catch-all of ANY effect for read/grep/glob refuses.

        Three actions x three effects: an allow suppresses the leading `.env`
        rules, an ask turns today's allow into ask and a deny narrows; none
        can be proven at parity, so all refuse (D6 second amendment).
        """
        for index, (variant, agent, action) in enumerate(self.CATCHALL_VARIANTS):
            with self.subTest(variant=variant):
                project = self.project(f"f5-{index}")
                source = variant_source(self.tmp, variant, name=f"f5-src-{index}")
                result = run_prepare(project, source=source)
                self.assert_refused(
                    result, Path(agent).stem, action,
                )
                self.assertFalse(
                    config_path(project).exists(),
                    f"PC-8/F5 ({variant}): no config on a refusal",
                )
                self.assertFalse(
                    record_path(project).exists(),
                    f"PC-8/F5 ({variant}): no record on a refusal",
                )

    def test_f5_action_star_after_first_owned(self) -> None:
        """PC-8/F5: an action-`*` rule after the first owned rule refuses."""
        project = self.project("f5-star")
        source = variant_source(self.tmp, "action-star-after-owned",
                                name="f5-star-src")
        result = run_prepare(project, source=source)
        self.assert_refused(result, "cdad-test-writer")
        combined = (result.stdout + result.stderr).lower()
        self.assertTrue(
            "action" in combined or "*" in combined,
            f"PC-8/F5: the message must identify the action-* cause; got: {combined!r}",
        )

    def test_f5_rule_less_role_with_installed_grep(self) -> None:
        """PC-8/F5 (D8): a rule-less role carrying installed grep rules refuses."""
        project = self.project("f5-d8")
        source = variant_source(self.tmp, "rule-less-with-grep", name="f5-d8-src")
        result = run_prepare(project, source=source)
        self.assert_refused(result, "cdad-architect", "grep")
        self.assertFalse(config_path(project).exists())


class TestF6AndPC16(SourceCase):
    def test_d11_xdg_union_precedence_and_home_fallback(self) -> None:
        """D11/PC-4: without this test users can receive rules from the wrong installation."""
        home = self.tmp / "union-home"
        home_agents = home_with_agents(home)
        xdg = self.tmp / "union-xdg"
        xdg_agents = xdg / "opencode" / "agents"
        xdg_agents.mkdir(parents=True)
        distinctive_agent(INSTALLED / "cdad-test-writer.md",
                          home_agents / "cdad-test-writer.md", "docs/home-only.md")
        distinctive_agent(INSTALLED / "cdad-test-writer.md",
                          xdg_agents / "cdad-test-writer.md", "docs/xdg-only.md")
        (xdg_agents / "cdad-implementer.md").write_bytes(
            (home_agents / "cdad-implementer.md").read_bytes())
        (home_agents / "cdad-implementer.md").unlink()
        for case, xdg_value in (("absolute", str(xdg)), ("unset", None),
                                ("empty", ""), ("relative", "relative-xdg")):
            with self.subTest(case=case):
                if case != "absolute":
                    (home_agents / "cdad-implementer.md").write_bytes(
                        (xdg_agents / "cdad-implementer.md").read_bytes())
                project = self.project("union-" + case)
                result = run_prepare(project, home=home,
                                     env_extra={"XDG_CONFIG_HOME": xdg_value})
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                config = load_config(project)
                self.assertEqual(entry_roles_with_entries(config), sorted(ENTRY_ROLES))
                resources = {rule.get("resource") for rule in
                             config["agents"]["cdad-test-writer"]["permissions"]}
                expected = "docs/xdg-only.md" if case == "absolute" else "docs/home-only.md"
                other = "docs/home-only.md" if case == "absolute" else "docs/xdg-only.md"
                self.assertIn(expected, resources, "D11: selected rules must come from the winning source")
                self.assertNotIn(other, resources)

    def activated_project(self, name: str):
        project = self.project(name)
        adopted = make_adopted_root(self.tmp / f"{name}-base")
        activation = run_activate(project.root, adopted)
        if activation.returncode != 0:
            raise AssertionError(
                "fixture precondition: the activation of the synthetic adopted "
                f"root failed: {activation.stdout}\n{activation.stderr}"
            )
        return project, adopted

    def test_f6_declared_adopted_root_agents_dir_refused(self) -> None:
        """PC-8/F6 (D11 amended): the retired isolation path is refused, named.

        The message names the declared directory, the registered root and the
        remedy (runtime global directory; adopted root supplies only skills).
        """
        project, adopted = self.activated_project("f6")
        declared = adopted / ".config" / "opencode" / "agents"
        self.assertTrue(
            declared.is_dir(), "fixture: the adopted root must expose its agents dir"
        )
        config = config_path(project)
        before = (config.read_bytes(), config.stat().st_mtime_ns)
        result = run_prepare(project, source=declared)
        self.assert_refused(result, str(declared), str(adopted))
        combined = (result.stdout + result.stderr).lower()
        self.assertIn("global", combined,
                      "PC-8/F6: the remedy must say the runtime loads agents "
                      "from its global agents directory")
        self.assertIn("skills", combined,
                      "PC-8/F6: the remedy must say the adopted root supplies "
                      "only skills")
        self.assertEqual(
            before, (config.read_bytes(), config.stat().st_mtime_ns),
            "PC-8/F6: the refusal writes nothing",
        )
        self.assertFalse(record_path(project).exists())

    def test_pc16_activated_isolated_root_uses_global(self) -> None:
        """PC-16 (AG-11): an ADR-017 activation prepares against HOME, not the root.

        The isolated root's agents carry a `docs/isolated-only.md` deny and
        HOME's carry `docs/global-only.md`: rc=0 alone is not discriminating;
        the block must carry the global fingerprint and not the isolated one.
        """
        project, adopted = self.activated_project("pc16")
        home = self.tmp / "pc16-home"
        global_agents = (
            self.tmp / "pc16-global"
        )
        global_agents.mkdir(parents=True)
        distinctive_agent(
            INSTALLED / "cdad-test-writer.md",
            global_agents / "cdad-test-writer.md",
            "docs/global-only.md",
        )
        home_with_agents(home, {"cdad-test-writer.md": global_agents / "cdad-test-writer.md"})

        result = run_prepare(project, home=home)
        if result.returncode != 0:
            self.fail(
                "PC-16: an ADR-017-activated project (registered isolated root, "
                "no variable) must prepare with rc=0 against the runtime's "
                f"global directory:\nrc={result.returncode}\n"
                f"stdout={result.stdout}\nstderr={result.stderr}"
            )
        config = load_config(project)
        self.assertEqual(
            entry_roles_with_entries(config), sorted(ENTRY_ROLES),
            "PC-16: the block carries the owned entries",
        )
        block = config["agents"]["cdad-test-writer"]["permissions"]
        self.assertIn(
            {"action": "read", "resource": "docs/global-only.md", "effect": "allow"},
            block,
            "PC-16/AG-11: the reset must show HOME's installed rules; without "
            "this fingerprint rc=0 could have come from the isolated root",
        )
        self.assertNotIn(
            "docs/isolated-only.md",
            {entry.get("resource") for entry in block},
            "PC-16/AG-11: the registered adopted root must NOT be an agents source",
        )
        self.assertEqual(
            config.get("$schema"), "https://opencode.ai/config.json",
            "PC-16: activation's `$schema` is preserved by prepare",
        )
        self.assertEqual(
            config.get("skills"),
            [str(adopted / ".config" / "opencode" / "skills")],
            "PC-16: the adopted root keeps supplying `skills`",
        )


class TestF7(SourceCase):
    def empty_home(self, name: str) -> Path:
        home = self.tmp / name
        home.mkdir()
        return home

    def test_f7_no_source_with_copies_refused(self) -> None:
        """PC-8/F7 (D9): no source and owned copies left -> refuse, no writes."""
        project = self.project("f7-refuse")
        copy = project.root / DERIVED_DIR / "cdad-test-writer.md"
        copy.parent.mkdir(parents=True)
        copy.write_bytes((INSTALLED / "cdad-test-writer.md").read_bytes())
        manifest = copy.parent / ".cdad-derived.json"
        manifest.write_text(json.dumps({"agents": {copy.name: {
            "base_sha256": sha256_bytes(copy.read_bytes()),
            "derived_sha256": sha256_bytes(copy.read_bytes()),
            "source_sha256": sha256_bytes(copy.read_bytes()),
        }}}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        _ = project.execution_path
        before = tree_snapshot(project.root)
        result = run_prepare(project, home=self.empty_home("f7-home-a"))
        self.assert_refused(result, "agent")
        self.assertEqual(
            before, tree_snapshot(project.root),
            "PC-8/F7: retiring the copies without writing the block would "
            "widen permissions; the refusal must write nothing",
        )

    def test_f7_no_source_no_copies_warns_rc0(self) -> None:
        """PC-8/F7 (D9/T-8): no source and no copies -> rc=0 warning, no artifacts."""
        project = self.project("f7-warn")
        result = run_prepare(project, home=self.empty_home("f7-home-b"))
        self.assertEqual(
            result.returncode,
            0,
            "PC-8/F7: with no source and no owned copies the existing rc=0 "
            f"warning stays: rc={result.returncode}\n{result.stderr}",
        )
        self.assertRegex(
            result.stderr,
            r"deriv|agent",
            f"PC-8/F7/R9: stderr must warn about agents; got {result.stderr!r}",
        )
        self.assertFalse(
            config_path(project).exists(),
            "PC-8/F7/T-8: no config is written when there is no source",
        )
        self.assertFalse(
            record_path(project).exists(),
            "PC-8/F7/T-8: no record is written when there is no source",
        )


if __name__ == "__main__":
    unittest.main()
