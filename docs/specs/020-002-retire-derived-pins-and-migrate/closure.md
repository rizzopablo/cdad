# Closure — 020-002 retire derived pins and migrate

Approved by the CDAD orchestrator under <owner>'s delegated HITL for epic 020
("eres el dueño del proceso… hasta completar las correcciones pendientes y el
epic completo"), as the same delegation that approved the spec and plan of this
feature.

## Accepted contract

`docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, sha256
`73440893b5259a82b7c82bf29024a95d93f5c43bdfe2df24890323bb384dee68`, status
approved; plan `38ab37a49fd70d78…`; the decisions that govern it are in
`decisions.md` (`fee210e0…`), D1–D11, including **D8 amended** (the
`.opencode/agents/**` deny stays) and **D11** (the documentary reference does not
govern this code engagement).

## Evidence per promise

### A — republication and the dead pin chain are gone (PC-1, PC-2)

- **PC-1.** `python3 …/cdad_packet.py republish-agents --project-root <dir>` exits
  2 with `invalid choice`, `--help` does not list the verb, and the target
  directory keeps its contents:
  `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes`.
  The removal is deletion-only in one file (483 lines, 0 insertions, `d0afa5fd`),
  and review-001 verified symbol by symbol that the sixteen removed helpers and
  three constants have **zero** remaining references while the migration readers
  (`_opencode_retirement`, `_load_union_sources`, `_load_derived_sources`) and
  the frontmatter/permission parsers stay, each with its caller.
- **PC-2.** `prepare` publishes permissions and the hash-only render record and
  copies no agents: `tests/test_020_001_prepare.py::…test_pc1_pc2_config_record_and_no_agent_copies`,
  and the live migration below shows the same on this checkout. The record's
  shape is `{"entries": {<id>: <digest>}, "schema": 1}` — no version, commit or
  model.

### B — the check compares what the runtime loads (PC-3, PC-4, PC-5, PC-6)

Seven tests, one per observable promise, in `tests/test_020_002_version_check.py`:

| PC | Nodeid | What it establishes |
|---|---|---|
| 3, 4 | `test_effective_agent_view_follows_prepare_sources` | explicit variable alone (with `~` expansion), else the XDG+HOME union, realpath dedupe, XDG winning a repeated id, the adopted root never a fallback, only winning roots contributing markers |
| 3, 4, 5 | `test_empty_or_unmarked_effective_view_is_unknown_with_named_sources` | an empty view is `UNKNOWN` naming the searched sources, never `COHERENT`; a missing/empty marker of a contributing root is unknown and names that root |
| 4, 5 | `test_conflicting_duplicate_agents_report_all_ids_and_roots` | the same id with different bytes is `DRIFT` naming the id and both roots **even when the markers agree**; identical duplicates are not conflicts; every conflict stays visible |
| 4, 5 | `test_agent_markers_respect_installation_boundaries` | a marker is read at its contractual boundary, never borrowed from an ancestor |
| 3, 5 | `test_retired_checker_interfaces_cannot_override_installation_evidence` | a stale project manifest fabricates no coherence (no project leg, no rc=4) and `--install-root` is a usage error rc=2 with no alias and no writes |
| 4, 6 | `test_status_preserves_evidence_without_inventing_a_culprit` | status names the conflicting id and both roots, never infers a culprit by majority without CLI evidence, and offers no repair |
| 5 | `test_cc_installation_root_prefers_activation_registry` | the registry's adopted root wins over a different global installation, using a **real** activation (the role ran the activator; the registry carries `adopted_root`, `manifest_sha256` and `paths`) |

The auditor measured PC-3 as uncovered before this feature and the orchestrator
measured the same for the CC precedence; both are now closed by the two rows
above. The surviving Claude Code behaviour keeps its own tests, adapted from
project manifests to installed agents, and the adapted 005-011/007-006 tests
assert `DRIFT` against a **real** disagreement between installed sources and the
CLI, where before they only asserted "not COHERENT".

### C — the barriers and the parity baseline are untouched (PC-7, PC-8)

- **PC-7.** `tests/test_020_002_retirement.py::test_rendered_agents_keep_explicit_local_agent_edit_deny`
  asserts the explicit `(edit, .opencode/agents/**, deny)` rule in the
  **rendered** surface for all five installed agents — not on a private helper,
  so a blanket `deny` cannot mask its removal from the parity verdicts.
- **PC-8.** `test_020_001_parity.py` and the frozen baseline
  `tests/fixtures/derived-copies-2026-11-21.json` are byte-identical before and
  after the feature (review-001 recomputed the baseline sha at `f072bec0` and at
  HEAD: `182c116a…`), and PC-4 keeps exactly its existing PC-7 exception.

### D — no promise lost with the retired coverage (PC-9, PC-10)

The retirements were adjudicated before removal (`u1-audit-adjudication-001.md`,
`u1-postaudit-adjudication-001.md`): the six republish guard variants retire
with the verb, and prepare's transaction keeps
`tests/test_020_001_prepare.py::…test_pc12_refusal_is_atomic` plus
`tests/test_020_001_renderer.py::…test_f2_handedit_refused_and_recorded_change_accepted`,
`…test_f3_unparseable_config_refused_named_cause`,
`…test_f4_orphan_removed_or_refused`. **No behavior substitute was invented**;
what had no surviving behaviour obligation went to `deferred-hardening` with its
reason (the `:101` source-update promise, whose defect needs a cache that does
not exist).

### E — the operative guidance describes the surviving world (PC-11, PC-12)

- Thirteen current instruction surfaces rewritten or regenerated
  (`orientation.md`, `project-start.md`, `project-execution.md`,
  `runtime-adoption.md`, `capabilities.md`, `sources/roles/orchestrator.md`, its
  generated agents, README, the adoption record, the installer comment).
  `make agents` run twice produces no second diff.
- Guards: `test_005_003_t2_examples_execute.py::test_pd4_reference_distinguishes_absence_from_incoherence`
  (absence vs incoherence kept, retired verdict dropped),
  `test_005_006_t6_owner_reviewfix.py::test_hallazgo_b2_single_version_check_not_manual_diff`
  (re-anchored on the single command rather than on a closed phrase list) and
  `test_008_001_home_xdg_isolation.py` (lazy HOME kept, hook moved to the
  surviving resolver).
- U4b's additive notes sit in thirteen closed documents — additions-only, 0
  deleted lines — with their map in `u4b-supersession-record.md`. The 006-005
  note is a **preservation** note: the deny retirement is withdrawn.

### F — the code was used on the product's own project (PC-13)

`u5-migration-record.md`, checked against the tree by review-002:

- **Before:** eleven derived copies, **11 of 11 intact** against their
  `derived_sha256` (none locally edited), plus `.cdad-derived.json`; no config.
- **The migration** was the ordinary `prepare` that published the review packet,
  run with this repository's own script (rc=0).
- **After:** `.opencode/agents/` gone; `.opencode/opencode.jsonc` with eleven
  permission blocks and no `model`, version or `source_dir`; the render record
  hash-only.
- **Idempotency:** the next plain prepare left both artifacts with identical
  sha256 **and** identical `mtime_ns`; the `path_policy` (`a0f552b9…`) and
  `temporary_roots` (`4f53cda1…`, value `[]`) digests are equal, computed from
  the accepted execution policy snapshot.
- **Withdrawn and re-made claim:** the first idempotency claim used
  `prepare --record-dispatch`, which never reaches the renderer; review-002's F1
  falsified it and the record keeps the error visible instead of rephrasing it.

## Findings and rounds

- **review-001** (U1+U2, `claude-opus-5-5`): both units accepted, no blocker;
  F1 (PC-7's explicit-presence assertion) required and added; F2–F5 accepted and
  fixed; F6 deferred.
- **review-002** (U4a/U4b/U5, separate session and model): U4a and U5's
  migration accepted; U4b withheld on F2/F3 (notes that overstated what the code
  does) and F1 (a false idempotency claim). All corrected; F5/F6 closed by
  `02cc180`; F8's narrowing of one guard's scan recorded as deferred-hardening
  with its promotion trigger.
- **Rounds:** audit 1 (one-pass), post-audit adjudicated at the ceiling, results
  family 2 of 3 for the review, one bounded review-fix dispatch per family.
  Every correction round is recorded in its adjudication file.

## Full suite

The complete collection (**255 files**) ran on 2026-11-22 as **two sequential
halves**, the same shape the previous closure used, because single-process runs of
this suite have shown load-dependent failures in concurrency/kill tests:

| Half | Result | Duration |
|---|---|---|
| A (127 files) | **932 passed, 4 skipped** | 21 m 33 s |
| B (128 files) | **1279 passed, 1 skipped** | 52 m 14 s |
| **Total** | **2211 passed, 5 skipped, 0 failed** | 73 m 47 s |

The five skips are the declared environment-gated integration omissions; no test
failed and no error occurred in either half. Raw output:
`.cdad-execution/work/020-002-suite/half-a.out` and `…/half-b.out`.

The run was taken at `df8c9184`, before the Memory Bank materialization. That
materialization changed **three documentation files only** (`activeContext.md`,
`projectbrief.md`, `systemPatterns.md`); the suite's own surface selector reports
no affected selection for a docs-only delta, so the five test files that actually
read those documents were run afterwards and are green (**49 passed**). The
complete-suite claim therefore belongs to the code state of this closure, and the
docs delta that followed it carries its own evidence.

## Live inventory

`python3 scripts/cdad-suite.py validate` → rc=0, with
`tests/test_020_002_version_check.py` entered (7 nodeids, counted by collection)
and the adapted modules' records reconciled by the orchestrator when the
implementer's regression surfaced the missing entry.

## Limits declared, not papered over

- ~~The installation was not updated.~~ **Updated on 2026-11-22**, after this
  closure and at the owner's request: `install.sh` rc=0, `--check` PASS (420
  groups), `make validate` PASS, and the installed checker reports `COHERENT` on
  the three legs at `b282a4f2…` (v10 in `docs/runtime-adopted-version.md`). The
  history above stands: every packet of this feature before U5 *was* rendered by
  the then-stale installed copy, which is why the train worked this way.
- **A development checkout without `version.txt` reports `UNKNOWN`**; the feature
  does not let it borrow a marker.
- **One guard's scan narrowed** (F8): the manual-comparison check in the B2 guard
  now covers the window around the command, not the whole file. Promotion
  trigger recorded.
- **Foreign-preservation** in the migration held vacuously: this checkout had no
  foreign file and no Claude Code artifact under `.opencode/`.
