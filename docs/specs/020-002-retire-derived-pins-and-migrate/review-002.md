# review.md — 020-002, reviewer-review-002 (U4a, U4b, U5)

## Intake

I validated the route C dispatch by hand. I did not run `intake` on the received message: I have no faithful file copy of it, so I make no claim of automated received-dispatch validation. What I ran against `/home/<user>/<workspace>/projects/cdad/cdad`, using the packet CLI the dispatch names:
- `validate-request` returned rc=0.
- `validate-packet` returned rc=0.
- `render` of REQUEST.json is byte-identical to PACKET.md (`cmp` reported them equal).
- `render --route C` gives the same identification block I received: same packet_id, execution_id, contract path and sha256 `73440893…`, request path and packet path.
- `sha256sum` of the spec on disk is `73440893…`.
- The execution context is v2 (`schema_version: 2`).

**Revisions reviewed:**
- U4a: `ee207957..631ddb9c`.
- U4b: `631ddb9c..0a0ea634`.
- U5 record: as committed in `c6d6a2ec`. That commit landed during my review; I checked it is byte-identical to the file I read.

## Can they be accepted?

- **U4a: yes, with no blocking finding.** No operative surface still sends a reader to republish agents, fix a project pin or manifest, or diagnose a project-leg drift. The checker's three legs and three verdicts are described the way the code implements them. The layout-migration trigger is a present, observed incoherence with named causes, and `UNKNOWN` is expressly not proof of a changed layout. `layout-migration.md` was not touched, so the legacy-layout write refusals are intact. The installer comment is correct. The generated agents come from their sources. Two minor findings remain (F5, F6).
- **U4b: not yet.** The scope is right and every touched document shows additions only (0 deleted lines in all 13 files). But two notes state current behaviour wrongly (F2, F3). Both are cheap to fix.
- **U5, migration half: yes.** I checked it against the tree itself (details under PC-13 below).
- **U5, idempotency half: not established.** The record claims it passed, but the command it used cannot write the config at all (F1). This half must be recorded as pending.

## Findings

### F1 — The idempotency "pass" rests on a command that never runs the renderer
- **Severity:** blocker (on the claim, not on the migration). **Verdict:** BLOCKING. **Bucket:** h.
- **Where:** `u5-migration-record.md` §"Idempotency — observed by the next ordinary prepare"; `.cdad-execution/work/020-002-u5-idempotency.json`.
- **What the record says:** idempotency was observed by `prepare --record-dispatch … --attempt-id attempt-074`, called "the next ordinary approved prepare".
- **What the code shows (`cdad_packet.py`):**
  - The config and the render record are written only through `_build_opencode_plan` (line 5393). Its one caller is `_publish_generation` (6664).
  - `_publish_generation` is called only from `_replace_packet` (4229) and the ordinary `prepare` (7185).
  - `_record_dispatch` (lines 4629–4814) contains none of these calls. In `main`, it returns before `prepare()` runs (11356–11358).
  - The `_reject_mode_mix` docstring (10637) names `--record-dispatch` as its own mode, separate from "ordinary".
- **Consequence:** unchanged bytes and mtimes after that command were certain whatever the renderer would do. The observation cannot detect a non-idempotent render, so PC-13's second half is not shown.
- **Done when:**
  - The record marks idempotency as **pending** for the next plain `prepare`.
  - When that prepare happens, the record compares, before and after:
    - sha256 and `mtime_ns` of `.opencode/opencode.jsonc` and `.cdad-execution/opencode-agents.json`. The current "before" values are intact: both `1795369976401414670`, sha `3306d458…` and `3888d8c3…`;
    - the execution id and the accepted policy sha256;
    - the `path_policy` and `temporary_roots` values **and** digests from that execution's snapshot (`digests-2.json` records digests only, no values);
    - the installed agents source. A deployment would change the render inputs without changing any policy digest.

### F2 — The 005-011 note keeps a promise the code says it does not keep
- **Severity:** major. **Verdict:** BLOCKING for U4b. **Bucket:** h.
- **Where:** `docs/specs/005-011-common-entry/spec.md`, the 020-002 amendment.
- **What it says:** "La promesa de (c) se conserva y es lo que la vista hace hoy: ante `DRIFT` nombra la pata que diverge y **qué lo resuelve**…"
- **What the code says:** the status docstring, just before `cdad_packet.py:9423`, reads "No repair is offered: the check does not know one". The ADR-027 note agrees: "ya no tiene resolución ofrecida". The note also contradicts itself a few words later ("sin prometer una reparación que no existe").
- **Consequence:** someone reading the closed contract expects the view to name a fix, and it never does.
- **Done when:** the note says the view names the divergent leg and its cause, and that the "qué lo resuelve" part of (c) is superseded. The diff against `ee207957` still shows additions only.

