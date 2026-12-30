# Plan review: 021-002-focused-route (draft spec)

**Object:** `docs/specs/021-002-focused-route/spec.md`, `draft-1`, sha256 `545f1f35ef4e210a2464a8e51daa3310259788e224ebc222df0e3e865a89b976`
**Family and round:** draft, round 1 of 2 (provisional maximum)
**Dictamen:** **returns for correction, with 2 blocking findings.** This is not an approval.

## Answer to the scope question

**Limiting the route to semantic documentary corrections does not satisfy the plan.** Small executable fixes must be admitted, with all their existing obligations. This needs no new methodology, because the existing rules already cover them:

- **Trivial covers code.** The calibration is defined first for executable work: "one paragraph + one failing test (for pending executable behavior; semantic-only work declares its acceptance criterion…)" (`stage-2-specification.md:165`). Semantic-only work is the alternative case. The draft adopts this calibration but drops its main case.
- **The obligations are already assigned.** `stage-3-tdd.md` §"Routing by verification method" (from line 148) covers all three cases:
  - Executable: independent test-writer (AUDIT / POST-AUDIT where applicable, then RED), then GREEN.
  - Semantic-only: production, then contextual review.
  - Mixed: both, each on its own part.
- **The README can cite that routing.** It does not need a new analysis of audit, test ownership and regression.

## Blocking findings

### B1. The route excludes most of what the plan asks for, and may narrow an existing mode
`Verdict: BLOCKING` · `Bucket: h` · Severity: Required · Axis: correctness
**Location:** spec lines 25, 33 (PC-1) and 77

**Evidence**
- The plan asks for "a proportional route for small, contained changes, reusing existing modes" (`plan.md:76`; also `plan.md:27`). It has no documentary restriction.
- PC-1 excludes every "executable or mixed" promise. It also excludes tooling, shared contracts and methodology defaults.
- Line 25 justifies this by saying executable changes would need new distinctions. The routing above already makes them.
- The draft's own maintenance precedent, `019-007`, is a contained fix to test selectors with combined verification (commit `b08d1ad8`, three test files). It would be refused entry.
- Line 77 defers executable routes without an owner or destination, and `021-003` does not cover them.

**Consequence**
- A maintainer with a one-point code or test fix gets no route.
- PC-1 and PC-2 send excluded work to "the ordinary cycle". A maintainer could read that as withdrawing the Trivial calibration that code fixes already have. That conflicts with "Every existing mode remains available" (`plan.md:100`).
- For the admitted class, the draft's own comparison (line 57) keeps all five ordinary dispatches unless the owner exempts the draft review. The practical gain is therefore small.

**Remedy**
- Define entry by containment, not by product type: one outcome, a known cause or source, known consumers, no open design decision, and a verification method already available.
- Then route by the promise's method, citing stage-3.
- For executable fixes, keep:
  - a failing test from an independent test-writer, with AUDIT / POST-AUDIT where applicable;
  - GREEN by a separate implementer who does not edit tests;
  - proportional regression under the `021-001` cadence;
  - independent result review.
- Changes to methodology defaults, permissions or shared contracts can stay excluded.
- PC-1's "without changing an oracle" must still allow the test-writer to add or legitimately adapt a test. The ban on the producer editing its oracle stays.

**Closure condition**
- PC-1, PC-3 and PC-4 admit a contained executable or mixed fix and name its retained obligations by reference.
- The text says that ineligibility does not remove the existing Trivial calibration.
- Promise A's acceptance includes an eligible executable example and an excluded one.
- Alternatively, <owner> expressly approves the narrower scope as a plan change, and the deferral gets a destination.

### B2. The return to the full cycle has no acceptance criterion
`Verdict: BLOCKING` · `Bucket: m` · Severity: Required · Axis: correctness
**Location:** spec line 35 (PC-2) against line 37 (verification of promise A)

