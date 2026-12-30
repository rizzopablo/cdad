# Closing re-review: `021-004-native-result-record` (stage 4, result family, round 1 of 3)

**Reviewed:** correction `c833b6ab` against spec `a15a2fd0…b64b5f` (hash verified).

**Result: 0 blocking findings. B1 is closed.** The correction added no new blocking issue, and nothing here continues the correction loop. All promises are independently supported within their declared limits, so **the feature can proceed to approval**, which remains the user's decision.

## B1: closed

I ran the real `record` command on disposable projects, separately from the committed tests. Every refusal below exited 1, named `incomplete capture`, and left the ledger, staged files, descriptor and receipts unchanged.

| Case | Refused because |
|---|---|
| Later turn, no trigger row (required) | 2 assistant messages with `finish = stop` |
| Later turn after a `synthetic` row (required) | 2 assistant messages with `finish = stop` |
| `shell` row between answer and idle (required) | names the row and its type |
| Two completed answers, only one idle | 2 assistant messages with `finish = stop` |
| Earlier idle (succeeded or interrupted), only one answer | 2 idle messages |
| Two trailing idles | 2 idle messages |
| Row after the idle | a message follows the terminal idle |
| Later turn ending in `length` | last finish is not `stop` |

- The checks are at `cdad_delegate_opencode.py:2663-2671` (one completed answer), `:2718-2723` (one idle) and `:2729-2737` (nothing between them).
- A valid child is still recovered.

## Optional items from the first review

| Item | Status | Basis |
|---|---|---|
| **O1** invalid ordinal | Closed | A NULL text ordinal is refused (committed test). NULL, `1.5` and `'x'` on a reasoning part are also refused, naming `invalid` and `ordinal`, with no effects. |
| **O3** repeat guidance | Closed | An identical repeat, a retry after lost staging, and recovery after an attempt-only record all exit 1 with `different observation data` and change nothing. The documented way out works: explicit bytes under a fresh attempt id were staged. |
| **O6** handoff contradiction | Closed | `handoff-prompts.md` now names the preamble line as the exception to "unchanged", and places it outside the packet or identification. |

These three remain open and **non-blocking**:

- **O2, same child under two attempts.** `Verdict: OPTIONAL` · `Bucket: h` · `cdad_dispatch.py`, PC-4. The recovered attempt is still the correctly bound one. The new guidance also uses a second attempt id deliberately when an attempt cannot be recovered, so a blanket refusal would now conflict with it. I recommend recording it as accepted behaviour.
- **O4, traceback for text that cannot be encoded.** `Verdict: OPTIONAL` · `Bucket: h` · `cdad_delegate_opencode.py`, `_run_observe`, PC-5. The code is unchanged. The first review found no durable effects, so the cost is a poor diagnosis in a rare case.
- **O5, several reads without a shared transaction.** `Verdict: OPTIONAL` · `Bucket: h` · `cdad_delegate_opencode.py`, `_recovery_observation_document`, PC-2. I found no interleaving that yields a wrong delivery. The new checks also refuse a later turn seen in the message read.

Register O4 and O5 in `deferred-hardening` with these reasons if you don't apply them.

## New observation

- **FYI: a `synthetic` row inside the single turn is still accepted.** `Verdict: OPTIONAL` · `Bucket: h` · PC-2. With one completed answer and one idle, the capture still describes one finished turn. No change is needed.

## Final closure categories

| PC | Category | Basis and limit |
|---|---|---|
| PC-1 | Supported within declared limits | A1–A3 are green and the binding code is unchanged. Route A is shown by fixtures only. |
| PC-2 | Supported within declared limits | B1 is closed, including the extra variants above. |
| PC-3 | Supported within declared limits | Exact bytes in A1; invalid ordinals are now refused. |
| PC-4 | Supported within declared limits | Reception returns identical bytes and nothing is overwritten; O2 noted. |
| PC-5 | Supported within declared limits | The "subsequent turn" row now holds; O4 noted. |
| PC-6 | Supported within declared limits | My regression run passed, and the correction touches only recovery functions and guidance. |
| PC-7 | Supported within declared limits | I compared the guidance with the observed CLI behaviour. "No later turn" is now true. |

**Promises A, B and C:** each is **Supported within declared limits**.

## Abstentions

- **Live store rows:** I cannot tell whether the real runtime ever writes a row between the last answer and the idle. If it does, recovery refuses safely and the explicit mechanism is needed. The live store is outside my read scope.
- **Live end-to-end recovery:** no evidence of a real run with the corrected code was supplied, and I did not perform one.
- **Audit §2b regression (126 passed, 2 skipped):** this is the implementer's report; I did not repeat it.

## Verification

- **Packet:** `validate-packet` returned 0. `render` is identical to `PACKET.md`, and `render --route C` matches the identification I received. Automated `intake` was **not run**, because I had no verbatim copy of the message.
- **Contract tests:** `python3 -m pytest -q -p no:cacheprovider -n 2 tests/test_021_004_native_result_recovery.py` gave **10 passed in 52.52s**.
- **Regression:** the same command with `-n 3` gave **100 passed in 439.83s** on the modules below. Together with the 10 contract tests, this reproduces the reported 110.
  - `006_005_u1b_dispatch_entry`
  - `006_005_u6fix4_native_selection`
  - `006_005_reviewfix`
  - `007_003_continuity_at_edges`
  - `004_002_t4_dispatch`
  - `019_004_received_intake`
  - `006_005_u2_opencode_module`
- **Tests untouched by the fix:** `git diff --stat e9027d78 HEAD -- tests` is empty, and `c833b6ab` changes only one script and two guides.
- **Inventory:** `python3 scripts/cdad-suite.py validate` returned 0, `status: ok`, with 2226 nodeids and 268 modules. The module entry now says 10 tests.
- **Extra cases:** `/tmp/opencode/rv2/probe2.py`.
- **`suite completa no realizada`:** only the focused selection above was run.
- **Modified files:** none in the repository. ` M docs/.cdad-state.json` was already there. **Commit:** none.

## Round status

The result family closes in round 1 of 3, and no further verification is required before approval. The user decides on approval and on what to do with O2, O4 and O5.