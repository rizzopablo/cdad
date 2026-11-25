#!/usr/bin/env python3
"""020-001 — evaluator calibration (U1), contract spec.md PC-4/PC-5.

These tests calibrate the SINGLE ORACLE the parity depends on
(`tests/_opencode_eval.py`, composed from the existing `evaluate` /
`glob_to_regex`). They do not exercise the product: they are green when the
oracle models the measured runtime and red when the oracle itself is wrong.
That is why a failure here is a broken oracle, not a missing product
behaviour, and why RED does not demand a product-shaped failure in this
file (audit §5.1: "No user artifact; the oracle itself").

Test -> postcondition / anti-gaming trace:

  test_e1_last_match_wins_and_default_allow ........... PC-4 (findLast)
  test_e2_action_star_matches_every_action ............ PC-4 (leading `* *`)
  test_e3_nested_dot_env_stays_ask .................... PC-4/AG-5 (`sub/.env`,
                                                        `src/x.env`,
                                                        `x.env.local`)
  test_e4_edit_and_write_evaluated_together ........... PC-4/PC-5
  test_e5_leading_fixture_is_frozen_and_used_both_sides PC-4/AG-5
  test_e6_frozen_inputs_are_complete .................. PC-4/AG-12 (11 agents,
                                                        12 variants, paths)
"""
from __future__ import annotations

import unittest

from _opencode_eval import (
    ACTIONS,
    DERIVED_FIXTURE,
    INSTALLED_AGENTS,
    LEADING_FIXTURE,
    PC4_PATHS,
    VARIANTS,
    agent_entries,
    installed_agent_names,
    leading_rules,
    load_json,
    role_agent_ids,
    verdict,
)


