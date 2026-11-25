#!/usr/bin/env python3
"""006-005 U3b RED — el temporal es escribible por el agente derivado (PD-24).

Contract: `docs/specs/006-005-native-path-parity/spec.md` §2.9, §3 PD-24, §4
INV-16, §5 D-5 (extendida); O-4 de la review por escenarios (precedencia
probada con dos fixtures de colisión). Plan: §3 ficha U3 y su bloque
`plan-tasks`.

Superficie observable bajo prueba (la que el contrato declara):

    CDAD_OPENCODE_AGENTS_DIR=<copia de agents/cdad-*.md> \
      python3 scripts/cdad_packet.py prepare --project-root R --role test-writer \
          --substage red --objective ...
    → publica los permisos del proyecto en `.opencode/opencode.jsonc`;
      los cuerpos de agentes se conservan en la fuente instalada.

El mapa `edit` del derivado se evalúa con el evaluador findLast EXISTENTE
(`tests/pd10_permission_semantics.py`, reutilizado por import): la ÚLTIMA
regla que coincide gana. Ese es el oráculo de precedencia que el contrato
nombra (O-4), no un evaluador nuevo.

Mapa test → postcondición:

  TestPd24DeclaredRootIsEditable
    test_pd24_declared_temporary_root_is_allow_in_edit_map
        -> PD-24: con una raíz temporal declarada por la política aceptada, el
           `edit` del derivado test-writer la lista como `allow`; el scope de
           tests y los co-ubicados se conservan.
    test_pd24_no_other_path_gains_permission
        -> PD-24/INV-16: ninguna otra ruta gana permiso — producto, la
           política, el directorio de derivados y las rutas privadas siguen
           `deny`.
    test_pd24_publication_path_and_manifest_are_unchanged
        -> PD-24: la superficie publicada no cambia (mismos nombres, mismo
           manifiesto con el sha de la política y el sha de cada derivado).
  TestPd24EmptyTemporaryRootsIsByteIdentical
    test_pd24_empty_list_keeps_todays_edit_map
        -> PD-24 (control negativo): con `temporary_roots: []` el mapa `edit`
           del derivado no lleva ninguna entrada de temporal y el resto del
           derivado es byte-idéntico al de un proyecto con la misma política
           donde la única diferencia es la raíz temporal declarada (una vez
           descontadas las líneas de esa raíz).
  TestPd24PrivatePathOverTemporaryRoot
    test_pd24_private_path_overlapping_temporary_root_wins
        -> PD-24/O-4(a): una raíz temporal que solapa una ruta privada
           declarada FUERA de las regiones de producto (el validador la
           admite) ⇒ el `deny` privado gana por findLast.
  TestPd24DerivedDirOverTemporaryRoot
    test_pd24_derived_directory_overlapping_temporary_root_wins
        -> PD-24/O-4(b): una raíz temporal que solapa el directorio de
           derivados (`.opencode/agents/`) ⇒ el `deny` de derivados gana.

Estado RED: hoy el mapa `edit` del derivado test-writer no lleva ninguna raíz
temporal (probe declarado en el plan: `temporary_roots: []` en la política
vigente), así que los casos positivos —incluido el control positivo del
fixture de colisión privada— fallan en su aserción de permiso (AssertionError
de comportamiento ausente, no ImportError ni error de fixture). El control
negativo y las dos colisiones son anclas en su parte de precedencia: hoy
`deny` gana porque no hay `allow` que lo preceda; deben seguir ganando después
de U3 (esa es exactamente la regresión que O-4 vigila).
"""

from __future__ import annotations

from _layout_support import write_declaration
from _opencode_eval import agent_entries, block_entries, composed, leading_rules, verdict as composed_verdict
from _020_001_support import INSTALLED, load_config

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_004_002_t2_bootstrap import (  # noqa: E402
    POLICY_FILE,
    REPO_ROOT,
    SCRIPT,
    build_project,
    prepare_args,
)
from test_004_002_t5_runtime import (  # noqa: E402
    AGENTS_ENV,
    DERIVED_DIR,
    LAYOUT_FILES,
    MANIFEST,
    TEST_WRITER,
    derived_dir,
    policy_doc,
    published_derived,
    require_derived,
)
from pd10_permission_semantics import perm_map, verdict  # noqa: E402

