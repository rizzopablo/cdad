# Draft specification — `021-004-native-result-record`

**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md`) on 2026-12-22. Independent re-review: `plan-review-2.md` (no blocking finding; B1 closed). Adopted correction maximum: 3 per family.  
**Epic:** `epic-021-cycle-efficiency` · Dependency: `021-001`  
**Product:** CDAD repository only.  
**Evidence baseline:** `0d41c522c6f4e1baee5091474b609d644a43b7cf`.

## 1. Functional description

After a native OpenCode child finishes, the orchestrator can record its final text without copying it from the conversation. The existing recording path obtains the text from the configured session store, checks that it belongs to the intended packet attempt and finished child, and stages it for ordinary reception.

Recovery is explicitly requested. It never substitutes a guessed result for missing evidence, and it does not change the existing ways to deliver a result.

## 2. Discovery and design decision

The current consumers establish three separate responsibilities:

- **Runtime observation:** `cdad_delegate_opencode.py:744–901,2368–2476` owns store access, candidate selection, timestamp normalization and assistant-message extraction. The existing text helper reads inline `session_message.data.content` and joins multiple text parts with newlines. Neither behavior establishes the exact final text in the observed native store.
- **Recording:** `cdad_dispatch.py:1108–1211` already checks packet admission, suspension and continuity, correlates identity, registers the attempt and stages bytes. Its ordinary observation can legitimately return an unverified identity. That is sufficient for explicitly supplied bytes under the existing contract, not for obtaining bytes from the store.
- **Reception:** `references/cli-delegation.md:153–193,219` distinguishes a staged descriptor from reception. `cdad_packet.py:4634–4761` owns attempt registration and conflicting retries. Neither needs a new result protocol.

**Native representation established for this scope.** `docs/specs/021-004-native-result-record/store-observation.md`, observed facts 1–6, documents the observed native children on OpenCode 2.6.7 in server mode. The original user dispatch survives in `session_message.data.text` after an inert runtime preamble. The last assistant message has `finish = stop` and empty inline content; its text resides in `session_part`, keyed by `message_id` and ordered by `ordinal`. Successful terminal idle evidence follows it. The observed text digest matches the explicitly staged result.

This resolves the draft's representation prerequisite within those limits. The draft-1 dispatch did not contain an attempt line; its preservation was inferred from the stored dispatch. Fact 6 of the same observation directly confirms that the line survives in the stored draft-002 dispatch. Neither the observation nor this design establishes compatibility with other versions, standalone stores or unrecorded upstream content.

**Proposed design:** extend native `record` with an opt-in `--recover-native` switch, mutually exclusive with `--native-result`. Keep store-specific interpretation in the OpenCode module and reuse existing registration and staging. Do not change the meaning of omitting `--native-result`: existing callers rely on attempt-only recording.

Require a fresh attempt identifier chosen before dispatch. Include an inert, unambiguous `CDAD native attempt: <attempt-id>` line in the dispatch preamble, outside the canonical packet or Route C identification. Require the exact child session ID returned by native dispatch, the dispatching parent and a pre-dispatch `--since` instant. Validate the stored user dispatch against the intended packet and attempt. The preamble carries correlation evidence only, never authority.

A parent/agent/time search alone cannot distinguish concurrent work or retries of the same packet. A session ID alone does not establish which packet attempt the child received. The additional binding avoids a new reservation service or ledger while retaining the existing native handoff.

Support the observed `session_part` representation only for recovery. Refuse older inline-only assistant text and mixed inline/part text rather than guessing which is authoritative. Concatenate ordered text parts directly: inserting separators would invent bytes. Existing non-recovery consumers retain their behavior.

## 3. Contract and verification

Proposed invocation:

```text
cdad_dispatch.py record --project-root R --packet P --attempt-id A
    --runtime opencode --recover-native
    --session CHILD --parent PARENT --since TS
    [--continuity-attempt N] [--json]
