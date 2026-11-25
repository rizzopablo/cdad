#!/usr/bin/env python3
"""020-001 — OpenCode delegation without project agent copies (U6).

Contract: spec.md §2 "Delegation (D10)" and §3 PC-15; audit §5.8 and AG-1:
the REFUSAL is a control (it already passes on the old adapter for another
cause); the only evidence of D10 is a POSITIVE dispatch in a project with no
`.opencode/agents/`.

Fixture: the existing 005-009 adapter harness (a fake `opencode` binary is
the process boundary; no live runtime is invoked). No implementation source
is read.

Test -> postcondition trace:

  test_pc15_owned_entry_dispatches_without_copies .... PC-15
  test_pc15_installed_agent_dispatches_without_copies  PC-15 (discriminating)
  test_pc15_neither_exists_refuses_named ............. PC-15 (control, AG-1)
  test_pc15_entry_without_installed_body_refuses ..... PC-15 (review F-1)
"""
from __future__ import annotations

import os
import shutil
import unittest
from pathlib import Path

from test_005_009_t2_opencode_adapter import AGENTS_ENV, AdapterCase

from _opencode_eval import block_entries
from _020_001_support import config_path, load_config

DERIVED = ".opencode/agents"


class DelegationCase(AdapterCase):
    """The 005-009 harness, with the pre-change copies removed explicitly."""

    def remove_project_copies(self) -> None:
        directory = self.root / DERIVED
        if directory.exists():
            shutil.rmtree(directory)
        self.assertFalse(
            directory.exists(),
            "fixture: the project must have no .opencode/agents/ before dispatch "
            "(D4 retires the copies; this test simulates the post-D4 project)",
        )

    def set_agents_env(self, source: Path) -> None:
        os.environ[AGENTS_ENV] = str(source)
        self.addCleanup(os.environ.pop, AGENTS_ENV, None)

    def test_pc15_owned_entry_dispatches_without_copies(self) -> None:
        """PC-15: an owned entry plus its installed body allows dispatch."""
        self.remove_project_copies()
        config = load_config(self.root)
        entry = block_entries(config, "cdad-test-writer")
        self.assertTrue(
            entry,
            "fixture/PC-15: prepare must leave an owned entry for the packet "
            "agent; this case exercises the entry plus installed body",
        )
        self.assertTrue((self.agents_src / "cdad-test-writer.md").is_file())
        self.set_agents_env(self.agents_src)
        fake = self.fake_runtime("pc15-entry", variant="succeeded")
        proc = self.run_opencode(fake)
        out = self.envelope(proc, "PC-15 owned entry")
        self.assertEqual(
            out["termination"],
            "completed",
            "PC-15/D10: with no `.opencode/agents/` but an owned entry and installed body, the "
            "adapter must dispatch; got "
            f"{out['termination']!r} (diagnosis {out.get('diagnosis')!r})",
        )
        call = self.packet_call(fake, "PC-15 owned entry")
        self.assertIn("cdad-test-writer", " ".join(call["argv"]))
        self.assert_no_generic_agent_fallback(fake)

    def test_pc15_entry_without_installed_body_refuses(self) -> None:
        """PC-15: without this test, the user could dispatch an allow-all agent
        lacking its installed body merely because a stale owned entry exists.
        """
        self.remove_project_copies()
        self.assertTrue(block_entries(load_config(self.root), "cdad-test-writer"),
                        "fixture: the owned entry must exist")
        empty_source = Path(self._tmp) / "entry-without-body"
        empty_source.mkdir()
        self.set_agents_env(empty_source)
        empty_home = self.empty_user_home()
        fake = self.fake_runtime("pc15-entry-no-body", variant="succeeded")
        proc = self.run_opencode(fake, user_home=empty_home)
        out = self.envelope(proc, "PC-15 entry without body")
        self.assertEqual(out["termination"], "blocked")
        self.assertIn("cdad-test-writer", (out.get("diagnosis") or "").lower())
        self.assertEqual(self.binary_calls(fake), [],
                         "PC-15: no session may launch")
        self.assert_no_receipt_fabricated("PC-15 entry without body")
        self.assert_no_generic_agent_fallback(fake)

    def test_pc15_installed_agent_dispatches_without_copies(self) -> None:
        """PC-15: an installed `<id>.md` alone allows the dispatch.

        Discriminating: the old adapter requires the project copy.
        """
        self.remove_project_copies()
        # No owned entry is needed: an empty config is absence of entries.
        config = config_path(self.root)
        if config.is_file():
            config.write_text("{}\n", encoding="utf-8")
        installed = self.agents_src / "cdad-test-writer.md"
        self.assertTrue(
            installed.is_file(),
            "fixture: the installed source must carry the packet agent",
        )
        self.set_agents_env(self.agents_src)
        fake = self.fake_runtime("pc15-installed", variant="succeeded")
        proc = self.run_opencode(fake)
        out = self.envelope(proc, "PC-15 installed agent")
        self.assertEqual(
            out["termination"],
            "completed",
            "PC-15/D10: with no project copy and no entry, the installed agent "
            f"in the source must allow the dispatch; got {out['termination']!r}",
        )
        self.assert_no_generic_agent_fallback(fake)

    def test_pc15_neither_exists_refuses_named(self) -> None:
        """PC-15 (control, AG-1): neither source -> blocked before dispatch."""
        self.remove_project_copies()
        config = config_path(self.root)
        if config.is_file():
            config.write_text("{}\n", encoding="utf-8")
        empty_source = Path(self._tmp) / "empty-agents"
        empty_source.mkdir(parents=True, exist_ok=True)
        self.set_agents_env(empty_source)
        empty_home = self.empty_user_home()
        fake = self.fake_runtime("pc15-neither", variant="succeeded")
        proc = self.run_opencode(fake, user_home=empty_home)
        out = self.envelope(proc, "PC-15 neither")
        self.assertEqual(
            out["termination"], "blocked",
            "PC-15: with neither the entry nor the installed agent the adapter "
            f"must refuse before dispatch; got {out['termination']!r}",
        )
        diagnosis = out.get("diagnosis") or ""
        self.assertIn(
            "cdad-test-writer", diagnosis.lower(),
            f"PC-15: the refusal must name the agent; got {diagnosis!r}",
        )
        self.assertEqual(self.binary_calls(fake), [],
                         "PC-15: no dispatch may happen before the refusal")
        self.assert_no_receipt_fabricated("PC-15 neither")
        self.assert_no_generic_agent_fallback(fake)


if __name__ == "__main__":
    unittest.main()