# Raíz temporal del caso: subdirectorio de primer nivel, disjunto de producto
# (D-5 C2: subdirectorio, nunca una raíz de producto ni `.cdad/` raíz).
TEMPORARY_ROOT = "scratch"
SELECTOR = "scratch/work"
PRIVATE_PATH = "scratch/secret"
DERIVED_TEMP_ROOT = ".opencode/agents/tmp"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_policy(root: Path, *, temporary_roots: list[str],
                 private_paths: list[str] | None = None) -> dict:
    """Política válida del layout CDAD con las raíces del caso."""
    doc = policy_doc("cdad")
    doc["temporary_roots"] = list(temporary_roots)
    if private_paths is not None:
        doc["path_policy"]["private_paths"] = list(private_paths)
    write_declaration(root)
    (root / POLICY_FILE).write_text(
        json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return doc


def materialize_layout(root: Path) -> None:
    for rel in LAYOUT_FILES["cdad"]:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# fixture {rel}\n", encoding="utf-8")


def edit_rules(agent_text: str) -> list[tuple[str, str]]:
    """Reglas del mapa `edit` en orden de archivo (findLast necesita el orden)."""
    return perm_map(agent_text, "edit")


class DerivedProjectCase(unittest.TestCase):
    """Proyecto sintético con layout CDAD, política del caso y prepare real."""

    TEMPORARY_ROOTS: tuple[str, ...] = ()
    PRIVATE_PATHS: tuple[str, ...] | None = None

    def setUp(self) -> None:
        self._tmp = tempfile.mkdtemp(prefix="cdad-006-005-u3b-red-")
        self.addCleanup(lambda: subprocess.run(
            ["rm", "-rf", self._tmp], check=False))
        self.root = Path(self._tmp) / "proj"
        build_project(self.root)
        materialize_layout(self.root)
        write_policy(self.root, temporary_roots=list(self.TEMPORARY_ROOTS),
                     private_paths=(list(self.PRIVATE_PATHS)
                                    if self.PRIVATE_PATHS is not None
                                    else None))
        # Fuente I9: copia temporal de los agentes generados del repo, copiada
        # sin inspección (salida declarada del generador, mismo precedente que
        # test_004_002_t5_runtime.py).
        self.agents_src = Path(self._tmp) / "agents-src"
        self.agents_src.mkdir()
        for source in sorted(INSTALLED.glob("cdad-*.md")):
            shutil.copy2(source, self.agents_src / source.name)

    def prepare(self) -> subprocess.CompletedProcess:
        env = dict(os.environ)
        env[AGENTS_ENV] = str(self.agents_src)
        return subprocess.run(
            [sys.executable, str(SCRIPT),
             *prepare_args(self.root, role="test-writer", substage="red",
                           objective="U3b derived temporary permission")],
            capture_output=True, text=True, cwd=str(REPO_ROOT), env=env,
        )

    def published_test_writer(self) -> str:
        proc = self.prepare()
        self.assertEqual(
            proc.returncode, 0,
            msg=f"PD-24 (precondición): el prepare del fixture debe publicar "
                f"los derivados; rc={proc.returncode} "
                f"stdout={proc.stdout[:400]!r} stderr={proc.stderr[:600]!r}")
        return composed(leading_rules(), agent_entries(TEST_WRITER),
                        block_entries(load_config(self.root), Path(TEST_WRITER).stem))

    def assert_verdict(self, agent_text: str, probe: str, expected: str,
                       *, why: str) -> None:
        got = composed_verdict(agent_text, "edit", probe)
        self.assertEqual(
            got, expected,
            msg=f"PD-24: edit({probe!r}) resolvió {got!r}, el contrato exige "
                f"{expected!r} — {why}")


# --------------------------------------------------- PD-24 lado positivo


class TestPd24PrivatePathOverTemporaryRoot(DerivedProjectCase):
    """PD-24/O-4(a): una raíz temporal que solapa una ruta privada."""

    TEMPORARY_ROOTS = (TEMPORARY_ROOT,)
    PRIVATE_PATHS = (PRIVATE_PATH,)

    def test_pd24_private_path_overlapping_temporary_root_wins(self) -> None:
        """PD-24/O-4(a): la ruta privada `scratch/secret` está declarada fuera
        de las regiones de producto (el validador de raíces temporales la
        admite) y solapa la raíz temporal `scratch` ⇒ el `deny` privado gana
        por findLast; el resto de la raíz temporal sigue escribible."""
        # Precondición del fixture: la política es válida (el validador sólo
        # garantiza disjunción con producto, no con rutas privadas).
        validated = subprocess.run(
            [sys.executable, str(SCRIPT), "validate-policy",
             "--project-root", str(self.root)],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )
        self.assertEqual(
            validated.returncode, 0,
            msg=f"PD-24/O-4(a) (precondición): la política del fixture debe "
                f"validar; salida={validated.stdout!r} "
                f"{validated.stderr!r}")
        tw = self.published_test_writer()
        # Control positivo: la raíz temporal declarada es escribible.
        self.assert_verdict(
            tw, f"{TEMPORARY_ROOT}/aux.py", "allow",
            why="la raíz temporal declarada es escribible por el rol")
        # La colisión: la barrera privada se emite después y gana.
        for probe in (PRIVATE_PATH, f"{PRIVATE_PATH}/notes.md"):
            with self.subTest(probe=probe):
                self.assert_verdict(
                    tw, probe, "deny",
                    why="la ruta privada declarada por la política conserva "
                        "su precedencia sobre el allow del temporal "
                        "(findLast: las barreras se emiten después de las "
                        "reglas de permiso del rol)")


class TestPd24DerivedDirOverTemporaryRoot(DerivedProjectCase):
    """PD-24/O-4(b): una raíz temporal que solapa `.opencode/agents/`."""

    TEMPORARY_ROOTS = (DERIVED_TEMP_ROOT,)

    def test_pd24_derived_directory_overlapping_temporary_root_wins(self) -> None:
        """PD-24/O-4(b): la raíz temporal `.opencode/agents/tmp` solapa el
        directorio de derivados ⇒ el `deny` de derivados gana por findLast y
        ningún archivo de derivado queda editable."""
        tw = self.published_test_writer()
        for probe in (f"{DERIVED_TEMP_ROOT}/x.md",
                      f"{DERIVED_TEMP_ROOT}/deep/y.md",
                      f"{DERIVED_DIR}/cdad-test-writer.md"):
            with self.subTest(probe=probe):
                self.assert_verdict(
                    tw, probe, "deny",
                    why="el directorio de derivados conserva su barrera sobre "
                        "el allow del temporal (findLast)")
        # Control: el permiso del rol no se perdió.
        self.assert_verdict(
            tw, "tests/test_u3_fixture.py", "allow",
            why="el scope de tests del test-writer se conserva")


if __name__ == "__main__":
    unittest.main()
