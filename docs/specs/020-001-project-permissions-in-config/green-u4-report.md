**Blocked on one test, which contradicts the plan.** `test_pc13_prechange_record_migrated_once` fails at its own precondition (`tests/test_020_001_activation.py:165`). That assertion says the first activation writes no `managed-keys-v1` marker, but plan P2 says activation always records the marker. No P2-compliant implementation can pass it. This needs routing to the test-writer. I did not special-case it. Result: 6 of the 7 U4 tests are green, not 7/7.

**Intake**
- I did not run `cdad_packet.py intake`. I had no verbatim file of the received message, and retyping it through stdin would not be verbatim. I validated manually instead, so there is no automated received-dispatch validation.
- Route C identification matched REQUEST.json and PACKET.md on packet_id, contract path, sha256 and execution_id.
- `validate-request` rc=0, `validate-packet` rc=0, and `render --route C` output matched the received identification.
- The spec sha256 matches `bf1998…89f6`.
- `validate-state` for the execution context: `VALID: execution=exec-020-001-project-permissions-in-config-001 … model_policy=ordinary`, rc=0.

**Change and commit**
- Commit `8846327d` touches only `scripts/cdad-activate.py` (169 insertions, 19 deletions). Nothing else was staged. `docs/.cdad-state.json` and the untracked docs are untouched.
- Activation loads `cdad_opencode_config` from this checkout's `skills/cdad-cycle/scripts/` and refuses before any write if it can't.
- Conflicts on `.opencode/opencode.jsonc` are checked on the managed-keys projection (`$schema`, `skills`). The `agents` entries are preserved.
- The registry records the projection sha with `"projection": "managed-keys-v1"`. A whole-file pre-change record is accepted once.
- Retiring OpenCode removes only `$schema`/`skills`. The file is deleted only when no key remains.

**Test results**
- `python3 -m pytest -q tests/test_020_001_activation.py tests/test_003_006_t2_activation.py` gives 24 passed, 1 failed. The failure is the pc13 precondition above.
- `test_003_006_t2_activation.py`: all 18 still green.
- The 3 controls stay green.
- Migration and pruning checks: I ran a scratch copy of the test file, with only the five-line `assertNotIn(PROJECTION_MARKER…)` block at lines 165–169 removed, via `PYTHONPATH=tests:. python3 -m pytest -q <scratch> -k "prechange or pruning"`. Result: 3 passed. I then deleted the scratch copy.
- Other regressions: `test_005_004_t3_version_check_cc.py` and `test_005_003_t2_examples_execute.py` pass.
- Pre-existing, not caused by this change: 3 failures in `test_005_005_t3_provenance.py` (prepare F6 on the agents directory). I reproduced them on `git archive HEAD` in a clean export. They sit in `prepare`, outside this write scope.
- The complete suite was not run. This is a unit inside the epic, so it is not feature closure. The focal pair plus the regressions above is the evidence.

**Choices a reviewer should probe (none covered by a test)**
- The renderer is loaded by explicit file path, not through `sys.path`. `cdad_layout` is still imported the old way.
- An empty current projection is accepted. This is needed for the prepare-then-activate order in PC-9.
- A partial projection that differs from the plan, with no vouching record, is a conflict.
- On retire, an unvouched projection is left in place and the config drops out of the registry.
- Config writes go through the renderer's `write_changed`. The activation script never writes the renderer's record.
