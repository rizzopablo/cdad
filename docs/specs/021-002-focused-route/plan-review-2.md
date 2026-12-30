# Focused re-review: 021-002-focused-route (corrected draft spec)

**Object:** `docs/specs/021-002-focused-route/spec.md`, `draft-2`, sha256 `32fe0ce234231579b0a634e8a709bac1449bd7ad05ea6fb578287059db673686`
**Family and round:** draft, verification of correction round 1 of 2 (provisional maximum)
**Dictamen:** **B1 and B2 are closed, O1–O4 are resolved, and there are no blocking findings.** One new optional finding, N1. This is not an approval; that decision belongs to the competent approver.

## Closure of the round 1 blockers

### B1. Scope of the route: **closed**

| Closure condition | Evidence in the corrected draft |
|---|---|
| A contained executable or mixed fix is admitted | PC-1 admits executable, semantic-only and mixed corrections "on the same terms", including tooling and test maintenance. The design choice sets eligibility "by containment, not by product type". |
| Retained obligations are named by reference | PC-4 cites `stage-3-tdd.md` §"Routing by verification method" and matches it: independent test-writer, AUDIT / POST-AUDIT where applicable, RED, then GREEN by a separate implementer. PC-5 keeps proportional regression and independent result review. |
| Test ownership is clear | The test-writer may add or legitimately adapt tests. The producer never changes its acceptance oracle. |
| Ineligibility does not withdraw Trivial | Stated in PC-1, for Trivial and "any other mode". This is consistent with `plan.md:100`. |
| Promise A has executable examples | One eligible (local defect with reproducible failure) and one excluded (shared permission rule). |

- **Deferral:** the executable-route item is gone from §6, so it no longer needs a destination.
- **Practical gain:** PC-3 limits it to preparation, documentation and conditional consultation. It says no extra saving over a correctly calibrated Trivial execution is guaranteed.

### B2. Return to the full cycle: **closed**

Promise A now includes a case that loses eligibility during execution. Its acceptance requires the reviewer to establish the trigger, record, retained obligations, resumption stage and approval consequence. A declaration that omitted PC-2's mid-execution behaviour would no longer pass.

The worked case returns to discovery, which is consistent with PC-2's "earliest affected stage".

## Round 1 optional findings

| Finding | Result |
|---|---|
| O1. Structural checks not named | Resolved. Five modules are listed, and they match `021-001/spec.md:179–185`. All five exist. |
| O2. Comparison in the README | Resolved. PC-6 places it in `closure.md`, "not in README". See N1 for a consequence. |
| O3. "In one draft" ambiguous | Resolved: "one compact Trivial specification, plus corrections within the bounded rounds". |
| O4. Imprecise citation | Resolved: `docs/systemPatterns.md:211–212`. |

## New finding

**N1. The comparison has no named preparer or review moment.**
`Verdict: OPTIONAL` · `Bucket: m` · Consider · Axis: architecture
**Location:** PC-6, the verification of promise C, and §4 (invariant and acceptance)

- **Evidence:** the comparison moved out of the implementer's product and into the closure record. Acceptance still requires it to be "independently verified for closure". The draft does not say who prepares it or when the reviewer receives it.
- **Consequence:** if it is written after the result review, it needs one more review dispatch. `021-001` had a similar third review for its late pointer. No check is lost, so this does not block.
- **Suggestion:** when dispatching the result review, the orchestrator includes the prepared comparison text as an input. This can be handled in scheduling and needs no redraft.

## Regressions checked

- **Safeguards:** I found no waiver. Role separation, regression, contextual re-review, approval and closure are retained. An exempted draft review is never credited as performed.
- **Verification sufficiency:** adequate for the three promises. Promise B now traces both an executable and a mixed correction, which matches the wider scope.
- **Comparison:** the counts reproduce at `c99c091a`: 10 distinct packet IDs and 7 tracked files. The scenario arithmetic is correct (5 dispatches and 4 artifacts; an exemption removes one of each). PC-7 forbids extending the semantic example to executable work.
- **Numbering:** the move from six to seven postconditions is reflected in the acceptance section.
- **Correction maximum:** declared as 2, provisional, with a concrete justification updated for the new scope.

## Next step

**No finding continues the correction loop, so round 2 is not opened.** N1 needs only a disposition. No further draft verification is required for these bytes; the draft can go to the competent approver, who also adopts the maximum.

## Abstentions

- **Real savings:** I cannot judge time, token or read savings. No comparable executed unit exists, and the draft says so.
- **Final README wording:** it does not exist yet. Its brevity and fidelity belong to the result review.

## Evidence

- **Intake:** manual route C check. The received identification matches the output of `render --route C` by visual comparison. I did not run automated `intake`, because I had no verbatim file of the received message.
- **Packet validation**, with the CLI named in the dispatch:
  - `validate-request`: rc=0
  - `validate-packet`: rc=0
  - `render … | cmp - PACKET.md`: identical
- **Baseline commands:**
  - `git show c99c091a:docs/.cdad-state.json | grep -o '"packet_id": "021-001-[^"]*"' | sort -u | wc -l`: 10
  - `git ls-tree --name-only c99c091a:docs/specs/021-001-evidence-cadence`: 7 files
- **Correction diff:** `git diff 5fb00ec1 HEAD -- docs/specs/021-002-focused-route/spec.md`, read in full. That commit range touches only the spec and `docs/.cdad-state.json`.
- **Tests:** `python3 -B -m pytest -q -p no:cacheprovider` on the five listed modules: 23 passed in 0.67 s. This shows the selection runs on the current baseline. It is not evidence for the future README change. The full suite was not run.
- **Object digest:** matched the contract at the start and at the end.
- **Modified files:** none by this role. `docs/.cdad-state.json` was already modified when I started.
- **Commit:** none. HEAD examined: `a2c4b950`.