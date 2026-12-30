---
epic_id: epic-020-project-agents-from-system
epic_name: Project agents from the system, without version or model pins
created_at: 2026-11-21
approved_by: <owner>
approved_at: 2026-11-21
---

# Epic 020: Project agents from the system, without version or model pins

## Purpose and opening mandate

The owner reported a defect: every project materializes the CDAD agents and
records there a **version** (`.opencode/agents/.cdad-derived.json` →
`source_version`) and, when someone edited it, a **model**
(`project_model`), although no one asked to pin either. Projects therefore keep
running an old agent set and the pin is only discoverable by measuring.

Owner decision (2026-11-21): the project keeps only what is **project data** —
the path policy and its translation into permission rules. The role body,
description, mode and model come from the installation (the system). No version
and no model are stored in the project.

Evidence for the chosen design:
`docs/evidence/project-agents-from-system/probe-2026-11-21.md`.

## Scope

**In:**

- OpenCode: declare in `.opencode/opencode.jsonc` only
  `agents.<id>.permissions`, derived from `docs/cdad-policy.json`; stop
  publishing `.opencode/agents/*.md` and their manifest.
- Retire the pin machinery: `project_model`, `source_version`, the `project`
  leg of the version check, and the derived-agent hand-modification rules.
- Claude Code: **keeps** its `.claude/agents/*.md` copies and the existing guard,
  which reads the project policy at run time. D17 (owner scope amendment,
  2026-11-21) supersedes the earlier "stop copying" bullet: the OpenCode
  config-only mechanism does not exist for Claude Code, so its project copies
  stay and 020-002 does not retire them.
- Migration of existing projects (only files the product owns), and the
  documentation/skill/orchestrator-prompt updates the removal requires.

**Out:**

- Choosing per-role models. If the owner wants them, they belong to the runtime
  configuration; CDAD does not choose a model.
- Redesigning the role contracts or the permission semantics.
- Projects with the legacy operational layout (`.cdad/`) that require
  `layout-migration.md` first (e.g. `mcp-supervisors`): separate follow-up.
- Publishing or deploying a new version.

## Features

| # | Feature | Depends on | Observable result |
|---|---|---|---|
| 020-001 | `020-001-project-permissions-in-config` | — | A project with policy has **no** `.opencode/agents/`; its `.opencode/opencode.jsonc` declares only the permission rules per role; `opencode debug agents` shows the installation's body/model/mode and the project rules last. Missing installed agent fails closed. Re-render is idempotent. |
| 020-002 | `020-002-retire-derived-pins-and-migrate` | 020-001 | No manifest, `source_version` or `project_model` in any project; version check compares only installation pieces; owned derived files are retired safely; **Claude Code keeps its `.claude/agents` copies (D17)**; docs and prompts stop naming `republish-agents`/DRIFT resolution for OpenCode. |

## Cross-feature contracts

- 020-001 is the **single writer** of the `agents` block; 020-002 removes the old
  writers and does not invent a second renderer.
- `docs/cdad-policy.json` remains the only project declaration of paths.
- The renderer validates every installed agent id before writing (probe: an
  unknown id creates an empty `primary` agent with allow-all).
- The merge strategy and ownership of `.opencode/opencode.jsonc` (activation
  already writes `skills`) is decided in 020-001's spec; foreign content is
  preserved or the renderer refuses, never clobbered silently.

## Epic acceptance criteria

1. In a project with an accepted policy and a prepared packet, the only project
   artifact describing agents is the permission block in
   `.opencode/opencode.jsonc`.
2. Effective permissions for the reference project equal today's derived
   agents' for every role (parity proven by test, not by inspection).
3. No version, commit or model of a CDAD agent is recorded inside a project.
4. Removing the product's project artifacts is safe: foreign files untouched,
   owned files retired, reruns idempotent.
5. Focused evidence per feature plus the complete suite green at epic closure
   (or the owner's express exemption recorded for that closure).

## Risks and limits

- Appended rules do not replace the installation's rules (the derivation today
  replaces the `read/grep/glob/edit` region). Parity must be proven; a rule the
  installation denies and the policy does not re-allow would survive.
- Config-declared agents depend on the runtime merge order; the evidence is
  valid for OpenCode v2.3.0 and must be re-verified if the runtime changes.
- Claude Code has no config-declared agent: its route (global agents + guard) is
  a separate assumption, with its own evidence and test.
- The product repository itself currently reports `DRIFT` on the `project` leg;
  the first `prepare` of this epic refreshes it. No manual republish is needed.

## Status

**Status: Approved by <owner> on 2026-11-21.**


## Amendment — 020-002 (2026-11-22)

Two statements of this plan are superseded by what 020-002 measured and built.

**The checkout's own state, and its remedy.** The bullet that observed
`DRIFT` on the `project` leg and said "the first `prepare` of this epic
refreshes it. No manual republish is needed" is superseded twice over: the
project leg no longer exists (020-002 PC-5), and no mechanism refreshes a
derived copy any more — `prepare` stopped publishing agents in 020-001 (PC-2)
and `republish-agents` is retired here (PC-1), so the remedy the bullet named is
not merely unnecessary but impossible. (It was real when the adoption record of
2026-10-10 was written: `prepare` published derived payloads then, and the dated
row stays as the record of that date.) This development checkout, which carries
no `version.txt`, reports `UNKNOWN` with the cause named, because an unmarked
tree does not borrow an installation marker. Migrating an owned project is a
deliberate operation on the **actual checkout**, through its own `prepare` with
the approved scopes (020-002 U5), never a side effect of a first dispatch.

**Acceptance and the parity delta.** Acceptance of the OpenCode side is on the
**owned installed agents** — the ones the runtime loads — not on project copies,
which no longer exist. The parity promise carries exactly one declared exception,
020-001 PC-7's three-policy rule (`edit` on `.opencode/opencode.jsonc` resolves
to deny), and 020-002 adds none: the `agents` block written by `prepare` is
unchanged, the `.opencode/agents/**` deny stays (D8 amendment), and the frozen
parity baseline is byte-identical before and after the feature.
