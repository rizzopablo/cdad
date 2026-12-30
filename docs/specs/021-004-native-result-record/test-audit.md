# test-audit.md — `021-004-native-result-record`

**Stage:** 3, AUDIT (audit family, **round 1 of 3**)
**Contract:** `docs/specs/021-004-native-result-record/spec.md` (sha256 `a15a2fd0…b64b5f`, verified)
**Revision:** `9d6cd1bcab399968508d31299ce76610374e8e4b`
**Files changed:** none. No commit, since AUDIT does not edit tests.

## 1. Verdict

- **Existing tests:** all 377 audited tests are **Mantener**. None needs Extender, Sustituir, Consolidar or Retirar, so there is **no POST-AUDIT work**.
- **Missing protection:** nothing tests recovery. A search of `tests/` for `session_part`, `recover-native` and `CDAD native attempt` finds nothing.
- **For RED:** **8 Añadir** tests in one new file, `tests/test_021_004_native_result_recovery.py`.

## 2. Existing tests: one disposition each (all nodeids of each module)

### 2a. Run in this audit: 249 passed

| Module (`tests/test_…`) | Tests | Protects, for this spec |
|---|---|---|
| `006_005_u1b_dispatch_entry` | 17 | PC-4/PC-6: exact explicit bytes, pending receipt, attempt-only mode, absent configuration, correlation and contradiction, invalid configuration, descriptor kind |
| `006_005_u6fix4_native_selection` | 9 | PC-1/PC-6: child selection by parent, agent and time; ambiguity is never accredited |
| `006_005_u6fix6_model_parity` | 2 | PC-4: reported model |
| `006_005_reviewfix` | 9 | PC-1/PC-6: `--session` selection and time contradiction |
| `007_004_termination_not_success` | 69 | PC-4/PC-6: staged is not received, contradiction has no effects, external delivery |
| `007_003_continuity_at_edges` | 10 | PC-6: continuity admission before registration |
| `007_007_suspend_resume_units` | 19 | PC-6: suspension blocks mutating consumers (`record` is not in that test's list) |
| `019_002_discovery_delivery` | 4 | PC-4: native derived kind |
| `015_001_frozen_reception` | 9 | PC-6: altered packet rejected in `record` and `receive` |
| `003_002_t1_receive` | 7 | PC-4: reception; identical and conflicting retry |
| `004_002_t4_dispatch` | 15 | PC-4: attempt ledger is idempotent and never overwritten on conflict |
| `019_004_received_intake`, `015_002_intake_guards` | 21, 10 | PC-1: route A and C admission |
| `005_010_t1_durable_signal`, `005_010_b1_last_assistant`, `005_010_reviewfix` | 6, 2, 8 | PC-2/PC-6: non-recovery text extraction, including newline joining, last assistant only, and no text meaning no delivery |
| `005_009_t2_opencode_adapter`, `006_005_u2_opencode_module` | 8, 19 | PC-6: external dispatch and OpenCode module |
| `006_005_u6fix8_version_by_observation` | 5 | PC-6: runtime observation |

### 2b. Proportional regression for PC-6: 128 tests, not run here

These were judged from module docstrings and search hits, not read test by test.

| Modules | Tests |
|---|---|
| `005_010_t2`, `_t3`, `_t4` | 7, 5, 1 |
| `006_001_t1_selection`, `_t1b`, `_t2`, `_t3_concurrency`, `_t3_integration`, `_reviewfix` (server, standalone and service modes) | 20, 16, 12, 2, 1, 4 |
| `006_005_u1a`, `_u1c`, `_u5`, `_u6fix1`, `_u6fix5` | 19, 5, 6, 3, 11 |
| `019_004_installed_intake`, `006_002_u3_runtime_references`, `020_001_delegation`, `010_000_continuity_relative_root` | 1, 6, 4, 5 |

The rest of the suite is outside this audit, including tests of other `record` verbs such as guard or status records.

## 3. Añadir (all for RED, no substitutes)

| # | Test | PC | Without this test, the user… | What is missing today |
|---|---|---|---|---|
| A1 | `test_recover_native_stages_exact_final_text_and_receives`, partitions route A and C | 1, 2, 3, 4, 6 | …has to retype the result, or receives altered text | No `session_part` recovery |
| A2 | `test_recover_native_identity_contradiction_blocks` | 1, 5 | …gets another child's or attempt's answer attributed to this one | Existing contradiction tests have no attempt line or recovery |
| A3 | `test_recover_native_unattributable_dispatch_refuses` | 1, 5 | …accepts a delivery whose stored dispatch cannot be tied to the packet | Intake tests do not cover the stored dispatch |
| A4 | `test_recover_native_incomplete_or_failed_child_never_delivers_earlier_answer` | 2, 5 | …receives a partial or earlier answer as the final one | Existing completion tests cover only the external path |
| A5 | `test_recover_native_unusable_text_refuses` | 3, 5 | …receives empty, mixed or truncated text | No representation checks |
| A6 | `test_recover_native_retry_never_overwrites` | 4 | …loses the first evidence when retrying after the store or the input changed | The ledger is covered; staged part bytes on recovery are not |
| A7 | `test_recover_native_unavailable_or_invalid_leaves_no_effects` | 5, 6 | …thinks something was recorded when recovery was impossible | Explicit recording tolerates absence; recovery must not |
| A8 | `test_recover_native_respects_suspension_and_continuity` | 6 | …recovers into a suspended unit or without a current `begin` | Admission is not tested with recovery |

### Fixtures and partitions

**Common setup:** run the real entry and the real OpenCode module against a disposable store shaped like `store-observation.md`. That means `session_v2`, `session_message` with `data.text` and the repeated preamble, `session_part`, and a final `idle` row.

- **A1**
  - Fixture: earlier tool-call turns, a reasoning part before two or more text parts, CRLF, non-NFC Unicode and no final newline.
  - Expected: `completed + staged`; one attempt; no receipt before `receive`; received bytes equal the source; store unchanged.
  - Control: the same store without `--recover-native` stages nothing.
- **A2**
  - Cases: another attempt of the same packet, another parent, another agent, not strictly after `--since`, foreign directory.
  - Expected: `blocked + none + null`, exit 0, the conflicting key named, no effects.
- **A3**
  - Cases: attempt line missing or duplicated, altered packet, different packet, two identification blocks.
  - Expected: no effects and a diagnosis.
- **A4**
  - Cases: `finish` of `length` or missing with idle reporting success; missing final message; failed; interrupted; pending; no terminal idle; idle before the last assistant message; no completion time; later user message; reused child.
  - Expected: nonzero exit naming incomplete capture or the terminal failure, no effects.
- **A5**
  - Cases: no `session_part` table (the message must name `session_part`), no rows, inline only, inline and parts together, only reasoning or tool parts, empty text, one malformed fragment among valid ones, non-string text, duplicated `ordinal`.
  - Expected: nonzero exit, no effects.
- **A6**
  - Cases: identical repeat; repeat after the store text changed; a different `--attempt-id` for the same child.
  - Expected: ledger and staged part bytes unchanged, one attempt only. The spec does not fix the exit code of an identical repeat, so the test should not assert it.
- **A7**
  - Cases: no `runtimes.json`; no store; invalid JSON; incompatible schema; another runtime; missing `--session`, `--parent` or `--since`; combined with `--native-result`; locked store.
  - Expected: nonzero exit with a cause, no registration, part, descriptor or receipt.
  - The locked-store time ceiling is a **liveness** check, not a performance bound.
- **A8**
  - Cases: suspended unit; missing or stale `--continuity-attempt`.
  - Expected: rejection before any effect.

### Instructions for RED

- **Avoid false passes.** Today `--recover-native` is an unknown argument, so "nonzero exit with no effects" would already pass. Every refusal case must also require the diagnosis specific to its cause, so that it fails now by assertion.
- **Controls inside new tests** (such as A1's opt-in control) do not change existing tests.
- **PC-7 gets no string-matching test.** The spec assigns the guidance to independent contextual review.

## 4. Points the spec leaves open (RED should not invent them)

1. **Key name for another attempt.** The spec does not give the exact token. A2 will require that the message mention `attempt`.
2. **Altered or different packet in the stored dispatch.** The PC-5 table does not say whether this is `blocked` with exit 0 or a nonzero exit. A3 will accept either and require no effects plus a diagnosis. The orchestrator can fix this before RED if a single outcome is wanted.
3. **Diagnostic wording.** Only `session_part` is named literally. The other cases should match stems such as `incomplete`, `fail`, `interrupt` and `attempt`, not whole sentences.

No finding blocks RED.

## 5. Inventory and map delta (text only)

- **Now:** none.
- **With RED, one new module in `suite-inventory.json`:**
  - path `tests/test_021_004_native_result_recovery.py`
  - capability `delivery-evidence`
  - contract `docs/specs/021-004-native-result-record/spec.md`, PC-1 to PC-6
  - provenance: this AUDIT, A1–A8
- **`pc-map.json`:** no change, since nothing is substituted.

## 6. Evidence

| Command | Result |
|---|---|
| `python3 -I <cli> render … --request …/REQUEST.json \| cmp - …/PACKET.md` | `PACKET_EQ_RENDER`; `render --route C` matches the identification block |
| `sha256sum` of the spec | matches the contract |
| `python3 scripts/cdad-suite.py validate` | exit 0, `status: ok`, 2216 nodeids, 267 modules, 31 map entries |
| `python3 -m pytest --collect-only -q -p no:cacheprovider tests` | used for the per-module counts |
| `python3 -m pytest -q -p no:cacheprovider -n 2 <the 19 modules in §2a>` | **249 passed** in 515.48s |
| `git status --short` | ` M docs/.cdad-state.json`, already there at my first check and not touched by me |

The full suite was **not** run (`suite completa no realizada`: AUDIT, focal selection only).

## 7. Limits and stop conditions

- **Intake:** automated `intake` was **not run**, because I could not pass it the received message verbatim. I validated route C by hand (first two rows of §6).
- **Isolation:** I read no implementation code. I read only tests, docs and the packet's control files. I ran `cdad_packet.py` and `cdad-suite.py` without opening their source.
- **Template:** the packet mentions a required template but does not include one, so this uses its own structure.
- **Still required:** user approval of this audit. Any correction uses audit round 2 of 3.