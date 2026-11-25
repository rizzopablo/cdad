# review.md — 020-002 U1 + U2 combined review (U3 absorbed as verification only)

**Summary.** U1 and U2 can both be accepted. There are no blocking findings against either unit. The code matches PC-1 to PC-6, the tests pass, and the permission barriers and migration safety are intact.

One gap blocks closing PC-7 through this review: the spec requires a test asserting the agents-directory deny for all five agents, and that test doesn't exist yet. The rule itself is in place.

There are also four smaller, optional items: three wording problems in the status and checker output, and one test fixture that runs a configuration the installer never ships.

- **Round:** result family, round 1. The packet declares no ceiling, so the adopted ceiling is the orchestrator's to state.
- **Revision reviewed:** HEAD `01f8f92a`. Production commits `d0afa5fd` (U1) and `ecb0dab7` (U2). Test commits `790c4c91`, `cbc68908`, `81bcc0e2`, `127ded9e` and `4c9ebd5e`.
- **Files modified:** none. This review is read-only. Scratch probes are in `/tmp/rv0202/`.

## Intake

This was a manual route C check, not automated validation. The runtime gave me no file of the received message and no exact text to pipe in, so I did not run `intake` on a retyped copy.

- **Identification:** the block I received is byte-identical to `cdad_packet.py render --request …/REQUEST.json --route C`.
- **Packet:** `render` output compared to `PACKET.md` gives `cmp` IDENTICAL.
- **Contract:** the spec's sha256 is `73440893…ee68`, as declared.
- **Execution context:** schema_version 2.

## Verification I ran

**Tests at HEAD.** I ran the U1, U2 and U3 focal tests and the regression files declared in the plan (18 files, list below): **165 passed** in 190 s, rc=0.

The files were: `test_020_002_retirement`, `test_007_006_withdraw_and_republish`, `test_008_001_home_xdg_isolation`, `test_020_002_version_check`, `test_005_004_t3_version_check_cc`, `test_005_011_t3_view_action`, `test_020_001_prepare`, `test_020_001_source`, `test_020_001_renderer`, `test_005_005_t4_integration`, `test_020_001_parity`, `test_006_005_u3b_derived_temporary_permission`, `test_006_005_reviewfix`, `test_020_001_activation`, `test_020_001_delegation`, `test_install_ownership`, `test_005_004_t2_installer_claims` and `test_005_003_t2_examples_execute`.

**Live checks.**
- `cdad_packet.py republish-agents --project-root <empty dir>` → rc=2, `invalid choice`, and the directory is still empty.
- `--help` mentions `republish` 0 times. `register-transition` still offers `withdraw`.
- `cdad-version-check.py --install-root /x` → rc=2, `unrecognized arguments`.
- The checker on this checkout → UNKNOWN, rc=3, with `missing: CLI (no readable version.txt at …)`.

**Symbol inventory.** All 16 removed functions, `republish_agents`/`_same_bytes` and the three constants have zero references in `cdad_packet.py`. Three names still appear elsewhere, and none is a dangling reference:
- `_installation_root` in `cdad-version-check.py` is only a comment pointing at the removed helper (`agents_installation_root` "Mirrors `cdad_packet.py _installation_root`"), so it is now stale. Rewording it is U4a work.
- `_installation_version` appears in an `install.sh` comment, which is U4a scope.
- `_yaml_scalar` is a separate function in `scripts/cdad-generate.py`.

Each kept symbol is defined exactly once and still has callers: `_derived_maps`, `_derived_role`, `_opencode_agents_sources`, `_opencode_retirement`, `_load_union_sources`, `_load_derived_sources`, `_activation_registry`, `_default_derived_source`, `withdraw_transition`, `cleanup_stale_transactions` (10 uses), `_build_opencode_plan`, `_publish_generation` and `_opencode_block`.

**Resolver probe.** I copied `cdad_layout.py` next to the checker in the new test fixture. `test_cc_installation_root_prefers_activation_registry` and `test_effective_agent_view_follows_prepare_sources` still pass, so the path real installs use works.

**Deny probe.** `_derived_maps` returns `('.opencode/agents/**','deny')` in `edit` for cdad-test-writer, cdad-test-writer-odoo, cdad-implementer, cdad-implementer-odoo and cdad-orchestrator.

**Frozen baseline.** `tests/fixtures/derived-copies-2026-11-21.json` has sha256 `182c116a…503b30` both at `f072bec0` (before 020-002) and at HEAD. The parity test, `_opencode_eval.py`, both 006-005 test files and `cdad_opencode_config.py` have no diff since `f072bec0`.

