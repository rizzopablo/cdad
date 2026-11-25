#!/usr/bin/env python3
"""004-002 T7 W-2 — semántica real de grep/glob en OpenCode.

020-001 PC-4/PC-8 y adjudicación T-5: el reset se excluye del mapa
derivado; se verifica la vista compuesta y el registro de render.
Sin estas pruebas el usuario podría recibir permisos o una reconciliación
distintos de lo prometido.

Contrato: docs/specs/004-002-project-execution-bootstrap/spec.md
(PD-7/PD-8/PD-5) + docs/specs/004-002-project-execution-bootstrap/
t7-live-walk.md §3–4 (sondas en vivo) + plan.md I9; disposición firmada del
orquestador (paquete red-020).

Hallazgo W-2 (sonda en vivo, t7-live-walk.md §3): en OpenCode los permisos
de `grep` y `glob` se evalúan contra el PATRÓN DE BÚSQUEDA (la regex o el
glob que se busca), NO contra la ruta. Los mapas por ruta que los derivados
I9 emiten para grep/glob son inertes: declaran una barrera que no existe.
Disposición: los derivados dejan de emitir entradas por ruta en
`grep`/`glob`; `read`/`edit` conservan sus mapas por ruta (verificados en
vivo). En Claude Code el guard SÍ media Grep/Glob por path/pattern (C2) —
esas pruebas no cambian.

Superficie observable: config y registro publicados por `prepare` en
proyectos sintéticos, y cuerpos instalados de fixtures de tests.

Mapa test → postcondición:

  TestW2ANoPathSearchEntriesCdad / …Conventional / …Odoo
    test_w2_a_no_path_entries_in_grep_glob
       -> W-2(a)/020-001 PC-4: la región derivada no contiene entradas
          `grep` ni `glob`; el reset previo es esperado (T-5).
  TestW2BReadEditRoleMapsRetained
    test_w2_b_read_edit_maps_retained
      -> W-2(b) (PD-7/I9, parte NO enmendada): `read` y `edit` conservan sus
         mapas por rol (impl. denegada al test-writer, tests y co-ubicados
         permitidos, política no editable, lectores sin escritura).
  TestW2CStaleDerivationRegeneration
    test_w2_c_stale_derivation_regenerated_without_reconciliation
       -> W-2(c)/020-001 PC-8: una entrada anterior consistente con su
          registro se regenera sin reconciliación.
    test_w2_c_hand_modified_contrast_still_fails
       -> W-2(c)/020-001 PC-8/F2: entrada editada a mano (≠ registro)
          sigue fallando SIN sobrescribir.

La derivación anterior se simula con otra entrada publicada y su hash
publicado: la pareja es autoconsistente y distinta del render actual.
"""

from __future__ import annotations

import json
from pathlib import Path
import unittest

from _opencode_eval import agent_entries, leading_rules, verdict  # noqa: E402
from test_004_002_t5_runtime import (  # noqa: E402
    LayoutProject,
    TEST_WRITER,
    mark_active_packet,
)

POLICY_REL = "docs/cdad-policy.json"

STALE_MSG = (
    "W-2(c): el prepare pidió reconciliación (o falló) ante derivados "
    "publicados por una derivación ANTERIOR autoconsistente (bytes = "
    "manifiesto, política sin cambios) — debe regenerarlos sin pedir "
    "reconciliación")


# ------------------------------------------------------------------- (a)


class _W2NoPathEntriesMixin:
    """W-2(a): ningún derivado publicado contiene entradas por ruta de
    raíces de la política en `grep`/`glob` (mixin; cada layout es una
    clase con su propio fixture)."""

    def test_w2_a_no_path_entries_in_grep_glob(self) -> None:
        proc = self.prepare()
        self.assertEqual(
            proc.returncode, 0,
            msg=f"precondición: el prepare del fixture debe tener éxito: "
                f"{proc.stdout} {proc.stderr}")
        pub = json.loads((self.root / ".opencode/opencode.jsonc").read_text())["agents"]
        self.assertTrue(
            pub, msg="precondición: el prepare no publicó derivados")
        for agent, entry in pub.items():
            installed = agent_entries(self.agents_src / f"{agent}.md")
            reset = [
                {"action": action, "resource": rule["resource"], "effect": "allow"}
                for action in ("read", "grep", "glob")
                for rule in installed if rule["action"] == action
            ]
            actions = {rule["action"] for rule in reset}
            leading = [
                rule for action in ("read", "grep", "glob") if action in actions
                for rule in leading_rules()
                if rule["action"] == action and rule["resource"] != "*"
            ]
            block = entry["permissions"]
            prefix = reset + leading
            with self.subTest(agent=agent):
                self.assertEqual(block[:len(prefix)], prefix)
                self.assertFalse(
                    [rule for rule in block[len(prefix):]
                     if rule["action"] in ("grep", "glob")],
                    f"W-2: entradas grep/glob en la región derivada: {agent}")


