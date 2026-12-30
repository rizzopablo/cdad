## Role report — implementer GREEN, `021-008-technical-debt`

### Packet validation (route C)
- `intake` on the verbatim received dispatch: `{"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "021-008-technical-debt-implementer-green-001", "execution_id": "exec-021-008-technical-debt-001", ...}`.
- `validate-request` and `validate-packet`: rc 0 (no output).
- `render` of `REQUEST.json` matched `PACKET.md` byte for byte; `render --route C` matched the identification block; spec sha256 `606f90b8…7d119` matched.
- Product root: `<repo>`.

### Modified files (only authorized surfaces, tests/docs untouched)
- `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` — 20 changed lines (`+17/-3`)
  - `_recovery_observation_document`: `isolation_level=None` + explicit `BEGIN` before schema/session/message/part reads; one consistent read snapshot; `ROLLBACK` + `close()` in `finally` (released on success/failure).
  - `_run_observe` recovery branch: recovery JSON emitted with `ensure_ascii=True` (lossless JSON escapes, transportable under any output encoding).
- `skills/cdad-cycle/scripts/cdad_dispatch.py` — 38 changed lines (`+34/-4`)
  - `_report_envelope`: JSON branch `ensure_ascii=True`; plain branch uses `ascii(...)` — pure-ASCII envelope output under constrained stdout.
  - `record` (`--recover-native`): `final_text.encode("utf-8")` bounded by `UnicodeEncodeError` → controlled `DispatchError` diagnosis before any effect.
  - `_recovery_binding_diagnosis`: Route A UTF-8 encoding of stored dispatch text bounded by `UnicodeEncodeError` → controlled `DispatchError`; Route C path unchanged (inert trailing text tolerated).

Diffstat: `2 files changed, 51 insertions(+), 7 deletions(-)`; `git diff --check` → rc 0.

### Commands and outputs
1) Four RED tests (after final tweak, on committed code):
```
PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -p no:cacheprovider -q -rA tests/test_021_004_native_result_recovery.py -k 'constrained_output or unencodable or concurrent_commit'
4 passed, 10 deselected in 33.41s
```
Captured coherent PC‑7 outcomes:
```
021-008 PC-7 journal=wal    before=session_message writer=committed exit=0 delivery=staged
021-008 PC-7 journal=wal    before=session_part    writer=committed exit=0 delivery=staged
021-008 PC-7 journal=delete before=session_message writer=locked    exit=0 delivery=staged
021-008 PC-7 journal=delete before=session_part    writer=locked    exit=0 delivery=staged
```
2) Focused audit selection (16 modules, 158 existing + 4 new = 162):
```
PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider \
  tests/test_021_004_native_result_recovery.py tests/test_019_004_received_intake.py \
  tests/test_006_005_u2_opencode_module.py tests/test_006_005_u6fix4_native_selection.py \
  tests/test_005_003_t1_compact_view.py tests/test_005_012_t5_approval_vigency.py \
  tests/test_005_001_t1_role_approval.py tests/test_019_002_resting_orientation.py
→ 91 passed in 393.16s

PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider \
  tests/test_015_002_intake_guards.py tests/test_005_006_t2_intake.py \
  tests/test_005_002_t5_bounded_output.py tests/test_015_001_frozen_reception.py
→ 29 passed in 39.48s

PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider \
  tests/test_003_002_t1_receive.py tests/test_006_005_u1b_dispatch_entry.py \
  tests/test_006_005_u4_single_entry.py tests/test_006_005_u6fix5_write_ahead.py
→ 42 passed in 112.19s
```
Total: **162 passed** (91 + 29 + 42). The 162-selection ran just before the final cosmetic local-variable rename (`compared` → `dispatch_bytes`); the four affected tests were rerun afterward (above). No failures.

### Commit
`47258e05e8c2d808f8b60fe65c9f0ff5b0c29078`
```
fix(021-008): handle recovery encoding and one-snapshot observation (PC-5..PC-7)
```
Contains exactly the two scripts; `docs/.cdad-state.json` remains the pre-existing working-tree modification, untouched and not committed. Not pushed; no branches, install or epic close.

### Risks / limits
- **Suite completa no realizada** (feature inside epic 021, per packet): only the declared focused selection was run.
- `_report_envelope` now emits ASCII-escaped JSON / ASCII `repr` for non-ASCII values globally; semantic JSON values are identical and all focused consumers pass.
- Snapshot transaction covers only the recovery observation reads; rollback is best-effort cleanup before `close()` (cleanup errors suppressed so the original outcome is not masked).
- Refusal diagnosis under constrained ASCII output was not separately tested; the new diagnosis messages are pure ASCII and the recovery JSON transport is ASCII-only.