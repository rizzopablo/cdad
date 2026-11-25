#!/usr/bin/env python3
"""020-001 — renderer behaviour through the public CLI (U2).

Contract: docs/specs/020-001-project-permissions-in-config/spec.md §2 (single
renderer D1; fail-closed F2/F3/F4; record) and §3 PC-1, PC-3, PC-8, PC-10,
PC-11; audit test-audit.md §5.2 and AG-2/AG-3/AG-7/AG-8/AG-16.

Black-box: every case creates a synthetic packet project and invokes
`python3 scripts/cdad_packet.py prepare` as a subprocess with
`CDAD_OPENCODE_AGENTS_DIR` pointing at a private copy of the captured
installed agents. No implementation source is read. In RED the config and
the record do not exist yet, so every case fails with an AssertionError that
names the missing artifact (never ImportError/syntax).

Test -> postcondition trace:

  test_pc1_owned_entry_is_exactly_permissions .......... PC-1
  test_pc3_empty_map_role_has_no_entry ................. PC-3 (D3)
  test_f2_hand_edit_refused_and_recorded_change_accepted  PC-8/F2 (AG-2)
  test_f3_unparseable_config_refused_named_cause ....... PC-8/F3 (AG-3)
  test_f4_orphan_removed_or_refused .................... PC-8/F4 (AG-2)
  test_pc10_second_render_same_bytes_and_no_write ...... PC-10 (AG-16)
  test_pc11_foreign_keys_and_other_agents_preserved .... PC-11
  test_record_schema_has_no_version_or_model ........... PC-1/I-1
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _020_001_support import (
    ENTRY_ROLES,
    RULE_LESS_ROLES,
    config_path,
    entry_roles_with_entries,
    load_config,
    load_record,
    make_project,
    prepare_ok,
    record_path,
    run_prepare,
    source_copy,
    write_policy,
)


class RendererCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="cdad-020-001-renderer-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.project = make_project(self.tmp)
        self.source = source_copy(self.tmp)

    def prepare_once(self) -> None:
        prepare_ok(self.project, source=self.source)

    def complete_active_packet(self) -> None:
        state = json.loads(self.project.state_path.read_text(encoding="utf-8"))
        state["active_packet"]["status"] = "completed"
        self.project.state_path.write_text(json.dumps(state), encoding="utf-8")

    def test_pc1_owned_entry_is_exactly_permissions(self) -> None:
        """PC-1: every owned entry is exactly `{"permissions": [...]}`.

        Non-vacuous first: the expected entry set is asserted (AG-8/AG-7)
        before iterating. The metadata grep is scoped to the owned artifacts
        and a clean fixture (T-6/AG-6), never to foreign files.
        """
        self.prepare_once()
        config = load_config(self.project)
        entries = entry_roles_with_entries(config)
        self.assertEqual(
            entries,
            sorted(ENTRY_ROLES),
            "PC-1/PC-3: the owned entry set must be exactly the roles whose "
            f"derived maps are non-empty; got {entries!r}",
        )
        for agent in entries:
            with self.subTest(agent=agent):
                entry = config["agents"][agent]
                self.assertEqual(
                    set(entry),
                    {"permissions"},
                    f"PC-1: the owned entry {agent!r} must carry ONLY the "
                    f"'permissions' key (no model/mode/prompt/version); keys: "
                    f"{sorted(entry)}",
                )
                self.assertIsInstance(entry["permissions"], list)
                self.assertTrue(entry["permissions"], "PC-1: empty permission list")

        # PC-1/I-1 is a KEY/TEXT check on the owned artifacts (T-6/AG-6): a
        # resource string such as `**/models/**` legitimately contains
        # "model", so scanning values blindly would make PC-1 unsatisfiable.
        def keys_of(value):
            if isinstance(value, dict):
                for key, inner in value.items():
                    yield key
                    yield from keys_of(inner)
            elif isinstance(value, list):
                for inner in value:
                    yield from keys_of(inner)

        for token in ("model", "source_version", "project_model", "commit"):
            with self.subTest(token=token):
                offenders = [key for key in keys_of(config) if token in key]
                self.assertEqual(
                    offenders,
                    [],
                    f"PC-1/I-1: the owned config must not carry a {token!r} key; "
                    f"found {offenders!r}",
                )
                record = load_record(self.project)
                record_offenders = [key for key in keys_of(record) if token in key]
                self.assertEqual(
                    record_offenders,
                    [],
                    f"PC-1/I-1: the record must not carry a {token!r} key",
                )

    def test_pc3_empty_map_role_has_no_entry(self) -> None:
        """PC-3 (D3): a role whose maps are empty has no entry; others exist."""
        self.prepare_once()
        config = load_config(self.project)
        entries = entry_roles_with_entries(config)
        self.assertEqual(entries, sorted(ENTRY_ROLES))
        for role in RULE_LESS_ROLES:
            with self.subTest(role=role):
                self.assertNotIn(
                    role,
                    config.get("agents", {}),
                    f"PC-3 (D3): {role!r} resolves to empty maps and must not "
                    "declare an entry (an empty entry is a second place to "
                    "reason about)",
                )

    def test_f2_hand_edit_refused_and_recorded_change_accepted(self) -> None:
        """PC-8/F2: a hand edit is refused; a record-matching change is accepted.

        AG-2: the refusal is paired with its acceptance counterpart, so an
        implementation that refuses every difference cannot pass.
        """
        self.prepare_once()
        config = load_config(self.project)
        record = load_record(self.project)
        agent = "cdad-test-writer"
        self.assertIn(agent, config["agents"])
        self.assertIn(agent, record["entries"])

        # Acceptance: the source/policy moves, the declared entry still
        # matches its record -> accepted once and rewritten.
        before = config["agents"][agent]["permissions"]
        old_record_sha = record["entries"][agent]
        policy = json.loads(
            (self.project.root / "docs/cdad-policy.json").read_text(encoding="utf-8")
        )
        policy["temporary_roots"] = ["scratch"]
        write_policy(self.project, policy)
        self.complete_active_packet()
        accepted = run_prepare(self.project, source=self.source)
        self.assertEqual(
            accepted.returncode,
            0,
            "PC-8/F2: a change that matches the record must be accepted and "
            "rewritten, not refused (otherwise only 'refuse everything' "
            f"passes):\nrc={accepted.returncode}\nstderr={accepted.stderr}",
        )
        updated = load_config(self.project)["agents"][agent]["permissions"]
        self.assertNotEqual(before, updated, "the render must follow the policy change")
        self.assertIn(
            {"action": "edit", "resource": "scratch", "effect": "allow"},
            updated,
            "PC-8/F2: the accepted change must be the new render (temporary root)",
        )
        new_record = load_record(self.project)["entries"][agent]
        self.assertNotEqual(
            new_record, old_record_sha, "PC-8/F2: the record must be updated"
        )

        # Refusal: an entry that differs from BOTH the render and the record.
        live = load_config(self.project)
        live["agents"][agent]["permissions"].append(
            {"action": "read", "resource": "hand/edited.txt", "effect": "allow"}
        )
        config_path(self.project).write_text(
            json.dumps(live, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        before_bytes = config_path(self.project).read_bytes()
        before_stat = config_path(self.project).stat()
        record_before = record_path(self.project).read_bytes()
        self.complete_active_packet()
        refused = run_prepare(self.project, source=self.source)
        self.assertNotEqual(
            refused.returncode, 0,
            "PC-8/F2: a hand-edited owned entry (different from the render "
            "AND from the record) must make prepare refuse",
        )
        self.assertIn(
            agent,
            refused.stdout + refused.stderr,
            "PC-8/F2/AG-3: the refusal must name the owned entry",
        )
        after = config_path(self.project).stat()
        self.assertEqual(
            (before_bytes, before_stat.st_mtime_ns),
            (config_path(self.project).read_bytes(), after.st_mtime_ns),
            "PC-8: a refusal writes nothing (same bytes and same mtime)",
        )
        self.assertEqual(
            record_before,
            record_path(self.project).read_bytes(),
            "PC-8: a refusal leaves the record byte-identical",
        )

    def test_f3_unparseable_config_refused_named_cause(self) -> None:
        """PC-8/F3 (D5): comments, non-object top level, non-object agents."""
        cases = {
            "comments": '{\n  // hand comment\n  "agents": {}\n}\n',
            "top-level-array": '[{"agents": {}}]\n',
            "agents-array": '{"agents": []}\n',
        }
        for label, text in cases.items():
            with self.subTest(label=label):
                path = config_path(self.project)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
                before = (path.read_bytes(), path.stat().st_mtime_ns)
                result = run_prepare(self.project, source=self.source)
                self.assertNotEqual(
                    result.returncode,
                    0,
                    f"PC-8/F3 ({label}): an unparseable config must be refused",
                )
                combined = result.stdout + result.stderr
                self.assertIn(
                    "opencode.jsonc",
                    combined,
                    f"PC-8/F3/AG-3 ({label}): the refusal must name the file",
                )
                self.assertTrue(
                    any(word in combined.lower() for word in ("json", "parse", "comment")),
                    f"PC-8/F3/AG-3 ({label}): the refusal must name the cause; "
                    f"got: {combined!r}",
                )
                self.assertEqual(
                    before,
                    (path.read_bytes(), path.stat().st_mtime_ns),
                    f"PC-8/F3 ({label}): the refusal writes nothing",
                )
                self.assertFalse(
                    record_path(self.project).exists(),
                    "PC-8/F3: no record may be written on a refusal",
                )

    def test_f4_orphan_removed_or_refused(self) -> None:
        """PC-8/F4: a recorded missing id is removed; an edited one refuses."""
        self.prepare_once()
        config = load_config(self.project)
        self.assertIn("cdad-implementer", config["agents"])
        record = load_record(self.project)
        self.assertIn("cdad-implementer", record["entries"])

        # Direction 1: recorded, no longer installed, still matches its record.
        (self.source / "cdad-implementer.md").unlink()
        self.complete_active_packet()
        removed = run_prepare(self.project, source=self.source)
        self.assertEqual(
            removed.returncode,
            0,
            "PC-8/F4: a recorded entry whose installed id no longer exists, "
            "still matching its record, is removed (rc=0):\n"
            f"rc={removed.returncode}\nstderr={removed.stderr}",
        )
        after = load_config(self.project)
        self.assertNotIn(
            "cdad-implementer",
            after["agents"],
            "PC-8/F4: the matching orphan must be removed",
        )
        self.assertNotIn(
            "cdad-implementer",
            load_record(self.project)["entries"],
            "PC-8/F4: the record must drop the removed orphan",
        )

        # Direction 2: another recorded id, hand-edited then missing -> refuse.
        other = "cdad-implementer-odoo"
        live = load_config(self.project)
        self.assertIn(other, live["agents"])
        live["agents"][other]["permissions"] = [
            {"action": "edit", "resource": "*", "effect": "allow"}
        ]
        config_path(self.project).write_text(
            json.dumps(live, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        (self.source / "cdad-implementer-odoo.md").unlink()
        before = config_path(self.project).read_bytes()
        self.complete_active_packet()
        refused = run_prepare(self.project, source=self.source)
        self.assertNotEqual(
            refused.returncode,
            0,
            "PC-8/F4: an EDITED orphan must be refused, never removed",
        )
        self.assertIn(
            other,
            refused.stdout + refused.stderr,
            "PC-8/F4/AG-3: the refusal must name the edited orphan",
        )
        self.assertEqual(
            before,
            config_path(self.project).read_bytes(),
            "PC-8/F4: the refusal writes nothing",
        )

    def test_pc10_second_render_same_bytes_and_no_write(self) -> None:
        """PC-10/AG-16: a second render gives the same bytes and does NOT write."""
        self.prepare_once()
        load_config(self.project)  # contract-shaped AssertionError when absent
        path = config_path(self.project)
        record = record_path(self.project)
        before = (
            path.read_bytes(),
            path.stat().st_mtime_ns,
            record.read_bytes(),
            record.stat().st_mtime_ns,
        )
        self.complete_active_packet()
        second = run_prepare(self.project, source=self.source)
        self.assertEqual(
            second.returncode,
            0,
            "PC-10: a second prepare on unchanged inputs must succeed: "
            f"{second.stderr}",
        )
        after = (
            path.read_bytes(),
            path.stat().st_mtime_ns,
            record.read_bytes(),
            record.stat().st_mtime_ns,
        )
        self.assertEqual(
            before[0], after[0], "PC-10: the second render must give the same bytes"
        )
        self.assertEqual(
            before[1],
            after[1],
            "PC-10/AG-16: rewriting identical bytes still violates 'no write'; "
            "the config mtime must be unchanged",
        )
        self.assertEqual(
            before[2], after[2], "PC-10: the record bytes must be unchanged"
        )
        self.assertEqual(
            before[3], after[3], "PC-10/AG-16: the record must not be rewritten"
        )

    def test_pc11_foreign_keys_and_other_agents_preserved(self) -> None:
        """PC-11: foreign top-level keys and `agents.<other>` are preserved."""
        path = config_path(self.project)
        path.parent.mkdir(parents=True, exist_ok=True)
        foreign = {
            "theme": "hand-written",
            "agents": {
                "other-agent": {"model": "vendor/other", "prompt": "keep me"},
            },
        }
        path.write_text(json.dumps(foreign, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
        self.prepare_once()
        config = load_config(self.project)
        self.assertEqual(
            config.get("theme"), "hand-written", "PC-11: foreign top-level key lost"
        )
        self.assertEqual(
            config["agents"].get("other-agent"),
            {"model": "vendor/other", "prompt": "keep me"},
            "PC-11: a foreign agent entry must be preserved byte-equivalent",
        )
        self.assertEqual(
            entry_roles_with_entries(config), sorted(ENTRY_ROLES),
            "PC-11/PC-1: the owned entries must be present alongside the foreign ones",
        )

    def test_record_schema_has_no_version_or_model(self) -> None:
        """PC-1/I-1: the record is exactly `{"schema": 1, "entries": {...}}`."""
        self.prepare_once()
        record = load_record(self.project)
        self.assertEqual(
            set(record),
            {"schema", "entries"},
            "PC-1: the render record carries no version, commit or model",
        )
        self.assertEqual(record["schema"], 1)
        self.assertEqual(
            sorted(record["entries"]),
            sorted(ENTRY_ROLES),
            "PC-1: the record lists exactly the owned entries",
        )
        for agent, digest in record["entries"].items():
            with self.subTest(agent=agent):
                self.assertRegex(digest, r"^[0-9a-f]{64}$")

    def test_pc11_render_does_not_touch_agents_regions_out_of_ownership(self) -> None:
        """PC-11: an existing foreign file's mtime is not the renderer's business."""
        path = config_path(self.project)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"agents": {}}, indent=2) + "\n", encoding="utf-8")
        manifest = self.project.root / ".opencode" / "agents" / ".cdad-derived.json"
        manifest.parent.mkdir(parents=True, exist_ok=True)
        foreign = manifest.parent / "hand-written.md"
        foreign.write_text("# hand-written agent\n", encoding="utf-8")
        self.prepare_once()
        self.assertEqual(
            foreign.read_text(encoding="utf-8"),
            "# hand-written agent\n",
            "PC-12: a foreign file inside the retired directory is left alone",
        )
        config = load_config(self.project)
        self.assertEqual(
            entry_roles_with_entries(config),
            sorted(ENTRY_ROLES),
            "PC-1: the config is the surviving artifact and carries the owned entries",
        )


if __name__ == "__main__":
    unittest.main()