class TestW2ANoPathSearchEntriesCdad(_W2NoPathEntriesMixin, LayoutProject):
    """W-2(a) layout CDAD (el de este repo)."""
    LAYOUT = "cdad"


class TestW2ANoPathSearchEntriesConventional(_W2NoPathEntriesMixin,
                                             LayoutProject):
    """W-2(a) layout convencional."""
    LAYOUT = "conventional"


class TestW2ANoPathSearchEntriesOdoo(_W2NoPathEntriesMixin, LayoutProject):
    """W-2(a) layout Odoo."""
    LAYOUT = "odoo"


# ------------------------------------------------------------------- (b)


class TestW2BReadEditRoleMapsRetained(LayoutProject):
    """W-2(b): `read` y `edit` conservan sus mapas por rol (PD-7/I9, la
    parte del contrato que W-2 NO enmienda)."""
    LAYOUT = "cdad"

    def assert_verdicts(self, agent_text: str, agent: str,
                        expectations: tuple[tuple[str, str, str], ...]) -> None:
        for tool, probe, expected in expectations:
            with self.subTest(agent=agent, tool=tool, probe=probe):
                got = verdict(agent_text, tool, probe)
                self.assertEqual(
                    got, expected,
                    msg=f"W-2(b): {agent} — {tool}({probe!r}) resolvió "
                        f"{got!r}, la política exige {expected!r}")

    def test_w2_b_read_edit_maps_retained(self) -> None:
        proc = self.prepare()
        self.assertEqual(
            proc.returncode, 0,
            msg=f"precondición: el prepare del fixture debe tener éxito: "
                f"{proc.stdout} {proc.stderr}")
        entries = json.loads((self.root / ".opencode/opencode.jsonc").read_text())["agents"]
        names = ("cdad-test-writer.md", "cdad-implementer.md", "cdad-reviewer.md")
        self.assertTrue(entries, "prepare debe publicar entradas no vacías")
        pub = {name: leading_rules() + agent_entries(self.agents_src / name)
               + entries.get(Path(name).stem, {}).get("permissions", [])
               for name in names}
        self.assert_verdicts(pub["cdad-test-writer.md"],
                             "cdad-test-writer.md", (
            ("read", "scripts/x.py", "deny"),        # implementación
            ("read", "agents/y.md", "deny"),         # implementación
            ("read", "scripts/test_h.py", "allow"),  # co-ubicado declarado
            ("read", "tests/test_a.py", "allow"),
            ("edit", "tests/test_a.py", "allow"),
            ("edit", "scripts/test_h.py", "allow"),
            ("edit", "scripts/x.py", "deny"),
            ("edit", "docs/cdad-policy.json", "deny"),
        ))
        self.assert_verdicts(pub["cdad-implementer.md"],
                             "cdad-implementer.md", (
            ("edit", "scripts/x.py", "allow"),
            ("edit", "scripts/test_h.py", "deny"),   # co-ubicado es test
            ("edit", "tests/test_a.py", "deny"),
            ("edit", "docs/cdad-policy.json", "deny"),
        ))
        self.assert_verdicts(pub["cdad-reviewer.md"], "cdad-reviewer.md", (
            ("edit", "scripts/x.py", "deny"),
            ("edit", "tests/test_a.py", "deny"),
            ("edit", "docs/cdad-policy.json", "deny"),
        ))


# ------------------------------------------------------------------- (c)


