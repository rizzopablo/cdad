U5a is implemented and committed as `11ca2736`. The focal tests pass, but three 007-006 tests that passed before now fail, and they assert the manifest and copy behavior that 020-001 D4 retires. Those need an orchestrator decision.

**Intake:** The dispatch is Route C. I ran the installed `intake` on the received text, and it passed structurally. I passed the text by stdin from my copy of the dispatch, so this does not prove its origin. `validate-request` and `validate-packet` both exited 0.

**Change:** `republish-agents` in `skills/cdad-cycle/scripts/cdad_packet.py` now uses the same plan as `prepare`: `_build_opencode_plan` and `_commit_opencode_plan`. It writes the `agents.<id>.permissions` block in `.opencode/opencode.jsonc` and its render record. It writes no `cdad-*.md` copies and no manifest. Files whose bytes already match are not rewritten, and it refuses with the same F1-F7 checks as prepare. I also updated the docstring and the argparse help text.

**Test results** (`python3 -m pytest`, run from the repo root):

| Set | Before | After |
|---|---|---|
| `test_020_001_republish.py` (focal) | 2 failed, 1 passed | 3 passed |
| `test_020_001_prepare`, `parity`, `source`, `renderer` | passing | 33 passed (with focal) |
| `test_020_001_delegation.py` | 2 failed | 2 failed (unchanged, not in my scope) |
| `test_007_006_withdraw_and_republish.py` | 6 failed | 9 failed |

**Conflicts for the orchestrator** (I did not edit tests or restore the manifest):
- `test_republish_agents_preserves_existing_derivation_guards[manifest-write-failure]` expects republish to refuse when the manifest destination is blocked. D4 says republish writes no manifest, so the guard has nothing to protect.
- `test_prepared_begin_and_project_drift_recovery_both_orders[republish-then-withdraw]` and `[withdraw-then-republish]` expect the version verdict to be `COHERENT` after republish. That verdict reads the derived copies and manifest, which D4 removes, so it now reports `NO-PROJECT-AGENTS`.

Both need a decision on whether the 007-006 tests should be updated to the D4 behavior. The two `test_020_001_delegation` failures existed before my change.

**Not run:** The full suite. Under the stage-3 policy, this is the focal and proportional regression for this feature.
