# Draft review: 021-005-minimal-verified-fix-cycle

**Reviewed object:** `docs/specs/021-005-minimal-verified-fix-cycle/spec.md` (spec, `draft-1`), sha256 `1a2ca340b04bd723999ce0710288dc8bc0dff2783481028fab9a74e7c76229ec`, re-hashed after the review with no change.
**Round:** draft family, round 1 of 2 (provisional maximum).
**Dictamen:** two blocking findings and three optional. The surface, the production sequence and the first acceptance case are sound. The draft does not yet say which unit authorizes a fix after closure, or how the orchestrator finds the rule. Both can be closed with a few lines of text. This is not an approval.

## Blocking findings

### B1. The route does not say which unit and contract carry a fix after closure
`Verdict: BLOCKING` · `Bucket: h` · Required · Correctness
**Location:** spec §3.1 (line 59), §3.2 (lines 63 and 72–74), PC-4

**Evidence**
- §3.2 says to "reuse the existing active unit". §3.1 says the originating feature stays closed and is neither a reopened unit nor an authorization.
- Ordinary closure leaves `current_stage: idle` and `active_feature: null` (`stage-5-merge.md:189`).
- In that state a first packet cannot be prepared: "no active feature in state: cannot bootstrap an execution" (`cdad_packet.py`, `_bootstrap_v2_execution`).
- `open-unit` only opens an entry already `queued` in `epic_features`.
- The contract for non-architect roles, except a declared draft review, must be an approved specification pinned by path and digest (`project-execution.md` §2).

**Consequence**
- With no active unit, which is the normal state after closure, the instruction cannot be followed.
- With an unrelated unit active, it can be read as permission to put the fix under a contract that never approved it.
- §3.2 also rules out a "parallel specification" while retaining the "applicable specification". It never says that the focused route's compact Trivial specification is the compact contract.
- The first real case runs inside `021-005`, which is already open, so it will not reveal this gap. §4 does not declare it as a limit.

**Closure condition**
- The contract, and PC-4 or PC-2, state three things:
  1. An active unit is used only if its approved contract covers the correction.
  2. Otherwise, a competently authorized unit is opened through the existing mechanisms before dispatch. If none is available, the shortcut stops and escalates.
  3. The compact contract is that unit's one approved compact specification, which the dispatch pins and carries.
- Promise A's acceptance adds the "no active unit" decision.
- Promise C's limits state that the first application does not exercise that case.
- No new command, state or mode is needed.

### B2. Nothing leads the orchestrator to the README rule, and the draft does not say so
`Verdict: BLOCKING` · `Bucket: m` · Required · Architecture
**Location:** spec §2 (lines 33–40), PC-1, Promise A limits (line 114)

**Evidence**
- D12 requires the orchestrator to evaluate this route *first*.
- Neither `sources/roles/orchestrator.md` nor `skills/cdad-cycle/SKILL.md` directs it to this README section. Its session entry is the `status` view.
- The project's own pointer, `docs/systemPatterns.md:849-852`, names only the evidence cadence section, not the focused route.
- The same weakness is already recorded as open for `021-003`: "the ordinary scribe route does not lead to the README convention" (its `closure.md`, O1).

**Consequence:** a new orchestrator session receiving a post-closure finding may never see the rule. PC-1 would pass on text its intended consumer does not reach. The declared limit covers enforcement and future compliance, not discoverability.

**Closure condition:** either of these is enough.
- **Recommended:** keep `README.md` as the only implementation product, and commit the ordinary Stage 5 Memory Bank update to one pointer in `docs/systemPatterns.md`, next to the existing cadence pointer. Name who checks it.
- **Alternative:** declare discoverability as an explicit limit and record it as debt, with the competent authority accepting that reduced reach against D12.

Changing the shipped role sources is not required and would exceed the scope.

## Optional findings

### O1. The pre-fix evidence has two steps and no named owner for the second
`Verdict: OPTIONAL` · `Bucket: h` · Consider
**Location:** spec §5, steps 2–3 (lines 153–154)

Step 3 edits the README, so a failure recorded in step 2 is no longer equivalent evidence for the pre-fix state (`re-entry.md` §"Equivalence of a registered run"). Step 3 does ask to confirm the defect again, but not who runs it.

Suggestion: step 2 supplies the test-writer's mapping and baseline failure. The attributable pre-fix run for PC-8 is the one taken after the procedural extension, with its owner named. The line number will move, which PC-8 already allows by asking for the "actual offending line".

