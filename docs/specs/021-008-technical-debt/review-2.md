# Stage 4 focused re-review: `021-008-technical-debt`

**Result family, round 2 of 3 (verification).** Base `aa847f65`, commits `47258e05` and `8a67df7b`, reviewed at `HEAD` `cfaada1c`.

## Verdict: 0 blocking findings; the round-2 verification closes

O1 and O2 are closed. No finding continues the correction loop, so result round 3 does not need to open. Nothing in the reviewed code blocks approval of this correction. This is not an approval.

The feature still needs its closing documents (PC-1, PC-2, PC-4, PC-9, PC-10, and the PC-3 recheck).

## Requested checks

| Check | Result | Evidence |
|---|---|---|
| **O1** | **Closed** | `cdad_dispatch.py:528-562`. UTF-8 output shows `España` and `—` unescaped. ASCII and Latin-1 output fall back to escapes. |
| **O2** | **Closed** | `cdad_delegate_opencode.py:2898-2915`. The final text is checked before it is serialized, and the comment now states the real guarantee. |
| **O3** | Untouched | The correction has no change near `_register_attempt` or the `model` field. I did not rerun its traceback. |
| **Scope** | Held | Each product commit contains exactly the two authorized scripts. There is no new command, field, hook, role, gate or state format. |

**O1 observations** (real `record` runs):

| Output | Result |
|---|---|
| Recovery under `España/` and under a plain path; UTF-8, ASCII and Latin-1; `--json` and plain text | All 12 exit 0, with one attempt and exact staged bytes |
| Recovery under a plain path, C locale with Python's UTF-8 fallbacks off | Both forms exit 0 with an ASCII envelope and exact bytes |
| Recovery under `España/`, ordinary `LC_ALL=C` | Exit 0 with exact bytes (plain text only) |
| Ordinary `record`, UTF-8 and ASCII (plain text only) | Both exit 0; literal `—` under UTF-8, `\u2014` under ASCII |

`dispatch` calls the same function (`:644`). I checked that by reading and through its regression module, not with a separate accented-path run.

**O2 observations** (routes A and C, UTF-8 and ASCII output):
- **Split pair across two parts:** exit 1 with a UTF-8/surrogate diagnosis, no traceback and no effects.
- **Lone surrogate:** the same controlled refusal.
- **Valid emoji inside one part:** recovers and stages its correct UTF-8 bytes, so valid text is not refused.
- **Existing PC-6 cases:** the route A rejection and the route C inert trailing text tests still pass.

## Findings

**N1. The two corrected behaviours have no committed test.**
`Verdict: OPTIONAL` · `Bucket: h` · `tests/test_021_004_native_result_recovery.py` (021-008 section)
- **Evidence:** the PC-5 test covers ASCII output only, and the PC-6 test uses a lone surrogate, not a split pair.
- **User consequence:** a later edit could bring back escaped paths, or silently join a split character, with the suite still green.
- **Why it does not block:** the promised PC-5 and PC-6 behaviour is tested, and I observed both corrections directly.
- **Remedy:** record it in `deferred-hardening`, or add two small cases if the test file is reopened.

**FYI 1. A non-ASCII project path still gives a traceback when Python's filesystem encoding is forced to ASCII.**
`Verdict: OPTIONAL` · `Bucket: h` · `cdad_dispatch.py:948`
- **Evidence:** this needs `LC_ALL=C` with `PYTHONCOERCECLOCALE=0` and `PYTHONUTF8=0`, on a project under `España/`. It exits 1 before registration, with no effects.
- **Why it does not block:** it is a path-resolution limit, not an output-encoding failure. The base also fails with a traceback in this setup, with and without recovery.
- **Remedy:** none needed here. Do not describe PC-5 as covering this configuration.

**FYI 2. `git diff --check` reports trailing whitespace in `review-fix-report.md:50,51,66`.**
`Verdict: OPTIONAL` · `Bucket: h`
- These are context lines of a pasted diff. Both product commits are clean.

## Postconditions and invariants

| Item | Status |
|---|---|
| **PC-5** | Supported within declared limits; see FYI 1 for the boundary. |
| **PC-6** | Supported, now including the split pair. |
| **PC-7** | Supported. Both WAL cases gave `writer=committed`, both rollback-journal cases gave `writer=locked`, and all four staged the original text. |
| **PC-8** | Supported. The transaction code is unchanged since round 1, and the new check runs after the connection closes. Release and absence of retries rest on reading. |
| **I-1, I-2, I-4, I-5, I-6** | Hold in this diff. |
| **I-3** | Holds; the round-1 exception (O2) is gone. |
| **I-7** | Nothing in the diff breaches it. I did not check remotes or installed copies. |

## Evidence

**Modified files:** none by me. `docs/.cdad-state.json` was already modified.
**Commit:** none by me.

Tests ran with `PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider`:

| Selection | Result |
|---|---|
| `tests/test_021_004_native_result_recovery.py` with `-rA` (includes the four new tests) | **14 passed** (172.16s) |
| `test_006_005_u1b_dispatch_entry`, `test_006_005_u6fix5_write_ahead`, `test_006_005_u2_opencode_module`, `test_003_002_t1_receive`, `test_006_005_u4_single_entry` | **61 passed** (213.98s) |

That is **75 passed**.

| Other command | Result |
|---|---|
| `python3 scripts/cdad-suite.py validate` | `status: ok`, 2236 nodeids, 270 modules, 31 map entries |
| `git diff --check` on each product commit against its parent | Clean |
| `git diff --check aa847f65 HEAD` | rc 2, only the three lines in FYI 2 |
| `git diff --name-only` on each product commit | Only the two scripts |

**Probes:** `probe.py`, `probe2.py` and `probe3.py` are in `/tmp/opencode/rev021008r2`, along with an exported copy of the base. The first script needed two fixture fixes: a closed buffer and an empty text part. The O2 results above come from the corrected `probe2.py`.

**Packet:** the full render is byte-identical to `PACKET.md`. The route C identification matches the dispatch, and the spec hash is `606f90b8…7d119`. I did not run `intake`, because I had no verbatim file of the received message. I claim no automated received-dispatch validation.

## Abstentions

- **Suite completa no realizada:** this is a focused re-review inside the epic. I claim nothing beyond the 75 tests and my probes. I did not rerun the packet-intake, status or approval modules, because the correction does not touch their code.
- **Live session store:** I did not examine it or its journal mode.
- **Closing documents:** I did not assess the pending pointer, comparison, equivalence matrix or closure.

## Next step

The orchestrator can record O1 and O2 as closed, O3 as accepted residue, and a disposition for N1. Then it can move on to the closing documents, which need their own independent review.