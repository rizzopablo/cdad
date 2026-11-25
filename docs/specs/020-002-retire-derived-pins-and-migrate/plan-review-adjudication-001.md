# Plan-review 001 — adjudication (draft round 1 of 3)

Review object: `spec.md` `de7b1083…af47` and `plan.md` `668109b6…51dd`
(DRAFT-001). Reviewer verdict: three blocking findings, all from one cause —
the §3 supersession list was built from the discovery's documentary surfaces and
did not search the tests for the retired identifiers.

## Findings

- **F1 (blocking) — accepted.** PC-8 declares the parity difference "for both
  product and temporary policies", but the frozen baseline has three
  (`product`, `temporary`, `private`) and
  `test_020_001_parity.py::test_pc4_private_paths_policy_parity` asserts the
  private policy. Verified: `_derived_maps` adds the retired deny independently
  of the policy, so the private policy gains the same six differences
  (implementer, implementer-odoo, orchestrator × `edit`/`write` on
  `.opencode/agents/cdad-test-writer.md`, deny → allow). Correction: PC-8 names
  all three policies; U3 adds that test to its focal set and gate.
- **F2 (blocking) — accepted.** `tests/test_008_001_home_xdg_isolation.py:17`
  and `:415` call `cdad_packet._derived_source_dir` directly, and U1 retires
  that function (D7). Verified in code. Correction: §3 lists 008-001 PC-2 with
  the disposition "point the lazy-HOME assertion at the surviving resolver
  `_opencode_agents_sources`, keep the promise (the source follows the HOME in
  effect at call time); retire only if no equivalent assertion is possible";
  U1 includes the test in its files and focal set under the test-writer's
  AUDIT.
- **F3 (blocking) — accepted.** `tests/test_005_003_t2_examples_execute.py:665`
  requires `orientation.md` to contain the literal `NO-PROJECT-AGENTS` and to
  call it absence; PC-5 retires that verdict. Verified. Correction: §3 lists
  005-003 PD-4 with the disposition "keep the absence-versus-incoherence
  distinction and the named `UNKNOWN`/`DRIFT`; retire `NO-PROJECT-AGENTS`";
  U4 (now U4a) includes the test under AUDIT.

## The class search the reviewer asked for (done by the orchestrator)

Repository search (`tests/`, `skills/`, `scripts/`, `sources/`, `agents/`,
`install.sh`, `Makefile`), excluding `__pycache__`:

| Identifier | Real hits | Disposition |
|---|---|---|
| `republish-agents` | `tests/_020_001_support.py`, `test_020_001_republish.py`, `test_007_006_withdraw_and_republish.py`; `tests/fixtures/installed-agents/cdad-orchestrator.md`; `references/orientation.md`, `project-execution.md`; `sources/roles/orchestrator.md` + generated agents; `docs/planning/handoff-2026-10-24-epic-007.md` | Tests: already §3/U1. **Fixture: stays byte-identical** — it is the frozen installed-agent oracle of the 020-001 parity baseline, not a live instruction. Prose/source/generated: U4a. Planning handoff: historical. |
| `NO-PROJECT-AGENTS` | `test_007_006`, `test_005_004_t3`, `test_005_003_t2`, `test_005_011_t3`; `cdad_packet.py`, `cdad-version-check.py`; `capabilities.md`, `orientation.md`, `project-start.md` | 007-006/005-004/005-011 already in §3 (U1/U2). **005-003 is the gap (F3).** Code: U2. Refs: U4a. |
| `_derived_source_dir` | `test_008_001_home_xdg_isolation.py:17,415`; `cdad_packet.py:4887,5512` | Code: U1 retires. **Test: the gap (F2).** |
| `_installation_version` | `cdad_packet.py:4914,4933,5560` (inside `_build_derived_payloads`); `install.sh:632` **comment only** | Code: U1 retires with the chain. The installer has **no** such function: only the comment D9 corrects. |
| `_build_derived_payloads` | `cdad_packet.py` only | U1 retires (zero read references). |
| `_project_models` | `cdad_packet.py` only | U1 retires. |
| checker `--install-root` | **No test invokes it** (`grep version-check.*install-root`: none). `install.sh` has its own `guard_install_root`/`install_root_abs`, and tests use "install-root-relative" prose | D3 stands. §4 should state that the installer's own root helpers are **not** the checker option, so nobody removes them. |
| `.cdad-derived.json` | 020-001's own prepare/source/renderer/reviewfix/t5/runtime/private-path tests; `005_004_t3`, `005_011_t3`, `005_005_t4`, `006_005_reviewfix`, `006_005_u3b` (docstring) | The **migration reader is kept** (D7), so these stay green; those already named in §3 belong to U1/U2. `006_005_u3b:14` is a stale docstring: a nit for U4a, not a test change. |
| `source_version` | tests `005_005_t4`, `005_004_t3`, `020_001_renderer`, `005_011_t3`; `cdad_packet.py`, `cdad-version-check.py`; refs; `install.sh` (installation manifest) | Project side: U1/U2. **Installation manifest property: kept** (D9). `020_001_renderer`'s mention is a negative assertion (the record carries none) and stays valid. `005_005_t4`'s surviving tests pass today and are covered by U1's regressions. |

