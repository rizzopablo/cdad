I've finished the checks and I'm writing up the audit now; it follows in full.

# test-audit.md: `021-008-technical-debt`, Stage 3 AUDIT

**Audit family:** round 1 of 3 (provisional ceiling). No stop or escalation condition. **Not yet verified:** an independent session still needs to check this test-to-postcondition mapping, and the user needs to approve it.

**Revision:** `7df849d075877d2f758b739475372a34d996fa09`. `docs/.cdad-state.json` was already modified.

## 1. Verdict

- **Existing tests:** all 158 audited nodeids are **Mantener**. There is no Extender, Sustituir, Consolidar or Retirar.
- **Añadir (for RED):** four tests, covering PC-5, PC-6 and PC-7.
- **POST-AUDIT maintenance:** none.
- **No new test:** PC-1 to PC-4 and PC-8 to PC-10 rely on existing protection, reproducible measurement or contextual review.

## 2. Existing tests and dispositions

### 2.1 `tests/test_021_004_native_result_recovery.py` (read in full)

All ten methods are in `TestNativeResultRecovery`.

| Test (`test_recover_native_…`) | Protects today | Contribution to 021-008 | Disposition |
|---|---|---|---|
| `stages_exact_final_text_and_receives` | Exact bytes on routes A and C, reception, store not written | PC-5 under UTF-8 only; PC-8 read-only | Mantener |
| `identity_contradiction_blocks` | Child correlation | Invariant 4 | Mantener |
| `unattributable_dispatch_refuses` | Dispatch tied to packet and attempt | PC-6 neighbour, no encoding case | Mantener |
| `incomplete_or_failed_child_never_delivers_earlier_answer` | Eligibility | PC-7 static eligibility | Mantener |
| `unusable_text_refuses` | Absent, empty, malformed or ambiguous text | PC-6 neighbour, no unencodable case | Mantener |
| `retry_never_overwrites` | Idempotence, no overwrite | Invariant 3 | Mantener |
| `unavailable_or_invalid_leaves_no_effects` | Locked, missing or incompatible store records nothing | PC-8 unavailable and locked | Mantener |
| `respects_suspension_and_continuity` | Admission happens before recovery | Recovery regression | Mantener |
| `refuses_anything_past_the_dispatch_answer` | Later rows never replace the answer | PC-7 static, not concurrent | Mantener |
| `refuses_null_part_ordinal` | Unambiguous order | Recovery regression | Mantener |

### 2.2 Regression modules

The disposition **Mantener** applies to every nodeid that `python3 -m pytest --collect-only -q <module>` lists at this revision.

| Module under `tests/` | Nodeids | Promise it contributes | Disposition |
|---|---:|---|---|
| `test_006_005_u2_opencode_module.py` | 19 | Adapter `--observe`: read-only, single bounded read, closed schema failure, capabilities, artifact kind (PC-8, invariant 4) | Mantener |
| `test_006_005_u6fix4_native_selection.py` | 9 | Native child selection and diagnostics (invariant 4) | Mantener |
| `test_019_004_received_intake.py` | 21 | Received-message comparison, routes A and C, context and publication rejection (PC-4) | Mantener |
| `test_015_001_frozen_reception.py` | 9 | Altered or forged packet rejected at record and receive (PC-4) | Mantener |
| `test_003_002_t1_receive.py` | 7 | Exact bytes, invalid payload, replay and conflict at registration (PC-4) | Mantener |
| `test_006_005_u1b_dispatch_entry.py` | 17 | Dispatch entry and envelope consumers, which the `_report_envelope` change must not break | Mantener |
| `test_006_005_u4_single_entry.py` | 7 | Delegation text structure (entry consumer) | Mantener |
| `test_006_005_u6fix5_write_ahead.py` | 11 | Registration and crash recovery through the entry | Mantener |
| `test_005_003_t1_compact_view.py` | 11 | Bounded, read-only status that does not grow with history (PC-3) | Mantener |
| `test_019_002_resting_orientation.py` | 2 | Closure and resting orientation (PC-3) | Mantener |
| `test_005_012_t5_approval_vigency.py` | 8 | Approval reading and append-only history (PC-3) | Mantener |
| `test_005_001_t1_role_approval.py` | 7 | Approval consumers of `stage_history` (PC-3) | Mantener |
| `test_015_002_intake_guards.py` | 10 | Operator diagnostics and unit opening; no direct 021-008 postcondition | Mantener |
| `test_005_006_t2_intake.py` | 6 | Orchestrator start wording; no received-dispatch coverage | Mantener |
| `test_005_002_t5_bounded_output.py` | 4 | Bounded output of the **context meter**, not of status; it does not protect PC-3 | Mantener |

