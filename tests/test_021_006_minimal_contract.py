#!/usr/bin/env python3
"""021-006 — minimal but sufficient contract (stage 3 RED).

Contract: docs/specs/021-006-minimal-contract/spec.md (approved) and its
approved test-audit.md §2. One test per observable promise:

- test_pc1_architect_contract_asks_only_principal_conditions   -> PC-1
- test_pc2_draft_review_assesses_minimality_and_sufficiency    -> PC-2
- test_pc3_default_reaches_runtimes_shipped_guidance_and_repository -> PC-3

Assertions look for stable markers (rule names R1/R3/R7, spec vocabulary),
never exact prose. Product files are read only at run time; a missing file or
section is reported as missing behaviour (AssertionError). Each test collects
every missing marker before asserting.

Left to contextual review (no test): whether the wording really keeps only
indispensable conditions, the two witness decisions, rejection of a needed
guarantee being removed as "simplification", optional treatment of excess
detail, competing definitions, and usability of each route on its own.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from tests.test_006_006_u3_review_route_and_gate import (
    _is_draft_review_heading,
    _sections,
)
from tests.test_006_006_u4_reviewer_role_agents import _ignore, _run_staging

REPO = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO / "skills" / "cdad-cycle"
REFERENCES = SKILL_ROOT / "references"

ARCHITECT_SOURCE = REPO / "sources" / "roles" / "architect.md"
REVIEWER_SOURCE = REPO / "sources" / "roles" / "reviewer.md"
TEMPLATE = SKILL_ROOT / "assets" / "spec-template" / "spec.md"
STAGE2 = REFERENCES / "stage-2-specification.md"
STAGE4 = REFERENCES / "stage-4-review.md"
HANDOFF = REFERENCES / "handoff-prompts.md"
RE_ENTRY = REFERENCES / "re-entry.md"
ARCHITECT_PACKET = SKILL_ROOT / "packets" / "substages" / "architect-draft.md"
REVIEWER_PACKET = SKILL_ROOT / "packets" / "substages" / "reviewer-plan-review.md"
LEGACY_SKILL = REPO / "skills" / "cdad-spec-and-test" / "SKILL.md"
README = REPO / "README.md"

R1 = re.compile(r"\bR1\b")
R3 = re.compile(r"\bR3\b")
INDISPENSABLE = re.compile(r"(?i)\bindispensable\b|\bprincipal conditions?\b")
MINIMALITY = re.compile(r"(?i)\bminimal(?:ity)?\b")
CARRIER = re.compile(r"(?i)\binstructions?\b|\bagents?\b|\brole\b")
ARCHITECT = re.compile(r"(?i)\barchitect\b")
REVIEWER = re.compile(r"(?i)\breviewer\b")


def _read(path: Path, missing: list[str]) -> str:
    if not path.is_file():
        missing.append(f"required file absent: {path.relative_to(REPO)}")
        return ""
    return path.read_text(encoding="utf-8")


def _near(text: str, anchor: re.Pattern, *others: re.Pattern, radius: int = 300) -> bool:
    """True if some match of `anchor` has every other marker around it."""
    for match in anchor.finditer(text):
        window = text[max(0, match.start() - radius) : match.end() + radius]
        if all(other.search(window) for other in others):
            return True
    return False


def _require(missing: list[str], condition: bool, what: str) -> None:
    if not condition:
        missing.append(what)


def _section_where(text: str, wanted) -> str:
    return "\n".join(
        f"{heading}\n{body}" for heading, body in _sections(text) if wanted(heading, body)
    )


def _draft_prompt(text: str) -> str:
    """The manual handoff's Draft prompt (the one that supplies the template)."""
    return _section_where(
        text,
        lambda heading, body: "review" not in heading.lower()
        and (
            re.search(r"(?i)\bdraft\b", heading) is not None or "spec-template" in body
        ),
    )


def _architect_checklist(text: str) -> str:
    return _section_where(
        text,
        lambda heading, _: re.search(r"(?i)architect.*spec draft", heading) is not None,
    )


