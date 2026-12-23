# Focused re-review: `021-004-native-result-record`, draft-2

- **Object:** `docs/specs/021-004-native-result-record/spec.md`, draft-2
- **SHA-256:** `1940946271f3348fd53c8caf438e89bd610fbd3c66b6d411ab0587b0ae94e0e4` (recomputed, matches the contract)
- **Round:** draft family, 1 of a provisional 3. This is the closing check of round 1.

## Dictamen

**B1 is closed, and I found no new blocking issue.** The spec can go to the competent approver. My three remaining findings are optional and do not continue the correction loop, so round 2 is not opened. This review approves nothing and does not authorize implementation.

## Closure of B1

| Condition from round 1 | Result | Evidence |
|---|---|---|
| 1. Name the supported representation | Closed | §2 (lines 22, 32) cites `store-observation.md`. PC-3 (line 65) selects the last assistant message's `session_part` text parts by `message_id` in `ordinal` order, excluding reasoning and tool parts. Inline-only and mixed text are refused (lines 32, 67). |
| 2. One rule for several text parts | Closed | Direct concatenation, with no added separators or normalization (lines 32, 65). Malformed fragments are refused, never dropped (line 67). |
| 3. Normal finish required | Closed | PC-2 (line 53) requires `finish = stop`. Any other or missing finish is an incomplete capture, even if idle reports success. |
| 4. Fixtures in the observed shape and a named diagnosis | Closed | Line 71 requires empty inline content, earlier tool-call messages and reasoning before the final text. PC-5 (line 81) requires the diagnosis to name `session_part`, and line 99 requires a check for it. |
| 5. Prerequisite resolved, with limits | Closed | Lines 24 and 119 limit it to one child on OpenCode 2.6.7 in server mode. The open "VERIFY" and "Decision outstanding" items are gone. |

The specified shape agrees with observed facts 2–5. A test-writer working only from this spec would no longer build fixtures from the older inline form.

## Earlier optional findings

| Finding | Result |
|---|---|
| **O1:** outcome table | **Addressed.** Lines 85–91 cover the cases I raised: pending, failed or interrupted child, and missing versus mismatched attempt line. One small gap remains (N1). |
| **O2:** observe the attempt line | **Addressed.** Fact 6 records the line in the stored draft-002 dispatch, before the Route C identification. The spec does not cite it yet (N2). |
| **O3:** overwrite limit | **Addressed.** Lines 69 and 73 limit the promise to the attempt record and staged part. Line 75 states the shared-descriptor limit, and PC-7 says to receive each result before recording the next. |
| **O4:** active-packet limit | **Addressed** in PC-7 (line 97). |
| **O5:** remove the transport report | **Correctly left for approval** (line 138). See N3. |

## Optional findings

- **N1: the table does not explicitly place a completed later turn or a reused child.** `Verdict: OPTIONAL` · `Bucket: m` · Correctness
  - **Evidence:** PC-2 (line 53) makes both ineligible, but no row in lines 87–91 names them. The implementer could choose either a nonzero exit or `blocked` with exit 0.
  - **Consequence:** both choices refuse and leave no durable effect, so no promise is at risk. Only the exit code is open.
  - **Suggested text for the second row:** "Unfinished or pending child, a subsequent turn or additional user dispatch, missing terminal evidence, or non-normal assistant finish".
- **N2: the spec is behind the evidence on the attempt line.** `Verdict: OPTIONAL` · `Bucket: h` · Documentary
  - **Evidence:** lines 24 and 119 describe the direct observation as separate or pending, but fact 6 now exists. The Limits section of `store-observation.md` also still says "One child session", although fact 6 covers a second.
  - **Consequence:** the wording understates the evidence and misleads nobody about safety.
  - **Suggested text for line 24, third sentence:** "Fact 6 of the same observation directly confirms that the line survives in the stored draft-002 dispatch."
- **N3: remove lines 134–177 at approval.** `Verdict: OPTIONAL` · `Bucket: h` · Nit
  - **Evidence:** they are transport evidence, not contract. Decision D6 did the same for `021-003`.
  - **Before removal:** the contract itself does not depend on that section.

I have no objection to N1 and N2 being inserted literally as written, together with N3 and the status line. Any other change to the contract text would need its own check.

## Remaining checks

| Item | Assessment |
|---|---|
| Promise A | **Sufficient.** The checks include a different attempt of the same packet, an abnormal finish and a later incomplete turn. Contextual review covers both packet routes. |
| Promise B | **Now sufficient.** Source, staged and received bytes are compared on the observed shape. |
| Promise C | **Sufficient.** It covers refusals, absence of durable effects, opt-in isolation and regression of existing modes. |
| Scope | **Unchanged and consistent** with the plan's `021-004` row and D8. No new expected file, and existing helpers keep their behaviour for other callers. |
| Correction ceiling | **Sound.** Three rounds per family, provisional, with a concrete justification. The approver still has to adopt it. |
| Evidence cadence | **Sound.** Focused and proportional checks, with `suite completa no realizada` recorded by default at feature closure. |

**FYI, outside this unit:** the external path still uses the inline-only text helper. PC-6 keeps that behaviour unchanged, so the owner should decide separately whether to address it.

## Abstentions

- Whether the store facts are true: I checked the recorded observation, not the database.
- Compatibility with other OpenCode versions or standalone mode.
- How long, compacted or multi-text-part children are stored.
- Whether the configured `sessions_db` is available in this installation.

## Evidence and limits

- **Intake:** Route C, checked manually. The received identification matches `render --route C`. I had no verbatim file of the received message, so I did not run automated `intake` and do not claim it.
- **Commands and results:**
  - `cdad_packet.py render … | cmp - PACKET.md`: rc=0
  - `validate-request`: rc=0
  - `validate-packet`: rc=0
  - `sha256sum` on the spec: matches
  - `git diff 87a63da4 HEAD`: only the state file and this feature's spec, review and observation changed
  - `git diff --stat`: only `docs/.cdad-state.json`
  - `sed`, `cat` and `grep` for the source reads
- **Code read:** the recording, correlation, staging, registration and store-access sections cited by the spec. A search for `session_part` in `skills`, `scripts` and `tests` found nothing, as expected before implementation.
- **HEAD:** `d3138ff43328d5ab6556ee51065b8c13a57dadbf`
- **Modified files:** none. **Commit:** none.
- **Tests:** none run, as this is a draft review; `suite completa no realizada`.
- **Verification still required for this round:** none.