**Hygiene.** `ruff --select F` shows only the existing F841 (`packet_status`). `git diff --check` is clean.

**Full suite:** not run. This is focal plus proportional review, so the result is "suite completa no realizada" for this review.

## Checks A–G

**A — PC-1: met.** The parser block, the dispatch branch and the function are deleted, with no alias or stub left. `withdraw_transition` is untouched: the diff only borders its hunk. `test_020_002_retirement` covers the help text, the rc=2 refusal and the unchanged project tree.

**B — PC-2: met.** U1 is deletion-only (0 insertions). `_build_opencode_plan` and the publication path are unchanged, so prepare still writes only permissions and the render record. The retention list holds symbol by symbol, as listed above.

**C — PC-3 to PC-6: met.**
- **Agent source resolution:** it matches `_opencode_agents_sources` exactly — the explicit variable alone with `~` expansion, absolute XDG then HOME, realpath dedupe, XDG wins a repeated id.
- **Marker comparison:** only roots that win at least one id contribute a marker. The marker is read at the installation boundary and never by walking up.
- **Conflicts:** a byte conflict names the id and both roots. A missing marker is UNKNOWN, and any conflicts stay visible beside it.
- **Removed interfaces:** the project leg, NO-PROJECT-AGENTS, rc=4 and `--install-root` are gone.
- **Status:** `divergent_legs` comes from evidence only, with `agents` named when its copies conflict. Majority inference and `resolution` are gone.

**D — deviations: both acceptable.**
- **Registry fallback (D1):** see F2 below. It is not a PC-4 or PC-5 violation in any shipped configuration, because `install.sh` deploys the whole skill tree per file.
- **Output wording (D2):** it satisfies the stdout contract that status reads. The leg regex parses the `agents:`, `CLI:` and `claude-code:` lines, and `missing:`, `empty:` and `conflict:` lines are quoted as they are. There are two wording defects in what status derives from them (F3, F4).

**E — test integrity: honest.**
- No nodeid was renamed.
- One parameter was retired, `[no-project-agents-NO-PROJECT-AGENTS-4]`, as the audit approved.
- Assertions were strengthened, not weakened:
  - The CC missing-marker test now also asserts UNKNOWN/3.
  - `VA::…non_project_leg…` now asserts `agents` is in `divergent_legs` and neither `project` nor `republish-agents` appears.
  - The 007-006 tests now assert DRIFT, where before they only asserted "not COHERENT".
- The variants that U1 could not build (installation DRIFT) are now actually reached.
- The CC registry fixture uses the real `run_activate`, but the copied checker lacks the resolver (F2).

**F — PC-7/PC-8: preserved, but PC-7's explicit-presence assertion is missing (F1).**

**G — PC-9/PC-10: protected.**
- The tests retired in `cbc68908` match the adjudicated dispositions.
- The surviving obligations have named homes: `test_020_001_prepare.py` (no copies, foreign-file preservation, `test_pc12_refusal_is_atomic`) and `test_020_001_renderer.py` (F2–F4, idempotency). Both files are green.
- The mid-transaction write-failure gap for prepare is already recorded as deferred hardening. It is not a new uncovered promise.

## Findings

### F1 — Required (major): PC-7's explicit-presence assertion for all five agents doesn't exist
- **Verdict:** BLOCKING, but only for closing PC-7/U3. It does not block U1 or U2. **Bucket:** h.
- **Location:** `tests/` has no assertion of `('.opencode/agents/**','deny')`. A search for `opencode/agents/**` only hits the frozen fixture. Plan U3 assigns "any missing preservation assertions" to `tests/test_020_002_retirement.py`.
- **Evidence:** spec PC-7 says "Assert its presence for all five installed agents … A blanket edit deny alone does not prove the explicit rule's presence." My probe shows the rule is present today. But for the test-writer variants, the `('*','deny')` rule masks a removal from the parity verdicts. Only the 006-005 collision test covers `cdad-test-writer`; nothing covers `cdad-test-writer-odoo` explicitly.
- **User consequence:** someone could drop the role barrier against writing a same-named local agent (which the runtime prefers over the global one, 006-005 V-14) for the odoo test-writer, and no test would fail.
- **Done when:** a test-writer dispatch adds an assertion that the rendered map or config entry contains the explicit rule for all five agents, and it passes. U3 can't be closed as "verification-only, absorbed" without it.

