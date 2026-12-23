# Stage 4 review: 021-005-minimal-verified-fix-cycle (result family, round 1 of 2)

## Verdict

**I found no blocking findings in the product diff or the execution trace.** There are three optional findings, and none of them continues the correction loop, so round 2 is not opened.

**The feature is not ready to close.** The `docs/systemPatterns.md` pointer that PC-1 requires doesn't exist yet. The spec places it in Stage 5, so it is pending work rather than a GREEN defect. This is not an approval.

## Intake

- **Route C, checked manually:** `validate-request` returned rc=0 and the full render is byte-identical to `PACKET.md`. The `render --route C` values match the identification I received, and the spec digest matches.
- **`intake` was not run:** I had no verbatim file of the received message and did not retype one. I don't claim automated validation of the dispatch.

## Findings

### O1. The README asks for correlation data that doesn't exist yet
`Verdict: OPTIONAL` · `Bucket: h` · Nit · Readability
**Location:** `README.md`, "Native recording and traceability" bullet

- **Evidence:** the bullet says to "retain its correlation data before dispatch". The child session ID only exists once the dispatch returns. `handoff-prompts.md:119-126` separates the two steps: choose the attempt ID and instant first, then keep the returned session ID.
- **Consequence:** small. Someone following only the README could miss the returned ID, but the bullet links to the correct procedure. The wording comes from spec §3.4, so the implementer followed the contract.
- **Suggestion:** "retain its correlation data as that procedure specifies".

### O2. The eligibility note doesn't mention the focused-route exclusions
`Verdict: OPTIONAL` · `Bucket: m` · Consider · Correctness
**Location:** `docs/.cdad-state.json`, RED gate note (commit `fe118612`)

- **Evidence:** the note covers all six conditions, the carrying unit and the authorization. It doesn't say that the existing exclusions were checked, although the new README text says they still apply.
- **Consequence:** the first real example is slightly less complete than the rule it demonstrates. I checked the exclusions against this one-line fix and none applies, so eligibility stands.
- **Suggestion:** add one sentence in `closure.md`; no new record is needed.

### O3. The correction's records don't say how its result was recovered
`Verdict: OPTIONAL` · `Bucket: m` · Consider · Traceability
**Location:** `docs/.cdad-state.json`, `implementer-green-002` delivery note (commit `c8e6ec53`)

- **Evidence:** the `test-writer-red-001` note says "native recovery"; the two implementer delivery notes don't. The ledger shows a session verified against the store, and the staged file and receipt exist. Those records don't distinguish `--recover-native` from explicit delivery.
- **Consequence:** reception is proven, but the use of 021-004 for this step is only inferred. PC-6 and PC-11 require it "when applicable" and allow other modes, so no promise fails.
- **Suggestion:** state the mode actually used in `closure.md`.

## Promise A: recognizing a contained post-closure fix

I applied the README text to the cases in the spec:

| Case | Result |
|---|---|
| The reported README defect | Eligible; `021-005` covers it explicitly |
| Unresolved impact or unreliable test | Shortcut stops, reason recorded, existing route continues |
| Eligible, but no active unit | Authorized unit opened before dispatch, or stop and escalate |
| Unrelated active unit | Cannot carry the fix |

| PC | Category | Basis |
|---|---|---|
| **PC-1** | README part **supported**; pointer **missing (pending Stage 5)** | All six conditions and "evaluate first" are present. `docs/systemPatterns.md` has only the existing cadence pointer. |
| **PC-2** | **Supported within declared limits** | Exclusions, approval, stop and escalation are kept. The originating feature stays closed. |
| **PC-3** | **Supported within declared limits** | The section applies to this repository only, and the text keeps every other mode. |

## Promise B: less repeated work, same safeguards

| PC | Category | Basis |
|---|---|---|
| **PC-4** | **Supported within declared limits** | One approved spec is pinned by path and digest, and the dispatch content is listed. The wording also resolves draft note N1: an active unit uses its own approved spec. |
| **PC-5** | **Supported within declared limits** | Test-writer, AUDIT and RED obligations, isolated implementer, protected oracle, regression, review and closure are all retained. This agrees with `stage-3-tdd.md:148-158` and `re-entry.md:195-207`. |
| **PC-6** | **Supported within declared limits** | Staging is kept distinct from reception, and other delivery modes remain (see O1). |
| **PC-7** | **Supported within declared limits** | Only the usual reports, receipts and state entries were used. I found no parallel spec, new schema or new command. |

I found no conflict with the 021-002 focused route, the 021-003 closing evidence convention, 021-004 recovery or stage-3 routing.