**Evidence**
- PC-2 promises stop triggers, a recorded reason, retained evidence and obligations, a resumption stage and renewed approval.
- The acceptance check only classifies two cases at entry: one eligible and one excluded. A declaration that omitted all of PC-2's mid-execution behaviour could still pass it.
- Promise B's mapping does not clearly cover this either. It addresses reductions and retained responsibilities.
- "Escalation back to the full cycle" is one of the three elements the plan names (`plan.md:76`). An insufficient verification must return for correction (`stage-2-specification.md`, "Sufficiency of verification (PC-2)").

**Consequence:** the safeguard for a small change that turns out not to be small could be missing or ambiguous, and the unit would still be accepted.

**Closure condition:** promise A's acceptance adds at least one case that starts eligible and loses eligibility during execution. The reviewer must be able to trace the trigger, the record, what is retained, the stage resumed and whether approval is renewed.

## Optional findings

- **O1. Structural checks are not named.** `Verdict: OPTIONAL` · `Bucket: m` · Nit. Line 69 requires "applicable structural checks" without listing them. The same README surface had an explicit list in `021-001` (`spec.md:181–185`), including `test_005_006_t4_readme.py`. Name the selection or cite that list.
- **O2. The historical comparison may not belong in the README.** `Verdict: OPTIONAL` · `Bucket: m` · Consider. PC-5 and PC-6 put packet counts and their caveats into what line 13 calls "one short declaration". An operator does not need them to use the route. Consider keeping the comparison in the unit's closure, with a link at most.
- **O3. "In one draft" is ambiguous.** `Verdict: OPTIONAL` · `Bucket: m` · Nit. Line 45 could be read as forbidding a redraft after a blocker. "One compact draft, plus corrections within the bounded rounds" avoids that.
- **O4. One citation is imprecise.** `Verdict: OPTIONAL` · `Bucket: h` · Nit. `docs/systemPatterns.md:212` is only the end of the delegation bullet. Cite `211–212`.

## What I checked

| Aspect | Result |
|---|---|
| Observed baseline (PC-5) | Reproduced at `c99c091a`: 10 distinct packet IDs with the stated role breakdown, within lines 51158–51743, and 7 tracked files |
| Scenario arithmetic | Correct: 5 dispatches and 4 artifacts; an exemption removes one of each |
| Other cited mechanisms | The passages I read support the claims, except for the scope conclusion in B1 and the precision issue in O4 |
| Weakened checks | No waiver found for the admitted class. Result review, contextual re-review, role separation and approval are retained, and an exemption is not presented as a review |
| Promise B verification | Sufficient for its current scope; the mapping must be extended after B1 |
| Promise C verification | Sufficient, with honest limits |
| Correction maximum | Declared as 2, provisional, with a concrete justification |

**Next step:** B1 and B2 continue the correction loop within round 1. B1 changes the design, so the corrected draft needs a focused re-review. If that re-review finds issues that continue the loop, it opens round 2, the last one allowed.

## Abstentions

- **Authority to narrow the plan.** I do not decide whether the orchestrator's delegation covers approving a narrower scope than `plan.md:76`. If the narrow scope is kept, I recommend taking it to <owner>.
- **Real savings.** I cannot judge time, token or read savings. No comparable executed unit exists, and the draft says so.

## Evidence

- **Intake:** manual route C check. The received identification matches the CLI's `render --route C` output by visual comparison. I did not run automated `intake`, because I had no verbatim file of the received message.
- **Packet validation**, using the CLI named in the dispatch with `--project-root .`, the declared execution context and the request:
  - `validate-request`: rc=0
  - `validate-packet`: rc=0
  - `render … | cmp - PACKET.md`: 0 (identical)
- **Baseline commands:**
  - `git show c99c091a:docs/.cdad-state.json | grep -n '"packet_id": "021-001-'`
  - `git ls-tree --name-only c99c091a:docs/specs/021-001-evidence-cadence`
- **Object digest:** `sha256sum` matched the contract at the start and at the end.
- **Tests:** none run. This is a draft review with no product change to test.
- **Modified files:** none by this role. `docs/.cdad-state.json` was already modified when I started, and its diff changed during the review through no action of mine.
- **Commit:** none. HEAD examined: `fa41ddb7`.