"""021-007 RED — epic branch and push hygiene (structural verifiers).

Oracles derive from `docs/specs/021-007-epic-branch-hygiene/spec.md` (P1–P3)
and its approved `test-audit.md` §3. They check location and references, not
literal wording (either source language is accepted). Whether the rules are
well formulated and free of contradictions is left to contextual review.
"""

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DISCOVERY = REPO / "skills/cdad-epic/references/epic-discovery.md"
CLOSURE = REPO / "skills/cdad-epic/references/epic-closure.md"
STAGE5 = REPO / "skills/cdad-cycle/references/stage-5-merge.md"
README = REPO / "README.md"
LOCAL_POLICY = REPO / "docs/publication-policy.md"

EPIC_BRANCH = (
    r"\bepic(?:'s)?(?:[ -]feature)?(?:[ -]own)?[ -]branch"
    r"|\bbranch (?:of|for) (?:the|its|that|this|an|each|a new) (?:new )?epic\b"
    r"|\bepic\b[^.]{0,60}\b(?:its )?own\b[^.]{0,20}\bbranch\b"
    r"|\brama (?:propia )?(?:de|para) (?:la |esa |su |una |cada )?[ée]pic"
    r"|\b[ée]pica?\b[^.]{0,60}\brama propia\b"
)
PUBLICATION = r"\bpush|\bpublish|\bpublicat|\bpublicaci|\bpublicar"


def _read(path: Path) -> str:
    assert path.is_file(), f"required document does not exist: {path}"
    return path.read_text(encoding="utf-8")


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[*`_]", "", text))


def _has(pattern: str, text: str) -> bool:
    return re.search(pattern, _flat(text), re.IGNORECASE) is not None


def _sections(text: str):
    """(level, title, subtree) per heading; fenced `#` lines are not headings."""
    lines = text.splitlines()
    heads, fenced = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        match = None if fenced else re.match(r"^(#{1,6})\s+(.*)$", line)
        if match:
            heads.append((i, len(match.group(1)), match.group(2).strip()))
    for n, (start, level, title) in enumerate(heads):
        end = next((i for i, lv, _ in heads[n + 1 :] if lv <= level), len(lines))
        yield level, title, "\n".join(lines[start:end])


def _missing(text: str, concepts: dict) -> list:
    return [name for name, pattern in concepts.items() if not _has(pattern, text)]


def _closest_gap(path: Path, concepts: dict) -> list:
    """[] when one section (H2 or deeper) holds every concept; else the gap."""
    text = _read(path)
    gaps = [_missing(body, concepts) for level, _, body in _sections(text) if level >= 2]
    return min(gaps, key=len, default=list(concepts))


def _unresolved(path: Path, filename: str) -> list:
    """Path-like references to `filename` in `path` that do not resolve."""
    refs = re.findall(r"[\w./-]*/" + re.escape(filename), _read(path))
    bases = (path.parent, path.parent.parent, REPO, REPO / "skills")
    return [ref for ref in refs if not any((b / ref).is_file() for b in bases)]


def test_p1_epic_branch_is_defined_at_start_and_used_as_integration_target():
    """PC-1, PC-2. Without it, the user may integrate every feature of an epic
    straight into the project base."""
    problems = []

    gap = _closest_gap(
        DISCOVERY,
        {
            "confirmed start": r"\bconfirm",
            "epic branch": EPIC_BRANCH,
            "reference to stage-5-merge.md": r"stage-?5-?merge\.md",
            "reference to §5.6": r"5\.6\b",
        },
    )
    if gap:
        problems.append(f"epic-discovery.md: no section defines the epic branch; missing {gap}")

    stage5 = list(_sections(_read(STAGE5)))
    for number in ("5.5", "5.6"):
        bodies = [b for _, title, b in stage5 if re.match(rf"§?{re.escape(number)}\b", title)]
        assert bodies, f"stage-5-merge.md: section {number} not found"
        if not any(_has(EPIC_BRANCH, body) for body in bodies):
            problems.append(f"stage-5-merge.md §{number} does not handle the epic branch")

    assert not problems, "PC-1/PC-2: " + "; ".join(problems)


def test_p2_stage5_defines_squash_before_each_push():
    """PC-3, PC-4. Without it, the user may upload local commits unsquashed and
    an unsanitized tree."""
    gap = _closest_gap(
        STAGE5,
        {
            "push": r"\bpush",
            "squash": r"\bsquash",
            "existing destination": (
                r"remote (?:branch )?(?:tip|head)\b|\btip of the (?:updated )?(?:remote|destination)"
                r"|(?:destination|target)[^.]{0,20}already exists|existing (?:remote )?(?:destination|target|branch)"
                r"|punta remota|destino (?:remoto )?ya existe"
            ),
            "new destination": (
                r"first (?:publication|push|time)|new (?:remote )?(?:destination|target)"
                r"|does not (?:yet )?exist|primera publicaci|destino (?:remoto )?nuevo"
            ),
            "secrets": r"\bsecret",
            "private data": r"private (?:data|information)|datos privados",
            "local paths": r"local (?:file ?system )?paths?\b|rutas? locales?",
        },
    )
    assert not gap, (
        "PC-3/PC-4: stage-5-merge.md has no section with the squash-before-push rule; "
        f"closest section is missing {gap}"
    )


def test_p3_adoption_and_rule_are_reachable_from_their_entry_points():
    """PC-6, PC-7, PC-8. Without it, the user reaches epic start, closure or the
    README without finding the rule, or depends on a private document."""
    # Retention (PC-8): may already hold; it is not RED evidence.
    dependent = [p.name for p in (DISCOVERY, CLOSURE, STAGE5) if "publication-policy" in _read(p)]
    assert not dependent, f"PC-8: distributed references depend on the local policy: {dependent}"

    problems = []
    rule = {
        "reference to stage-5-merge.md": r"stage-?5-?merge\.md",
        "publication/push subject": PUBLICATION,
    }
    for path in (DISCOVERY, CLOSURE):
        gap = _closest_gap(path, rule)
        if gap:
            problems.append(f"{path.name}: no pointer to the publication rule; missing {gap}")
        broken = _unresolved(path, STAGE5.name)
        if broken:
            problems.append(f"{path.name}: unresolved references {broken}")

    targets = (DISCOVERY, STAGE5, LOCAL_POLICY)
    gap = _closest_gap(
        README,
        {
            "epic": r"\b[ée]pic",
            "branch": r"\bbranch|\brama",
            **{f"reference to {t.name}": re.escape(t.name) for t in targets},
        },
    )
    if gap:
        problems.append(f"README.md: no section declares the adoption; missing {gap}")
    for target in targets:
        assert target.is_file(), f"referenced owner does not exist: {target}"
        broken = _unresolved(README, target.name)
        if broken:
            problems.append(f"README.md: unresolved references {broken}")

    assert not problems, "PC-6/PC-7: " + "; ".join(problems)
