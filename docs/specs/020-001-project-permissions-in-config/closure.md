# Closure — 020-001 project permissions in config

Approved by the CDAD orchestrator under <owner>'s delegated HITL for epic 020
(2026-11-21, renewed the same day to carry the pending corrections and the full
epic through closure).

## Accepted contract

`docs/specs/020-001-project-permissions-in-config/spec.md`, sha256
`754da5eb2400d48f73f056ffdbfcc52cdd9e12c05bb14a5fbce64736551b62dd`, with the
amendments recorded in `decisions.md`: D6/D6-a, D11 (XDG union, measured),
D12, D15, D16 and the owner's D17 (OpenCode only; Claude Code keeps its
copies), plus the review-001 amendment (D10/PC-15: the installed body is
required, an owned entry alone is never accepted). Plan
`ca3d0c322a7403ab7057256cddddf993f15104c1066555fec27d384f78524ce6`.

## Evidence per promise

- **A — the project carries only permissions (PC-1, PC-2).** `prepare`
  publishes `agents.<id>.permissions` in `.opencode/opencode.jsonc` plus the
  render record, and no `.md` copy or manifest anywhere in the tree
  (`tests/test_020_001_prepare.py::test_pc1_pc2_config_record_and_no_agent_copies`,
  `test_020_001_renderer.py::test_owned_entry_is_exactly_permissions`). The
  live capture by the reviewer confirmed, for the five entry roles, that every
  key other than `permissions` (body, description, mode, model) is identical to
  the installed agent and the block is last.
- **B — verdict parity (PC-4, PC-5, PC-6, PC-7).** The parity test compares
  11 roles × six actions × the frozen path set with the leading rules on both
  sides and asserts the **exact** difference set equals the PC-7 paths
  (`test_020_001_parity.py`). PC-5 and PC-6 substitutes are green and were shown
  sensitive by narrow mutations (`sensitivity-evidence.md`: removing the
  write-ask handling fails PC-5; emptying the temporary roots fails PC-6); the
  originals were retired on that evidence.
- **C — fail closed and named causes (PC-8).** F1–F7 tests assert the named
  cause and that a refusal leaves bytes and mtimes unchanged; the F7 no-source
  branch warns (rc=0) only when there are no owned copies and writes nothing
  (`test_020_001_source.py`). Review F-1 closed the last hole: the dispatch
  check now requires the installed body (amended PC-15/D10) and refuses an
  entry that has none (`test_020_001_delegation.py`).
- **D — ownership, idempotency, migration (PC-9, PC-10, PC-11, PC-12, PC-13).**
  Activation and prepare combine in both orders with no "destino en conflicto"
  (`test_020_001_activation.py::test_pc9_activation_then_prepare_and_reverse`);
  a second render writes nothing (mtime asserted); foreign keys and
  `agents.<other>` survive; intact owned copies and the manifest are retired in
  the transaction, a modified one refuses, and the directory is removed only
  when empty; the pre-change whole-file record is accepted once and rewritten
  as `managed-keys-v1`.
- **E — republish shares the writer (PC-14).** `republish-agents` uses the same
  plan and renderer, writes no `.md`, produces the same block, and is
  idempotent (`test_020_001_republish.py`, `test_007_006_withdraw_and_republish.py`).
- **F — delegation without copies and PC-16.** The adapter accepts an agent
  whose installed file exists in the resolved source, refuses with the agent
  named otherwise and never falls back
  (`test_020_001_delegation.py`); a project activated against an isolated root,
  with no variable, prepares against the runtime's global view
  (`test_020_001_source.py::test_pc16_activated_isolated_root_uses_global`).

## The D11 measurement and the amendments it forced

The spec's VERIFY was executed: opencode v2.3.0 reads
`$XDG_CONFIG_HOME/opencode/agents` when set and XDG wins for a repeated id. The
source is the union (XDG first, then HOME), deduplicated by `realpath`; the
evidence and the run are in `decisions.md` (D11 amendment) and
`docs/evidence/project-agents-from-system/probe-2026-11-21.md`. Amendment
notes were written for ADR-017, 003-006 §2.2, `references/runtime-adoption.md`,
008-001 §4, the epic plan (D4 and D17), and 004-002, 005-005, 005-008, 005-009,
005-010, 006-005 and 009-002.

## Review and corrections

`review-001.md` (reviewer, stage 4) found F-1 (blocking), F-2..F-7. F-1 was
accepted and fixed in a review-fix round with a test first: the adapter now
requires the installed body, and the PC-15/D10/spec §2 text says so. F-2 was
waived by the delegated owner with the reviewer's structural `debug agents`
capture as evidence, and a declared limit for the live denied read. F-3 is
accepted debt, closed in substance by F-1. F-4 was tightened in the 007-006
guard. F-5 and F-6 were aligned in the spec text. F-7 is accepted and was
disclosed by the implementer. The review-fix rounds are recorded in
`review-fix-red-001.md`, `green-u8-reviewfix-report.md`,
`review-fix-2-report.md` and `review-fix-3-report.md`.

## Full suite and the live inventory

- **Full suite:** the complete collection (254 files, 2222 tests) ran on
  2026-11-22 as two sequential halves: **A 929 passed, 4 skipped; B 1288
  passed, 1 skipped; 0 failed** (the five skips are the declared
  environment-gated integration omissions). Single-process runs of the same
  suite (75 min) showed one and two failures in concurrency/kill tests
  (`test_003_002_t1_reviewfix::test_r2a_kill_before_publish_retry_completes`
  passes 12/12 isolated; `test_006_001_t3_concurrency.py` passes 3/3 isolated),
  recorded as a suite-load limit, not a product failure; the two-half run is
  the complete evidence and covers every test.
- **Live inventory (013-002 PC-7):** `python3 scripts/cdad-suite.py validate`
  → rc=0 on the revision that already contains the last test delta and the
  eight new 020-001 modules; the inventory gained those modules and the two
  helpers, lost the four retired files, and `tests/install_backup_oracle.py`
  moved from `VERIFY` to its recoverable contract (009-001 §9).

## Accepted limits and residual risks

- A project with a non-empty `stack` needs the suffixed variant installed
  (`cdad-<role>-<stack>`); otherwise F1 refuses and the operator must install it
  or declare `CDAD_OPENCODE_AGENTS_DIR`. This is the amended D2/F1 behaviour.
- The render record is operational (`.cdad-execution/opencode-agents.json`): a
  clone without it keeps the owned entries and refuses (F2) until they are
  removed or the record restored. Documented in the adjudication.
- The version check's `project` leg reports `NO-PROJECT-AGENTS` and the product
  keeps dead text about republishing derived agents; 020-002 owns the version
  leg and the text.
- The evaluator's `*`/`**` matching against the runtime was not proven by a
  live denied read; the reviewer's structural capture and the frozen leading
  rules are the declared substitute (waiver recorded).
- F6 compares the resolved declaration path (`realpath`), not the runtime's
  view; an alternate spelling that resolves elsewhere is not detected.

## Rounds

Audit 1/2 (no second round); results family: U7a needed several dispatches
inside one round, and the review-fix family used two test rounds and one
product fix, all recorded in the stage history with their notes. No
unmet-promise adjudication was needed at the ceiling.
