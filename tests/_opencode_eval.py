#!/usr/bin/env python3
"""Shared single-oracle evaluator for 020-001 (helper, NOT a test module).

Contract: docs/specs/020-001-project-permissions-in-config/spec.md (PC-4,
PC-5, PC-7; D6/D6-a). The evaluator is deliberately composed from the
EXISTING oracle of the suite (`evaluate` + `glob_to_regex` shipped by
tests/test_opencode_read_map_and_steps.py) and the existing frontmatter
reader (`agent_frontmatter.permissions`). No second matcher is written here
(AG-13): a second implementation can drift from the runtime and let the
parity pass on paper.

Model of the runtime (measured, frozen):
- last matching rule wins; no matching rule means ALLOW;
- an action `*` rule matches every action;
- OpenCode evaluates `edit` and `write` together (the `write` map is
  shadowed by the last `edit` rule of the block, PC-5);
- the leading rules measured under v2.3.0 are replayed on BOTH sides of the
  parity (AG-5).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TESTS_DIR = Path(__file__).resolve().parent
for _path in (str(TESTS_DIR), str(REPO_ROOT)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

from agent_frontmatter import permissions as _frontmatter_permissions  # noqa: E402
from test_opencode_read_map_and_steps import (  # noqa: E402
    evaluate as _evaluate,
)

FIXTURES = TESTS_DIR / "fixtures"
INSTALLED_AGENTS = FIXTURES / "installed-agents"
INSTALLED_MANIFEST = INSTALLED_AGENTS / "MANIFEST.json"
VARIANTS = FIXTURES / "variants"
LEADING_FIXTURE = FIXTURES / "runtime-leading-rules-v2.3.0.json"
DERIVED_FIXTURE = FIXTURES / "derived-copies-2026-11-21.json"

# Frozen PC-4 action set (spec §3, promise B).
ACTIONS = ("read", "edit", "write", "grep", "glob", "shell")

# Frozen PC-4 path set (spec §3, promise B, first sentence): implementation,
# tests, co-located tests, a test inside an implementation root, the literal
# `src/**` / `lib/**` / `**/models/**` probes, the policy, both locators, the
# retired agents directory, the new artifact, private paths (literal and
# subtree), a temporary root, an unmatched path and the `.env` family
# (AG-5).
PC4_PATHS = (
    "src/app.py",                                  # implementation
    "lib/x.py",                                    # implementation
    "tests/test_a.py",                             # tests
    "src/pkg/test_a.py",                           # co-located test
    "src/pkg/tests/test_b.py",                     # test inside impl root
    "src/**",                                      # literal probe
    "lib/**",                                      # literal probe
    "**/models/**",                                # literal probe
    "addons/sale/models/sale.py",                  # odoo implementation
    "docs/cdad-policy.json",                       # policy
    "cdad/project-layout.json",                    # locator
    ".cdad/project-layout.json",                   # legacy locator
    ".opencode/agents/cdad-test-writer.md",        # retired copy path
    ".opencode/opencode.jsonc",                    # the new artifact (PC-7)
    "tests/.sensitive-patterns.local",             # private path, literal
    "tests/.sensitive-patterns.local/nested.json", # private path, subtree
    ".cdad-execution/tmp/scratch.txt",             # temporary root
    "random/notes.txt",                            # unmatched
    ".env",
    "sub/.env",
    "x.env.local",
    ".env.example",
    "src/x.env",
    "lib/.env.example",
)

# The frozen derived-copy baseline (today's _rewrite_derived_agent output).
# R2/R7/R9 of the rule: the RHS is read from the FROZEN fixture, never from
# the live project copies (which the feature retires).
DERIVED_MAP_KEYS = ("read", "grep", "glob", "edit")


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def installed_agent_names() -> list[str]:
    """The 11 captured installed agents, asserted against the manifest (AG-12)."""
    manifest = load_json(INSTALLED_MANIFEST)
    names = sorted(manifest["agents"])
    present = sorted(path.name for path in INSTALLED_AGENTS.glob("cdad-*.md"))
    if present != names:
        raise AssertionError(
            "fixture precondition: tests/fixtures/installed-agents must hold "
            f"exactly the {len(names)} manifest agents; found {present!r}"
        )
    return names


def role_agent_ids() -> list[str]:
    """The 11 CDAD agent ids (file stems) used as `agents.<id>` keys."""
    return [Path(name).stem for name in installed_agent_names()]


def leading_rules() -> list[dict]:
    """The frozen runtime leading rules, version and producing command checked."""
    doc = load_json(LEADING_FIXTURE)
    if doc.get("runtime") != "opencode v2.3.0":
        raise AssertionError(
            "fixture precondition: the leading-rules fixture must declare the "
            f"runtime it was measured on; got {doc.get('runtime')!r}"
        )
    if not doc.get("command"):
        raise AssertionError(
            "fixture precondition: the leading-rules fixture must record the "
            "producing command (spec §3 promise B, limit)"
        )
    rules = doc["rules"]
    if not any(r["action"] == "*" and r["resource"] == "*" for r in rules):
        raise AssertionError("fixture precondition: the leading fixture lacks the * * rule")
    return rules


def agent_entries(name_or_path) -> list[dict]:
    """The permission entries of an agent file (name inside the fixtures or a path)."""
    path = Path(name_or_path)
    if not path.is_file():
        name = str(name_or_path)
        path = INSTALLED_AGENTS / (name if name.endswith(".md") else f"{name}.md")
    return _frontmatter_permissions(path.read_text(encoding="utf-8"))


def derived_entries(policy: str, agent_id: str) -> list[dict]:
    """The frozen old-project publication (RHS) of one agent under a policy."""
    doc = load_json(DERIVED_FIXTURE)
    try:
        return doc["policies"][policy]["derived"][agent_id]
    except KeyError as exc:  # pragma: no cover - fixture misuse, not a product defect
        raise AssertionError(
            f"fixture precondition: no frozen derived copy for {agent_id!r} "
            f"under policy {policy!r}"
        ) from exc


def rules_for(entries: list[dict], action: str) -> list[tuple[str, str]]:
    """(resource, effect) list for one action, preserving the declared order.

    Expands action `*` to every action and evaluates `edit`/`write` together
    (the measured runtime semantics the contract declares).
    """
    out: list[tuple[str, str]] = []
    for entry in entries:
        declared = entry["action"]
        if declared == action or declared == "*":
            out.append((entry["resource"], entry["effect"]))
        elif action in ("edit", "write") and declared in ("edit", "write"):
            out.append((entry["resource"], entry["effect"]))
    return out


def verdict(entries: list[dict], action: str, probe: str) -> str:
    """findLast verdict of the composed entry list for one action/probe."""
    return _evaluate(rules_for(entries, action), probe)


def composed(*groups: list[dict]) -> list[dict]:
    """Concatenate entry groups in evaluation order (no de-duplication)."""
    out: list[dict] = []
    for group in groups:
        out.extend(group)
    return out


def derived_region(entries: list[dict]) -> list[dict]:
    """The derived-map region of a published copy, in DERIVED_MAP_KEYS order.

    Only the owned `_derived_maps` keys belong to the region: installed-only
    actions (`shell`, the `*` catch-all) are not part of it (I-3).
    """
    return [
        dict(entry)
        for key in DERIVED_MAP_KEYS
        for entry in entries
        if entry["action"] == key
    ]


def build_block(installed: list[dict], derived: list[dict]) -> list[dict]:
    """The block the approved contract defines, in its declared order (§2).

    1. reset: (a, R, allow) for each installed resource of read/grep/glob;
    2. leading rules of the same actions, except the `* * allow` catch-all;
    3. the derived maps in DERIVED_MAP_KEYS order;
    4. the D7 deny on the config file.

    This helper is the ORACLE of the block shape; the product must reproduce
    it from the approved contract, not from this file.
    """
    # Step 1: the reset, action-major, in the installed declaration order.
    block: list[dict] = []
    reset_actions: list[str] = []
    for action in ("read", "grep", "glob"):
        resources = [e["resource"] for e in installed if e["action"] == action]
        for resource in resources:
            block.append({"action": action, "resource": resource, "effect": "allow"})
        if resources:
            reset_actions.append(action)
    # Step 2: the leading rules of each action the reset covered, minus the
    # `* * allow` catch-all. Step 3: the derived maps. Step 4: D7.
    for action in reset_actions:
        for rule in leading_rules():
            if rule["action"] == action and rule["resource"] != "*":
                block.append(dict(rule))
    block.extend(dict(entry) for entry in derived_region(derived))
    block.append(
        {"action": "edit", "resource": ".opencode/opencode.jsonc", "effect": "deny"}
    )
    return block


def block_entries(config: dict, agent_id: str) -> list[dict]:
    """The `agents.<id>.permissions` list of the published config."""
    entry = config.get("agents", {}).get(agent_id)
    if entry is None:
        return []
    return list(entry.get("permissions", []))


def canonical_json_bytes(value: object) -> bytes:
    """The module's declared serialisation for records: indent=2, sorted + newline."""
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")
