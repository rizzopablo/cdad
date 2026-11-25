The guard is green and the fix is committed as `90c28c70`. The proportional run still shows 26 failures, but the same 26 fail on the untouched HEAD, so they are not from this change.

**Intake:** Route C, validated. `intake` returned `route: C` with the packet id and execution id matching. `validate-request` and `validate-packet` both returned rc=0, and the spec sha256 matches `bf1998…89f6`.

**Root cause:** In `_commit_opencode_plan`, a failure between writing `.{name}.cdad-tmp` and `os.replace` left the staged file in the tree. This is the failure of `test_republish_agents_preserves_existing_derivation_guards[second-destination-directory]`: `.opencode/.opencode.jsonc.cdad-tmp` was left behind.

**Changes (one file, `skills/cdad-cycle/scripts/cdad_packet.py`):**
- `_commit_opencode_plan`: the staged write and rename are wrapped. On `OSError` the staged file is removed and the original error is re-raised, so the `prepare` rollback still catches it.
- `_restore_opencode`: removes the `.{name}.cdad-tmp` sibling of every restored path before restoring it.
- New helpers `_opencode_staged_path` and `_discard_staged`. `_discard_staged` unlinks only, never raises, and leaves a directory at that name alone.
- The same pattern in other paths, all fixed the same way:
  - `_restore_continuity_head`: cleans its `.restore` temp on failure.
  - `_write_impact_record`: cleans its `.tmp` on failure.
  - `_publish_owned_atomically`: registers the temp before writing it, so a write that fails partway is cleaned too.
  - `_publish_generation` extra temps: registered in `owned_files` before writing.
- Paths that already cleaned up on failure (`_atomic_write_bytes`, the dispatch/state commit, the `prepare` staging) were left as they were.

**Evidence:**
- `python3 -m py_compile skills/cdad-cycle/scripts/cdad_packet.py` → OK.
- `pytest tests/test_007_006_withdraw_and_republish.py tests/test_020_001_republish.py tests/test_020_001_prepare.py` → 68 passed, before the secondary edits.
- Proportional run of 94 test files that exercise the touched publish, republish, continuity, impact, withdraw and prepare paths, run after all edits: **995 passed, 26 failed, 3 skipped**. The target guard and the three named files are not among the failures.
- The 26 failing tests are in `test_005_009_t4_acceptance`, `test_006_005_u6fix5_write_ahead`, `test_007_004_termination_not_success`, `test_010_002_documentary_role_*`, and `test_020_001_delegation`. The messages point at derived agents not installed in the test home (`F1: no installed agent file…`). I ran the same 26 node IDs on a pristine `git archive HEAD` copy: **26 failed** with the same IDs. They predate this change. I did not dig into their root cause beyond that.
- `git diff -- tests` is empty.
- Full suite (257 files) was not run. The policy leaves that for the epic closure.

**Commit:** `90c28c70 fix: remove staged OpenCode temp files on failed publication`, touching only `skills/cdad-cycle/scripts/cdad_packet.py` (39 insertions, 10 deletions). I did not touch `docs/.cdad-state.json`, the untracked docs, or the outer `cdad` gitlink.

**Choices for you to confirm:**
- `_restore_opencode` removes any regular file named `.{name}.cdad-tmp` next to a restored path. That name is reserved for this tool, so a foreign file with that name would be deleted.
- Two extra publication sites beyond the one named in the objective were fixed, as the objective asked (`_restore_continuity_head` and `_write_impact_record`). Both changes are small; say if you want them reverted.