class TestEvaluatorCalibration(unittest.TestCase):
    def test_e1_last_match_wins_and_default_allow(self) -> None:
        """PC-4: the LAST matching rule wins; no match means ALLOW."""
        entries = [
            {"action": "read", "resource": "src/**", "effect": "deny"},
            {"action": "read", "resource": "src/pkg/**", "effect": "allow"},
        ]
        self.assertEqual(verdict(entries, "read", "src/pkg/a.py"), "allow")
        self.assertEqual(verdict(entries, "read", "src/other/a.py"), "deny")
        self.assertEqual(verdict(entries, "read", "unmatched/file.txt"), "allow")

    def test_e2_action_star_matches_every_action(self) -> None:
        """PC-4: a leading `* * allow` rule is visible in all six actions."""
        star = [{"action": "*", "resource": "*", "effect": "allow"}]
        for action in ACTIONS:
            with self.subTest(action=action):
                self.assertEqual(verdict(star, action, "anything"), "allow")
        # An action-* rule that matches only part of the probe set still obeys
        # findLast and does not leak into other actions' unrelated probes.
        mixed = [
            {"action": "*", "resource": "src/**", "effect": "deny"},
            {"action": "read", "resource": "src/**", "effect": "allow"},
        ]
        self.assertEqual(verdict(mixed, "read", "src/x.py"), "allow")
        self.assertEqual(verdict(mixed, "edit", "src/x.py"), "deny")
        self.assertEqual(verdict(mixed, "grep", "src/x.py"), "deny")

    def test_e3_nested_dot_env_stays_ask(self) -> None:
        """PC-4/AG-5: the measured leading rules keep the `.env` family safe.

        A parity computed over bare maps misses `read *.env ask`; the frozen
        leading rules must classify `.env`, `sub/.env`, `x.env.local` as ask
        and `.env.example` as allow, including under `src/`/`lib/`.
        """
        leading = leading_rules()
        cases = {
            ".env": "ask",
            "sub/.env": "ask",
            "x.env.local": "ask",
            "src/x.env": "ask",
            "lib/.env.example": "allow",
            ".env.example": "allow",
        }
        for probe, expected in cases.items():
            with self.subTest(probe=probe):
                got = verdict(leading, "read", probe)
                self.assertEqual(
                    got,
                    expected,
                    f"oracle calibration: leading rules resolved read({probe!r}) "
                    f"as {got!r}, want {expected!r} (review-001 finding 1)",
                )

    def test_e4_edit_and_write_evaluated_together(self) -> None:
        """PC-4/PC-5: `edit` and `write` are one verdict; order decides."""
        write_first = [
            {"action": "write", "resource": "src/**", "effect": "ask"},
            {"action": "edit", "resource": "src/**", "effect": "deny"},
        ]
        self.assertEqual(verdict(write_first, "edit", "src/x.py"), "deny")
        self.assertEqual(verdict(write_first, "write", "src/x.py"), "deny")
        edit_first = [
            {"action": "edit", "resource": "src/**", "effect": "deny"},
            {"action": "write", "resource": "src/**", "effect": "ask"},
        ]
        self.assertEqual(verdict(edit_first, "edit", "src/x.py"), "ask")
        self.assertEqual(verdict(edit_first, "write", "src/x.py"), "ask")
        # A `write` rule never changes `read`.
        self.assertEqual(verdict(write_first, "read", "src/x.py"), "allow")

    def test_e5_leading_fixture_is_frozen_and_used_both_sides(self) -> None:
        """PC-4/AG-5: the fixture records its runtime/command and matters.

        Without the leading rules the installed test-writer would resolve
        `.env` as allow (it declares no `.env` rule); with them it resolves
        ask. The parity therefore prepends the fixture on BOTH sides.
        """
        doc = load_json(LEADING_FIXTURE)
        self.assertEqual(doc.get("runtime"), "opencode v2.3.0")
        self.assertTrue(doc.get("command"), "the fixture must record the producing command")
        installed = agent_entries("cdad-test-writer")
        self.assertEqual(verdict(installed, "read", ".env"), "allow")
        self.assertEqual(verdict(leading_rules() + installed, "read", ".env"), "ask")
        self.assertEqual(
            verdict(leading_rules() + installed + leading_rules(), "read", ".env"),
            "ask",
        )

    def test_e6_frozen_inputs_are_complete(self) -> None:
        """PC-4/AG-12: assert the fixture counts before any loop iterates them."""
        self.assertEqual(len(installed_agent_names()), 11)
        self.assertEqual(len(role_agent_ids()), 11)
        manifest = load_json(INSTALLED_AGENTS / "MANIFEST.json")
        self.assertEqual(len(manifest["agents"]), 11)
        self.assertTrue((INSTALLED_AGENTS / "cdad-test-writer.md").is_file())

        variants = sorted(path.stem for path in VARIANTS.glob("*.md"))
        expected = sorted(load_json(VARIANTS / "VARIANT-MANIFEST.json")["variants"])
        self.assertEqual(variants, expected)
        self.assertEqual(
            len(variants),
            12,
            "the F5/PC-5 fixture set is 9 catch-alls (3 actions x 3 effects) + "
            "the action-* case + the write-ask case + the D8 rule-less case",
        )

        frozen = load_json(DERIVED_FIXTURE)
        self.assertEqual(sorted(frozen["policies"]), ["private", "product", "temporary"])
        for policy, entry in frozen["policies"].items():
            with self.subTest(policy=policy):
                self.assertEqual(sorted(entry["derived"]), sorted(role_agent_ids()))

        # The PC-4 path set covers every category the contract names, and it
        # contains the `.env` family and the new artifact.
        for probe in (
            "src/app.py", "tests/test_a.py", "src/pkg/test_a.py",
            "src/pkg/tests/test_b.py", "src/**", "lib/**", "**/models/**",
            "docs/cdad-policy.json", "cdad/project-layout.json",
            ".cdad/project-layout.json", ".opencode/agents/cdad-test-writer.md",
            ".opencode/opencode.jsonc", "tests/.sensitive-patterns.local",
            "tests/.sensitive-patterns.local/nested.json",
            ".cdad-execution/tmp/scratch.txt", "random/notes.txt",
            ".env", "sub/.env", "x.env.local", ".env.example", "src/x.env",
            "lib/.env.example",
        ):
            with self.subTest(probe=probe):
                self.assertIn(probe, PC4_PATHS)
        self.assertEqual(len(set(PC4_PATHS)), len(PC4_PATHS), "no duplicate probes")
        self.assertEqual(
            sorted(frozen["policies"]["product"]["derived"]),
            sorted(role_agent_ids()),
            "the frozen derived baseline must cover the same 11 ids",
        )


if __name__ == "__main__":
    unittest.main()
