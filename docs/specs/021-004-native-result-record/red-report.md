**RED is in place: all 8 new tests fail, each because `record --recover-native` doesn't exist yet.** They're committed as `7010984b84cc37ba2ca5889a99ac46892397df66` (`test(021-004): RED native result recovery A1-A8`), not pushed. The commit adds only `tests/test_021_004_native_result_recovery.py`. The earlier change to `docs/.cdad-state.json` is still uncommitted and untouched.

## What each test protects

| Test (`test_recover_native_…`) | Audit / postconditions | Without it, the user… | Failing cases today |
|---|---|---|---|
| `stages_exact_final_text_and_receives` | A1 / PC-1, 2, 3, 4, 6 | could get altered or partial text as the result, or lose the opt-in | 2 of 3 (the no-switch control passes) |
| `identity_contradiction_blocks` | A2 / PC-1, 5 | could accept another child's or attempt's result | 6 of 6 |
| `unattributable_dispatch_refuses` | A3 / PC-1, 5 | could get a result that can't be tied to the packet and one attempt | 5 of 5 |
| `incomplete_or_failed_child_never_delivers_earlier_answer` | A4 / PC-2, 5 | could receive an earlier answer from a failed or unfinished child | 13 of 13 |
| `unusable_text_refuses` | A5 / PC-3, 5 | could get text with fragments silently dropped | 10 of 10 |
| `retry_never_overwrites` | A6 / PC-4 | could have a recovered result overwritten by a retry | fails |
| `unavailable_or_invalid_leaves_no_effects` | A7 / PC-5, 6 | could be left with a half-recorded attempt when recovery is impossible | 10 of 10 |
| `respects_suspension_and_continuity` | A8 / PC-6 | could bypass a suspended unit or the continuity check | 2 of 2 |

## Run results

- **RED:** `python3 -m pytest -q -p no:cacheprovider tests/test_021_004_native_result_recovery.py` gave `8 failed in 47.08s`. The failures are `AssertionError` on `unrecognized arguments`, with no import, syntax or fixture errors. A2's extra "a different diagnosis per key" check also fails (`0 != 5`).
- **Fixtures can be satisfied:** I ran them through the existing `--native-result` path.
  - Record then `receive` recovered identical bytes.
  - The parent, agent, time and folder contradictions were each blocked, naming the key.
  - The continuity cases behaved as A8 expects.
- **Inventory:** `python3 scripts/cdad-suite.py validate` returns rc=1. It reports only the new module and its 8 nodeids as uninventoried, which is expected until the delta below is added.

## Choices to check before GREEN

- **Suspended unit (A8):** today's refusal says `state.execution must be an object` and never mentions suspension. The test requires `--recover-native` to give that same refusal and change nothing.
- **Stricter than the audit:** A2 requires a different diagnosis for each of the five contradictions. A4 also has a "later unfinished turn" case.
- **Store layout:** some `session_message` columns come from the suite's existing test stores, and the `session_part` columns are my assumption. `store-observation.md` doesn't list them all, so check them against the real store.
- **Not asserted:** the exit code of an identical retry (A6). The locked-store case (A7) only checks that the command finishes, not how fast. PC-7 is left to contextual review.

## Inventory delta (for the orchestrator; I edited no inventory or map file)

- **Capability:** `delivery-evidence`
- **Contract:** `docs/specs/021-004-native-result-record/spec.md` (PC-1 to PC-6)
- **Provenance:** this AUDIT, A1–A8
- **Map delta:** none
- **Nodeids:** each is prefixed with `tests/test_021_004_native_result_recovery.py::TestNativeResultRecovery::`
  - `test_recover_native_stages_exact_final_text_and_receives`
  - `test_recover_native_identity_contradiction_blocks`
  - `test_recover_native_unattributable_dispatch_refuses`
  - `test_recover_native_incomplete_or_failed_child_never_delivers_earlier_answer`
  - `test_recover_native_unusable_text_refuses`
  - `test_recover_native_retry_never_overwrites`
  - `test_recover_native_unavailable_or_invalid_leaves_no_effects`
  - `test_recover_native_respects_suspension_and_continuity`

## Limits

- I read no implementation code; the product commands were run only as black boxes.
- The packet matched route C by manual comparison. The automated `intake` check was not run, because I couldn't pass it the received message verbatim.