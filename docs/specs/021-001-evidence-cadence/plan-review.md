# Plan review: 021-001 evidence cadence, draft-1

**Reviewed object:** `docs/specs/021-001-evidence-cadence/spec.md`, SHA-256 `e60df426b37437a8fd4af35379ae69f4ef9ec5463385660f829fd57f2e538944`. The digest was the same before and after the review.
**Round:** 1 of 2, draft family.
**Dictamen: not ready for approval. 2 blocking, 5 optional, 2 abstentions.** Both blockers can be fixed with small text changes. This review does not approve anything.

The cadence itself matches the approved plan and D1, and shipped defaults stay untouched. Two parts fall short: the execution strategy, and the project documents that would still point maintainers to the old rule.

## Blocking findings

### B1. The execution strategy contradicts the evidence it relies on
**Verdict: BLOCKING | Bucket: h | Severity: Required**
**Provenance:** `spec.md:97`, `spec.md:99` (PC-9, PC-11); criterion at `spec.md:103`

**Evidence**
- PC-11 makes the single `tests/` selection the ordinary strategy. Sequential portions are only an "if".
- The cited 73 min 47 s came from two halves, not from the command in PC-8. The `020-002` closure says halves were used "because single-process runs of this suite have shown load-dependent failures in concurrency/kill tests" (§"Full suite").
- The `020-001` closure (lines 84–92) records one and two failures in single-process runs of about 75 minutes, and accepts the two-half run as the complete evidence.
- The draft cites the `020-002` closure for "execution strategy" (`spec.md:42`) but never mentions this reason.
- It also omits the project's other full-run routes:
  - `scripts/cdad-suite.py parallel`, listed in the plan's baseline (`plan.md:66`) and current under ADR-043 (`docs/systemPatterns.md:33`).
  - The CI gate, which runs `cdad-suite.py close --all` (`docs/ci-gate.md:33`).

A single-process run can pass: epic 019 got one in 5215.49 s without concurrent work (`docs/activeContext.md:135`). The problem is the undisclosed risk, not that the route is impossible.

**Consequence:** The next user of this text is the closure of epic 021. Following it means a run of over an hour in the mode with recorded load failures. A red result cannot simply be retried under PC-6 and PC-7, so the epic could pay for a second full run.

**Closure condition:** PC-11 does all of the following:
1. Names one ordinary strategy and its reason. I recommend two sequential halves with recorded file lists that together cover the collection exactly once.
2. States the known single-process limit.
3. Says in one line when `parallel` and the CI gate apply, or that they are not the ordinary route.
4. PC-9 says the measured cost belongs to the two-half shape.

### B2. Project documents keep the old rule, with no pointer to the new one
**Verdict: BLOCKING | Bucket: h | Severity: Required**
**Provenance:** `spec.md:111–115` (Promise D, PC-12 to PC-14)

**Evidence**
- The plan assigns "consistent consumers" to this feature (`plan.md:75`).
- Three of CDAD's own documents still say the full suite is "recommended" at feature closure: `docs/suite-maintenance.md:227–230`, `docs/ci-gate.md:6` and `docs/systemPatterns.md:836`.
- `suite-maintenance.md` says the complete selection *is governed by* those general defaults. That is a local operating instruction, not just a description of the methodology.
- PC-13 declares such text not to be a conflict in advance, and PC-14 limits the change to README. The reviewer could therefore pass Promise D without the problem being solved.
- The general policy tells people to look for project commands in "its Makefile or systemPatterns" (`stage-3-tdd.md:101–102`). Several handoff templates load `systemPatterns.md`. I found no role source or stage reference that sends them to this README section.

**Consequence:** Someone closing a CDAD feature by the normal route finds "recommended". They do not learn that epic features omit the full suite by default, or that standalone features schedule one. The repeated runs this epic wants to remove can continue.

**Closure condition:** At least `docs/systemPatterns.md`, the location the policy already names, points to the README declaration as CDAD's specific choice, without copying it. The spec must also:
- Name who writes the pointer. The Stage 5 scribe draft, materialized by the orchestrator, already covers that file and needs no policy change or wider implementer scope.
- Make the pointer part of Promise D's acceptance.
- Give an explicit disposition for `suite-maintenance.md` and `ci-gate.md`: a pointer, or a reasoned decision to leave them.

## Optional findings

### O1. The documented command can silently use `/tmp`
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `spec.md:89–95`; `tests/product_staging.py:43–52`

