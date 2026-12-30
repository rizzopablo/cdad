Review-fix complete for `021-004-native-result-record` (result round 1).

## Intake
- Route C identification matches `cdad_packet.py render ... --route C` exactly.
- `validate-request` and `validate-packet` both exit 0; spec sha256 `a15a2fd0…b64b5f` verified.
- Automated `intake` was not run (no verbatim copy of the received message available).

## Dispositions
- **B1 (blocking) — fixed** in `skills/cdad-cycle/scripts/cdad_delegate_opencode.py`:
  - requires exactly one `idle` row after the last assistant message and refuses earlier/multiple idles;
  - refuses any row between the last assistant message and the terminal idle;
  - refuses more than one assistant message with `finish = stop` (a later completed turn);
  - all refusals exit nonzero with `incomplete capture`, before any attempt/part/descriptor/receipt is written.
- **O1 — fixed** in `_recovery_final_text`: refuses NULL or non-integer `session_part` ordinals with a diagnosis naming `invalid` and `ordinal`, before any effect.
- **O3 — applied** in `skills/cdad-cycle/references/cli-delegation.md` and `handoff-prompts.md`: identical repeat is refused (`different observation data`) without overwriting, the first staged result remains the evidence to receive, and the way out is the unchanged explicit `--native-result FILE|-` mechanism (or FINAL TEXT flow) with a fresh attempt id for the active packet.
- **O6 — applied** in `skills/cdad-cycle/references/handoff-prompts.md`: the renderer-output “unchanged” passage now names the native-recovery attempt-preamble exception outside the canonical packet or Route C identification.

## Modified files
- `skills/cdad-cycle/scripts/cdad_delegate_opencode.py`
- `skills/cdad-cycle/references/cli-delegation.md`
- `skills/cdad-cycle/references/handoff-prompts.md`

Tests were not edited. Pre-existing ` M docs/.cdad-state.json` was left untouched and uncommitted.

## Commands and evidence
- `python3 <home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py validate-request ...` → rc 0
- `python3 <home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py validate-packet ...` → rc 0
- `python3 <home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py render ... --route C` → rc 0, matches received identification
- `python3 -m pytest -q -p no:cacheprovider -n 2 tests/test_021_004_native_result_recovery.py` → `10 passed in 47.12s`
- Audit proportional selection (§2b, 18 modules):
  `python3 -m pytest -q -p no:cacheprovider -n 2 tests/test_005_010_t2_load_mode_invocation.py tests/test_005_010_t3_references.py tests/test_005_010_t4_integration.py tests/test_006_001_t1_selection.py tests/test_006_001_t1b_service_mode.py tests/test_006_001_t2_wait_recovery.py tests/test_006_001_t3_concurrency.py tests/test_006_001_t3_integration.py tests/test_006_001_reviewfix.py tests/test_006_005_u1a_runtime_config.py tests/test_006_005_u1c_packet_agent.py tests/test_006_005_u5_disposition_failed.py tests/test_006_005_u6fix1_capabilities_entry.py tests/test_006_005_u6fix5_write_ahead.py tests/test_019_004_installed_intake.py tests/test_006_002_u3_runtime_references.py tests/test_020_001_delegation.py tests/test_010_000_continuity_relative_root.py`
  → `126 passed, 2 skipped in 205.34s`
- Native and dispatch regression selection:
  `python3 -m pytest -q -p no:cacheprovider -n 2 tests/test_021_004_native_result_recovery.py tests/test_006_005_u1b_dispatch_entry.py tests/test_006_005_u6fix4_native_selection.py tests/test_006_005_reviewfix.py tests/test_007_003_continuity_at_edges.py tests/test_004_002_t4_dispatch.py tests/test_019_004_received_intake.py tests/test_006_005_u2_opencode_module.py`
  → `110 passed in 362.64s`
- `python3 scripts/cdad-suite.py validate` → exit 0, `status: ok`, `collected_nodeids: 2226`, `inventoried_modules: 268`, `map_entries: 31`

**`suite completa no realizada`** (feature inside epic; per spec §5, focused + proportional selections above were executed).

## Commit
`c833b6ab` — `fix: refuse recovery past the dispatch answer and invalid part ordinals (021-004)`
(3 files changed, 58 insertions, 9 deletions; not pushed).