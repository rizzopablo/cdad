I've finished checking the evidence and am writing up the verdict now.

# Review: `021-004-native-result-record` (stage 4, result family, round 1 of 3)

**Commit reviewed:** `acf108c5` against spec `a15a2fd0…b64b5f` (hash verified)

**Result: 1 blocking, 6 optional, 4 abstentions.** Recovery can stage the text of a later turn as the result of the original dispatch, which PC-2 forbids. PC-2 and one row of the PC-5 table fail. The other postconditions hold within the limits below.

## Blocking

### B1. Critical: a subsequent turn is accepted and its text replaces the dispatch's answer
- **Verdict:** BLOCKING · **Bucket:** h
- **Provenance:** `skills/cdad-cycle/scripts/cdad_delegate_opencode.py:2632` and `:2697-2702`. It violates PC-2 ("no subsequent turn", "reused… child is ineligible") and the PC-5 row "a subsequent turn **or** additional user dispatch → incomplete capture".
- **Cause:** a later turn is only detected through a second `user` row, or a row after the *last* idle. The code takes `idles[-1]` and ignores earlier idles. A child that finished, was woken without a `user` row and finished again therefore passes.
- **Evidence:** I ran the real entry on the test file's own fixture. After the valid turn (`stop` at seq 81, idle at 89) I added an assistant `stop` at 93 and an idle at 99.

| Extra turn | Outcome | Staged bytes |
|---|---|---|
| Preceded by a `synthetic` row | exit 0, `completed + staged` | `SECOND TURN: noted.` |
| No trigger row | exit 0, `completed + staged` | `SECOND TURN: noted.` |

- **Consequence:** a child that delivers its report and is then woken gets its closing remark recorded as the role result. The real report is lost silently, under a "verified" diagnosis. `cli-delegation.md:112` also promises "no later turn", which is untrue today.
- **Limit:** I did not observe which row type OpenCode writes on a wake-up. The breach does not depend on the type, since it also occurs with no trigger row.
- **Remedy (whole family):** require one terminal idle after the dispatch, and refuse any earlier idle. Also refuse unrecognised rows between the last assistant message and that idle; an inserted `shell` row passes today.
- **Closure condition:** both cases above, plus a row in that gap, exit nonzero naming incomplete capture and leave no attempt, part or descriptor. A1 to A8 stay green. The new cases belong to the test-writer: A4's "reused child" always includes a second `user` row, so it misses this.

## Optional

1. **NULL `ordinal` reorders the text.** Bucket h · `cdad_delegate_opencode.py:2577` · PC-3.
   - With one NULL ordinal, the last fragment was staged first, with exit 0.
   - I have no evidence that the real store allows NULL, so this is not blocking.
   - Remedy: refuse non-integer ordinals. It is worth including with B1.
2. **The same child can end up under two attempts.** Bucket h · `cdad_dispatch.py:1381` · PC-4.
   - An explicit record as `other-1`, followed by recovery as `nat021-a1`, left both in the ledger for one child.
   - The recovered attempt is the correctly bound one, so the impact is low.
   - Remedy: refuse if the child is already registered under another attempt, or document it.
3. **A repeat is refused, with a misleading reason.** Bucket h · `cdad_dispatch.py:1110`, `cli-delegation.md:138`.
   - An identical repeat exits 1 with "different observation data".
   - The same happens after an attempt-only record, or if staging was lost after registration. That attempt can then never be recovered.
   - Nothing is overwritten and the spec excludes crash consistency. The guidance should state this outcome and the way out.
4. **Some failures show a traceback instead of a cause.** Bucket h · `cdad_delegate_opencode.py:2855` · PC-5.
   - Text with a lone surrogate, or a forced non-UTF-8 locale, gives a truncated `Traceback`. There are no durable effects.
   - Remedy: emit ASCII-escaped JSON and diagnose text that cannot be encoded, including at `cdad_dispatch.py:1325`.
5. **The observation is several separate reads.** Bucket h · `cdad_delegate_opencode.py:2749-2766` · PC-2 ("same consistent observation").
   - Schema, session, messages and parts are read without a shared transaction. I found no harmful interleaving.
   - Remedy: an explicit read transaction.
6. **The handoff guidance contradicts itself.** Bucket h · `handoff-prompts.md:97` and `:116` · PC-7.
   - One passage says the prompt is the renderer output "unchanged"; the new section requires an added preamble line.
   - Remedy: name the exception at line 97.

## Postconditions

| PC | Category | Basis |
|---|---|---|
| PC-1 | Supported within limits | Wrong attempt, parent, agent, instant or folder is `blocked`. A NULL parent or agent, or an unreadable `--since`, is refused. Route A is supported by fixtures only. |
| PC-2 | **Failed** | B1 |
| PC-3 | Supported within limits | Exact bytes confirmed, including CRLF, non-NFC text and no final newline; see optional 1. |
| PC-4 | Supported within limits | Bytes match through reception, there is no early receipt and nothing is overwritten; see optional 2 and 3. |
| PC-5 | **Failed** for "subsequent turn" | B1. The other tested refusals leave no effects. |
| PC-6 | Supported within limits | My regression run, the unchanged non-recovery branch in the diff, and the reported §2b run. |
| PC-7 | Supported within limits | It matches the CLI, separates staging from reception, states the active-packet and shared-descriptor limits, and does not prescribe retranscription. "No later turn" becomes true once B1 is fixed. |

**Promises:** A and C are **Failed** because of B1. B is **Supported within declared limits**.

**Tests:** the implementation commit did not touch `tests/`. A1 to A8 each map to a postcondition, run the real commands as black boxes and do not mock internals.

## Abstentions

- **Live store schema:** `session_part` columns and constraints are the test-writer's assumption. The live store is outside my read scope.
- **Route A in a real native store:** only Route C was observed. If the runtime drops the packet's final newline, Route A recovery is refused (I confirmed this on a fixture).
- **Live end-to-end recovery:** no evidence of a real run was supplied, and I did not perform one.
- **Audit §2b regression (126 passed, 2 skipped):** this is the implementer's report; I did not repeat it.

## Verification

- **Packet:** `cdad_packet.py render --project-root … --execution-context … --request …` compared with `PACKET.md` was identical, and the `--route C` output matches the identification I received. Automated `intake` was **not run**, because I had no verbatim copy of the message to give it.
- **Tests:** `python3 -m pytest -q -p no:cacheprovider -n 2` gave **108 passed in 421.85s** on these modules:
  - `021_004_native_result_recovery`
  - `006_005_u1b_dispatch_entry`
  - `006_005_u6fix4_native_selection`
  - `006_005_reviewfix`
  - `007_003_continuity_at_edges`
  - `004_002_t4_dispatch`
  - `019_004_received_intake`
  - `006_005_u2_opencode_module`
- **Inventory:** `python3 scripts/cdad-suite.py validate` returned exit 0 and `status: ok`, with 2224 nodeids and 268 modules.
- **Doctrine:** `python3 scripts/cdad-doctrine-check.py` reported OK (a presence check only).
- **Decisions table:** every ADR cited in `docs/systemPatterns.md` exists. I did not check the reverse direction.
- **Edge cases:** I ran them with `/tmp/opencode/rv/probe.py` on disposable projects.
- **`suite completa no realizada`:** only the focused selection above was run.
- **Modified files:** none in the repository. **Commit:** none.

## Round status

B1 continues the correction loop and opens result round 2 of 3. The closing re-review needs the B1 cases failing before the fix and passing after it, A1 to A8 green, and the native observation and dispatch regression repeated. The user decides on the blocking finding and which optional items to apply.