If `CDAD_TEST_TMP_BASE` names a missing directory, the suite falls back to `/tmp` without warning. I confirmed this with a nonexistent path. The prerequisites cited in `suite-maintenance.md` do not mention creating the directory. A full `/tmp` caused 357 setup errors on 2026-11-17 (`docs/suite-maintenance.md:253`).

The directory exists on this host today, so this does not block. **Move:** require that it exists and is writable, for example with `mkdir -p` before the run.

### O2. The budget ignores the project's own higher measurement
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `spec.md:97–98`; `docs/ci-gate.md:69`

`ci-gate.md` records 46–103 minutes per full run, depending on load. The 120-minute budget still covers that, but the margin is 17 minutes, not the roughly 46 implied by 73:47. **Move:** cite the range as well, so the project does not show two unexplained costs.

### O3. PC-3 does not say what happens without authorization
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `spec.md:58`; `stage-3-tdd.md:75–78`

The general policy pre-authorizes only the epic-closure run. PC-3 schedules a standalone run "subject to" authorization but does not state the outcome if it is missing. **Move:** say that the omission is recorded as `suite completa no realizada`, with reason, selection and limits, and is never reported as green.

### O4. The contract is heavy for one README section
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `spec.md:50–135`, `spec.md:153–154`

There are 14 postconditions and 5 invariants, each needing individual accounting. INV-1 largely repeats PC-14, INV-2 repeats PC-12, and INV-4 repeats PC-9 and PC-10. This sits badly with an epic about reducing administration. **Move:** merge the duplicates, and ask for a short declaration: a four-row table plus command, cost, budget and strategy.

### O5. One source digest has no path
**Verdict: OPTIONAL | Bucket: h | Severity: Nit**
**Provenance:** `spec.md:33`

Digest `c748d311…` belongs to `UNIT-CONTRACT.md` in the architect's packet, under the git-ignored `.cdad-execution/`. The spec gives no path, so a later reader cannot trace it. **Move:** add the path, or cite only the plan and D1.

## Promise by promise

| Promise | Correct against plan and D1 | Is its verification sufficient? |
|---|---|---|
| A. Evidence by moment | Yes; O3 would clarify PC-3 | Yes, contextual review fits |
| B. Reuse and repetition | Yes; it points to `re-entry.md` without copying the rule | Yes |
| C. Command, cost, budget, strategy | Figures match the closure; the strategy does not hold (B1) | No: the criterion requires consistency with sources, and PC-11 fails it |
| D. One declaration, consistent consumers | Shipped methodology is protected; project consumers are not resolved (B2) | No: PC-13 excuses the conflict in advance |

## Other checks requested

- **README location:** acceptable. The section already separates CDAD's own tooling from adopters' requirements. The validator claim is right: `suite-maintenance.md` is not a declared exact path, and a `root` selector must be a directory.
- **Tests that read README:** I found none that conflicts with adding this section. `test_005_006_t6_owner_reviewfix.py` requires `<skill-dir>` on lines naming `cdad_*.py`; `cdad-suite.py` has a hyphen and is not affected.
- **Role sources and packet text:** they state the general default and allow a recorded omission, so an epic feature can comply without changing them.
- **Correction rounds:** a maximum of 2 is declared, with a concrete justification and provisional status.

## Abstentions

- **Future full-suite result and present duration:** not judged. No full run was executed, and this review did not require one.
- **Automated intake of the received message:** not claimed, because I had no verbatim file of it. I validated route C manually: the identification matched, `validate-request` returned 0, and the render was byte-identical to `PACKET.md`.

## Evidence

- **Modified files:** no product files. `docs/.cdad-state.json` was already modified when I first checked.
- **Commit:** none. HEAD is `6be72c11`; since the draft's `791e046a`, only the spec and the state file changed.
- **Commands and results:**
  - `cdad_packet.py validate-request`: rc 0.
  - `cdad_packet.py render | cmp - PACKET.md`: identical.
  - `python3 scripts/cdad-suite.py validate`: rc 0, `status: ok`, 2216 nodeids collected.
  - `python3 -m pytest -q -p no:cacheprovider` on `test_014_001_suite_evidence_defaults.py`, `test_013_002_live_inventory.py`, `test_013_001_criterion_coherence.py`, `test_005_006_t4_readme.py` and `test_005_006_t6_owner_reviewfix.py`: **23 passed in 0.54 s**. This is a baseline before the change, not evidence for the future product.
- **Full suite:** `suite completa no realizada`. This is a draft review; only the five files above ran.

## Next step

B1 and B2 need one corrective batch from the architect. A focused re-review should then check their closure conditions and any regressions in PC-9 and PC-11 to PC-14. If that re-review finds issues that continue the loop, it opens round 2, the last one allowed.