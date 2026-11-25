#!/usr/bin/env python3
"""020-001 — activation, record migration, pruning and module layout (U4).

Contract: spec.md §2 (P2 record, migration D15, pruning D15) and §3 PC-9,
PC-11, PC-13; plan §1 P1/P2 and §2 U4; audit §5.6.

Black-box: `python3 scripts/cdad-activate.py` and `prepare` are subprocesses;
the adopted root is the synthetic activation fixture (public manifest) and
the installed agents are private copies of the frozen fixtures. No
implementation source is read.

Test -> postcondition trace:

  test_pc9_activation_then_prepare_and_reverse ... PC-9 (D12 order) + PC-11
  test_pc9_foreign_conflict_still_refuses ....... PC-9 negative control
  test_pc13_prechange_record_migrated_once ...... PC-13 (whole-file -> projection)
  test_pc13_pruning_keeps_config_with_entries ... PC-13 (D15 pruning)
  test_pc13_pruning_deletes_config_without_keys . PC-13 (D15 deletion)
  test_u4_checkout_layout_imports_own_module .... U4/P1 layout
  test_u4_install_deploys_module_next_to_cli ... U4/P1 install layout
"""
from __future__ import annotations

import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from _opencode_eval import canonical_json_bytes
from _020_001_support import (
    ENTRY_ROLES,
    REPO_ROOT,
    config_path,
    entry_roles_with_entries,
    home_with_agents,
    load_config,
    make_adopted_root,
    make_project,
    prepare_ok,
    run_activate,
    sha256_bytes,
    source_copy,
    tree_snapshot,
)

REGISTRY_REL = ".cdad-execution/activation.json"
CONFIG_REL = ".opencode/opencode.jsonc"
PROJECTION_MARKER = "managed-keys-v1"


class ActivationCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="cdad-020-001-activation-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.home = self.tmp / "home"
        home_with_agents(self.home)

    def project(self, name: str = "project"):
        return make_project(self.tmp / name)

    def adopted(self, name: str = "adopted"):
        return make_adopted_root(self.tmp / name)

    def activate(self, project, adopted, *extra: str):
        result = run_activate(project.root, adopted, home=self.home, extra=extra)
        if result.returncode != 0:
            raise AssertionError(
                "fixture precondition: a legitimate activation must succeed:\n"
                f"rc={result.returncode}\nstdout={result.stdout}\nstderr={result.stderr}"
            )
        return result

    def registry(self, project) -> dict:
        path = project.root / REGISTRY_REL
        self.assertTrue(path.is_file(), "activation must publish its record")
        return json.loads(path.read_text(encoding="utf-8"))

    def test_pc9_activation_then_prepare_and_reverse(self) -> None:
        """PC-9: both orders succeed; no 'destino en conflicto'; PC-11 holds."""
        adopted = self.adopted("pc9-a")

        # Order 1: activation -> prepare.
        first = self.project("pc9-one")
        self.activate(first, adopted)
        prepare_ok(first, source=source_copy(self.tmp / "pc9-src-one"))
        config = load_config(first)
        self.assertEqual(
            entry_roles_with_entries(config), sorted(ENTRY_ROLES),
            "PC-9/PC-11: prepare must add the owned entries on top of "
            "activation's keys",
        )
        self.assertEqual(config.get("$schema"), "https://opencode.ai/config.json")
        self.assertIn("skills", config, "PC-9: activation's skills key survives prepare")

        # Order 2: prepare -> activation (the direction the old no-clobber
        # check broke: "destino en conflicto").
        second = self.project("pc9-two")
        prepare_ok(second, source=source_copy(self.tmp / "pc9-src-two"))
        prepared = load_config(second)
        self.assertEqual(
            entry_roles_with_entries(prepared), sorted(ENTRY_ROLES),
            "PC-9/PC-11: prepare must publish the owned entries before "
            "activation runs (otherwise the preservation check is vacuous)",
        )
        before = prepared["agents"]
        result = run_activate(second.root, adopted, home=self.home)
        self.assertEqual(
            result.returncode,
            0,
            "PC-9 (D12): prepare -> activation must succeed; a hand-written "
            "agents block is not a conflict:\n"
            f"rc={result.returncode}\nstdout={result.stdout}\nstderr={result.stderr}",
        )
        self.assertNotIn(
            "destino en conflicto", result.stdout + result.stderr,
            "PC-9: no conflict message on a legitimate activation",
        )
        after = load_config(second)
        self.assertEqual(
            after["agents"], before,
            "PC-11: activation preserves the owned `agents` entries byte-equivalent",
        )
        self.assertEqual(after.get("$schema"), "https://opencode.ai/config.json")
        self.assertIn("skills", after)

    def test_pc9_foreign_conflict_still_refuses(self) -> None:
        """PC-9 negative control: a genuinely foreign destination still refuses."""
        project = self.project("pc9-conflict")
        adopted = self.adopted("pc9-conflict-a")
        conflict = project.root / ".claude" / "agents" / "cdad-architect.md"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("# foreign divergent agent\n", encoding="utf-8")
        before = tree_snapshot(project.root)
        result = run_activate(project.root, adopted, home=self.home)
        self.assertNotEqual(
            result.returncode, 0,
            "PC-9 control: a foreign divergent destination must still refuse",
        )
        self.assertIn(
            ".claude/agents/cdad-architect.md",
            result.stdout + result.stderr,
            "PC-9 control: the refusal names the conflicting path",
        )
        self.assertEqual(
            before, tree_snapshot(project.root),
            "PC-9 control: no partial write on the conflict",
        )

    def test_pc13_prechange_record_migrated_once(self) -> None:
        """PC-13 (D15): a whole-file record is accepted once and rewritten.

        The pre-change shape is rebuilt explicitly from the observed registry
        schema (a per-path sha with no projection marker), so the case does not
        depend on the old code being present.
        """
        project = self.project("pc13-migrate")
        adopted = self.adopted("pc13-a")
        self.activate(project, adopted)
        registry_path = project.root / REGISTRY_REL
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
        self.assertIn(CONFIG_REL, registry["paths"])
        config = load_config(project)
        projection = canonical_json_bytes(
            {"$schema": config["$schema"], "skills": config["skills"]}
        )
        projection_sha = sha256_bytes(projection)
        whole_file_sha = sha256_bytes(config_path(project).read_bytes())
        # Rebuild the PRE-CHANGE record: whole-file sha, no marker.
        registry["paths"][CONFIG_REL] = {
            "kind": "file",
            "sha256": whole_file_sha,
        }
        registry_path.write_text(
            json.dumps(registry, indent=2, sort_keys=True) + "\n", encoding="utf-8")

        migrated = run_activate(project.root, adopted, home=self.home)
        self.assertEqual(
            migrated.returncode,
            0,
            "PC-13: a pre-change whole-file sha must be accepted once (not the "
            f"existing conflict): rc={migrated.returncode}\n{migrated.stderr}",
        )
        raw = registry_path.read_text(encoding="utf-8")
        self.assertIn(
            PROJECTION_MARKER,
            raw,
            "PC-13: the migrated record must carry `managed-keys-v1`",
        )
        self.assertIn(
            projection_sha,
            raw,
            "PC-13: the record must carry the sha of the managed-keys "
            "projection ($schema + skills), not only the whole-file sha",
        )
        document = json.loads(raw)
        self.assertTrue(
            document["paths"][CONFIG_REL].get("projection") == PROJECTION_MARKER
            or document.get("projection") == PROJECTION_MARKER,
            "PC-13: the projection marker must be recorded (per path or at the "
            "record root)",
        )

        # A second run after the migration does not migrate again: the record
        # stays in projection form (bytes stable; activation may rewrite the
        # same bytes, so only content is asserted here).
        before = registry_path.read_bytes()
        again = run_activate(project.root, adopted, home=self.home)
        self.assertEqual(again.returncode, 0)
        self.assertEqual(
            before,
            registry_path.read_bytes(),
            "PC-13: the second run after migration leaves the projection record "
            "unchanged",
        )

        # Acceptance condition 2: managed keys equal planned while the record
        # sha is stale -> accepted and rewritten.
        other = self.project("pc13-stale")
        self.activate(other, adopted)
        other_registry = other.root / REGISTRY_REL
        doc = json.loads(other_registry.read_text(encoding="utf-8"))
        doc["paths"][CONFIG_REL]["sha256"] = "0" * 64
        other_registry.write_text(
            json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        accepted = run_activate(other.root, adopted, home=self.home)
        self.assertEqual(
            accepted.returncode,
            0,
            "PC-13: current managed keys equal to the planned ones are accepted "
            f"even with a stale record; rc={accepted.returncode}\n{accepted.stderr}",
        )
        self.assertIn(PROJECTION_MARKER,
                      other_registry.read_text(encoding="utf-8"))

    def test_pc13_pruning_keeps_config_with_entries(self) -> None:
        """PC-13 (D15): pruning never removes a file carrying owned entries."""
        project = self.project("pc13-prune")
        adopted = self.adopted("pc13-prune-a")
        self.activate(project, adopted)
        prepare_ok(project, source=source_copy(self.tmp / "pc13-prune-src"))
        config = load_config(project)
        self.assertEqual(
            entry_roles_with_entries(config), sorted(ENTRY_ROLES),
            "PC-13/D15: the config must carry the owned entries before pruning; "
            "without them the survival assertion is vacuous",
        )
        before = config["agents"]

        # Activation retires its own keys (runtime filter) -> the file must
        # survive and keep the owned entries; only $schema/skills go away.
        result = run_activate(project.root, adopted, home=self.home,
                              extra=("--runtime", "claude-code"))
        self.assertEqual(result.returncode, 0,
                         f"PC-13: pruning activation failed:\n{result.stderr}")
        self.assertTrue(
            config_path(project).is_file(),
            "PC-13/D15: pruning must NOT delete .opencode/opencode.jsonc while "
            "it carries owned entries",
        )
        after = load_config(project)
        self.assertEqual(
            after.get("agents"), before,
            "PC-13/D15: the owned entries survive the pruning of activation's keys",
        )
        self.assertNotIn("$schema", after,
                         "PC-13: pruning removes only activation's own keys")
        self.assertNotIn("skills", after)

    def test_pc13_pruning_deletes_config_without_keys(self) -> None:
        """PC-13 (D15): the file is deleted only when no key remains."""
        project = self.project("pc13-empty")
        adopted = self.adopted("pc13-empty-a")
        self.activate(project, adopted, *("--runtime", "opencode"))
        config = load_config(project)
        self.assertEqual(
            set(config), {"$schema", "skills"},
            "fixture: with no prepare the file carries only activation's keys",
        )
        result = run_activate(project.root, adopted, home=self.home,
                              extra=("--runtime", "claude-code"))
        self.assertEqual(result.returncode, 0)
        self.assertFalse(
            config_path(project).exists(),
            "PC-13/D15: with no remaining key the empty config file is deleted",
        )

    def test_u4_checkout_layout_imports_own_module(self) -> None:
        """U4/P1: activation imports the module from ITS OWN checkout tree.

        (a) a copied checkout runs; (b) removing the module from that copy
        makes activation fail closed and write nothing, which proves it did
        not fall back to the repository or to `None`.
        """
        checkout = self.tmp / "checkout"
        shutil.copytree(REPO_ROOT / "scripts", checkout / "scripts",
                        symlinks=True,
                        ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(
            REPO_ROOT / "skills" / "cdad-cycle" / "scripts",
            checkout / "skills" / "cdad-cycle" / "scripts",
            symlinks=True,
            ignore=shutil.ignore_patterns("__pycache__"),
        )
        module = checkout / "skills" / "cdad-cycle" / "scripts" / "cdad_opencode_config.py"
        self.assertTrue(
            module.is_file(),
            "U4/P1: the renderer module must ship in "
            "skills/cdad-cycle/scripts/ (the checkout layout activation "
            "imports from); it is absent",
        )
        activation = checkout / "scripts" / "cdad-activate.py"
        self.assertTrue(activation.is_file(), "fixture: the checkout activation script")

        project = self.project("u4-layout")
        adopted = self.adopted("u4-layout-a")
        # The copied checkout is invoked explicitly.
        import subprocess
        import sys

        copied = subprocess.run(
            [sys.executable, str(activation), "--project-root", str(project.root),
             "--adopted-root", str(adopted)],
            cwd=str(REPO_ROOT), env={**os.environ, "HOME": str(self.home)},
            capture_output=True, text=True, stdin=subprocess.DEVNULL,
        )
        self.assertEqual(
            copied.returncode,
            0,
            "U4/P1: activation from a copy of the checkout layout must import "
            f"the module in its own tree:\n{copied.stderr}",
        )

        module.unlink()
        fresh = self.project("u4-layout-missing")
        before = tree_snapshot(fresh.root)
        missing = subprocess.run(
            [sys.executable, str(activation), "--project-root", str(fresh.root),
             "--adopted-root", str(adopted)],
            cwd=str(REPO_ROOT), env={**os.environ, "HOME": str(self.home)},
            capture_output=True, text=True, stdin=subprocess.DEVNULL,
        )
        self.assertNotEqual(
            missing.returncode,
            0,
            "U4/P1: with the module missing, activation must fail closed "
            "(never fall back to None or to another tree)",
        )
        self.assertEqual(
            before, tree_snapshot(fresh.root),
            "U4/P1: the missing-module refusal writes nothing",
        )

    def test_u4_install_deploys_module_next_to_cli(self) -> None:
        """U4/P1: an install deploys the module next to `cdad_packet.py`."""
        from tests.install_harness import fresh_product, run_install

        product = fresh_product(self.tmp / "product")
        source = REPO_ROOT / "skills" / "cdad-cycle" / "scripts" / "cdad_opencode_config.py"
        self.assertTrue(
            source.is_file(),
            "U4/P1: the renderer module must exist in the shipped skill tree; "
            f"expected {source.relative_to(REPO_ROOT)}",
        )
        target = product / "skills" / "cdad-cycle" / "scripts" / "cdad_opencode_config.py"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

        install_root = self.tmp / "install-root"
        install_root.mkdir()
        code, stdout, stderr = run_install(product, install_root)
        self.assertEqual(
            code, 0,
            f"fixture precondition: the install failed:\n{stdout}\n{stderr}",
        )
        deployed = (
            install_root / ".config" / "opencode" / "skills" / "cdad-cycle"
            / "scripts" / "cdad_opencode_config.py"
        )
        self.assertTrue(
            deployed.is_file(),
            "U4/P1: install.sh must deploy the renderer module next to "
            "cdad_packet.py in the installed skill; it is absent",
        )


if __name__ == "__main__":
    unittest.main()