def _reviewer_checklist(text: str) -> str:
    return _section_where(
        text,
        lambda heading, _: re.search(r"(?i)reviewer.*draft review", heading) is not None,
    )


def test_pc1_architect_contract_asks_only_principal_conditions() -> None:
    """PC-1: without this, drafting could still ask for every variant, or the
    manual template would only work with `sources/` or generated agents."""
    missing: list[str] = []

    source = _read(ARCHITECT_SOURCE, missing)
    _require(
        missing,
        _near(source, R1, INDISPENSABLE, radius=1500),
        "architect source: R1 does not ask for indispensable principal conditions",
    )

    template = _read(TEMPLATE, missing)
    applications = [
        block
        for block in re.split(r"\n[ \t>]*\n", template)
        if re.search(r"(?i)application of R1\b", block)
    ]
    _require(missing, bool(applications), "spec template: no 'Application of R1'")
    application = "\n".join(applications)
    for label, pattern in (
        ("principal/indispensable conditions", r"(?i)\bprincipal\b|\bindispensable\b"),
        ("equivalent scenarios", r"(?i)\bequivalent\b"),
        ("distinct committed outcomes", r"(?i)\bdistinct\b"),
        ("deferred-hardening", r"deferred-hardening"),
        ("reason for the deferral", r"(?i)\breason"),
    ):
        _require(
            missing,
            re.search(pattern, application) is not None,
            f"spec template R1 application: lacks {label}",
        )
    _require(
        missing,
        bool(application) and "sources/" not in application,
        "spec template R1 application: absent or depends on `sources/`",
    )
    _require(missing, "deferred-hardening" in template, "spec template: deferred-hardening lost")
    _require(missing, re.search(r"\bR7\b", template) is not None, "spec template: R7 reference lost")

    _require(
        missing,
        _near(_read(STAGE2, missing), R1, ARCHITECT, CARRIER),
        "stage 2: drafting is not routed to the architect's R1",
    )
    _require(
        missing,
        _near(_draft_prompt(_read(HANDOFF, missing)), R1),
        "handoff Draft prompt: no R1 pointer",
    )
    _require(
        missing,
        _near(_architect_checklist(_read(RE_ENTRY, missing)), R1),
        "re-entry 'Architect — spec draft' checklist: no R1 pointer",
    )
    _require(
        missing,
        _near(_read(ARCHITECT_PACKET, missing), R1, ARCHITECT, CARRIER),
        "architect-draft packet: no R1 pointer naming the architect instructions",
    )
    _require(
        missing,
        _near(_read(LEGACY_SKILL, missing), R1, re.compile(r"(?i)\btemplate\b")),
        "cdad-spec-and-test: no pointer to the template application of R1",
    )

    assert not missing, "PC-1 missing behaviour:\n- " + "\n- ".join(missing)


def test_pc2_draft_review_assesses_minimality_and_sufficiency() -> None:
    """PC-2: without this, a draft verdict silent on minimality would be
    accepted because nothing asks for the assessment."""
    missing: list[str] = []

    source = _read(REVIEWER_SOURCE, missing)
    _require(
        missing,
        _near(source, R3, MINIMALITY, R1, re.compile(r"(?i)\bdraft\b"), radius=1500),
        "reviewer source: R3 does not assess the draft's minimality against R1",
    )
    start = source.find("<!-- cdad-section:directive -->")
    end = source.find("<!-- /cdad-section -->", start)
    directive = source[start:end] if start != -1 and end != -1 else ""
    _require(
        missing,
        R3.search(directive) is not None,
        "reviewer source: the draft duty (directive) does not reference R3",
    )

    draft_review = _section_where(
        _read(STAGE2, missing), lambda heading, _: _is_draft_review_heading(heading)
    )
    _require(
        missing,
        _near(draft_review, R3, MINIMALITY),
        "stage 2 draft review: no R3 route with the minimality assessment",
    )
    _require(
        missing,
        _near(_read(STAGE4, missing), R3, REVIEWER),
        "stage 4: no reference to the reviewer's R3",
    )
    _require(
        missing,
        _near(_read(REVIEWER_PACKET, missing), R3, REVIEWER, CARRIER),
        "reviewer-plan-review packet: no R3 pointer naming the reviewer instructions",
    )
    checklist = _reviewer_checklist(_read(RE_ENTRY, missing))
    _require(
        missing,
        _near(checklist, R3, R1),
        "draft-verdict re-entry checklist: no R3 assessment against R1",
    )
    _require(
        missing,
        MINIMALITY.search(checklist) is not None,
        "draft-verdict re-entry checklist: does not ask for minimality",
    )

    assert not missing, "PC-2 missing behaviour:\n- " + "\n- ".join(missing)