**Reading depth:** I read `test_021_004` in full. For the other modules I used docstring headers, test names and selected bodies, so their rows are not an assertion-by-assertion check.

## 3. Proposed additions (Añadir, RED)

All four go in the existing recovery module to reuse its harness without collecting its tests twice.

The harness changes are options only, with no assertion changes to existing tests:
- `record()` can omit `--json` and accept environment overrides.
- `write_store()` can set the journal mode.

**N1 `test_recover_native_constrained_output_keeps_exact_text_and_readable_envelope`** (PC-5)
- **Without this test, the user** with ASCII output gets a traceback from a valid recovery, or a crash after the attempt is registered and the text staged.
- **Cases:** routes A and C, each with `--json` and plain text (re-review N1), under `PYTHONIOENCODING=ascii`.
- **Asserts:** exit 0, no traceback, one attempt and staged bytes equal to the final bytes. The envelope is readable (completed, staged, attempt, child).
- **RED writer to confirm:** the plain-text field wording is not established by any test I read.

**N2 `test_recover_native_unencodable_final_text_is_diagnosed_without_effects`** (PC-6)
- **Without this test, the user** gets a traceback for bad final text, or could receive an altered substitute as a valid delivery.
- **Cases:** a lone surrogate in a final part, routes A and C.
- **Asserts:** non-success that names the text or encoding problem, no traceback, and no registration, staging or receipt. As in the existing A3, a nonzero exit and `blocked` both count.

**N3 `test_recover_native_unencodable_dispatch_text_by_route`** (PC-6)
- **Without this test, the user** gets a traceback on route A, or loses a valid route C recovery because of inert trailing text.
- **Route A:** a surrogate inside the compared body gives a controlled rejection with no effects.
- **Route C:** a surrogate only in the inert trailing text still recovers the exact bytes.

**N4 `test_recover_native_concurrent_commit_never_mixes_states`** (PC-7)
- **Without this test, the user** can receive as successful a text written after the child stopped being eligible.
- **Method:** a `sitecustomize` hook on `sqlite3.connect` in the product subprocess uses a statement trace to run one writer commit at a fixed point. This needs no product import.
- **Interleaving points:** between the session and message reads, and between the message and part reads.
- **Writer:** it atomically rewrites the final text and makes the session ineligible.
- **Journal modes:** WAL (the commit must succeed) and rollback journal (`database is locked` is allowed).
- **Coherent outcomes:** the original bytes staged, or a refusal with no effects. Staging the later text is the failure.
- **Guard against a false pass:** assert that the hook fired and record the writer's outcome. A hook that never fires is a fixture failure, not RED evidence.
- **Limits:** the hook depends on the observed table names and on Python `sqlite3`. I have not run this design.

**RED expectation:** the draft re-review reports tracebacks on the current code for the PC-5 and PC-6 cases, and a mixed success for PC-7. I did not reproduce either. Its route C inert-text row also shows a traceback today.

## 4. Postconditions without a new test