## Optional findings

- **F4 — accepted.** Plan §3 names the checker's output contract that `status`
  consumes (per-leg `leg: value`, the parenthesized absence placeholder, a
  conflict marker carrying id and roots), so an agents-internal conflict is
  expressible even when markers match the CLI.
- **F5 — accepted.** PC-13 names the idempotency observation: the next ordinary
  `prepare` in this checkout leaves the config and record bytes and mtimes
  unchanged; forcing a repeat through the packet/identity guards is not the
  observation, and the executable 020-001 PC-10 test is cited as the unit-level
  proof with that stated limit.
- **F6 — accepted.** U4 splits: **U4a** implementer (operative prose,
  `make agents`, installer comment, stale docstring) and **U4b** orchestrator
  (the §3 supersession notes in the closed specs and the epic plan; the Memory
  Bank draft stays with the scribe at closure). U4a's gate is the contextual
  review, not `@validation_strategy`.
- **F7 — accepted.** Spec §4 states the intentional asymmetry: after U3 an
  OpenCode implementer may edit `.opencode/agents/`, a Claude Code implementer
  may not (`claude-code-path-guard.sh:209` unchanged, D17).

## Rounds

Draft family round **1 of 3** consumed by this review. The correction is round
2's input; the re-review after it is round 2's event. No extension is granted.

## Plan-review 002 adjudication (draft round 2's event)

- **F1–F7: closed** by DRAFT-002, confirmed finding by finding by the reviewer.
- **N1 (blocking): accepted, resolved by keeping the rule.** The deny is preserved
  and re-justified (see the D8 amendment in `decisions.md`): the runtime prefers a
  project-local agent over the installed one of the same name, so the rule is the
  barrier against a role authoring its own agent body. The parity delta shrinks to
  exactly the 020-001 PC-7 exception. The 006-005 collision test and B-1's
  `DENY_PROBES` stay green untouched — the protected contract is not superseded.
- **O1 (order inside U4a): accepted.** test-writer AUDIT and test change first,
  implementer prose second, in separate dispatches.
- **O2 (PC-13 render inputs): accepted.** U5 records the policy and
  temporary-roots digests for both prepares.
- **Round accounting:** round 2's review consumed the round; the correction it
  triggers is draft round 3, the last. Any finding still open after round 3's
  re-review is adjudicated by the orchestrator (supported dismissal, accepted
  residue, or block/replan), never by another automatic correction.

## Ceiling adjudication — plan-review-003 N2 (draft round 4 of 4, authorized)

The draft family consumed its declared ceiling of 3 with the correction that
produced DRAFT-003. The closing verification found **N2**, and the rule at
exhaustion does not allow it to be called harmless: it is a **missing
verification of a current promise** (U3 must exercise PC-8 for `product`,
`temporary` and `private`).

Verified by the orchestrator with pytest 8.3.5 on the plan's exact command:

```text
pytest --collect-only -q tests/test_020_001_parity.py \
  tests/test_020_001_parity.py::ParityCase::test_pc4_private_paths_policy_parity
→ 1 test collected        (the file alone → 6)
```

When a file and a nodeid inside it are both passed, pytest collects **only**
the nodeid, so `test_pc4_verdict_parity_all_roles_actions_paths` (product),
`test_pc6_temporary_roots_policy_parity` (temporary), `test_pc7_...` and two
more would never run, and no other unit runs that file.

Adjudication: **block/replan with a finite correction.** One additional draft
round is authorized — **round 4 of ceiling 4** — scoped to exactly this:
remove the redundant nodeid from U3's focal command so the file is passed once
and all six tests collect; nothing else in either document changes. The spec
does not change (DRAFT-003 stays its version). The closing verification of
round 4 is the reviewer's mechanical check of the same command
(`--collect-only` must list 6; the run must count 17 with the two 006-005
files) — no new design review is opened.

This is the recorded unmet-promise adjudication the ceiling rule requires: the
promise is U3's three-policy verification; the ceiling carries the consumed
ordinal (4/4) and expires with this round. Any further finding after round 4 is
resolved by the orchestrator as supported dismissal, accepted residue with its
own record, or a stop — never another ordinary correction.
