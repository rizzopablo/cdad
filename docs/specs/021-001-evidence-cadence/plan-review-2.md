# Plan review: 021-001 evidence cadence, draft-2 (focused re-review)

**Reviewed object:** `docs/specs/021-001-evidence-cadence/spec.md`, SHA-256 `c97e23b03c16236f35c5447ec33333029344d03fcc3456c9edf0e299bf34a35c`. The digest was the same before and after the review.
**Round:** verification of correction round 1 of 2, draft family.
**Dictamen: B1 and B2 are closed. 0 blocking, 2 optional, 2 abstentions.** I found no review obstacle to submitting the draft for approval. This review does not approve it or authorize implementation.

No finding continues the correction loop, so round 2 is not opened. Both optional findings can be handled in the Stage 5 handoff without changing the draft.

## Closure of the blocking findings

### B1. Execution strategy: closed

| Condition | Result | Evidence |
|---|---|---|
| One ordinary strategy, with its reason | Met | PC-11 (`spec.md:124`) names two sequential halves because of load-dependent failures. Both epic 020 closures support this. The two file lists must be disjoint and cover the current collection exactly once. |
| Single-process limit stated | Met | `spec.md:116` says the single command is not the ordinary shape, and `spec.md:126` requires its load limitation to be disclosed. |
| `parallel` and CI routes placed | Met | `spec.md:126` says when each applies and that neither is the ordinary local route. |
| Cost tied to its execution shape | Met | PC-9 (`spec.md:120`) attributes 73 min 47 s to two sequential halves. The figures match the `020-002` closure. |

The strategy is compatible with ADR-043, which makes `parallel` a separate subcommand and keeps the serial path available. The verification is now sufficient because its criterion requires a strategy consistent with the sources and complete coverage.

### B2. Project documents and discovery: closed

| Condition | Result | Evidence |
|---|---|---|
| `systemPatterns.md` points to the README without copying it | Met | `spec.md:40`, PC-12 (`spec.md:140`) |
| Author of the pointer named | Met | The Stage 5 scribe drafts it and the orchestrator materializes it. |
| Pointer included in Promise D's acceptance | Met | `spec.md:146` requires the materialized pointer and says a proposed one is insufficient. Section 5, step 6 adds a focused check if the review came first. |
| `suite-maintenance.md` and `ci-gate.md` disposed of | Met | `spec.md:41–42` leaves both unchanged, with reasons. |

Leaving those two documents unchanged is sound. "Recommended" allows a recorded omission, so an epic feature can comply with both texts. `ci-gate.md` does not require the gate at every feature closure. PC-13 no longer excuses conflicts in advance: it requires a check of the instruction a maintainer actually obtains.

## Regression check

| Area | Result |
|---|---|
| PC-3 | No regression. It now states what to record when authorization is missing, consistent with `stage-3-tdd.md`. |
| PC-8 | No regression. The directory conditions and silent fallback match `tests/product_staging.py:43–52` and `suite-maintenance.md`. |
| PC-9 and PC-10 | No regression. The 46–103 minute range matches `ci-gate.md:69`. The 120-minute budget covers both halves and stays distinct from a measurement or an authorization. |
| PC-11 to PC-13 | No regression; see B1 and B2. |
| PC-14 | No regression. The README change and the Stage 5 pointer have separate write boundaries. |
| Merged invariants | No commitment lost. Former INV-1 and INV-2 are in row 3 of section 4, INV-3 in row 1, and INV-4 and INV-5 in row 2. |

The earlier optional findings O1 to O5 are also addressed.

## Optional findings

### N1. The pointer lands after the regression that reads its file
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `spec.md:173`, `spec.md:176`; `tests/test_014_001_suite_evidence_defaults.py:62`

That test module lists `docs/systemPatterns.md` among the documents it covers. The pointer is written in Stage 5, probably after the focused regressions have run. Step 6 asks for a contextual check of the pointer but does not mention repeating this test.

**Consequence:** the closure could cite a green result that predates the final text. PC-5 to PC-7 already require fresh evidence after invalidation, so this does not block.
**Move:** in the Stage 5 handoff, ask for this module to run again after the pointer is materialized.

### N2. The approver of the pointer is not named
**Verdict: OPTIONAL | Bucket: m | Severity: Consider**
**Provenance:** `spec.md:40`, `spec.md:140`; `stage-5-merge.md:206`; `execution.md`, delegation terms

The spec says "applicable approval". The Stage 5 reference says the decision to approve the Memory Bank belongs to the user and cannot be delegated. The epic grant lets the orchestrator approve "evidence and closure", but does not mention the Memory Bank. Promise D now depends on this step.

**Consequence:** the question could surface at closure and delay it. The contract is not wrong, because it defers to whichever approval applies.
**Move:** the orchestrator records before Stage 5 whether the grant covers this approval, or asks <owner>.

## Abstentions

- **Future README and pointer wording:** neither exists yet. Whether they leave any contradictory instruction must be judged in the result review.
- **Future full-suite result and present duration:** not judged. No full run was executed or required here.

## Evidence

- **Intake:** route C. I validated the dispatch manually because I had no verbatim file of the received message, so automated intake is not claimed. The identification matched the canonical render, and the execution context is schema version 2.
- **Modified files:** none by this role. `docs/.cdad-state.json` was already modified when I first checked.
- **Commit:** none. HEAD is `09ffd95c`; since the draft's snapshot `1b609fd5`, only the spec and the state file changed.

| Command | Result |
|---|---|
| `cdad_packet.py validate-request` | rc 0 |
| `cdad_packet.py validate-packet` | rc 0 |
| `cdad_packet.py render \| cmp - PACKET.md` | identical |
| `cdad_packet.py render --route C` | rc 0, identification matched |
| `python3 scripts/cdad-suite.py validate` | `status: ok`, 2216 nodeids collected; exit code not captured separately |
| `python3 -B -m pytest -q -p no:cacheprovider` on the five modules listed at `spec.md:181–185` | **23 passed in 0.49 s** |

The test result is a baseline before the change, not evidence for the future product.

**Full suite:** `suite completa no realizada`. This is a focused draft re-review; only the five modules above ran.