## Blocked: one regression failure is mine, and two parts of the packet are out of scope

**Scope gap.** The objective names two files that the declared `write_scope` does not cover. Their `path_policy` class is documentation, and the write scope grants only implementation roots and `install.sh`:
- `README.md:145` still describes `republish-agents` as a live command. Part (1) of the objective is therefore only partly done.
- `docs/runtime-adopted-version.md` has current-tense hits near lines 41, 75 and 189. Part (5) is not done.

I did not edit either file, and I did not work around the scope. Both need an owner decision: widen the write scope, or hand them to a documentary step.

**Failing test, caused by my change.** `tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_b2_single_version_check_not_manual_diff` requires `project-start.md` to name the project as one of three compared actors (project, agents, CLI). The surviving checker no longer compares a project leg, so the prose is correct and the test asserts the retired world. It passes on the parent commit and fails on mine. I did not edit it. It needs the test-writer to change it to the three surviving legs.

## Commit

`cb10e96d docs: describe the surviving installation coherence` (amended once, unpushed; the earlier `32983c2c` was replaced). Only the files below are staged. `docs/.cdad-state.json` was already dirty before I started and is not committed.

## Route C validation

- `intake --received received.txt`: rc=0, route C, the packet ID and execution ID match.
- `validate-request`: rc=0.
- `render` of the request is byte-identical to `PACKET.md`.
- `validate-packet`: rc=0.
- Contract sha256 `73440893…` matches the spec file on disk.

## Passages rewritten

- **`orientation.md`**
  - §3: removed the `republish-agents` row.
  - §4: the verdict table now has the three verdicts (COHERENT/0, DRIFT/1 incoherencia, UNKNOWN/3 ausencia). Added the three legs (agents, CLI, claude-code) and the conflict rule. Removed the "project leg resolution" paragraph. Rewrote the migration trigger as an observed present incoherence, keeping "read the guide and prepare a fresh assignment before dispatch".
  - §6: removed the `republish-agents` verb row.
- **`project-start.md` §10:** same three-verdict table and the same migration clause. Removed the manifest-based source_version reading and the parenthetical that assumed one installation.
- **`project-execution.md`**
  - §7 OpenCode bullet: `prepare` publishes permissions in `opencode.jsonc`, copies no agents, and retires intact manifest-owned copies only.
  - §10: retitled to withdraw only; removed the `republish-agents` command and its paragraph.
- **`runtime-adoption.md`:** rewrote the OpenCode provenance section with the surviving resolution order (env, then XDG, then HOME; the adopted root is not an OpenCode source). Removed the stderr contradiction warning, which the code no longer has.
- **`capabilities.md`:** removed `NO-PROJECT-AGENTS` from the verdict list.
- **`sources/roles/orchestrator.md`:** replaced the "DRIFT whose only divergent leg is project" bullet with a pointer to `orientation.md` §4, and removed "republishing its derived agents" from the cross-reference. This is my choice: the bullet is a pointer only and adds no instruction.
- **`install.sh`:** comment above `write_version_marker` only. `git diff` shows changes on `#` lines only.

## `make agents`

- Baseline before my edits: no diff.
- Run 1 after edits: only `agents/cdad-orchestrator.md` and `agents/claude-code/cdad-orchestrator.md` changed.
- Runs 2 and 4 (after the final fixes): no further diff, so idempotent.

## Remaining `republish` / retired hits and why they stay

- Spec paths named `…withdraw-and-republish…`: historical references.
- `install.sh:1144` `source_version`: the installation manifest, kept under D9.
- `project-execution.md:175` `.cdad-derived.json`: the migration description of retiring old copies.
- `layout-migration.md`: untouched, as the objective requires.
- `tests/fixtures/installed-agents/cdad-orchestrator.md` keeps historical repair text (per `review-001.md`). It is a test fixture, so I did not touch it.
- `cdad-version-check.py:107` docstring: I read it. It describes the installer layout and asserts no retired mechanism, so I left it. Flagging it because `review-001` called it stale.

## Verification and regression

- Guard tests (`test_005_003_t2`, `test_008_001`): 18 passed.
- `git diff --check`: clean.
- Regression: 111 test files found by grep for the touched prose terms. Results: 991 passed, 2 skipped, 3 failed.
  - `test_005_006_t6…test_hallazgo_b2…`: caused by my change (above).
  - `test_013_002_live_inventory.py`, two tests: "missing `tests/test_020_002_version_check.py`" from the inventory. These fail identically on the parent commit `dc249847`, so they are pre-existing.
- **Suite completa no realizada.** I ran the test files selected by grep, not the whole suite. The selection may miss tests that exercise generated output indirectly. This is the proportional regression the packet asks for, not a complete-suite claim.

## Next steps

- Widen the write scope, or hand off `README.md` and `docs/runtime-adopted-version.md`.
- Test-writer: adapt the B2 test to the three surviving legs.
- Test-writer: fix the stale `test_020_002_version_check.py` inventory entry (pre-existing).