```

Existing continuity requirements still apply.

### Promise A — Recover only the intended finished child

**Property:** A recovered delivery belongs to the specified fresh dispatch, not another child or an earlier turn.

**PC-1.** After existing admission checks, recovery performs one bounded, read-only observation of the configured store. It requires the specified child, matching parent and packet agent, creation strictly after the declared instant, existing project-correlation rules without contradiction, and a single original user dispatch whose packet identification passes existing Route A or C validation for the requested packet and whose unique attempt line matches `A`. Missing, conflicting or ambiguous binding cannot produce a delivery.

**PC-2.** The same consistent observation must establish successful terminal completion of that dispatch: a successful session idle outcome and completion time, a completed last assistant message with `finish = stop`, coherent ordered terminal idle evidence after that message, and no subsequent turn or unfinished work. Any other or missing assistant finish is an incomplete capture, even if idle reports success. A failed, interrupted, pending, contradictory, reused or stale child is ineligible. An earlier assistant answer must never replace a missing final answer.

**Verification — combined.** The test-writer supplies executable store-fixture checks covering successful binding and discriminating failures, including a different attempt of the same packet, a non-normal final finish and a later incomplete turn. Independent contextual review checks the dispatch representation against authorized native evidence and both packet routes.

**Acceptance:** only an attributable, successfully finished child reaches staging. All committed rejection classes produce no new attempt or staged result. Evidence: focused RED/GREEN output, fixture observations and independent review citing the native-representation evidence in §2.

**Limits:** fixtures establish decisions for the represented schema, not authenticity of the runtime database or compatibility with undocumented future versions. A prompt marker is not cryptographic attestation.

### Promise B — Preserve the final text and ordinary recording guarantees

**Property:** The operator receives the child's exact final text through the existing result workflow without retranscription.

**PC-3.** Recover only the last assistant message of the admitted turn. Select its `session_part` rows by `message_id`, in unambiguous `ordinal` order, and directly concatenate the string values of their `text` parts (`data.type = text`, `data.text`). Exclude reasoning, tool parts, idle metadata and previous messages. Stage the resulting UTF-8 bytes without trimming, Unicode or newline normalization, invented separators or a final newline.

Reject absent, empty, malformed or ambiguously reconstructible text. Never silently discard a malformed text fragment. Inline-only assistant text is unsupported; text in both inline content and `session_part` is ambiguous and must be refused.

**PC-4.** Successful recovery registers the attributable observation through the existing attempt mechanism and stages the ordinary byte-bound part and descriptor for the correct execution, packet, attempt and derived artifact kind. Return the existing `completed + staged` envelope with its reference and observed session. Ordinary reception must accept that descriptor and recover identical bytes. Recovery itself creates no receipt or approval. A retry must not replace conflicting attempt evidence or staged part bytes, associate the child with another attempt or duplicate an already recorded attempt.

**Verification — executable.** The test-writer supplies fixtures matching the observed representation: empty inline assistant content, earlier tool-call messages, and a reasoning part before the final text part. Checks distinguish ordered direct concatenation from inserted separators, omitted fragments and ambiguous representations. Compare source text bytes with staged and received bytes, exercise conflicting/repeated registration, and inspect the existing envelope, descriptor, ledger and receipt boundaries.

**Acceptance:** byte equality, correct bindings, one attributable registration, no premature reception, and no conflicting overwrite of the attempt record or staged part. Evidence: focused test output and fixture artifact comparisons.

**Limits:** this verifies the text represented by the admitted store record, not unrecorded upstream content or universal crash consistency between existing registration and staging operations. The existing shared `RESULT.json` descriptor is not an immutable per-attempt archive.

### Promise C — Fail safely without losing existing modes

**Property:** An operator can distinguish an unavailable or unsafe recovery from a recorded result and can still use every established delivery mechanism.

**PC-5.** Explicit recovery with unsupported runtime, missing required evidence, unavailable or invalid configuration/store, incompatible schema, timeout, ambiguity, incomplete capture or contradiction fails with a specific actionable diagnosis and no new registration, staged part, descriptor or receipt. Missing `session_part` support must name `session_part` as an unsupported or missing recovery representation.

Preserve existing CLI error conventions:

| Observed condition | Required outcome |
|---|---|
| Invalid invocation, unavailable observation, unsupported schema or unusable text | Nonzero exit with the specific cause |
| Unfinished or pending child, a subsequent turn or additional user dispatch, missing terminal evidence, or non-normal assistant finish | Nonzero exit identifying incomplete capture |
| Failed or interrupted child | Nonzero exit identifying the terminal failure or interruption |
| Missing or non-unique attempt line | Nonzero exit identifying missing or ambiguous attempt evidence |
| Unique attempt line identifying another attempt, or another observed identity contradiction | `blocked + none + null`, exit 0, naming the conflicting key |

Never turn unsuccessful recovery into attempt-only recording, explicit-byte success, a launch or a search for another store.

**PC-6.** Without the new switch, preserve manual/new-chat FINAL TEXT, `--native-result FILE|-`, omitted-payload attempt-only behavior, configuration-absent explicit recording and its lower-assurance reporting, contradiction rejection, external/default dispatch, server and standalone modes, and both packet routes. Existing packet verification, suspension and continuity admission still precede recovery effects.

**PC-7.** English operator guidance explains how to construct the inert attempt preamble, retain the returned child ID and dispatch instant, invoke recovery after completion, interpret refusal, and deliberately use the unchanged explicit mechanism when necessary. It states that only the active packet is admissible: recover before preparing the next packet. Receive each staged result before recording the next one because the descriptor path is shared. Distinguish staging from reception and never prescribe retranscription as a prerequisite for successful recovery.

**Verification — combined.** Executable checks cover the refusal outcomes and absence of durable effects, including missing `session_part` support, opt-in isolation, and proportional regression of existing native, observation, admission, reception and external dispatch contracts. Independent contextual review compares the guidance and implementation boundaries with these promises, the prior native-record specification and both handoff routes.

**Acceptance:** all mapped checks pass; the documented workflow is consistent with the accepted CLI and contains no silent fallback, removed mode or weakened gate. Evidence: selected test commands and outputs, no-effect fixture records, and independent review findings with dispositions.

**Limits:** regression fixtures do not certify every live runtime, transport or installation. Review establishes consistency of the examined guidance, not universal operator compliance.

## 4. Invariants and scope

- Existing packet, execution, suspension, continuity, role separation and approval rules remain authoritative.
- The configured runtime module owns store access and schema interpretation; the runtime-neutral entry does not discover databases or implement SQLite selection.
- Recovery is bounded and read-only with respect to the runtime. No polling, session reuse, new child, service management, configuration mutation or automatic fallback.
- Only existing recording and reception mechanisms produce durable result artifacts. No additional attempt ledger or approval surface.
- No orchestrator redesign, installation, publication, deployment or epic closure.

**Expected implementation scope:** `skills/cdad-cycle/scripts/cdad_dispatch.py`, `skills/cdad-cycle/scripts/cdad_delegate_opencode.py`, and targeted guidance in `skills/cdad-cycle/references/cli-delegation.md` and `handoff-prompts.md`. Reuse existing packet validation; any necessary change to its public semantics requires contract reconsideration.

**Test scope:** focused tests under `tests/`, retaining existing native-record, OpenCode observation/selection, external adapter and reception controls. Independent review checks the invariants and actual diff.

## 5. Acceptance and evidence cadence

The native-representation prerequisite is resolved for the observed OpenCode 2.6.7 server-mode representation (§2). The evidence covers the observed children and layout, not a compatibility matrix; fact 6 directly confirms the attempt line, separate from the draft-1 evidence. Recovery must always establish that binding at runtime.

Acceptance requires focused independent re-review of this correction, an approved contract, defect-sensitive RED evidence for new behavior, passing focused and proportional integration checks, independent result review, and disposition of every blocking finding.

Apply epic 021's evidence cadence. At feature closure record **`suite completa no realizada`** by default: this is a feature inside the epic; identify the actual selection and its limits, including unexercised live integrations. Do not report an omitted suite as green.

**Correction ceiling: 3 rounds, provisional**, independently for draft, audit and result families. Packet identity, native store timing and message reconstruction cross separate existing contracts. An incorrect correlation could silently attribute another role's delivery to this attempt; fixing that risk may require adjusting both observation and its recording consumer. Three rounds provide room for a focused correction and a consequential integration correction without authorizing an open-ended redesign. Adoption and adjudication remain with the competent authority.

## 6. deferred-hardening

- **Automatic discovery of child IDs or store locations — excluded.** Explicit correlation prevents selection by recency or guesswork.
- **Additional runtime adapters, older inline assistant content and undocumented message formats — deferred.** No supporting evidence establishes equivalent completion and text semantics. Unsupported captures must fail closed now.
- **Live-runtime compatibility matrix, performance campaign and exhaustive lock/crash testing — deferred.** Focused bounded-read and failure checks cover this unit's promises; broader operational characterization is separate.
- **New transactional ledger, cryptographic provenance and orchestrator automation beyond the recording invocation — excluded.** They are not required to reuse the existing recording protocol and would change the scope.
