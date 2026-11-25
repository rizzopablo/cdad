## Result: review F-1 fixed and committed, with 17 downstream test failures that need a decision

The delegation pre-check now accepts an agent only when its installed `<id>.md` exists in the resolved source. An owned `agents.<id>` entry alone is refused. The focal RED case is green. The refusal names the agent and says the owned entry does not replace the body. Nothing opens a session or falls back.

**Commits in `skills/cdad-cycle/scripts/cdad_delegate_opencode.py`:**
- `453ab5db` `fix: require installed agent body for OpenCode delegation (review F-1)`
- `1040b374` `docs: align delegation comments with the installed-body rule (review F-1)`

### Intake (manual, not automated)

- `validate-request`: rc=0; `validate-packet`: rc=0; `render --route C` matches; full render equals PACKET.md (trailing newline only).
- Automated intake was not run.

### Tests
- **Focal** `tests/test_020_001_delegation.py`: 4 passed, including `test_pc15_entry_without_installed_body_refuses`, which was RED.
- **Named regression set** (005-009 t2, 005-010 t2, 005-010 t4, 020-001 renderer/prepare/parity/source): 45 passed, 1 skipped (the PD-8 real-binary test, environment-gated).
- **Wider sweep** of the 27 test files that call the adapter: 189 passed, 2 skipped, **17 failed**.

### The 17 failures
All 17 pass at the parent commit `453ab5db~1` (temporary worktree, since removed), so they are consequences of this change.

- `test_005_010_t1_durable_signal.py::TestPd6WorkerI8FromDurableRow::test_pd6_worker_i8_session_and_model_from_durable_row`
- `test_006_003_rf_review_fixes.py`: O1, O4, O2 (×2)
- `test_006_003_u4_delegation_config.py`: PD-3b, PD-3c
- `test_006_003_u8_acceptance.py::TestPd3bPd5cAcceptanceDelegation::test_pd_3b_pd_5c_server_dispatch_uses_installed_config_and_no_leak`
- `test_006_005_reviewfix.py` and `test_006_005_reviewfix2.py`: B-3 external walk (1 each)
- `test_006_005_u6fix8_version_by_observation.py`: 3 tests
- `test_008_002_variant_controls.py::TestR2PlainTextVariantControls`: 4 tests

Cause: `U6Fix8Case` and similar fixtures redirect `HOME`/`XDG_CONFIG_HOME` to empty directories and rely on the owned entry alone. Under the amended PC-15 that is now refused; the diagnosis is `the agent 'cdad-test-writer' is not available: no cdad-test-writer.md in the agents source…`.

These need an owner decision: the fixtures should install the agent body into the redirected source.

### Items for the orchestrator
- **Spec contradiction:** `spec.md` §2 "Delegation (D10)" lines 84–88 still said the adapter accepts an entry *or* a body; the amended PC-15 row says the entry alone is never accepted. `docs/` is outside the implementer's write scope.
- **Commit prefixes:** `fix:`/`docs:` were used for a review fix; the role contract names `feat:`/`refactor:`.

**Not run:** the full suite.