class TestW2CStaleDerivationRegeneration(LayoutProject):
    """W-2(c): regeneración de una derivación anterior (PD-5/PD-8/I9) y su
    contraste con el derivado editado a mano."""
    LAYOUT = "cdad"

    def _first_prepare(self) -> dict:
        proc = self.prepare()
        self.assertEqual(
            proc.returncode, 0,
            msg=f"precondición: primer prepare falló: "
                f"{proc.stdout} {proc.stderr}")
        pub = json.loads((self.root / ".opencode/opencode.jsonc").read_text())["agents"]
        self.assertIn(
            Path(TEST_WRITER).stem, pub,
            msg="precondición: el derivado test-writer no fue publicado")
        return pub

    def test_w2_c_stale_derivation_regenerated_without_reconciliation(
            self) -> None:
        """W-2(c): una entrada consistente con su registro pero obsoleta
        se regenera sin reconciliación y el registro vuelve al hash original."""
        snapshot1 = self._first_prepare()
        config_path = self.root / ".opencode/opencode.jsonc"
        record_path = self.root / ".cdad-execution/opencode-agents.json"
        config = json.loads(config_path.read_text())
        record = json.loads(record_path.read_text())
        target, other = "cdad-test-writer", "cdad-implementer"
        expected_sha = record["entries"][target]
        self.assertNotEqual(snapshot1[target], snapshot1[other])
        self.assertNotEqual(record["entries"][target], record["entries"][other])
        # An existing entry and its published hash form a known-consistent
        # earlier render without reimplementing the canonical hash algorithm.
        config["agents"][target] = snapshot1[other]
        record["entries"][target] = record["entries"][other]
        config_path.write_text(json.dumps(config, indent=2) + "\n")
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        # Estado simulado: entrada == registro; la política NO
        # cambió; el contenido NO es el que la derivación actual produce.
        mark_active_packet(self.root, "completed")
        second = self.prepare(role="implementer", substage="green",
                              objective="encargo tras derivación anterior")
        self.assertEqual(
            second.returncode, 0,
            msg=f"{STALE_MSG} (rc={second.returncode}: "
                f"{second.stdout} {second.stderr})")
        # Regenerado: entrada y registro vuelven a la derivación actual.
        restored = json.loads(config_path.read_text())["agents"][target]
        self.assertNotEqual(restored, snapshot1[other])
        self.assertEqual(
            restored, snapshot1[target],
            msg="W-2(c): tras regenerar, el derivado no coincide con la "
                "derivación actual (bytes de referencia del primer prepare "
                "con la misma fuente y política)")
        new_record = json.loads(record_path.read_text())
        self.assertNotEqual(new_record["entries"][target], record["entries"][target])
        self.assertEqual(new_record["entries"][target], expected_sha)

    def test_w2_c_hand_modified_contrast_still_fails(self) -> None:
        """W-2(c) contraste: entrada editada a mano (≠ registro)
        hace fallar el siguiente prepare SIN sobrescribir config ni registro.
        Distingue la regeneración legítima de la mutación manual."""
        self._first_prepare()
        config_path = self.root / ".opencode/opencode.jsonc"
        record_path = self.root / ".cdad-execution/opencode-agents.json"
        config = json.loads(config_path.read_text())
        config["agents"]["cdad-test-writer"]["permissions"].append(
            {"action": "read", "resource": "hand-edited", "effect": "allow"})
        config_path.write_text(json.dumps(config, indent=2) + "\n")
        mutated = config_path.read_bytes()
        record_before = record_path.read_bytes()
        mark_active_packet(self.root, "completed")
        second = self.prepare(role="implementer", substage="green",
                              objective="encargo tras derivado a mano")
        self.assertNotEqual(
            second.returncode, 0,
            msg="W-2(c) contraste: prepare aceptó un derivado editado a "
                "mano (bytes ≠ manifiesto)")
        self.assertEqual(
            config_path.read_bytes(), mutated,
            msg="W-2(c) contraste: el derivado editado a mano fue "
                 "sobrescrito")
        self.assertEqual(record_path.read_bytes(), record_before)
        self.assertEqual(
            second.stdout, "",
            msg="W-2(c) contraste: el fallo imprimió un paquete despachable")


if __name__ == "__main__":
    unittest.main(verbosity=2)