### F3 — The 005-005 and ADR-020 notes overstate what the installation marker proves
- **Severity:** major. **Verdict:** BLOCKING for U4b. **Bucket:** h.
- **Where:**
  - `docs/specs/005-005-adoption-coherence/spec.md` amendment: the marker "is what the CLI leg reads — `version.txt` … **and `source_version` in the installation manifest**", and "the promise that the **loaded** version is verifiable from the artifact is therefore kept".
  - `docs/adr/ADR-020-…md` amendment: "Un lector debe buscar la **versión cargada** en el artefacto de la instalación…"
- **What the checker does:** `cdad-version-check.py` reads only `version.txt`, for the agents and CLI legs as well as Claude Code. `grep manifest|source_version` finds nothing in it.
- **What the spec says:** §2 B and §4 state that markers do not attest what a loaded session holds. The U4a installer comment was corrected to say exactly that ("does not attest what a running session loaded").
- **Consequence:** two current amendments say the opposite of the limit this feature declares, which is the overclaim PC-12 removed from the installer.
- **Done when:** both notes say the checker reads `version.txt` markers, that `source_version` stays installer metadata (D9), and that neither one attests the loaded-session version. Additions only.

### F4 — The 005-004 note calls an unchanged rule "superseded"
- **Severity:** nit. **Verdict:** OPTIONAL. **Bucket:** m.
- **Where:** `docs/specs/005-004-claude-code-roles/spec.md` amendment, clause (b).
- **What it says:** "registro de activación cuando existe y, si no, … global" is listed as superseded. Original PD-3, at line 59 of the same spec, already says that.
- **Consequence:** a reader may look for a change that does not exist, against D17 and PC-5's statement that Claude Code resolution "remains".
- **Done when:** (b) is worded as a confirmation, not a supersession.

### F5 — `project-start.md` still says "four verdicts"
- **Severity:** minor. **Verdict:** OPTIONAL. **Bucket:** h.
- **Where:** `skills/cdad-cycle/references/project-start.md:246`: "(without changing the four verdicts or their exit codes)".
- **Why minor:** the three-verdict table just above governs. This is the only literal miss against (A).
- **Done when:** the line says "three", and `make agents` and `git diff --check` stay clean.

### F6 — The operative guides leave out when DRIFT applies
- **Severity:** minor. **Verdict:** OPTIONAL. **Bucket:** h.
- **Where:** `orientation.md` §4 and `project-start.md` §10, the DRIFT rows.
- **What the code does:** at `cdad-version-check.py:340-345`, a missing marker makes the verdict `UNKNOWN` even when a conflict exists. The conflict line is still printed.
- **What the docs say:** commit `631ddb9c` added that precondition to the README and the adoption record only. The guides the orchestrator actually reads describe DRIFT as "versions differ, or the same agent id has different content" without it.
- **Consequence:** in an unmarked checkout, a reader who expects DRIFT for a conflict gets UNKNOWN.
- **Done when:** both rows carry "all markers present" and say that conflict lines stay visible under UNKNOWN.

### F7 — U5 evidence: the raw file contradicts the summary, and the command is elided
- **Severity:** minor. **Verdict:** OPTIONAL. **Bucket:** h.
- **Where:**
  - `.cdad-execution/work/020-002-u5-after-1.json` has `"agents_in_config": null` and `"record_ownership_field": []`. The record says 11 entries and eleven ids, and the tree confirms 11 (see below).
  - The U5 record shows the prepare command as `--objective … --input …`, but the packet requires "exact commands".
- **Done when:** the raw file is corrected or annotated, and the exact argv, or a pointer to it, is recorded.

### F8 — The B2 guard's scan for manual comparison is narrower than before
- **Severity:** minor. **Verdict:** OPTIONAL (deferred-hardening). **Bucket:** m.
- **Where:** `tests/test_005_006_t6_owner_reviewfix.py`, part (3) of `test_hallazgo_b2…`, commit `f1ee45d4`.
- **What changed:** the manual-comparison check now looks only within ±15 lines of a backticked `cdad-version-check.py` command. Before, it scanned the whole file. Uniqueness now counts only forms that name that script.
- **Consequence:** an instruction to compare versions by hand elsewhere in `project-start.md` would no longer fail the test. The report's "conserva la detección de comparación manual" holds only inside that window.
- **Why OPTIONAL:** the consequence is narrow, because the version section is where the original finding lived.
- **Note for the orchestrator:** if you apply spec §3's "unsupported weakening blocks" to this file (which is outside that list), this becomes BLOCKING.
- **Done when:** the scan covers the whole file again, or the narrowing is recorded with its reason under an AUDIT disposition.

