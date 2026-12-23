# Draft review: `021-003-lean-administration`

**Object:** `docs/specs/021-003-lean-administration/spec.md` (`draft-plan`, form spec, draft-1), sha256 `b05f9e273576206c1dcf19425273ff594f7a63408751125aba012f38de5d36f6`
**Round:** draft family, initial assessment, round 1 of a provisional maximum of 2

**Dictamen: 1 blocking finding, 3 optional.** The direction is sound: the remove, shorten and keep decisions are supported by their consumers, and I found no loss for recovery, approvals or committed checks. What fails is the verification of PC-3 and PC-5. They are accepted on Memory Bank entries that no independent reviewer is scheduled to see. This is not an approval.

## Blocking

### B1. The compact entries are never clearly given an independent review
**Verdict: BLOCKING | Bucket: h | Severity: Required**
**Provenance:** `spec.md:40-42`, `:52`, `:54`, `:65`, `:67`

- **Evidence:**
  - PC-3 needs the approved entries to agree with the reviewed result. PC-5 needs the narratives gone without dropping required content. Both are judgements about the finished text.
  - Line 54 lists as evidence an "independent review against §2, approved scribe drafts, closure and resulting Memory Bank diff". Those items exist only after the scribe runs in Stage 5.
  - The only independent review the spec assigns is the ordinary one of "the convention, sources and measured comparison" (`:40`). It happens in Stage 4, before the scribe.
  - After that, only the orchestrator checks the entries (`:54`), and it is also the one that materializes them. Line 67 likewise limits independent review to the "available comparison" and leaves the final figures to the orchestrator.
  - The Stage 4 exit gate requires a closure category for every committed promise before handing off to the scribe (`stage-4-review.md:216`). PC-3 and PC-5 cannot have one at that point.
- **Consequence:** shortening could silently drop a decision, a trade-off or a debt disposition. That is the main risk of this feature ("Lean removes a record that recovery needs", epic plan), and no independent check would catch it. The unit would close with either missing evidence or the author's own check presented as a review.
- **Precedent:** `021-001` had a separate focused review after the scribe (`review-3.md`). It found two real errors in the new entries, an incomplete test selection and a contradictory open/closed status.
- **Move:** name one focused independent review after the scribe drafts and before closure is registered. It covers PC-3, the final PC-5 figures and PC-6. Say that the Stage 4 review covers PC-1, PC-2 and PC-4 plus the measurement method, and that the other promises remain pending until the later check. Count this extra dispatch separately in PC-6, not as a correction.
- **Closure condition:** the spec states who independently reviews the actual entries, the closure and the final figures, on which inputs, and at a point when they exist. It also states that closure waits for that result.

## Optional

### O1. The "current status" lines outside the new entries have no explicit owner
**Verdict: OPTIONAL | Bucket: m | Severity: Consider**
**Provenance:** `spec.md:44`, `:51-52`; `docs/activeContext.md:7-9`; `docs/progress.md:7`

- **Evidence:** both files have an epic summary that says `021-003` is queued. PC-2 covers current status in `progress.md`, but nothing mentions the summary in `activeContext.md`. Meanwhile, line 44 protects "existing Memory Bank history".
- **Consequence:** the file could contradict itself about `021-003`. The same defect was reported as O2 in `021-001/review-3.md`.
- **Move:** say that both epic summaries are updated in place and are not protected history.

### O2. PC-5 does not say what happens if the reduction fails
**Verdict: OPTIONAL | Bucket: m | Severity: Consider**
**Provenance:** `spec.md:64`, `:67`

- **Evidence:** PC-5 promises fewer bytes, then says a failed reduction "is reported". Acceptance requires that "the reduction meets PC-5".
- **Consequence:** a reader could take reporting the failure as meeting the promise. Under `stage-4-review.md:84`, declaring a limitation does not turn it into success.
- **Move:** add that a failed reduction leaves PC-5 unmet and goes to adjudication.

