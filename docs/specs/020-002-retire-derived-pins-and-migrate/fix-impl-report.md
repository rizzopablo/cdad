# Role report — review-fix (implementer, GREEN/review-fix)

**Result:** committed `63da771d` `fix: review findings on the installation coherence causes`. F2, F3, F4, F5 and the stale comment are fixed. No test was edited.

### Intake
- **Route C, manual validation.** I did not run automated `intake`, because I had no verbatim capture of the received message.
- `validate-request` rc=0 and `validate-packet` rc=0.
- `render` (full) compared to `PACKET.md` with `cmp`: IDENTICAL.
- `render --route C` matches the received identification field by field. I compared the fields visually; I did not `cmp` them.
- The spec's sha256 matches `73440893…ee68`.

### Modified files
- `skills/cdad-cycle/scripts/cdad-version-check.py`: 42 lines changed.
  - **F2:** removed the guessed `.cdad-execution` fallback. Without `cdad_layout.py`, the registry is not detected and is never guessed. Docstrings updated to state this.
  - **F5:** when only an agent file is unreadable, the agents leg reads `(unreadable agent file: <name>)`. The `(no version.txt found)` placeholder is kept only for a missing marker.
  - **Stale comment:** both references to `cdad_packet.py _installation_root` removed. Verified: `grep` rc=1.
- `skills/cdad-cycle/scripts/cdad_packet.py`: 45 lines changed.
  - **F3:** when the UNKNOWN evidence contains `conflict:` lines, the cause splits them into "absent" and "conflicting copies, named apart". The phrase "absence, not incoherence" appears only when there is no conflict. The `_version_verdict` docstring is updated.
  - **F4:** the DRIFT cause names the leg values as printed (new helper `_drift_named`) and no longer ends in "no named evidence".

### Commands and outputs
- **Baseline** (before edits): `tests/test_020_002_retirement.py tests/test_020_002_version_check.py tests/test_005_004_t3_version_check_cc.py tests/test_005_011_t3_view_action.py`: 19 passed, 1 failed (the F3 assertion, as the report said).
- **After the fix:** the same four files: **20 passed**.
- **Proportional regression:** the 18 files from the review (list below), **166 passed in 201.55 s**. Full suite not run: "suite completa no realizada" for this selection.
  - test_020_002_retirement, test_007_006_withdraw_and_republish, test_008_001_home_xdg_isolation, test_020_002_version_check, test_005_004_t3_version_check_cc, test_005_011_t3_view_action, test_020_001_prepare, test_020_001_source, test_020_001_renderer, test_005_005_t4_integration, test_020_001_parity, test_006_005_u3b_derived_temporary_permission, test_006_005_reviewfix, test_020_001_activation, test_020_001_delegation, test_install_ownership, test_005_004_t2_installer_claims, test_005_003_t2_examples_execute.
- **Checkout:** `cdad-version-check.py --project-root .` → `CLI: (no version.txt found)`, `missing: CLI (no readable version.txt at …)`, `verdict: UNKNOWN`, **rc=3**. Status cause: "absence, not incoherence: missing: CLI …", which is correct because there is no conflict.
- **`--install-root /tmp`** → `unrecognized arguments`, **rc=2**.
- **Probes** (scratch directory outside the product, removed afterwards):
  - F4 (markers differ, no conflict): `DRIFT`, cause ends with `leg versions as printed: agents b2b2b2b2, CLI a1a1a1a1`.
  - F5 (unreadable agent): `agents: (unreadable agent file: cdad-b.md)`, UNKNOWN rc=3.
  - F2 (checker copied alone, activation registry present): `claude-code: (not detected …)`. The registry is not read or guessed.
- **Lint and hygiene:** `ruff check --select F` on both files shows only the pre-existing F841 (`packet_status`). `git diff --check` clean.

### Notes
- Shell redirects to `/tmp` were denied, so ephemeral output went to workspace paths and was removed.
- `docs/.cdad-state.json` was already modified before I started and is not in the commit.
- Tests, docs, references and generated agents were not touched.
