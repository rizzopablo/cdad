# review.md — 020-001 project-permissions-in-config (stage 4, reviewer)

**The feature mostly holds against its contract, but I found one blocking defect: the delegation adapter can send work to a CDAD agent that has no installed body.** With no installed agents, `prepare` exits 0 and leaves the old permission entries in place, and the adapter then accepts those entries. I reproduced the `prepare` half; the adapter half comes from the code and from a test that expects it. The parity claim (all roles get the same permissions as before, apart from the declared exception) is supported by the tests and by a live runtime capture I took. I did not get a full-suite result: my run timed out.

- **Packet:** `020-001-project-permissions-in-config-reviewer-review-002`, route C.
- **Intake:** `cdad_packet.py intake --project-root . --received -` returned `route: C` with rc=0. `validate-request` returned rc=0. `render` matched `PACKET.md` byte for byte (`cmp`). The spec's sha256 is `bf199891…89f6`, which matches.
- **Intake limit:** I fed the identification block to `intake` on stdin by retyping it, not from a captured copy of the message.
- **Diff reviewed:** `06e8d770..HEAD`, where HEAD is `1bf16233`.
- **Round and ceiling:** the packet declares neither. `review-001` was withdrawn before any review, so this is the first result review. Spec §4 sets the results ceiling at 3, and the 007-006 family already used 3 of 3 (adjudication §U5b). I can't authorize another round; the orchestrator rules on it.

## Findings

### F-1 — The adapter accepts a config entry whose agent is not installed (PC-15, PC-8/F7, D10)
**Critical · Verdict: BLOCKING · Bucket: h**

- **Evidence:**
  - `cdad_delegate_opencode.py:446-458`: `_owned_entry_present` accepts any `agents.<id>` dict in the config. It checks neither the render record nor whether the agent is installed.
  - `cdad_packet.py` `_build_opencode_plan`: the `sources is None → return None` branch runs before the request-agent F1 check. So with no installed source and no old copies, `prepare` warns (R9), exits 0, and leaves the existing owned entries untouched.
  - The probe (`docs/evidence/project-agents-from-system/probe-2026-11-21.md`, "Missing id failure mode") shows what the runtime builds from such an entry: a primary agent with no system prompt and the global `* * allow` rules.
  - `tests/test_020_001_delegation.py:66-70` fixes this case as a pass: it uses an empty agents source and a fake runtime, which can't show that the agent has no body.
