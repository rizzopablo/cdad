# Draft re-review: `021-003-lean-administration`

**Object:** `docs/specs/021-003-lean-administration/spec.md` (`draft-plan`, form spec, draft-2), sha256 `8c4bfac8cd9c798b9c8eb45f57bf2ecdad1e089649e32432ec0bd4d3a5eb0e53`
**Round:** draft family, verification of correction round 1 of a provisional maximum of 2

**Dictamen: 0 blocking findings, 1 new optional.** B1 is closed, O1–O3 are resolved, and I found no regression that breaks the contract. Recording PC-3, PC-5 and PC-6 as Missing does not block the handoff to the scribe. This is not an approval.

## Blocking

None.

## Closure of the round 1 findings

| Finding | Result | Evidence in draft-2 |
|---|---|---|
| **B1** independent review of the entries | **Closed** | See the breakdown below. |
| **O1** epic summaries | Resolved | The scribe drafts both and the orchestrator updates them in place (`:41-42`). They are "living status, not protected history" (`:44`). PC-3 requires it (`:58`). |
| **O2** failed reduction | Resolved | It "leaves PC-5 unmet and goes to adjudication", and reporting it does not satisfy the promise (`:70`). |
| **O3** scribe reading | Resolved | Full diff, plus current and relevant Memory Bank sections, expanding on doubt (`:64`). This fits the scribe handoff, which lists those files as context without requiring a complete read (`handoff-prompts.md:701-705`). |

B1's closure condition, part by part:

- **Who:** the independent reviewer, in one focused review. The orchestrator's materialization check expressly does not replace it (`:40`, `:52`).
- **On which inputs:** the approved spec, Stage 4 report, approved drafts, actual Memory Bank diff with both summaries, closure, baseline, and final commands, revisions and outputs (`:52`).
- **When they exist:** after the scribe's drafts and their approved materialization (`:52`).
- **Closure waits:** registration requires independent support for all six postconditions (`:52`).

## Is "Missing" compatible with the Stage 4 exit gate?

**Yes. It does not block the handoff to the scribe.**

- **What the gate asks:** every promise needs a closure category, and none may be accredited on missing evidence (`stage-4-review.md:216`). Missing is one of those categories (`:80`). The spec assigns it and calls the three postconditions "pending and unaccredited" (`:50`), so both halves are met.
- **What Missing prevents:** accreditation (`stage-4-review.md:84`). That text does not forbid moving to Stage 5, and the spec holds back closure until the evidence exists.
- **Why it is the accurate category:** the evidence can only be produced in Stage 5. If Missing barred the handoff, no promise about the scribe's output could ever be completed.
- **Precedent:** `021-001/review.md:45` recorded Promise D as "README part supported; not yet closed". The Stage 4 gate was registered, then the scribe, the third review and the closure followed, in that order.
- **No mechanical obstacle found:** a search of the cycle scripts for the category terms found nothing that enforces them at this gate.

**Limit:** this holds only for evidence that cannot exist before Stage 5. If PC-1, PC-2, PC-4 or the measurement method came out Missing or Failed in Stage 4, the ordinary gate would apply. The spec says so at `:50`.

## Optional

### O4. The closure must change after its final review, and the spec does not limit that edit
**Verdict: OPTIONAL | Bucket: m | Severity: Consider**
**Provenance:** `spec.md:52`, `:56`, `:58`

- **Evidence:** the focused review examines the closure and the entries. PC-1 also puts gates and verification results in the closure, which includes that review's own verdict. The verdict can only be added afterwards. Likewise, the summaries must show the feature as completed before closure is registered.
- **Consequence:** a later edit could go beyond recording the verdict without anyone noticing. A reviewer could also report "Closed" as premature, as happened in `021-001/review-3.md`, O2. The review report itself keeps the evidence, so this does not block.
- **Move:** add one sentence. After the focused review, only its outcome and the closure registration are added; any other change to the reviewed text returns to that review. The completed wording is reviewed as the text that takes effect at registration.

This can be applied or discarded at approval. It does not justify another round.

## Regressions checked

- **Scope of the correction:** the draft-1 to draft-2 diff touches only the review sequence, the epic summaries, PC-3 to PC-6, their evidence, the scribe reading and the round status. The consumer decisions keep their outcome.
- **"No new gate" (`:104`):** respected. The post-scribe check is an ordinary reviewer dispatch, already used in `021-001`.
- **Measurement:** the extra dispatch is counted separately from corrections (`:71`, `:90`). Epic summaries are excluded from the byte comparison on both sides, so updating them does not distort PC-5.
- **Baseline entries:** they still reproduce at 2,425 and 1,440 bytes.
- **Correction maximum:** declared as 2 per family, provisional, with a concrete justification (`:119`).

## Sufficiency of verification

| Promise | Assessment |
|---|---|
| A (PC-1, PC-2) | Sufficient, through the Stage 4 review |
| A (PC-3) | Sufficient, through the focused review of the real entries |
| B (PC-4) | Sufficient within its declared limit |
| C (PC-5, PC-6) | Sufficient: method in Stage 4, final figures in the focused review |

## Round status

No finding continues the correction loop, so round 2 is not opened. I require no further verification of this draft. Editing it for O4 would change the digest, and this verdict covers only the bytes named above.

## Abstentions

- **Session figures in `baseline.md`:** their source is a local database outside the repository, so I could not verify them.
- **Actual reading savings:** the evidence cannot establish them, and the spec says so.
- **Automated intake:** not run, because I had no verbatim file of the received message. I validated Route C manually and do not claim automated validation.

## Evidence

- **Modified files:** none by me. `docs/.cdad-state.json` was already modified when I started.
- **Commit:** none. HEAD is `ca4457f3982e32eb21511ab8dc2394638b948137`, and the reviewed spec matches it.
- **Tests:** none run; this is a draft review.

| Command | Result |
|---|---|
| `cdad_packet.py render --project-root . --execution-context … --request … \| cmp - PACKET.md` | identical, rc 0 / 0 |
| `cdad_packet.py render … --route C` | rc 0; matches the received identification by visual comparison; context schema v2 |
| `sha256sum docs/specs/021-003-lean-administration/spec.md` | matches the contract |
| `git diff --word-diff=plain a703cfed ca4457f3 -- <spec>` | correction reviewed in full |
| `git show 61b65cfb:<file> \| sed -n … \| wc -c` | 2425 and 1440 |
| `python3 scripts/cdad-doctrine-check.py --quiet` | rc 0 |