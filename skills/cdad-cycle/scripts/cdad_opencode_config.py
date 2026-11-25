"""OpenCode project permissions renderer (020-001 U2, spec §2, plan P1/P2).

The single owner of the ``agents.<id>`` block of ``.opencode/opencode.jsonc``
and of the render record ``opencode-agents.json``. Stdlib only.

Pure computation first: :func:`render` takes the current bytes, the current
record bytes, the owned permission lists computed by the caller, the installed
id set and the optional managed top-level keys, and returns the new bytes. It
writes nothing. :func:`write_changed` is the only writer; it skips identical
bytes so a second render does not touch the file (PC-10).

Fail closed: every refusal raises :class:`OpenCodeConfigError` whose message
names the cause and the id. Nothing is computed partially; the caller writes
only after :func:`render` returned.

The module never computes rules. The caller builds the permission lists (reset,
leading rules, derived maps, D7 deny) and passes them in.
"""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping

RUNTIME_VERSION = "opencode v2.3.0"
CONFIG_LABEL = ".opencode/opencode.jsonc"
RECORD_LABEL = "opencode-agents.json"
RECORD_SCHEMA = 1
OWNED_KEY = "permissions"

# Frozen leading rules (D6-a) for the actions the reset can cover. Taken from
# tests/fixtures/runtime-leading-rules-v2.3.0.json (command `opencode debug
# agents`, runtime v2.3.0), without the `* * allow` catch-all. Grep and glob
# have no non-catch-all leading rule under this runtime version.
RUNTIME_LEADING_RULES: tuple[dict[str, str], ...] = (
    {"action": "read", "resource": "*.env", "effect": "ask"},
    {"action": "read", "resource": "*.env.*", "effect": "ask"},
    {"action": "read", "resource": "*.env.example", "effect": "allow"},
)


def leading_rules(action: str) -> tuple[dict[str, str], ...]:
    """The leading rules to re-emit for ``action`` when the reset covers it."""
    return tuple(rule for rule in RUNTIME_LEADING_RULES if rule["action"] == action)


