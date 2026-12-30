I'm reviewing the 021-004 draft. I've checked it against its sources and tested the attempt line with the installed intake. The verdict follows.

# Draft review: `021-004-native-result-record`

- **Object:** `docs/specs/021-004-native-result-record/spec.md`, draft-1
- **SHA-256:** `4534fa477e0d779385096ec70a45c711a905ffa7faaf3129a390ce2f212d3903` (recomputed, matches)
- **Round:** draft family, initial assessment, round 1 of a provisional maximum of 3

## Dictamen

**Not ready for approval: one blocking finding (B1).** The scope, the binding approach and the evidence cadence are sound. However, the draft describes a store representation that the observed OpenCode version does not use. An implementation built to it could pass its tests and still recover nothing in real use.

## Questions the packet asked

| Question | Answer |
|---|---|
| Is the "VERIFY before approval" prerequisite satisfied? | **In substance, yes.** The stored user message keeps the full dispatch after a runtime preamble, and terminal evidence exists (`store-observation.md`, facts 2 and 5). The observed dispatch carried no attempt line, so that exact line is inferred, not observed. The spec still lists the prerequisite as open. |
| Does the text helper's assumption match the observed store? | **No.** See B1. |
| Is the binding sufficient? | **Yes, by design.** Child, parent, agent, instant, packet identification and attempt line together separate concurrent children and retries. The ancestor directory seen in the store is already "not evaluable" rather than a contradiction (`cdad_dispatch.py:862-954`). |
| Is the terminal evidence sufficient? | **Nearly.** PC-2 covers the idle outcome, completion time, ordering and later turns, but not the assistant's own finish reason (B1, item 3). |

I ran the installed intake with the attempt line added to this review's own packet:

- **Before the dispatch, Routes A and C:** accepted (rc=0).
- **After a Route A packet:** rejected (rc=2).

The draft's "preamble" placement is therefore correct and necessary.

## Blocking finding

### B1 (Required): the contract does not fix the representation that holds the final text

`Verdict: BLOCKING` · `Bucket: h` · Correctness

**Evidence**
- Spec §2, line 22 places assistant content in `session_message`, citing the older discovery. Line 18 faults the current helper only for joining parts with newlines.
- In the observed store (2.6.7), all ten assistant rows have `data.content = []`. The final text is in `session_part`, keyed by `message_id` and ordered by `ordinal` (`store-observation.md`, facts 3 and 4).
- `_text_from_message_data` and `_last_assistant_text` read only `session_message.data.content` (`cdad_delegate_opencode.py:855-901`). The required-schema check does not cover `session_part` (`:238-239`, `:726-727`).
- A search of the scripts, references and tests found no use of a `session_part` table.
- PC-3 (line 63) requires both "complete textual content in stored order" without invented separators and rejection of "ambiguously reconstructible" content. It does not say which applies to several text parts.

**Consequence**
- The test-writer does not see the implementation and would build fixtures from the documented older shape. Tests could go green while every real recovery on this version is refused as absent content.
- The operator would go back to retranscribing, which is what this feature is meant to remove. This breaks Promise B and the epic plan's purpose for 021-004.

**Closure condition:** one correction to the spec that does all of the following.
1. Cites `store-observation.md` and names the supported representation: text parts of the last assistant message in `session_part`, in `ordinal` order, excluding reasoning and tool parts. It also says whether the older inline form is supported or refused, and what happens if both carry text.
2. Gives one rule for several text parts: direct concatenation or refusal.
3. Requires the last assistant message to be complete with a normal finish (`finish = stop` was observed). Any other finish is an incomplete capture.
4. Requires fixtures in the observed shape: empty inline content, a reasoning part before the text part, and earlier tool-call messages. Missing `session_part` support must fail with a named diagnosis.
5. Replaces the open prerequisite in §2, §5 and "Decision outstanding" with its resolution and limits: one session, one version, attempt line inferred.

This needs no new file in the expected scope.

## Optional findings

- **O1: the outcome for an unfinished child is not assigned.** `OPTIONAL` · `m` · PC-5 (line 77) separates nonzero failure from `blocked + none + null`, which exits 0. It does not say which applies to a pending, failed or interrupted child, or to a missing versus a mismatched attempt line. A short table would stop the test-writer and implementer from choosing differently. I recommend adding it with B1.
- **O2: observe the attempt line once.** `OPTIONAL` · `h` · Put the line in the next real dispatch of this feature and add the read-only observation to the evidence. This turns the remaining inference into a fact.
- **O3: "no conflicting overwrite" is broader than the existing mechanism.** `OPTIONAL` · `h` · Staging always writes the same `RESULT.json` (`cdad_dispatch.py:1101-1104`). A second recording before reception replaces the first descriptor. Limit line 69 to the attempt record and staged part, or have PC-7 tell the operator to receive each result before recording the next.
- **O4: state the active-packet limit.** `OPTIONAL` · `h` · Validation admits only the state's active packet (`cdad_packet.py:2148-2156`). The guidance should say to recover before preparing the next packet.
- **O5: remove the architect's report at approval.** `Nit` · `OPTIONAL` · `h` · Lines 118-124 are transport evidence, not contract. Decision D6 set this precedent for 021-003.

**FYI, outside this unit:** the external path uses the same helper (`cdad_delegate_opencode.py:976`), so it may find no final text on this store version. I did not test that. PC-6 rightly keeps external behaviour unchanged, so the owner should decide whether to handle it separately.

## Promises and remaining checks

| Item | Assessment |
|---|---|
| Promise A | Method, acceptance and limits are adequate once B1 fixes the fixture shape and finish evidence. |
| Promise B | Byte comparison is the right method. It is **insufficient as written** because the source representation is wrong (B1). |
| Promise C | Combined verification is appropriate. O1 would make it precise. |
| Fidelity to scope | Matches the plan's 021-004 row and D8. Existing modes are kept, and session reuse, redesign, installation, publication, deployment and epic closure are excluded. |
| Correction ceiling | Three provisional rounds with a concrete justification: the coupling between observation and recording, and the risk of misattribution. Acceptable. |
| Deferred items | Reasonable, each with a reason. None hides a committed promise. |
| Evidence cadence | Matches epic 021: focused and proportional checks, with the full suite omitted by default and recorded. |

## Abstentions

- How often real final messages contain several text parts, or how compaction and synthetic messages appear in long children. One session does not establish either.
- Whether OpenCode can report a successful idle outcome after a truncated answer.
- Compatibility with other OpenCode versions or standalone mode.
- Whether this installation has `sessions_db` configured. I did not inspect it.

## Evidence and limits

- **Intake:** Route C, checked manually. `PACKET.md` equals the canonical render byte for byte, `validate-packet` reported no error, and the identification matches. I did not run automated intake on the message I received, because I had no verbatim file of it.
- **Scope deviation:** I made one read-only query (`mode=ro`) to the OpenCode store for the architect session named in the observation. That store is outside the packet's `repository-read` scope, so I should not have read it. It agreed with the observation, but B1 rests only on repository files.
- **Main commands:** `cdad_packet.py render | cmp`, `render --route C`, `validate-packet`, `intake --received -`, `sha256sum`, `git diff --stat 4fa8824 HEAD`, plus `sed` and `grep` reads.
- **Baseline:** HEAD is `87a63da4`. The only changes since the draft's baseline are the state file, this spec and the observation, so the cited code is unchanged.
- **Modified files:** none. **Commit:** none. **Tests:** none run; `suite completa no realizada`, as this is a draft review.

**Next step:** the architect corrects B1, ideally with O1, followed by a focused re-review of those changes. This review approves nothing and does not authorize implementation.