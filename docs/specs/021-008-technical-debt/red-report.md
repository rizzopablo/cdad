# RED report: `021-008-technical-debt` (attempt `021-008-red-a1`, red round 1 of 3)

All four new tests fail on the current code with an `AssertionError` about the missing behaviour. There were no import, collection or fixture errors. The test file is committed as `aa847f653f9ec82c10a0d00a2cbcda4c7d719613`.

## Modified files

Only `tests/test_021_004_native_result_recovery.py` (244 insertions, 8 deletions).

- The deleted lines are the old harness signatures and calls. No existing assertion changed.
- `run_cli()` and `record()` now accept environment overrides, and `record()` can omit `--json`.
- `write_store()` can set the journal mode and also removes the `-wal`, `-shm` and `-journal` files.
- I added a `sitecustomize` hook (as a string), two assertion helpers, the four tests and a docstring note.

`docs/.cdad-state.json` was already modified before I started. I did not touch or commit it.

## RED evidence

```
PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -p no:cacheprovider -q -rA tests/test_021_004_native_result_recovery.py -k 'constrained_output or unencodable or concurrent_commit'
→ 4 failed, 10 deselected in 33.21s
```

This ran on the working tree that was then committed unchanged.

| Test (`test_recover_native_…`) | PC | Failure now |
|---|---|---|
| `constrained_output_keeps_exact_text_and_readable_envelope` | PC-5 | 4 of 4 cases (routes A and C, `--json` and plain text): traceback from `--observe` under ASCII output, so nothing is recovered |
| `unencodable_final_text_is_diagnosed_without_effects` | PC-6 | 2 of 2 cases (routes A and C): traceback instead of a diagnosis |
| `unencodable_dispatch_text_by_route` | PC-6 | 2 of 2 cases: traceback on route A, and on route C where the bad character is only in inert trailing text |
| `concurrent_commit_never_mixes_states` | PC-7 | 4 of 4 cases: successful delivery of the later text |

The concurrency test printed this for its four cases:

```
journal=wal    before=session_message writer=committed exit=0 delivery=staged
journal=wal    before=session_part    writer=committed exit=0 delivery=staged
journal=delete before=session_message writer=committed exit=0 delivery=staged
journal=delete before=session_part    writer=committed exit=0 delivery=staged
```

Each case staged `…split across REWRITTEN after the child stopped being eligible` instead of the original text. The hook fired every time. Before each case, the same store recovered correctly with no concurrent writer.

**Plain-text check:** under UTF-8 output, the current code passes the plain-text assertions on routes A and C (`completed`, `staged`, attempt, child, exact staged bytes). I ran this with a throwaway script, `/tmp/opencode/plain021008.py`. This is retention, not RED evidence, and it settles the wording question the audit left open.

## Focused regression (the audit's 16 modules, at `aa847f65`)

Each run used `PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider`. Module names below omit `tests/` and `.py`.

| Modules | Result |
|---|---|
| `test_021_004_native_result_recovery` (with `-k 'not (constrained_output or unencodable or concurrent_commit)'`), `test_019_004_received_intake`, `test_006_005_u2_opencode_module`, `test_006_005_u6fix4_native_selection`, `test_005_003_t1_compact_view`, `test_005_012_t5_approval_vigency`, `test_005_001_t1_role_approval`, `test_019_002_resting_orientation` | 87 passed, 4 deselected (411.99s) |
| `test_015_002_intake_guards`, `test_005_006_t2_intake`, `test_005_002_t5_bounded_output`, `test_015_001_frozen_reception` | 29 passed (50.44s) |
| `test_003_002_t1_receive`, `test_006_005_u1b_dispatch_entry`, `test_006_005_u4_single_entry`, `test_006_005_u6fix5_write_ahead` | 42 passed (117.31s) |

That is 158 existing tests passed, the same count as the audit. **Suite completa no realizada:** this is a feature inside epic 021, and I claim nothing about modules outside this selection.

## Inventory delta to materialize

Add this to `assignments` in the existing `tests/test_021_004_native_result_recovery.py` record:

```json
{"capability": "delivery-evidence",
 "contract": "docs/specs/021-008-technical-debt/spec.md",
 "scope": "nodeids",
 "nodeids": [
  "tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_constrained_output_keeps_exact_text_and_readable_envelope",
  "tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_unencodable_final_text_is_diagnosed_without_effects",
  "tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_unencodable_dispatch_text_by_route",
  "tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_concurrent_commit_never_mixes_states"]}
```

- **Provenance:** 021-008 AUDIT, Añadir.
- **`pc-map.json`:** no change.
- **Integrity now:** `python3 scripts/cdad-suite.py validate` gives rc=0, `status: ok`, 2236 nodeids, 270 modules, 31 map entries.
- **Check after materializing:** the existing record already assigns the whole module to the 021-004 contract, so `validate` passes even without this delta. I have not checked that it accepts a `nodeids` assignment next to a `module` one, so run it again.

## Limits

- **Later output crash not yet exercised:** today the PC-5 and PC-6 cases all stop at the `--observe` crash. The crash after registering and staging, when the result is printed, will only be exercised once `--observe` is fixed.
- **Concurrency test dependencies:** the hook relies on Python `sqlite3`, the fixture's three table names and `FROM`/`JOIN` queries. If it never fires, the test raises a fixture `RuntimeError` rather than a RED failure.
- **Refusals in the concurrency test:** a refusal with no effects counts as coherent. At GREEN, read the printed `delivery=` lines (with `-rA`) to see which outcome each case got.
- **Intake:** I had no verbatim file of the received message, so I did not run `intake` and claim no automated received-dispatch validation. Instead, `validate-request` and `validate-packet` returned 0, `render` matched `PACKET.md` byte for byte, the route C identification matched by inspection, and the spec hash matched.
- **Isolation:** I did not open or search implementation code. The failing output showed the adapter's file path, a line number and one `raise SystemExit(main())` line.