def test_pc3_default_reaches_runtimes_shipped_guidance_and_repository(tmp_path: Path) -> None:
    """PC-3: without this, a runtime variant could lack the duty, a shipped
    pointer could lead to a file the adopter never received, or this repository
    would not declare the default."""
    missing: list[str] = []

    product = tmp_path / "product"
    shutil.copytree(REPO, product, symlinks=True, ignore=_ignore)
    home = tmp_path / "home"
    home.mkdir()
    staging = _run_staging(product, home)
    assert staging.returncode == 0, f"`make staging` failed:\n{staging.stdout}\n{staging.stderr}"

    for role in ("architect", "reviewer"):
        for suffix in ("", "-odoo"):
            name = f"cdad-{role}{suffix}.md"
            for runtime, tracked_dir in (
                ("opencode", "agents"),
                ("claude-code", "agents/claude-code"),
            ):
                tracked = REPO / tracked_dir / name
                label = f"{tracked_dir}/{name}"
                text = _read(tracked, missing)
                fresh = product / "build" / "staging" / "agents" / runtime / name
                _require(
                    missing,
                    bool(text)
                    and fresh.is_file()
                    and fresh.read_bytes() == tracked.read_bytes(),
                    f"{label}: differs from fresh generation",
                )
                if role == "architect":
                    carried = _near(text, R1, INDISPENSABLE, radius=1500)
                else:
                    carried = _near(text, R3, MINIMALITY, R1, radius=1500)
                _require(missing, carried, f"{label}: does not carry its duty")

    re_entry = _read(RE_ENTRY, missing)
    shipped = {
        "stage 2": (_read(STAGE2, missing), ((R1, ARCHITECT), (R3, REVIEWER))),
        "stage 4": (_read(STAGE4, missing), ((R3, REVIEWER),)),
        "handoff Draft prompt": (_draft_prompt(_read(HANDOFF, missing)), ((R1, ARCHITECT),)),
        "re-entry architect checklist": (_architect_checklist(re_entry), ((R1, ARCHITECT),)),
        "re-entry reviewer checklist": (_reviewer_checklist(re_entry), ((R3, REVIEWER),)),
        "architect-draft packet": (_read(ARCHITECT_PACKET, missing), ((R1, ARCHITECT),)),
        "reviewer-plan-review packet": (_read(REVIEWER_PACKET, missing), ((R3, REVIEWER),)),
    }
    for label, (text, pointers) in shipped.items():
        for rule, role_word in pointers:
            # The rule is identified by name together with the role that
            # carries it, so a bare `sources/` path is never the only route.
            _require(
                missing,
                _near(text, rule, role_word, CARRIER),
                f"{label}: {rule.pattern.strip(chr(92) + 'b')} not identified with its "
                "generated role instructions",
            )

    _require(
        missing,
        re.search(r"(?i)application of R1\b", _read(TEMPLATE, missing)) is not None,
        "shipped spec template: no operative application of R1",
    )
    _require(
        missing,
        _near(_read(LEGACY_SKILL, missing), R1, re.compile(r"(?i)\btemplate\b")),
        "cdad-spec-and-test: does not reach the template application",
    )
    _require(
        missing,
        _near(_read(README, missing), R1, R3, ARCHITECT, REVIEWER, radius=600),
        "README: does not declare the default naming both owners (R1 architect, R3 reviewer)",
    )

    assert not missing, "PC-3 missing behaviour:\n- " + "\n- ".join(missing)
