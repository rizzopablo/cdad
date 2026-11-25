The F5 and F6 review-fix is done and committed as `02cc180` ("docs: state the DRIFT precondition and the three verdicts"). Only the two named reference files changed.

**Intake.** I did not run `intake` on the dispatch as received. I had no file or stdin copy of it, and retyping it would be a substitute. Instead I ran the manual route C checks:
- `validate-request` and `validate-packet` on the on-disk `REQUEST.json` and `PACKET.md`: both rc 0.
- `PACKET.md` is byte-identical to the full canonical render.
- The identification block matches `render --route C` field by field.

I used the repository CLI at `skills/cdad-cycle/scripts/cdad_packet.py`, as the dispatch note asked, not the installed copy.

**Changes** (from `git show 02cc180`):
- `skills/cdad-cycle/references/project-start.md:246` (F5): "changing the four verdicts or their exit codes" → "changing the three verdicts or their exit codes".
- `skills/cdad-cycle/references/project-start.md:217` (F6), DRIFT row. Before: `**incoherencia**: the versions differ, or the same agent id has different content in two sources`. After: `**incoherencia**: with all contributing markers present, the versions differ, or the same agent id has different content in two sources. Conflict lines stay visible under \`UNKNOWN\`: a missing marker yields \`UNKNOWN\` even when a same-id conflict exists`.
- `skills/cdad-cycle/references/orientation.md:145` (F6), the same DRIFT row change.

**Code check.** In `cdad-version-check.py`, the conflict lines print at line 298, before the verdict. The `UNKNOWN` return at line 345 fires on missing markers, before the `DRIFT` branch at line 352. So the new wording matches the code.

**Verification (exit codes captured with `pipefail` and direct `$?`):**
- `make agents`: rc 0, and `git status` showed no change beyond the two files.
- `git diff --check`: clean.
- `pytest tests/test_005_003_t2_examples_execute.py tests/test_005_006_t6_owner_reviewfix.py`: rc 0, 15 passed.

**Test policy.** This was a review-fix during the cycle. I ran the two focal tests only. The complete suite was not run (suite completa no realizada).

**Staging and history.** I staged only the two files and did not touch `docs/.cdad-state.json` or `.opencode/`. After my commit, another actor committed `73cb8ba` ("docs(020-002): U4b supersession record") on top of `02cc180`. That is not my change. It adds the untracked `docs/specs/020-002-retire-derived-pins-and-migrate/u4b-supersession-record.md`, which was not mine to stage. My commit is intact in the history.
