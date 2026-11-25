#!/usr/bin/env python3
"""020-001 — verdict parity for the 11 roles (U3, epic invariant).

Contract: spec.md §3 promise B and C: PC-4, PC-5, PC-6 and PC-7; §2 D6/D6-a
and D7. Audit §5.4 and AG-4/AG-5/AG-8/AG-13.

Oracle (single, no second evaluator): `tests/_opencode_eval.py`, itself
composed from the suite's existing `evaluate`/`glob_to_regex`. The RHS is
the FROZEN publication of the old project copies
(`tests/fixtures/derived-copies-2026-11-21.json`, captured from the public
CLI before the change; the derivation is unchanged by I-3), never the live
copies (which the feature retires) and never HOME.

The only permitted difference is PC-7: `edit|write` on
`.opencode/opencode.jsonc` for the roles whose old copy resolved allow
(implementer, implementer-odoo, orchestrator). For the other two owned roles
it stays deny on both sides, so it is not a diff.

Test -> postcondition trace:

  test_pc4_verdict_parity_all_roles_actions_paths .... PC-4 (exact diff = PC-7)
  test_pc7_config_edit_denied_for_every_entry ........ PC-7 (AG-8)
  test_pc5_write_ask_gives_the_edit_verdict .......... PC-5 (Consolidar)
  test_pc6_temporary_roots_policy_parity ............. PC-6 (Consolidar)
  test_pc4_private_paths_policy_parity ............... PC-4 (private probes)
  test_pc4_dot_env_family_named_subtests ............. PC-4/AG-5
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _opencode_eval import (
    ACTIONS,
    PC4_PATHS,
    agent_entries,
    block_entries,
    build_block,
    composed,
    derived_entries,
    installed_agent_names,
    leading_rules,
    role_agent_ids,
    verdict,
)
from _020_001_support import (
    ENTRY_ROLES,
    entry_roles_with_entries,
    load_config,
    make_project,
    prepare_ok,
    source_copy,
    variant_source,
    write_policy,
)

CONFIG_FILE_PROBE = ".opencode/opencode.jsonc"
# The measured PC-7 exception: the old copy was ALLOW for these roles; the
# readers' copy already denied by its own `edit * deny`, so nothing changes
# there (spec §3 PC-7: "changes from allow to deny for the implementer and the
# orchestrator, and stays deny for the rest").
PC7_CHANGED_ROLES = ("cdad-implementer", "cdad-implementer-odoo", "cdad-orchestrator")


def parity_doc(project, *, policy: str = "product",
               entry_roles: tuple[str, ...] = ENTRY_ROLES) -> dict:
    config = load_config(project)
    leading = leading_rules()
    diffs = []
    for name in installed_agent_names():
        agent_id = Path(name).stem
        installed = agent_entries(name)
        derived = derived_entries(policy, agent_id)
        block = block_entries(config, agent_id)
        if agent_id in entry_roles:
            expected = build_block(installed, derived)
            if block != expected:
                raise AssertionError(
                    f"PC-4/D6: the block of {agent_id!r} is not the one the "
                    "approved contract defines (reset -> leading -> derived -> "
                    "D7 deny).\n"
                    f"expected: {json.dumps(expected, sort_keys=True)}\n"
                    f"published: {json.dumps(block, sort_keys=True)}"
                )
        else:
            if block:
                raise AssertionError(
                    f"PC-3/D3: {agent_id!r} has empty maps and must have no entry; "
                    f"got {block!r}"
                )
        lhs = composed(leading, installed, block)
        rhs = composed(leading, derived)
        for action in ACTIONS:
            for probe in PC4_PATHS:
                left = verdict(lhs, action, probe)
                right = verdict(rhs, action, probe)
                if left != right:
                    diffs.append((agent_id, action, probe, left, right))
    return {
        "config": config,
        "diffs": diffs,
        "leading": leading,
    }


class ParityCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="cdad-020-001-parity-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)

    def prepared(self, name: str = "product", *, variant: str | None = None,
                 source_name: str | None = None):
        project = make_project(self.tmp / name)
        if variant is None:
            source = source_copy(self.tmp / f"{name}-src")
        else:
            source = variant_source(self.tmp, variant, name=source_name or f"{name}-src")
        prepare_ok(project, source=source)
        return project, source

    def test_pc4_verdict_parity_all_roles_actions_paths(self) -> None:
        """PC-4: 11 roles x 6 actions x the frozen path set; diff set is PC-7.

        AG-4: the exact diff set is asserted, not merely "allowed". AG-5: the
        frozen leading rules are on both sides. AG-8: the entry set is
        asserted non-empty before iterating.
        """
        project = make_project(self.tmp / "product")
        policy = json.loads((project.root / "docs/cdad-policy.json").read_text())
        policy["path_policy"].pop("test_files", None)
        write_policy(project, policy)
        prepare_ok(project, source=source_copy(self.tmp / "product-src"))
        config = load_config(project)
        entries = entry_roles_with_entries(config)
        self.assertEqual(
            entries,
            sorted(ENTRY_ROLES),
            "PC-7/AG-8: 'for every role with an entry' must not be vacuous; "
            f"the owned entries are {entries!r}",
        )
        doc = parity_doc(project)
        expected_diffs = {
            (role, action, CONFIG_FILE_PROBE)
            for role in PC7_CHANGED_ROLES
            for action in ("edit", "write")
        }
        observed = {(role, action, probe) for role, action, probe, _, _ in doc["diffs"]}
        self.assertEqual(
            observed,
            expected_diffs,
            "PC-4/PC-7/AG-4: the parity may differ ONLY on the declared PC-7 "
            "exception. Differences:\n"
            + "\n".join(
                f"  {role} {action}({probe!r}): block={left!r} copy={right!r}"
                for role, action, probe, left, right in doc["diffs"]
            ),
        )
        for role, action, probe, left, right in doc["diffs"]:
            with self.subTest(role=role, action=action):
                self.assertEqual((left, right), ("deny", "allow"),
                                 "PC-7: the change is allow -> deny")
        self.assertEqual(
            len(doc["diffs"]),
            len(expected_diffs),
            "PC-4: no duplicate difference",
        )

    def test_pc7_config_edit_denied_for_every_entry(self) -> None:
        """PC-7: `edit|write` on the config resolves deny for every owned role."""
        project, _ = self.prepared("pc7")
        config = load_config(project)
        entries = entry_roles_with_entries(config)
        self.assertEqual(entries, sorted(ENTRY_ROLES), "AG-8: non-empty entry set")
        for agent in entries:
            block = block_entries(config, agent)
            for action in ("edit", "write"):
                with self.subTest(agent=agent, action=action):
                    self.assertEqual(
                        verdict(block, action, CONFIG_FILE_PROBE),
                        "deny",
                        f"PC-7: {agent!r} must not edit the file that holds all "
                        "permissions (self-widening hole)",
                    )

    def test_pc5_write_ask_gives_the_edit_verdict(self) -> None:
        """PC-5 (Consolidar): an installed `write: ask` gives the edit verdict.

        The old derivation strips `write` from the project copy, so the frozen
        RHS equals the base publication; the block must keep every edit/write
        verdict equal to it.
        """
        project, _ = self.prepared("pc5", variant="write-ask")
        config = load_config(project)
        agent = "cdad-test-writer"
        installed = _variant_entries()
        derived = derived_entries("product", agent)
        block = block_entries(config, agent)
        leading = leading_rules()
        lhs = composed(leading, installed, block)
        rhs = composed(leading, derived)
        self.assertIn(
            {"action": "write", "resource": "src/**", "effect": "ask"},
            installed,
            "fixture precondition: the installed variant carries write: ask",
        )
        for probe in PC4_PATHS:
            with self.subTest(probe=probe):
                self.assertEqual(
                    verdict(lhs, "edit", probe),
                    verdict(rhs, "edit", probe),
                    f"PC-5: write: ask changed edit({probe!r}); the block must "
                    "shadow it exactly as the old copy did",
                )
                self.assertEqual(
                    verdict(lhs, "write", probe),
                    verdict(rhs, "write", probe),
                )

    def test_pc6_temporary_roots_policy_parity(self) -> None:
        """PC-6 (Consolidar): the temporary-roots policy is covered at parity."""
        project = make_project(self.tmp / "pc6")
        doc = json.loads(
            (project.root / "docs/cdad-policy.json").read_text(encoding="utf-8")
        )
        doc["temporary_roots"] = ["scratch"]
        write_policy(project, doc)
        prepare_ok(project, source=source_copy(self.tmp / "pc6-src"))
        parity = parity_doc(project, policy="temporary")
        observed = {(r, a, p) for r, a, p, _, _ in parity["diffs"]}
        expected = {(r, a, CONFIG_FILE_PROBE) for r in PC7_CHANGED_ROLES
                    for a in ("edit", "write")}
        self.assertEqual(
            observed,
            expected,
            "PC-6: the temporary-roots policy must reach full parity except PC-7",
        )
        block = block_entries(parity["config"], "cdad-test-writer")
        self.assertIn(
            {"action": "edit", "resource": "scratch", "effect": "allow"},
            block,
            "PC-6: the publication must follow the temporary-roots policy (a "
            "vacuous policy would leave this absent)",
        )
        for probe in (".cdad-execution/tmp/x", "scratch/work/a.txt"):
            with self.subTest(probe=probe):
                self.assertEqual(
                    verdict(block, "edit", probe),
                    verdict(derived_entries("temporary", "cdad-test-writer"),
                            "edit", probe),
                    f"PC-6: edit({probe!r}) diverges under the temporary policy",
                )

    def test_pc4_private_paths_policy_parity(self) -> None:
        """PC-4: private paths (literal and subtree) are exercised at parity."""
        project = make_project(self.tmp / "private")
        doc = json.loads(
            (project.root / "docs/cdad-policy.json").read_text(encoding="utf-8")
        )
        doc["path_policy"]["private_paths"] = ["tests/.sensitive-patterns.local"]
        write_policy(project, doc)
        prepare_ok(project, source=source_copy(self.tmp / "private-src"))
        parity = parity_doc(project, policy="private",
                            entry_roles=tuple(role_agent_ids()))
        observed = {(r, a, p) for r, a, p, _, _ in parity["diffs"]}
        # Under private_paths the readers gain read denies (their maps are no
        # longer empty) and therefore entries; PC-7 changes role set: every
        # role whose old copy allowed the config now denies it.
        expected = {
            (role, action, CONFIG_FILE_PROBE)
            for role in PC7_CHANGED_ROLES
            for action in ("edit", "write")
        }
        self.assertEqual(
            observed,
            expected,
            "PC-4: the private-paths policy must reach parity except PC-7",
        )
        config = parity["config"]
        entries = entry_roles_with_entries(config)
        for reader in ("cdad-architect", "cdad-reviewer", "cdad-scribe"):
            with self.subTest(reader=reader):
                self.assertIn(
                    reader, entries,
                    "PC-4: private_paths gives the reader roles non-empty maps "
                    "(measured); a missing entry means the reset/derived region "
                    "was built from the wrong source",
                )
                block = block_entries(config, reader)
                for probe in (
                    "tests/.sensitive-patterns.local",
                    "tests/.sensitive-patterns.local/nested.json",
                ):
                    self.assertEqual(
                        verdict(block, "read", probe),
                        "deny",
                        f"PC-4: private path {probe!r} must stay denied",
                    )

    def test_pc4_dot_env_family_named_subtests(self) -> None:
        """PC-4/AG-5: the `.env` family is named and matches on both sides."""
        project, _ = self.prepared("dotenv")
        config = load_config(project)
        leading = leading_rules()
        installed = agent_entries("cdad-test-writer")
        block = block_entries(config, "cdad-test-writer")
        derived = derived_entries("product", "cdad-test-writer")
        lhs = composed(leading, installed, block)
        rhs = composed(leading, derived)
        cases = {
            ".env": ("ask", "ask"),
            "sub/.env": ("ask", "ask"),
            "x.env.local": ("ask", "ask"),
            ".env.example": ("allow", "allow"),
            "src/x.env": ("deny", "deny"),
            "lib/.env.example": ("deny", "deny"),
        }
        for probe, (want_lhs, want_rhs) in cases.items():
            with self.subTest(probe=probe):
                self.assertEqual(verdict(lhs, "read", probe), want_lhs,
                                 f"PC-4/AG-5: read({probe!r}) on the block")
                self.assertEqual(verdict(rhs, "read", probe), want_rhs,
                                 f"PC-4/AG-5: read({probe!r}) on the old copy")
        self.assertEqual(
            sorted(role for role in role_agent_ids() if role not in ENTRY_ROLES),
            sorted(set(role_agent_ids()) - set(ENTRY_ROLES)),
            "fixture: the 11 roles split into 5 with entries and 6 readers",
        )


def _variant_entries() -> list[dict]:
    from _020_001_support import VARIANTS

    from agent_frontmatter import permissions

    return permissions((VARIANTS / "write-ask.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
