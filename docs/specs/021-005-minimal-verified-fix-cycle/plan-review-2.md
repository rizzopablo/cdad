# Focused draft re-review: 021-005-minimal-verified-fix-cycle

**Reviewed object:** `docs/specs/021-005-minimal-verified-fix-cycle/spec.md` (spec, `draft-2`), sha256 `91c40e9e866b9a1ed3f5ea62bb8e938f7c883fb0c14dc4a31f3b929d21f94a3a`, unchanged after the review.
**Round:** draft family, verification of round 1 of 2 (provisional maximum).
**Dictamen:** no blocking findings. B1 and B2 are closed, and O1, O2 and O3 are resolved. Two optional wording points remain. Neither continues the correction loop, so **round 2 is not opened**. This is not an approval; that decision belongs to the competent authority under D12.

## Closure of the round 1 findings

| Finding | Result | Basis in the corrected spec |
|---|---|---|
| **B1**: which unit and contract carry the fix | **Closed** | <ul><li>§3.1 (line 64) allows an active unit only if its approved contract covers the correction. Otherwise an authorized unit is opened before dispatch, or the shortcut stops and escalates.</li><li>§3.2 (line 68) defines the compact contract as that unit's one approved specification, pinned by path and digest.</li><li>PC-2 and PC-4 carry both rules.</li><li>Promise A's acceptance adds the no-active-unit case and rejects an unrelated active unit.</li><li>Promise C's limits (line 157) say the first application does not exercise that case.</li></ul> |
| **B2**: how the orchestrator finds the rule | **Closed** | <ul><li>PC-1 commits one pointer in `docs/systemPatterns.md` beside the cadence pointer, which is at lines 849–852 as cited.</li><li>Promise A's acceptance has the independent post-scribe/closure review check its position, target and lack of duplication.</li><li>§5 step 6 requires that check before closure.</li><li>`README.md` remains the only implementation product.</li></ul> |
| **O1**: owner of the pre-fix evidence | **Resolved** | PC-8 and §5 step 3 name the independent test-writer, on the revision that contains the procedural extension. The initial baseline failure does not substitute for that run. |
| **O2**: cadence and criterion checks | **Resolved** | §6 includes `test_014_001`, `test_013_001` and `test_013_002`. |
| **O3**: role report inside the contract | **Resolved** | The report is gone and the file ends at §8. Approval can be limited to the status line, which can also record the adopted maximum, as `021-002` did. |

## Findings

### N1. "Compact" and "Trivial" do not literally describe the first carrying unit
`Verdict: OPTIONAL` · `Bucket: m` · Nit · Readability
**Location:** spec §3.2 (line 68), PC-4 (line 129), PC-9 (line 147)

- **Evidence:** §3.2 says the carrying unit's specification uses the Trivial calibration. PC-9 uses the `021-005` specification, which is a full-length one.
- **Consequence:** if the README copies the wording literally, an operator could think that an active unit with a standard specification cannot carry a fix it covers. §3.1 already makes coverage the test, and PC-9 names the contract explicitly, so authorization is not in doubt.
- **Suggestion:** have the README say that a unit opened for the fix uses one compact Trivial specification, while an active unit uses its existing approved specification if it covers the fix. This can be handled during production without changing the spec.

### N2. The cadence test should run again after the pointer is added
`Verdict: OPTIONAL` · `Bucket: h` · Consider · Correctness
**Location:** spec §5 step 6 (line 166), §6 item 5 (line 195)

- **Evidence:** `tests/test_014_001_suite_evidence_defaults.py:62` reads `docs/systemPatterns.md`. The pointer arrives in Stage 5, after the ordinary regression, and the spec does not say when to run this test.
- **Consequence:** an earlier run would not cover the changed file. The existing equivalence rule already requires a new run in that case, so no promise is left unprotected.
- **Suggestion:** note at closure that this module is rerun after the pointer is added, as `execution.md` did for `021-001`.

## Consistency check

I found no new blocking conflict:

- **Focused route (`021-002`):** its exclusions, per-use approval, Trivial calibration and default draft review are retained. The six conditions apply only to the post-closure shortcut.
- **Closing evidence (`021-003`):** existing records are reused. The new pointer fills the discoverability gap for this rule only; the lean closing convention's own open pointer (`021-003` O1) stays outside this unit.
- **Native recovery (`021-004`):** recovery happens while the packet is active, and staging is kept distinct from reception. Other delivery modes remain.
- **Verification routing:** the procedural text gets contextual review and the example gets executable verification. An existing failing test is reused, with no invented RED.
- **Cadence and invariants:** the full suite is omitted at feature level with the required record. The pointer is Memory Bank work, separate from GREEN's scope.
- **Sufficiency of verification:** each promise declares its property, method, acceptance, evidence and limits, and these can establish it. The pointer part of PC-1 can only be accepted in Stage 5, which the spec provides for.
- **Correction maximum:** 2 per family, with a concrete justification and provisional status.

## Verification still required

No further draft review is needed for these bytes. Any contract change beyond the approval status line would need its new digest covered. The production, result and post-scribe checks in the spec remain pending.

## Abstentions

- **Automated intake of the received message:** I had no verbatim file of it, so I did not run `intake` and do not claim that validation. I used the manual route C procedure.
- **Opening a unit outside an epic:** I did not establish a complete CLI path. The spec stops and escalates if no authorized unit is available, so the verdict does not depend on it.
- **Live native recovery for this unit:** I did not check it against the session store.

## Role report

- **Modified files:** none. `docs/.cdad-state.json` was already modified; its diff registers this packet.
- **Commit:** none. Examined `HEAD`: `36bcccdb254cdc619b0942d7809052c2d5b5c703`.
- **Suite completa no realizada:** this is a draft review, so I ran only the selection in spec §6. No claim extends beyond it.

Commands were run from the product root. `$CLI` is the CLI named in the dispatch, `$P` the packet directory, `$E` the execution context and `$S` the spec directory.

| Command | Result |
|---|---|
| `python3 $CLI render --project-root . --execution-context $E --request $P/REQUEST.json \| cmp - $P/PACKET.md` | identical |
| Same `render` with `--route C` | identification matches the one received |
| `sha256sum $S/spec.md` | matches the contract, before and after |
| `git show b2e68674:$S/spec.md \| sha256sum` | `1a2ca340…`, the `draft-1` digest |
| `git diff b2e68674 HEAD -- $S/spec.md` | full correction inspected |
| `python3 -B -m pytest -q -p no:cacheprovider tests/test_005_006_t6_owner_reviewfix.py tests/test_005_006_t4_readme.py tests/test_014_001_suite_evidence_defaults.py tests/test_013_001_criterion_coherence.py tests/test_013_002_live_inventory.py tests/test_021_004_native_result_recovery.py` | 1 failed, 32 passed in 68.38 s |

The one failure is the expected, still uncorrected defect, and it is the only offender:

```text
FAILED tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_a2_cli_invocations_derived_from_skill_dir
AssertionError: ... README.md:349: orientation (`cdad_packet.py status`; see
```

I also read the packet's declared inputs except the full `021-004` spec, for which I used its closure and the shipped recovery guidance. I read the relevant sections of the shipped stage, re-entry, handoff and bounded-round references with `cat`, `sed` and `grep`.