class OpenCodeConfigError(Exception):
    """A refusal. ``code`` is the spec case (F1–F4); the message names the cause."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


@dataclass(frozen=True)
class RenderResult:
    """The new bytes to write. ``None`` means the file is already up to date."""

    config: bytes | None
    record: bytes | None
    removed: tuple[str, ...] = ()
    entries: Mapping[str, str] = field(default_factory=dict)


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def _reject_constant(name: str) -> Any:
    raise ValueError(f"non-standard JSON constant {name!r}")


def _strict_loads(raw: bytes, label: str) -> Any:
    try:
        text = raw.decode("utf-8")
        return json.loads(
            text,
            object_pairs_hook=_reject_duplicate_keys,
            parse_constant=_reject_constant,
        )
    except (UnicodeDecodeError, ValueError) as exc:
        raise OpenCodeConfigError(
            "F3",
            f"{label}: not strict JSON (comments and duplicate keys are refused; "
            f"hand edits must be valid JSON): {exc}",
        ) from None


def _dump(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _entry_sha(value: Any) -> str:
    return hashlib.sha256(_dump(value)).hexdigest()


def _validate_permissions(entry_id: str, permissions: Any) -> None:
    if not isinstance(permissions, list):
        raise OpenCodeConfigError(
            "F2", f"{entry_id}: permissions must be a list, got {type(permissions).__name__}"
        )
    for rule in permissions:
        if not isinstance(rule, dict) or set(rule) != {"action", "resource", "effect"}:
            raise OpenCodeConfigError(
                "F2", f"{entry_id}: each permission must be exactly action/resource/effect"
            )
        if not all(isinstance(rule[key], str) for key in rule):
            raise OpenCodeConfigError(
                "F2", f"{entry_id}: permission fields must be strings"
            )


def _owned_entries(owned: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    """Owned ids with a non-empty rule list. An empty map means no entry (D3)."""
    entries: dict[str, dict[str, Any]] = {}
    for entry_id, permissions in owned.items():
        _validate_permissions(entry_id, permissions)
        if permissions:
            entries[entry_id] = {OWNED_KEY: list(permissions)}
    return entries


def _recorded_entries(record_raw: bytes | None) -> dict[str, str]:
    if record_raw is None:
        return {}
    record = _strict_loads(record_raw, RECORD_LABEL)
    if (
        not isinstance(record, dict)
        or set(record) != {"schema", "entries"}
        or record["schema"] != RECORD_SCHEMA
        or not isinstance(record["entries"], dict)
    ):
        raise OpenCodeConfigError(
            "F3", f"{RECORD_LABEL}: not the render record {{schema, entries}}"
        )
    return dict(record["entries"])


def render(
    config_raw: bytes | None,
    record_raw: bytes | None,
    owned: Mapping[str, Any],
    installed_ids: Iterable[str],
    *,
    managed: Mapping[str, Any] | None = None,
    managed_remove: Iterable[str] = (),
) -> RenderResult:
    """Compute the new config and record bytes. Writes nothing.

    ``owned`` maps each owned id to its permission list. ``installed_ids`` is
    the set of ids present in the agent source (F1). ``managed`` carries the
    top-level keys only activation passes in (``$schema``, ``skills``);
    ``managed_remove`` names those keys to retire.
    """
    document = _strict_loads(config_raw, CONFIG_LABEL) if config_raw is not None else {}
    if not isinstance(document, dict):
        raise OpenCodeConfigError("F3", f"{CONFIG_LABEL}: top level must be a JSON object")
    had_agents = "agents" in document
    agents = document.get("agents", {})
    if not isinstance(agents, dict):
        raise OpenCodeConfigError("F3", f"{CONFIG_LABEL}: `agents` must be a JSON object")
    agents = dict(agents)

    desired = _owned_entries(owned)
    installed = set(installed_ids)

    missing = sorted(entry_id for entry_id in desired if entry_id not in installed)
    if missing:
        raise OpenCodeConfigError(
            "F1",
            "F1: no installed agent file for "
            + ", ".join(missing)
            + "; refusing to declare an entry without its agent (it would create an allow-all agent)",
        )

    recorded = _recorded_entries(record_raw)

    for entry_id, entry in desired.items():
        if entry_id not in agents or agents[entry_id] == entry:
            continue
        current = agents[entry_id]
        if entry_id not in recorded:
            # F2 with no render record (audit adjudication 001): the cause is the
            # missing record, not a hash mismatch; nothing recorded can vouch for it.
            state = "is missing" if record_raw is None else "does not list it"
            raise OpenCodeConfigError(
                "F2",
                f"F2: owned entry {entry_id} in {CONFIG_LABEL} has no render record: "
                f"{RECORD_LABEL} {state}, so the entry cannot be checked against what was "
                f"rendered. Remove the entry from {CONFIG_LABEL} (or restore the record "
                "that rendered it), then prepare again",
            )
        matches_record = (
            isinstance(current, dict)
            and set(current) == {OWNED_KEY}
            and _entry_sha(current) == recorded[entry_id]
        )
        if not matches_record:
            raise OpenCodeConfigError(
                "F2",
                f"F2: owned entry {entry_id} in {CONFIG_LABEL} was hand-edited "
                "(it differs from the new render and from the recorded hash); "
                "revert the edit or remove the entry, then prepare again",
            )

    removed: list[str] = []
    for entry_id in sorted(recorded):
        if entry_id in desired:
            continue
        if entry_id not in agents:
            continue
        if _entry_sha(agents[entry_id]) != recorded[entry_id]:
            raise OpenCodeConfigError(
                "F4",
                f"F4: recorded entry {entry_id} is no longer installed and was "
                f"edited in {CONFIG_LABEL}; refusing to remove it. Remove it by hand, then prepare again",
            )
        del agents[entry_id]
        removed.append(entry_id)

    agents.update(desired)
    if agents or had_agents:
        document["agents"] = agents

    for key in managed_remove:
        document.pop(key, None)
    if managed:
        document.update(managed)

    if config_raw is None and not document:
        config_bytes = None
    else:
        config_bytes = _dump(document)
        if config_raw is not None and config_bytes == config_raw:
            config_bytes = None

    entries = {entry_id: _entry_sha(entry) for entry_id, entry in desired.items()}
    if not entries and record_raw is None:
        record_bytes = None
    else:
        record_bytes = _dump({"schema": RECORD_SCHEMA, "entries": entries})
        if record_raw is not None and record_bytes == record_raw:
            record_bytes = None

    return RenderResult(
        config=config_bytes,
        record=record_bytes,
        removed=tuple(removed),
        entries=entries,
    )


def write_changed(path: Path, data: bytes | None) -> bool:
    """Write ``data`` to ``path`` unless it is None or already identical."""
    if data is None:
        return False
    if path.is_file() and path.read_bytes() == data:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp_name, path)
    except BaseException:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return True