## Per-item results

**(A) PC-11 surfaces:**
- `orientation.md`: the republish rows are gone in §3 and §6, and §4 is rewritten.
- `project-start.md` §10: rewritten; F5 remains.
- `project-execution.md` §7 and §10: describe permissions in `opencode.jsonc`, retirement of intact manifest-owned copies only, and withdraw alone.
- `runtime-adoption.md`: the resolution order matches PC-3, the adopted root is not an OpenCode source, and the stderr warning is gone.
- `capabilities.md`: three verdicts.
- `sources/roles/orchestrator.md`: now a pointer only.
- README and the adoption record: the remaining history is marked by the "Regla vigente (020-002)" block. Removed lines were current-tense instructions only; no dated row or hash was removed.
- Grep for `republish|NO-PROJECT|source_version|project leg` on the operative surfaces: only spec paths, the migration description and installer metadata remain.

**(B) PC-12:**
- The `install.sh` diff touches comment lines only, and the new rationale is right.
- I ran `make agents`. `git status --short` was identical before and after (clean), so the generated agents equal their sources and the run is idempotent. The `cp` updated the mtimes of the tracked agent files, but their bytes are unchanged, so nothing needed restoring.

**(C) U4b, note by note:**
- 007-006, 008-001, 005-003, 003-006, 006-005, 020-001 §7, ADR-017, ADR-027 and the epic plan: faithful and bounded.
- 006-005: the five-agent deny it claims is confirmed by the published config in this checkout.
- Epic plan: its claim "020-001 (PC-2)" is confirmed by 020-001 spec line 94.
- 005-011: F2. 005-005 and ADR-020: F3. 005-004: F4.
- `git diff --numstat`: 0 deletions in all 13 files.

**(D) PC-13, migration half, checked against the tree:**
- `.opencode/agents/` is absent, and `.opencode/` holds only `opencode.jsonc` (sha `3306d458…`).
- The config has 11 `cdad-*` entries, each keyed only by `permissions`. It has no `model`, version or `source_dir` key.
- The edit deny on `.opencode/agents/**` is present for test-writer, test-writer-odoo, implementer, implementer-odoo and orchestrator.
- The render record (sha `3888d8c3…`) is hash-only: `{"entries": {11 ids: digest}, "schema": 1}`.
- I recomputed from the execution snapshot: policy sha `bfcab391…`, `path_policy` `a0f552b9…` (equal to the execution's `path_policy`), `temporary_roots` `[]` → `4f53cda1…`. These match `digests-1` and `digests-2`.
- The before-snapshot shows 11 of 11 copies intact.
- **Limit:** there was nothing foreign and no Claude Code artifact to preserve, so preservation holds only vacuously here and rests on the tests.

**(D) PC-13, idempotency half:** not observed (F1). What to compare at the next plain prepare is listed under F1.

## Commands run and their output

- `python3 -m pytest -q tests/test_005_003_t2_examples_execute.py tests/test_006_005_u3b_derived_temporary_permission.py tests/test_005_006_t6_owner_reviewfix.py tests/test_006_005_reviewfix.py` → `26 passed`.
- `git diff --check ee207957 HEAD` → clean.
- `make validate` → **FAIL**: 182 pass, 1 fail (F011, `validate-subagents.sh`: `install.sh --check` reports drift between this checkout and the HOME installation). It is pre-existing: it fails the same way at `ee207957`, and the cause is the undeployed changes, which deployment is out of scope to fix. An earlier "rc=0" in my log was the exit status of `tail`, not of `make`.
- **Suite completa no realizada**: I ran only the selection above.

## Modified files and disclosure

- No tracked files were modified, and nothing was committed by me.
- **Disclosure:** to establish that F011 was pre-existing I ran `git checkout -q ee207957` and then `git checkout -q main`. Before and after: HEAD at main, `git status --short` empty. `ee207957` tracks nothing under `.opencode/`, and both artifacts kept `mtime_ns 1795369976401414670`. That was a working-tree mutation, even though it was reverted.
- I wrote temporary files outside the repository: `/tmp/r2full.md`, `/tmp/rv-before.txt`, `/tmp/rv-after.txt`.

## Abstentions

- **Round and ceiling:** the packet states neither. F1, F2 and F3 would open a correction round. F4 to F8 are for your decision.
- **Which CLI ran the migration prepare:** I accept the record's statement that it was the repository copy. The tree's state is consistent with that, but I did not observe the run itself.
- **The installed tree under `~/.agents`:** outside repository-read scope, so not examined.
- **Inherited test acceptance:** I did not re-judge PC-7/PC-8 tests or other accepted test changes beyond the B2 guard and the two U4a test edits.