- **My repro** (scratch directory `/tmp/rev020/r2`, the suite's own harness):
  1. `prepare` with the fixture source.
  2. `prepare` again with `CDAD_OPENCODE_AGENTS_DIR` set to an empty directory and an empty HOME.
  3. Result: rc 0, the R9 warning, config bytes unchanged, and the 5 entries `cdad-implementer`, `-odoo`, `cdad-orchestrator`, `cdad-test-writer`, `-odoo` still present.
- **Consequence:** in that state the adapter's branch (a) accepts the packet agent. The runtime then runs a generic, allow-all primary agent under the CDAD name, and the identity check (`session_v2.agent == <id>`) passes on the name alone. This breaks PC-15's "never falls back to a generic agent", and it is the very outcome F1 exists to prevent.
  - Realistic triggers: the global agents were uninstalled or moved, or the dispatch runs with a different HOME or XDG than the last good `prepare`.
- **Contract defect:** D10 literally says "either". By §2's definition, an owned id is one *present in the installation*, which would make (a) imply (b). The text contradicts itself, and the owner decides which reading stands.
- **Closure (either one):**
  - the adapter requires `<id>.md` in the resolved source, so (a) alone is not enough;
  - or the F7/R9 branch refuses, or removes, recorded owned entries when no source exists.
  - In both cases `test_020_001_delegation.py:66` must expect `blocked` when the source is empty.

### F-2 — The contextual PC-4 evidence from the declared owner is missing (promise B)
**Required · Verdict: OPTIONAL · Bucket: h**

- **Evidence:**
  - The plan's U3 check requires a `debug agents` capture plus one real denied read, with the implementer as owner and the reviewer checking it.
  - No such capture exists in `docs/specs/020-001-*`, `.cdad-execution/evidence/020-001/` or the implementer inbox reports.
- **What I captured myself:**
  - I ran `opencode debug agents` (v2.3.0, no `--standalone`, real HOME) in a project prepared with the fixture source, and compared it against an empty directory.
  - For all 5 entry roles: every key other than `permissions` is identical (system, description, mode, model). The original rules are an unchanged prefix, and the block is the last part of the array (`block_last True`, `prefix_is_base True`).
  - This structurally closes the "config = frontmatter merge" question.
  - Side note: `--standalone` does not load the global agents at all here. It listed only the built-in agents.
- **Still open:** the real denied read, and whether the test evaluator's `*`/`**` matching equals the runtime's. See Abstentions.
- **Closure:** attach the denied-read capture, or the owner records a waiver.

### F-3 — Stale entries survive when the installed source disappears (PC-8/F7, residual risk)
**Required · Verdict: OPTIONAL · Bucket: h**

- This is the same mechanism as F-1, seen from `prepare`'s side. The F7 no-copies branch writes nothing, so permission entries for agents that no longer exist stay in `opencode.jsonc`.
- The spec allows this as written. If F-1 is closed through the adapter, this remains only as debt.

### F-4 — Named-cause checks in the 007-006 guard cases are weak (gaming item b)
**Minor/Nit · Verdict: OPTIONAL · Bucket: h**

- `tests/test_007_006_withdraw_and_republish.py:741-758` accepts the regexes `opencode|config|director|exist` as the "named cause". Almost any message about this file matches.
- The promise is still carried by the refusal itself plus the check that nothing was partly written.
- **Closure:** match the specific cause, for example the path plus `IsADirectory` or `Permission`.

### F-5 — The spec describes the matching more weakly than the code does (§2 / PC-8 limit)
**Nit · Verdict: OPTIONAL · Bucket: h**

- The PC-8 limit says F6 compares the declaration *text*, so a symlink is missed. `_refuse_adopted_agents_declaration` actually uses `realpath`, which does catch symlinks.
- Spec §2 says duplicates are removed by "expanded absolute path". The code and the 008-001 amendment use the resolved path (`realpath`).
- In both cases the code is safer than the text says; only the text needs fixing.

### F-6 — F1 and F4 overlap for an agent that was recorded and then uninstalled (§2)
**FYI · Verdict: OPTIONAL · Bucket: h**

- The code drops such an id from F1 (`agent_id not in recorded`) and lets F4 remove the intact entry silently. This is safe, but the spec's F1 text ("any id that would be declared") says it should refuse.
- **Closure:** a note in the spec.

### F-7 — Small U5c fixes outside the feature's own paths (scope item c)
**FYI · Verdict: OPTIONAL · Bucket: h**

- `_publish_owned_atomically` (no longer used by republish), `_restore_continuity_head` and `_write_impact_record` were hardened the same way as the feature's own write path.
- They are small, were disclosed in `green-u5c-report.md`, and only narrow behaviour.

## Status of each named postcondition

| PC | Status | Basis |
|---|---|---|
| PC-1 | holds | Renderer writes only `permissions`; the record has no version or model; the live capture confirms it |
| PC-2 | holds | Prepare writes no copies or manifest (`test_pc1_pc2`); the tree-wide check now looks for `cdad-*.md` |
| PC-4 | executable part holds; contextual part partly closed by me (F-2) | `test_pc4_*` asserts the exact difference set equals PC-7, with leading rules on both sides |
| PC-8 | holds as written; F7 gap in F-1/F-3 | Tests for F1–F7 name the cause; every refusal is computed before the transaction |
| PC-10 | holds | `render` returns None for identical bytes; `write_changed` skips the write; mtime is tested |
| PC-12 | holds | Retirement and rollback go through `_restore_opencode` |
| PC-13 | holds | Old whole-file record accepted when it still matches; pruning keeps a file that carries entries |
| PC-14 | holds | Republish uses the same plan, called with `{}` |
| PC-15 | **fails in substance** (F-1) | |
| PC-16 | holds | `test_pc16_activated_isolated_root_uses_global` |

On the other review targets:
- **Gaming checks:**
  - U5c temp-file fix: real cause, targeted fix.
  - U7c fixture seeding: seeds byte copies of the frozen fixtures. The PD-14 refusal is set up honestly: it removes the entry and the installed variant before dispatching.
  - U7b1 collection fix: only constants carried over, unused imports dropped, nothing weakened.
- **Documents vs shipped code:** the ADR-017, 008-001 and runtime-adoption amendments match the shipped XDG+HOME union and D17. Under D17, Claude Code is untouched.

## Commands and evidence

- **Focal tests:** `python3 -m pytest -q tests/test_020_001_*.py` → 49 passed (65.8s).
- **Full suite: not completed.**
  - Command: `timeout 3000 python3 -m pytest -q -n 6 -p no:cacheprovider tests` → rc=124 (timeout) at about 85%, with about 31 `F` marks.
  - I did not attribute them. Re-running the at-risk modules with `-n 6` gave 2 failures in `test_006_005_u6fix5_write_ahead.py`, and that module run alone passes (11 passed). The failures under `-n 6` look like parallel-run interference, but I have not proven that.
  - The orchestrator must arrange a full serial run before closing the feature.
- **Live check:** `opencode debug agents` in `/tmp/rev020/proj/project` and in `/tmp/rev020/empty`, compared with a Python script (results under F-2).
- **Modified files:** none in the product. `git status --short` shows the same state as at session start: `M docs/.cdad-state.json` and two untracked paths under `docs/`.
- **Side effects outside the repo:** the scratch directory `/tmp/rev020`, and OpenCode's own runtime state from the `debug` calls.
- **Commit:** HEAD `1bf16233` (reviewed, nothing committed).

## Abstentions

- **Behavioural match of `*`/`**` over nested paths** between the test evaluator and the runtime: there is no real denied-read capture, so I can't judge it.
- **Whether the ~31 failures under `-n 6` are regressions:** the run timed out and `-q` gave no test names.
- **The full set of D13 rework files:** I did not read every reworked older test. I sampled `test_007_006` and the three named fixes.