### O3. The guidance leaves the scribe's Memory Bank reading unclear
**Verdict: OPTIONAL | Bucket: m | Severity: Consider**
**Provenance:** `spec.md:26`, `:58`; `handoff-prompts.md:701-705`

- **Evidence:** the scribe's handoff lists the current Memory Bank files as context without saying whether they must be read whole. `activeContext.md` alone was 628,073 bytes in the baseline. PC-4 gives priority to "explicitly required complete reads" without saying whether this is one.
- **Consequence:** the largest files involved in closing a unit could be treated as mandatory full reads, which would cancel much of the practical benefit.
- **Move:** state how PC-4 applies here. For example, the full diff is required, while the Memory Bank is read by current and relevant sections, expanding on doubt. If the owner reads the source differently, say so and defer it.

## Checks requested

| Question | Result |
|---|---|
| Fidelity to the epic plan | Supported. It measures reads, records and re-dispatches, removes a shown duplicate, and stays within CDAD. It uses the `021-001` cadence without redefining it, and does not claim epic closure. |
| Remove the repeated narratives | Supported. The three copies exist. I found no script or test that parses the prose of these entries. State detection needs only that the entry exists, and closure pins the path and digest of `closure.md`. |
| Shorten both living entries | Supported. PC-2 keeps the scribe's required decisions, trade-offs, debt and next feature. |
| Keep `stage_history` | Supported. Approval lookup reads it directly (`cdad_packet.py:3051-3083`). |
| Keep receiver validation and correction dispatches | Supported. The evidence shows repeated commands, not that they are equivalent or unused. |
| Deferrals | Justified. Each needs tooling, instruction changes or a recovery contract. |
| Reduction real and measurable | Real but modest. The two dedicated evidence paragraphs total 812 of 3,865 bytes, about 21%. Further savings depend on shortening the delivery and review text. The spec properly reports closure size separately and claims no runtime saving. |
| Correction maximum | Declared as 2, provisional, with a concrete justification. |

**Baseline figures:** all reproduce at `61b65cfb`: 2,425 + 1,440 bytes of entries, 3,040 bytes of closure, 7 packet IDs and 5 tracked files. The two re-dispatches match `baseline.md`.

## Sufficiency of verification

| Promise | Assessment |
|---|---|
| A (PC-1, PC-2) | Sufficient for the README convention. |
| A (PC-3) | **Insufficient** until B1 is closed. |
| B (PC-4) | Sufficient within its declared limit. O3 would make it clearer. |
| C (PC-5) | **Insufficient** for the final entries until B1 is closed. |
| C (PC-6) | Method sufficient; the final figures depend on B1. |

## Round status

B1 continues the correction loop, so it needs one corrected draft and a focused re-review of B1 and any regressions from the fix. The optional findings can travel in the same correction and do not justify a round on their own. I authorize no extra round.

## Abstentions

- **Session figures:** I could not verify the tool calls, the characters returned, or the claim that all 16 sessions ran validation. Their source is a local database outside the repository, as `baseline.md` states.
- **Actual reading savings:** the evidence cannot establish them, and the spec says so.
- **Automated intake:** I did not run it, because I had no verbatim file of the received message. I validated Route C manually: the full render was byte-identical to `PACKET.md`, and the regenerated identification matched the received one by visual comparison.

## Evidence

- **Modified files:** none by me. `docs/.cdad-state.json` was already modified when I first checked `git status`.
- **Main commands:**
  - `cdad_packet.py render … | cmp - PACKET.md` returned `RENDER_OK`.
  - I also ran `render --route C`, `cdad_packet.py status`, the measurement commands from §5 of the spec, `sha256sum`, and targeted `grep` and `sed` reads of the cited sources.
- **Tests:** none run. I only confirmed that the three regression modules and the two intake modules exist.
- **Commit:** none. The repository was at `a703cfed`.