### F2 — Minor: the registry test runs a configuration the installer never ships, and the checker was changed to suit it
- **Verdict:** OPTIONAL. **Bucket:** m.
- **Location:** `tests/test_020_002_version_check.py:34` copies only the checker; the registry test is at `:260`. `cdad-version-check.py:70` and `:215-218` hold the fallback.
- **Evidence:**
  - Before U2, the code said the registry is "not detectable, never guessed" when `cdad_layout` is absent.
  - U2 now guesses `.cdad-execution`.
  - The only thing that needs the guess is this fixture. The shipped path (with the resolver) passes in my probe but is not what this test exercises.
  - In a copy without the resolver, a project that declares another operational directory would get a CC leg read from an undeclared registry. That contradicts 020-001 PC-1's "declared operational directory". The case is unreachable in any installed tree.
- **User consequence:** none today. The cost is evidence: if the shipped resolver path broke, this test would stay green.
- **Done when:** the fixture copies `cdad_layout.py` (test-writer) and the test stays green. The implementer then either restores the earlier "never guessed" behaviour or keeps the fallback with this limit written in the docstring.

### F3 — Minor: an UNKNOWN cause says "absence, not incoherence" while quoting a known conflict
- **Verdict:** OPTIONAL. **Bucket:** h.
- **Location:** `cdad_packet.py:9436-9437`.
- **Evidence:** in my probe, a contributing root with no marker plus a byte conflict gives this cause: `"…absence, not incoherence: missing: agents …; conflict: cdad-test-writer differs between …"`. The verdict (UNKNOWN) is correct under PC-4, but PC-6 asks the cause to keep absence and conflict apart, and this sentence says the opposite of the line it quotes.
- **User consequence:** a reader may only fix the marker and be surprised by the DRIFT that follows.
- **Done when:** the UNKNOWN cause drops "not incoherence" whenever `conflict:` lines are present, or names the conflict separately, with a test assertion.

### F4 — Nit: a DRIFT from differing markers says "no named evidence"
- **Verdict:** OPTIONAL. **Bucket:** h.
- **Location:** `cdad_packet.py:9426` and `:9432-9434`.
- **Evidence:** when the agents marker differs from CLI (no conflict), the cause ends in `"…: no named evidence"`, even though the version difference is the evidence. `divergent_legs: ["agents"]` is correct.
- **Done when:** the DRIFT cause names the differing leg values, or uses neutral wording.

### F5 — Nit: the agents leg says no marker was found when a file was unreadable
- **Verdict:** OPTIONAL. **Bucket:** m.
- **Location:** `cdad-version-check.py:299-300`.
- **Evidence:** when an agent file is unreadable but every contributing marker is known, the leg prints `(no version.txt found)`. The verdict (UNKNOWN) and the `missing: agent file … unreadable` line are correct; only the leg placeholder is wrong.
- **Done when:** the placeholder names the unreadable agent instead.

### F6 — FYI: two test-sensitivity gaps
- **Verdict:** OPTIONAL, deferred hardening. **Bucket:** m.
- **Location:** `tests/test_020_002_version_check.py:87` and the relative-XDG step.
- **Evidence:**
  - The `~/chosen` step can't tell "explicit variable alone" apart from "explicit plus union", because every winner carries the same marker. The variable is proved to be used only by the boundaries test.
  - The relative-XDG step can't tell an ignored XDG apart from an honoured one.
  - The code is correct by reading: it is identical to prepare's resolver.
- **Consequence if this regresses:** the checker would judge a different view from prepare's.
- **Promote when:** the resolver logic changes.

## Abstentions

- **Ownership of the operative prose and generated agents.** Seven files still prescribe `republish-agents`: `orientation.md`, `project-execution.md`, `sources/roles/orchestrator.md` and four generated agents. The installed-agent fixture also keeps historical repair text. Together with the stale comments (`install.sh`, the docstring at `cdad-version-check.py:107`), this belongs to U4a (PC-11), which is not reviewed here. I am not judging it.
- **`test_005_003_t2_examples_execute.py`** still passes because it requires `NO-PROJECT-AGENTS` in the guidance. Its adaptation is U4a. I am not judging it.
- **Unreadable-marker variant.** Its sensitivity was not observable in my run, and I abstain on whether it ran as root or was skipped.
- **Round ceiling.** The packet states none.

## Can U1 and U2 be accepted?

**U1: yes.** **U2: yes.** Neither has a blocking finding. F2 to F6 are optional, and the decision on them is yours.

**PC-7 can't be closed by this review** until F1's assertion exists. PC-8, PC-9 and PC-10 are established as preserved by the evidence above.