| PC | Verification |
|---|---|
| PC-1 | Contextual review of the pointer after it is materialized. |
| PC-2 | Recorded measurement commands and outputs, plus review. |
| PC-3 | Status, orientation and approval tests in §2.2, plus a scoped history diff. |
| PC-4 | Intake, frozen-reception and receive tests in §2.2, plus the equivalence matrix and its review. |
| PC-8 | A1 (store unchanged) and A7 (locked or unavailable records nothing). Release of the transaction and absence of internal retries need contextual review of the implementation; a test from outside the process cannot show them well. |
| PC-9, PC-10 | Reproducible counts and contextual review. |

PC-6 asks only for controlled handling of unusable text. No test here checks a refusal diagnosis under ASCII output; the reviewer should look at that path.

## 5. Inventory delta (projection, not applied)

**Rule:** `docs/suite-maintenance.md` §"Inventario vivo". The orchestrator materializes this after RED.

**Add to the existing `tests/test_021_004_native_result_recovery.py` record, under `assignments`:**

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

- **Provenance:** this AUDIT (attempt `021-008-audit-a1`), all four Añadir.
- **`pc-map.json`:** no change, since nothing is substituted.
- **Counts:** collected nodeids would go from 2232 to 2236. Modules (270) and map entries (31) stay the same.

**Integrity command:** `python3 scripts/cdad-suite.py validate` gave **rc=0**, `status: ok`, 2232 nodeids, 270 modules, 31 map entries. It also reports three existing placeholder targets and timing `pending`.

## 6. Evidence

All commands ran from the product root with `PYTHONDONTWRITEBYTECODE=1`. Each pytest run used `timeout 590 python3 -m pytest -q -p no:cacheprovider <modules>`; module names below omit `tests/` and `.py`.

| Run | Modules | Output |
|---|---|---|
| 1 | `test_021_004_native_result_recovery`, `test_019_004_received_intake`, `test_006_005_u2_opencode_module`, `test_006_005_u6fix4_native_selection`, `test_005_003_t1_compact_view`, `test_005_012_t5_approval_vigency`, `test_005_001_t1_role_approval`, `test_019_002_resting_orientation` | `87 passed in 383.76s` |
| 2 | `test_015_002_intake_guards`, `test_005_006_t2_intake`, `test_005_002_t5_bounded_output` | `20 passed in 12.18s` |
| 3 | `test_003_002_t1_receive`, `test_006_005_u1b_dispatch_entry`, `test_006_005_u4_single_entry`, `test_006_005_u6fix5_write_ahead` | `42 passed in 266.99s` |
| 4 | `test_015_001_frozen_reception` | `9 passed in 27.35s` |

- **Collection:** `python3 -m pytest -p no:cacheprovider --collect-only -q tests` reported `2232 tests collected`.
- **Packet checks:**
  - `cdad_packet.py intake … --received -` returned rc=0 (route C, `structural-dispatch`).
  - `render --request REQUEST.json | cmp - PACKET.md` matched.
  - `render --route C` matched the identification.
  - The spec hash `606f90b8…7d119` matched.

**Suite omission record:** **suite completa no realizada.** This is an audit during the cycle, under the epic 021 cadence and the test evidence policy. The selection was the 16 modules above (158 passed). I claim nothing about the other modules.

## 7. Limits and deviations

- **Intake input:** I ran `intake` on text I retyped into the command, not on a captured copy of the message. I therefore claim **no automated received-dispatch validation**; the manual render comparisons above stand.
- **Skill loaded against the packet:** I loaded the full `cdad-cycle` skill although the packet says not to. I took no instructions, scope or oracle from it.
- **Out-of-scope read:** I printed the first five lines of `scripts/cdad-suite.py` (its header docstring), an implementation path. It is not the code under change and did not shape any proposed test. I also ran that script and the packet CLI.
- **Recovery code:** I did not open or search the code under change. What I know of its behaviour comes from the spec and the re-review.
- **Not examined:** the live session store and its journal mode, and `tests/test_019_004_installed_intake.py`.

**Modified files:** none.
**Commit:** none; this text is for the orchestrator to materialize as `test-audit.md`.