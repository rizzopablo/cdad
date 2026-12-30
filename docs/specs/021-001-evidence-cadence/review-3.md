# Focused result review: 021-001 `systemPatterns.md` pointer

**Object:** commit `bb94bf9f` (`docs/systemPatterns.md:848-851`, plus the new 021-001 entries in `docs/activeContext.md` and `docs/progress.md`), against spec `9147645b…`
**Round:** result family, correction round 1 of 2 already closed. This is the remaining Stage 5 check, not a new round.
**Verdict: 0 blocking, 2 optional.** PC-12 and PC-13 are met, and Promise D is supported within its declared limits. No finding continues the correction loop. The orchestrator decides acceptance.

## The pointer (Promise D)

| Requirement | Result | Evidence |
|---|---|---|
| Reaches its target | Met | It names `README.md` §«Evidence cadence for this repository». That heading exists exactly once (`README.md:182`), under "Maintaining CDAD itself". |
| Means what the spec requires | Met | It calls the README text this repository's "elección operativa" and the application of the general policy to developing CDAD. It keeps that distinct from the defaults for adopting projects. |
| Copies no cadence, command or budget | Met | The four added lines contain none, and they end with "no se reproduce aquí". The moment defaults just above them are older text describing the methodology. |
| Easy to find | Met | It sits in the paragraph about the evidence policy, in the file that `stage-3-tdd.md` names as a place for project commands. |
| One project owner | Met | Outside the README, the declaration is only referenced or summarized as history in the Memory Bank. |
| Separate write boundary | Met | The commit changes only the three Memory Bank files and the state file. |

**Consumer compatibility (PC-13):** I found no contradictory instruction.
- **General default next to the pointer:** the preceding sentence still says the full suite is "recomendada" at feature closure. The pointer now sends the reader to CDAD's specific choice. That choice fits the general rule, which allows a recorded omission.
- **Other consumers:** `suite-maintenance.md`, `ci-gate.md`, the role sources, and the stage and epic references defer to the same general policy. None requires a full run at every feature closure.
- **ADR-042 and ADR-043:** the pointer is consistent with both.

## Optional findings

Both can be fixed in the pending-wording update you already plan.

### O1. The test selection is recorded incompletely
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `docs/activeContext.md`, "Evidence" paragraph of the 021-001 entry; `docs/progress.md:15`, "Evidencia"; `review.md`, evidence table

- **Evidence:** both entries describe the selection as the five spec modules plus `test_role_packet_consumers.py`, then list "23 + 48 + 5 passed" for round 1. The 48 came from two modules that neither entry names: `test_010_002_documentary_role_integration.py` and `test_008_005_ci_gate.py`. The statement that the selection is "the focused modules above" is therefore inaccurate.
- **Consequence:** a reader cannot tell what the 48 tests covered, although PC-2 asks for the selection actually executed. The error under-reports and claims no false green, and `review.md` has the full detail, so it does not block.
- **Move:** name those two modules beside the 48, and state that they ran only in round 1, before the fix.

### O2. The feature is called closed while its status is still open elsewhere
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `docs/activeContext.md:9` and `:15`; `docs/progress.md:7` and `:15`

- **Evidence:** the new entries say "Closed" and "cerrada", but also say final acceptance is pending. The epic entry directly above in `activeContext.md` still says "**In progress:** `021-001-evidence-cadence`". The state file's latest recorded transition is `delivery`, not closure.
- **Consequence:** someone resuming the epic from `activeContext.md` gets two answers about 021-001. The pending wording alone would not fix line 9.
- **Move:** when closure is registered, update line 9 along with the pending wording. Until then, "Closed" is premature.

## Rest of the new entries

I found no other false statement. These points match their sources:
- **Identifiers:** the commits, the contract hash, and the B1, O1 and O2 outcomes.
- **Figures:** the historical cost, the 46–103 minute range and the 120-minute budget.
- **Reasons and limits:** the reasons given for the decisions, the deferred items and the feature queue.
- **Full suite:** the recorded omission and its limits.

The "pointer pending" sentences are now outdated, as you said, and I do not count them as findings.

## Abstentions

- **"Nothing published or installed":** I did not check remotes or the installation. The claim is consistent with the epic mandate.
- **Previously accepted matter:** not reopened, as instructed.

## Evidence

- **Intake:** route C, checked manually because I had no verbatim file of the received message. I do not claim automated intake. The identification matched the canonical render, and the execution context is schema version 2.
- **Files modified by this role:** none. `docs/.cdad-state.json` was already modified, with only the active-packet change for this review.
- **Commit:** none created. HEAD is `bb94bf9f965ad61c16dd38dbf42e68f64a17a395`.

| Command | Result |
|---|---|
| `cdad_packet.py validate-request` / `validate-packet` | rc 0 / rc 0 |
| `cdad_packet.py render \| cmp - PACKET.md` | identical |
| `python3 -B -m pytest -q -p no:cacheprovider` on the first selection | **28 passed in 11.20 s** |
| Same command on the second selection | **31 passed in 6.58 s** |
| `python3 scripts/cdad-doctrine-check.py --quiet` | rc 0 |
| `python3 scripts/cdad-suite.py validate` | rc 0 (inventory check, not test execution) |
| `git diff --check bb94bf9f^ bb94bf9f` | rc 0 |

**First selection:** the five modules in spec §5 plus `test_role_packet_consumers.py`. It includes `test_014_001_suite_evidence_defaults.py`, so **the rerun required by note N1 is done with the pointer in place**.

**Second selection:** four modules that mention `systemPatterns.md`:
- `test_006_004_u4_decisions_table.py`
- `test_006_004_b1_template_empty.py`
- `test_005_006_t5_acceptance.py`
- `test_005_006_t1_start_procedure.py`

The tests show no regression in those ten modules. The conclusion on Promise D rests on the contextual review.

**Full suite:** `suite completa no realizada`. This is a focused documentary check inside an epic, so nothing is claimed about other modules.

**Verification still required:** none for the pointer. If `systemPatterns.md` changes again, this check and the N1 rerun need repeating. Correcting only the two Memory Bank entries does not invalidate them.