## Promise C: the real correction

| PC | Category | Basis |
|---|---|---|
| **PC-8** | **Supported** | The independent run on `beaabbda` fails with `README.md:428` as the only offender. I reproduced that failure on an export of `dcb99508`. |
| **PC-9** | **Supported** | The order is correct and the verifier is unchanged (`f7f6b4a7…`). |
| **PC-10** | **Supported within declared limits** | The path is now `<skill-dir>/scripts/cdad_packet.py status`. It keeps `status` and agrees with `orientation.md`. |
| **PC-11** | **Supported by this review**, once it is received | Before/after evidence, route use and boundaries were checked (see O3). |

**Sequence (local time, -03:00):**

| Time | Event |
|---|---|
| 04:25:45 | README extension committed (`dcb99508`) |
| 04:28:52 | Pre-fix report received |
| 04:29:05 | RED gate and eligibility decision committed (`fe118612`) |
| 04:29:23 | Correction packet created |
| 04:32:34 | Fix committed (`db471912`) |
| 04:33:11 | Correction result received |

- **The route was used, not bypassed.** The correction packet carries the finding, evidence, decision, authorization, boundary, verifier and stop conditions. Its write scope is `README.md` only.
- **Records match.** The seven reports or reviews received so far have the same digests as their materialized files where I compared them: audit, RED, both GREEN reports and both plan reviews. The approved spec differs from the received draft only in its status line.
- **Receipt limits.** The correction receipt says `scope_validation: unknown` and `run_evidence_status: not-provided`. I therefore relied on the Git diff and my own runs for scope and test evidence.

## Scope check

- The product diff from `a199c3e5` is `README.md` only: 79 insertions, then one changed line.
- Nothing changed in `tests`, `skills`, `sources`, `agents`, `scripts`, `build` or `install.sh`. The other changed files are this unit's records and the epic's plan and execution files.
- The epic remains open. I saw no sign of an installation or push, but I can't rule out a push from local data alone.

## Commands and outputs

Tests ran from the product root with `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider -q <selection>`.

| Selection | Result |
|---|---|
| Focal test, current tree | `1 passed in 0.08s` |
| Focal test, export of `dcb99508` | `1 failed in 0.10s`, only `README.md:428` |
| Focal test, export of `db471912` | `1 passed in 0.08s` |
| `tests/test_005_006_t6_owner_reviewfix.py` | `5 passed in 0.11s` |
| `tests/test_005_006_t4_readme.py` | `2 passed in 0.11s` |
| `tests/test_014_001_suite_evidence_defaults.py` | `4 passed in 0.14s` |
| `tests/test_013_001_criterion_coherence.py` | `5 passed in 0.10s` |
| `tests/test_013_002_live_inventory.py` | `7 passed in 0.13s` |
| `tests/test_021_004_native_result_recovery.py` | `10 passed in 69.32s` |

- `python3 scripts/cdad-suite.py validate` reports `status: ok`; its separate `timing` block says `pending`.
- `git diff a199c3e5 HEAD --check -- README.md` returned rc=0.
- **Adverse output:** the same check over the whole range returned rc=2. It flags trailing spaces on `spec.md` lines 3-5. These are Markdown line breaks in the approved contract, so I don't treat them as a defect.
- **Suite completa no realizada:** this is a feature inside an open epic. These results say nothing about the rest of the suite.

## Pending before closure

1. Receive this review and record what is decided on O1–O3.
2. Add the `docs/systemPatterns.md` pointer beside the cadence pointer, without copying the rule.
3. Rerun `tests/test_014_001_suite_evidence_defaults.py` after that edit, because it reads the file (N2).
4. Complete the Memory Bank drafts, their approval and `closure.md`, including the suite omission record.
5. Obtain the independent post-scribe/closure review of the pointer's position, target and lack of duplication.

If O1 is applied, the README changes, so the focal test, the t6 and t4 modules and a focused check of that sentence need to run again.

## Abstentions

- **Exact recovery command for the correction:** I did not read the runtime session store, which is outside my read scope.
- **Following the route with no active unit:** this was only checked by reading the text, as the spec declares.
- **Future compliance and behavior in other runtimes:** not established by this evidence.

## Role report

- **Modified files:** none in the repository. `docs/.cdad-state.json` was already modified; its diff only registers this packet. I deleted my temporary exports under `/tmp/opencode/r5`.
- **Commit:** none. Reviewed HEAD: `c8e6ec535ca589910dc942243dedc3c889aa2ad0`.