### O2. The regression selection omits the cadence and criterion checks used by the earlier README unit
`Verdict: OPTIONAL` · `Bucket: m` · Consider
**Location:** spec §6 (lines 180–187)

`021-002` changed this same section and also ran `test_014_001`, `test_013_001` and `test_013_002`. None of the three mentions `README` by name, so omitting them is defensible. They took 0.36 s here (16 passed). Include them, or give the reason for leaving them out.

### O3. The architect's transport report is still inside the contract
`Verdict: OPTIONAL` · `Bucket: h` · Nit
**Location:** spec lines 215–282

Remove it at approval, as was done for `021-003` and `021-004` (D6, D9), so the approved digest covers only the contract.

## Answers to the five questions

1. **Surface:** `README.md` only is the smallest coherent implementation surface, and extending the existing section is better than adding a mode. Reaching the orchestrator is not resolved (B2).
2. **First real acceptance:** well built.
   - The existing test fails today, and its only offender is `README.md:349`.
   - The first dispatch excludes that line, and the second is confined to it.
   - The test stays unchanged, and PC-8 prevents the new text from adding another offender.
3. **Authorizing unit after closure:** unclear and not declared as a limit (B1). For `021-005` itself, D12 and the active unit are sufficient.
4. **Gates and conflicts:** I found no skipped gate.
   - The test-writer, isolated implementer, independent review and closure are retained.
   - No conflict with `021-003`, `021-004` or stage-3 routing.
   - The tension with `021-002` is the specification wording in B1.
   - The only duplication is minor (O1).
5. **Verification and limits:**
   - Every promise declares its method, acceptance, evidence and limits. Promise C's combined method is right. Promise A's acceptance is insufficient until B1 and B2 close.
   - The invariants match D12's exclusions.
   - The deferred items hide no other committed promise. SIGINT and unrelated failures are set aside without hiding adverse results.
   - The maximum of 2 has a concrete justification and a provisional status.
   - The evidence cadence matches epic 021.

## Next verification

Correcting B1 and B2 is the corrective batch of round 1. It then needs a focused re-review of the changed passages and the new digest. If that re-review finds issues that continue the loop, it opens round 2, the last one ordinarily allowed.

## Abstentions

- **Reviewer's received-dispatch intake:** I could not feed the received message verbatim to `intake`, so I do not claim automated validation. I used the manual route C procedure instead.
- **Live native recovery for this unit:** the state records that the architect draft was recovered through `021-004`. I did not check that against the session store.
- **Standalone opening outside an epic:** I did not establish a complete CLI path for it, so B1 asks for the existing mechanisms without naming one.

## Role report

- **Modified files:** none. `docs/.cdad-state.json` was already modified when I started.
- **Commit:** none. Examined `HEAD`: `cb058575ef44e67085d73ad17735c4ab7579caf5`.
- **Suite completa no realizada:** this is a draft review, so I ran only the selection below.

Commands were run from the product root, where `$CLI` is the CLI named in the dispatch, `$P` the packet directory and `$E` the execution context:

| Command | Result |
|---|---|
| `python3 -B $CLI validate-request --project-root $PWD --execution-context $E --request $P/REQUEST.json` | rc 0 |
| `python3 -B $CLI validate-packet --project-root $PWD --execution-context $E --request $P/REQUEST.json --packet $P/PACKET.md` | rc 0 |
| `python3 -B $CLI render --project-root $PWD --execution-context $E --request $P/REQUEST.json \| cmp - $P/PACKET.md` | identical, rc 0 and 0 |
| Same `render` with `--route C` | identification matches the one received |
| `python3 -B -m pytest -q -p no:cacheprovider tests/test_005_006_t6_owner_reviewfix.py tests/test_005_006_t4_readme.py` | 1 failed, 6 passed |
| `python3 -B -m pytest -q -p no:cacheprovider tests/test_014_001_suite_evidence_defaults.py tests/test_013_001_criterion_coherence.py tests/test_013_002_live_inventory.py` | 16 passed |
| `sha256sum docs/specs/021-005-minimal-verified-fix-cycle/spec.md` | matches the contract |

The one failure is the expected, still uncorrected defect:

```text
FAILED tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_a2_cli_invocations_derived_from_skill_dir
AssertionError: ... README.md:349: orientation (`cdad_packet.py status`; see
```

I also read the inputs declared in the packet and the shipped references cited above, using `sed`, `grep` and `git log`/`git diff --stat`.