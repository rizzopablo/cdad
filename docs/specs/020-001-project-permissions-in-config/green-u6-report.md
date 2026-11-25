## 020-001 U6: implemented and committed, but the focal file is not fully green

**Commit:** `c6018406` (`feat: accept the packet agent by owned entry or installed source (020-001 U6)`), touching only `skills/cdad-cycle/scripts/cdad_delegate_opencode.py`. The pre-existing uncommitted `docs/.cdad-state.json` and untracked `docs/epics/`, `docs/evidence/` were left out.

**Intake:** Route C. `cdad_packet.py intake --project-root <product-root> --received -` (stdin, the dispatch text as received) returned rc=0, `"validation": "structural-dispatch"`, `"route": "C"`.

### Change
The pre-dispatch check now accepts the packet agent when either holds:
- **(a)** `.opencode/opencode.jsonc` has an object at `agents.<agent>`.
- **(b)** `<agent>.md` exists in any directory returned by `cdad_packet._opencode_agents_sources(project_root)`. This is the same resolution `prepare` uses: `CDAD_OPENCODE_AGENTS_DIR`, else the XDG+HOME union.

Otherwise it refuses before dispatch, names the agent, and never falls back to a generic agent. `.opencode/agents/` is no longer a precondition. The now-unused `DERIVED_AGENTS_RELPATH` constant was replaced by `OPENCODE_CONFIG_RELPATH`. A grep of `skills scripts tests` shows no other importers.

**Interpretation:** "owned" means a literal `agents.<id>` object in the config, per spec §D10. I did not cross-check the render record. An unparseable config is treated as "not owned" and falls through to (b).

### Focal file: `tests/test_020_001_delegation.py`
| Test | Result |
|---|---|
| `test_pc15_installed_agent_dispatches_without_copies` | ok (was FAIL) |
| `test_pc15_owned_entry_dispatches_without_copies` | **FAIL in setUp** (test-harness defect, below) |
| `test_pc15_neither_exists_refuses_named` (control) | **FAIL now**; it passed before my change |

The control turned red because of the same harness defect. The test's config reset never runs, so the owned entry from prepare survives and is correctly accepted.

**Harness defect (not in my write scope; not edited):** `tests/_020_001_support.py`, `config_path` / `record_path` do `getattr(project, "root", project)`. When given a `pathlib.Path`, `.root` is `"/"`, so `load_config(self.root)` looks at `/.opencode/opencode.jsonc`.

**Diagnostic only:** `/tmp/cdad-020-001-verify/run_patched.py` runs the unedited test module with a corrected resolver. All 3 tests pass. This is not the suite result. The 020-001 focal file needs the helper fixed (or the owner's call on the test) before it can be green.

### Regressions
- **Required, 4 files:** `test_020_001_prepare`, `_parity`, `_source`, `_renderer`: **30 tests, OK**. Command: `cd tests && PYTHONPATH=<root>:<root>/tests python3 -m unittest -v test_020_001_prepare test_020_001_parity test_020_001_source test_020_001_renderer`. The `PYTHONPATH` is needed because `_020_001_support` imports `tests.product_staging`.
- **`test_005_009_t2_opencode_adapter`:** 11 subtests failed before. After: the PD-5/PD-6/PD-7 failures now pass, and nothing new fails.
- **`test_005_010_*` (6 modules, 29 tests):** I ran the same selection on `HEAD~1` in a temporary worktree (since removed). Before: 26 failing. After: 19 failing. Seven subtests moved to ok (PD-4 ×3, PD-5 ×4). The after-change failures are a strict subset of the before-change failures, so none are new. The remaining 19 fail before and after; I did not triage their causes.

### Contract conflict to report
- `test_005_009…test_pd4_unpublished_derived_fails_closed_before_dispatch` and `test_005_010…test_pd3_unpublished_derived_fails_closed_before_dispatch` assert the copy precondition that D10 retires. They fail before and after, and should be superseded.

### Not done
- The full suite was not run. This is mid-feature, so the focal tests plus the proportional selection above is what the policy calls for.
- `tests/validate-consistency.sh` was not run.
