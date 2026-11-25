#!/usr/bin/env python3
"""020-001 — prepare, transaction and retirement through the public CLI (U3).

Contract: spec.md §2 "Retirement (D4)" and §3 PC-1, PC-2, PC-8, PC-10, PC-12;
audit §5.3 and AG-9/AG-14.

Every project is synthetic and invoked as a subprocess. In RED the config and
the record do not exist and the retired copies are still published, so the
cases fail with AssertionError on the missing behaviour.

Test -> postcondition trace:

  test_pc1_pc2_config_record_and_no_agent_copies ... PC-1, PC-2 (tree-wide)
  test_pc12_retirement_intact_modified_foreign .... PC-12 (AG-9)
  test_pc12_directory_removed_only_if_empty ...... PC-12
  test_pc12_refusal_is_atomic ..................... PC-12/PC-8 (bytes+mtime)
"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _020_001_support import (
    ENTRY_ROLES,
    config_path,
    entry_roles_with_entries,
    load_config,
    make_project,
    prepare_ok,
    record_path,
    run_prepare,
    sha256_bytes,
    source_copy,
    tree_snapshot,
)

DERIVED_DIR = ".opencode/agents"
MANIFEST_NAME = ".cdad-derived.json"


def write_manifest(root: Path, entries: dict[str, str]) -> Path:
    """Prime the retired manifest in the observed public schema.

    Schema captured from the product's own publication (a public output of
    prepare before the change): {"agents": {file: {base_sha256,
    derived_sha256, source_sha256}}}.
    """
    manifest = root / DERIVED_DIR / MANIFEST_NAME
    manifest.parent.mkdir(parents=True, exist_ok=True)
    document = {
        "agents": {
            name: {
                "base_sha256": digest,
                "derived_sha256": digest,
                "source_sha256": digest,
            }
            for name, digest in entries.items()
        }
    }
    manifest.write_text(json.dumps(document, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
    return manifest


def plant_copy(root: Path, source: Path, name: str = "cdad-test-writer.md") -> Path:
    target = root / DERIVED_DIR / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((source / name).read_bytes())
    return target


def all_files(root: Path) -> list[str]:
    return sorted(
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file()
    )


class PrepareCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="cdad-020-001-prepare-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.source = source_copy(self.tmp)

    def project(self) -> object:
        return make_project(self.tmp)


class TestPrepareArtifacts(PrepareCase):
    def test_pc1_pc2_config_record_and_no_agent_copies(self) -> None:
        """PC-1/PC-2: prepare writes the config + record and NO agent copies."""
        project = self.project()
        prepare_ok(project, source=self.source)
        config = load_config(project)
        self.assertEqual(
            entry_roles_with_entries(config),
            sorted(ENTRY_ROLES),
            "PC-1: the config carries exactly the owned entries",
        )
        record = json.loads(record_path(project).read_text(encoding="utf-8"))
        self.assertEqual(sorted(record["entries"]), sorted(ENTRY_ROLES))

        # PC-2 is tree-wide (audit §4, AG-9): a copy written outside
        # `.opencode/agents/` would pass a directory-scoped check.
        files = all_files(project.root)
        copies = [name for name in files if Path(name).match("cdad-*.md")]
        self.assertEqual(
            copies,
            [],
            "PC-2/D4: prepare must not write any cdad-*.md copy anywhere in "
            f"the project; found {copies!r}",
        )
        self.assertNotIn(
            MANIFEST_NAME,
            [Path(name).name for name in files],
            "PC-2/D4: the derived manifest must not be written",
        )
        self.assertFalse(
            (project.root / DERIVED_DIR).exists(),
            "PC-2/D4: the retired agents directory must not exist after prepare",
        )


class TestRetirement(PrepareCase):
    def test_pc12_retirement_intact_modified_foreign(self) -> None:
        """PC-12 (AG-9): intact listed copies + manifest retire; foreign stays.

        The pre-state is PRIMED and asserted before prepare, so the test
        cannot pass on a project that never had the copies.
        """
        project = self.project()
        copy = plant_copy(project.root, self.source)
        digest = sha256_bytes(copy.read_bytes())
        manifest = write_manifest(project.root, {copy.name: digest})
        foreign = project.root / DERIVED_DIR / "hand-written.md"
        foreign.write_text("# foreign agent\n", encoding="utf-8")
        directory = project.root / DERIVED_DIR
        self.assertTrue(copy.is_file(), "fixture: the owned copy must be primed")
        self.assertTrue(manifest.is_file(), "fixture: the manifest must be primed")
        self.assertTrue(foreign.is_file(), "fixture: the foreign file must be primed")

        prepare_ok(project, source=self.source)

        self.assertFalse(
            copy.exists(),
            "PC-12/D4: an intact manifest-listed owned copy must be retired",
        )
        self.assertFalse(
            manifest.exists(), "PC-12/D4: the manifest is removed last (gone)"
        )
        self.assertEqual(
            foreign.read_text(encoding="utf-8"),
            "# foreign agent\n",
            "PC-12: an unlisted (foreign) file is left alone",
        )
        self.assertTrue(
            directory.is_dir(),
            "PC-12: the directory survives while the foreign file remains",
        )
        config = load_config(project)
        self.assertEqual(
            entry_roles_with_entries(config), sorted(ENTRY_ROLES),
            "PC-12: the block is written in the same transaction as the retirement",
        )

        # Second direction: a MODIFIED listed copy makes the run refuse.
        other = make_project(self.tmp / "modified")
        modified = plant_copy(other.root, self.source)
        write_manifest(other.root, {modified.name: sha256_bytes(modified.read_bytes())})
        with modified.open("a", encoding="utf-8") as handle:
            handle.write("\n# hand edit after the record\n")
        _ = other.execution_path
        before = tree_snapshot(other.root)
        result = run_prepare(other, source=self.source)
        self.assertNotEqual(
            result.returncode,
            0,
            "PC-12: a manifest-listed copy modified after the record must make "
            "the run refuse (never retire a hand-edited file)",
        )
        self.assertIn(
            modified.name,
            result.stdout + result.stderr,
            "PC-12/AG-3: the refusal must name the modified copy",
        )
        self.assertEqual(
            before,
            tree_snapshot(other.root),
            "PC-12/PC-8: the refusal writes nothing (same bytes and mtimes)",
        )
        self.assertFalse(
            config_path(other).exists(),
            "PC-12: no config is written on the refusal",
        )

    def test_pc12_directory_removed_only_if_empty(self) -> None:
        """PC-12: after retirement the directory is removed only if it is empty."""
        project = self.project()
        copy = plant_copy(project.root, self.source)
        write_manifest(project.root, {copy.name: sha256_bytes(copy.read_bytes())})
        prepare_ok(project, source=self.source)
        self.assertFalse(
            (project.root / DERIVED_DIR).exists(),
            "PC-12: with no foreign file the emptied directory is removed",
        )

    def test_pc12_refusal_is_atomic(self) -> None:
        """PC-12/PC-8: a failing step leaves the whole project byte-identical."""
        project = self.project()
        copy = plant_copy(project.root, self.source)
        write_manifest(project.root, {copy.name: sha256_bytes(copy.read_bytes())})
        copy.write_text(copy.read_text(encoding="utf-8") + "\n# drift\n",
                        encoding="utf-8")
        _ = project.execution_path
        before = tree_snapshot(project.root)
        result = run_prepare(project, source=self.source)
        self.assertNotEqual(
            result.returncode,
            0,
            "PC-12/PC-8: a modified manifest-listed owned copy must make the "
            f"run refuse; got rc=0\nstdout={result.stdout}\nstderr={result.stderr}",
        )
        after = tree_snapshot(project.root)
        self.assertEqual(
            sorted(before), sorted(after),
            "PC-12: a refusal adds or removes no path",
        )
        changed = [rel for rel in before if before[rel] != after[rel]]
        self.assertEqual(
            changed,
            [],
            "PC-12: a refusal changes no byte and no mtime; changed: "
            f"{changed[:8]!r}",
        )


if __name__ == "__main__":
    unittest.main()
