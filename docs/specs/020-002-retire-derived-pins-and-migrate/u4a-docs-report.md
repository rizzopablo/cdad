The docs task is done and committed in two commits on `main`: 688cfef2, then 631ddb9c. Route C validated. The named test and the two README readers pass, 17 of 17, both before and after the edits.

**Intake caveat.** I ran `intake` on a copy of the dispatch that I re-emitted through a heredoc, not on a native capture. Faithful capture of the received message is unverified, so this is not automated received-dispatch validation. What does hold: `validate-request` and `validate-packet` both returned rc=0 against the on-disk REQUEST.json and PACKET.md with the execution context bound. The identification fields match, and the spec's sha256 on disk is `73440893…`, as declared.

**What changed (only `README.md` and `docs/runtime-adopted-version.md`)**
- **README, "Recover without repeating effects":** removed the `republish-agents` sentence. Added a bullet on permissions, agents and version: `prepare` publishes permissions into `.opencode/opencode.jsonc` when there is a policy and installed agents; no derived copies are published; the agents leg resolves from `CDAD_OPENCODE_AGENTS_DIR` or the XDG/HOME agents directories; COHERENT 0, DRIFT 1 (all markers present), UNKNOWN 3; no project leg.
- **Adoption record, under "Versión vigente":** new marked block "Regla vigente (020-002)". It states the three legs, the verdicts, that absence and conflict are separate causes, that the CLI marker comes from the script's own tree, that Claude Code takes part only when detectable, that no `source_version` is read for the version, and that there is no project leg.
- **"Cómo se adopta" intro:** dropped "republicarlos mediante el flujo normal".
- **Step 3:** now says `prepare` publishes permissions, not derived `.md` copies, and that `.cdad-derived.json` is not a version source.
- All dated rows are unchanged. The "Agentes de proyecto" row still says to republish and check the project leg. The new current-rule block says those instructions no longer apply.

**Verification**
- `grep republish` on both files: 0 hits.
- `git diff --check`: clean.
- Tests: 17 passed, both before and after.
- Suite completa no realizada. The selection is the named test plus the two README readers. This does not cover the rest of the suite.

**Still open, outside this write scope**
- `review-001` lists seven files that still prescribe `republish-agents`: `orientation.md`, `project-execution.md`, `sources/roles/orchestrator.md` and four generated agents. Stale comments remain in `install.sh` and at `cdad-version-check.py:107`. These need their own dispatch.
- The 020-002 spec's §3 supersession record is not written. The packet reserves that for the orchestrator.
- The dated history lines that still say `source_version` (2026-10-10 verification and deploy) are kept as history. They are not current instructions.

**Concurrent changes.** At my first status check only `docs/.cdad-state.json` was modified. During the run, 13 more files under `docs/adr`, `docs/specs` and `docs/epics` became modified. I did not touch, inspect or stage them. Both commits list only the two files above.
