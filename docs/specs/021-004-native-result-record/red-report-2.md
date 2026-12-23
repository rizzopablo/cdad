# RED report: `021-004-native-result-record`, result round 1 correction

Both new tests fail by `AssertionError` against the current behaviour, and A1–A8 still pass.

## New tests
Both are in `tests/test_021_004_native_result_recovery.py`. No existing line was changed or removed (54 lines added).

| Test | Protects | Without it, the user… | Failure today |
|---|---|---|---|
| `test_recover_native_refuses_anything_past_the_dispatch_answer` | B1: PC-2, PC-5 | …can get a later closing remark, or an answer with unexplained activity after it, recorded as the role result | 3 of 3 cases exit 0 with `completed` |
| `test_recover_native_refuses_null_part_ordinal` | O1: PC-3, PC-5 | …can get the text fragments staged in the wrong order | exit 0 with `completed` |

- **B1 cases:**
  - A later turn with no trigger row (assistant `stop`, then a second idle).
  - The same later turn after a `synthetic` row.
  - A `shell` row between the last assistant message and the terminal idle.
- **What B1 requires:** each case must exit nonzero with `incomplete` in the diagnosis, and leave no attempt, part, descriptor or receipt.
- **What O1 requires:** the same, with `ordinal` in the diagnosis.

## Run output
`python3 -m pytest -q -p no:cacheprovider -n 2 tests/test_021_004_native_result_recovery.py`

```
.FF.......
E   AssertionError: 3 of 3 cases failed:
E   [later turn without trigger row] 0 == 0 : must exit nonzero: … "termination": "completed"}
E   [later turn after a synthetic row] 0 == 0 : must exit nonzero: … "termination": "completed"}
E   [row between answer and terminal idle] 0 == 0 : must exit nonzero: … "termination": "completed"}
E   AssertionError: 0 == 0 : must exit nonzero: … "termination": "completed"}   (NULL ordinal)
FAILED …::test_recover_native_refuses_anything_past_the_dispatch_answer
FAILED …::test_recover_native_refuses_null_part_ordinal
2 failed, 8 passed in 62.27s
```

## Commit
- `e9027d78`, `test: RED for 021-004 review B1 and O1 (later turn, row before idle, NULL ordinal)`. It contains only the test file and was not pushed.
- ` M docs/.cdad-state.json` was already modified before my edits; I did not touch it.

## Inventory delta (for the orchestrator to apply)
`python3 scripts/cdad-suite.py validate` exited 0 with `status: ok`, 2226 nodeids and 268 modules.

The module's entry in `suite-inventory.json` still says `static_test_nodeids: 8`; it should now be **10**. The validator did not flag this.

New nodeids, both with capability `delivery-evidence` (as the approved audit assigns) and contract `docs/specs/021-004-native-result-record/spec.md`:

| Nodeid | Postconditions | Provenance |
|---|---|---|
| `tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_refuses_anything_past_the_dispatch_answer` | PC-2, PC-5 | `review.md` B1, result round 1 |
| `tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::test_recover_native_refuses_null_part_ordinal` | PC-3, PC-5 | `review.md` O1, result round 1 |

**`pc-map.json` delta:** none.

## Limits
- **Intake:** automated `intake` was not run, because I had no verbatim copy of the received message. I checked route C by hand: the rendered packet is identical to `PACKET.md`, the `--route C` identification matches the one I received, the execution context is schema v2 and the spec hash matches.
- **Isolation:** I read no implementation code. The test output does show the product's success diagnosis.
- **Fixture assumptions:** the shapes of the `synthetic` and `shell` rows, and a NULL `ordinal` in `session_part`, are not covered by `store-observation.md`. The required behaviour comes from the review.
- **Suite:** `suite completa no realizada`. Only this module was run, as a focal RED run; the wider native and dispatch regression was not repeated.