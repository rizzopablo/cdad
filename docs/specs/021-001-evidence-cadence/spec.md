# 021-001 — Evidence cadence for CDAD itself

**Epic:** `epic-021-cycle-efficiency`  
**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md`) on 2026-12-22. Independent re-review: `plan-review-2.md` (no blocking finding). Adopted correction maximum: 2 per family.  
**Correction:** Draft family, round 1 of 2.  
**Delivery:** Documentary change, one implementation unit; no separate plan.

## 1. Functional description

Maintainers of CDAD need to know which verification to perform at each point in the development cycle, when existing evidence is sufficient, and how to budget a complete run.

This feature establishes one project-specific declaration that avoids routine full-suite repetition without losing committed checks. It distinguishes a feature within an epic from a standalone feature.

The declaration applies to **development of this repository only**. It does not change the methodology distributed to adopting projects.

## 2. Contract and design

### 2.1 Product and ownership

The editable product for GREEN is `README.md`, limited to **Maintaining CDAD itself**. Add a short, clearly identifiable project evidence declaration there, preserving the existing maintenance links and distinctions.

The intended shape is a four-row table covering the evidence moments, followed by concise guidance on reuse, commands, environment, cost, budget and execution strategy. Link to existing technical instructions instead of reproducing them.

This location is proposed because:

- It already distinguishes CDAD's own development tooling from requirements for adopting projects (`README.md:167–180`).
- It is an exact documentary path admitted by the current policy (`docs/cdad-policy.json:22–25`).
- It allows the existing suite-maintenance document, methodology and acceptance inputs to remain protected, without widening the implementer's write scope.

The alternative of editing `docs/suite-maintenance.md` is attractive for proximity to the technical instructions, but that exact path is not declared in `documentation_files`. The packet validator requires an explicitly declared exact documentary path (`skills/cdad-cycle/scripts/cdad_packet.py:1491–1494`). A broad `docs/` write scope would also overlap protected inputs. Neither changing project policy nor widening permissions is justified for this feature.

The general methodology remains owned by `skills/cdad-cycle/references/stage-3-tdd.md` §“Test evidence policy”. The README declaration owns only CDAD's application of that policy. It references the existing equivalence rule and technical instructions rather than reproducing them.

### 2.2 Discovery through project consumers

The general policy names `systemPatterns.md` as a location for finding project-specific commands. The following dispositions make the local choice recoverable without creating another editable definition.

| Consumer | Disposition | Responsibility and rationale |
|---|---|---|
| `docs/systemPatterns.md:830–844` | Add a direct pointer to the README declaration, identifying it as CDAD's specific operational choice under the general policy. Do not copy the cadence, commands or budget. | The Stage 5 scribe drafts the Memory Bank update from the verified result; the orchestrator materializes it following the applicable approval. The existing paragraph identifies the methodology defaults but does not direct maintainers to CDAD's choice. |
| `docs/suite-maintenance.md:225–233` | Leave unchanged. | Its statement governs authorization and use of complete selections produced by `surface`. The general recommendation permits recorded omission. The README must explicitly distinguish that general recommendation from the project's choice of when to select a complete run, while retaining the maintenance document's authority over selection mechanics. |
| `docs/ci-gate.md:3–9,33,69` | Leave unchanged. | It describes a particular full-run gate, its authorization, execution and cost. It does not require invoking that gate at every feature closure. The README must distinguish use of that gate from CDAD's ordinary execution strategy. |

These are proposed dispositions, not a presumption of compatibility. Independent review must examine the actual resulting instructions together. A reader following the project guidance must not be required to take contradictory actions. An unresolved contradiction blocks acceptance and returns to the orchestrator for disposition.

The `systemPatterns.md` pointer is a required closure deliverable, not an expansion of GREEN's scope. Its absence cannot be excused by the README implementation being complete.

### 2.3 Authorized sources and protected inputs

Source snapshot: repository revision `1b609fd552e07aa83368146e55f7f944239903dc`, with the approved plan and decision D1 identified below.

| Source | Applicable evidence |
|---|---|
| `docs/epics/epic-021-cycle-efficiency/plan.md:38–69,75,85–114` | Approved cadence, historical baseline, ownership, acceptance and reach |
| `docs/epics/epic-021-cycle-efficiency/execution.md:3–23` | Delegation, current stopping point and decision D1 |
| `skills/cdad-cycle/references/stage-3-tdd.md:62–116` | General defaults, authorization, project declarations and evidence sufficiency |
| `skills/cdad-cycle/references/re-entry.md:195–207` | Equivalence of recorded runs and retry conditions |
| `docs/suite-maintenance.md:6–23,113–151,197–232,246–271` | Inventory obligations, structural limits, execution command and environment |
| `tests/product_staging.py:43–52` | Temporary-base eligibility and fallback behavior |
| `docs/specs/020-002-retire-derived-pins-and-migrate/closure.md:131–145` | Historical full-suite measurement and two-half execution strategy |
| `docs/specs/020-001-project-permissions-in-config/closure.md:84–92` | Prior two-half evidence and single-process load failures |
| `docs/ci-gate.md:3–9,33,69` | CI authorization, runner and historical cost range |
| `docs/systemPatterns.md:33,830–844` | Parallel runner reference and existing methodology guidance |
| `tests/test_014_001_suite_evidence_defaults.py`, `tests/test_013_002_live_inventory.py` | Existing regression and consumer surfaces; not new semantic oracles |
| `docs/specs/021-001-evidence-cadence/plan-review.md` | Draft-1 findings and correction criteria |

The approved contract, sources, existing tests, independent review and acceptance records are protected from GREEN. The implementer receives only the declared documentary product as writable. The separate Stage 5 pointer follows the existing Memory Bank responsibilities.

The reviewer may inspect existing role sources, packet common instructions, stage references, epic integration and closure references, and relevant README regressions to establish consumer compatibility. No external evidence is required.

## 3. Observable promises and postconditions

### Promise A — Maintainers can choose the right evidence at each moment

**Property:** A maintainer can determine the ordinary verification for a task, an epic feature, a standalone feature and epic closure without having to reconcile competing project rules.

- **PC-1. Task:** The project declaration requires focused verification and proportional regression over the affected surface. It does not prescribe a routine complete suite during iteration, debugging or a role handoff.
- **PC-2. Feature inside an epic:** The ordinary closure uses proportional integration, including affected shared contracts. The full suite is omitted by default. The closure records `suite completa no realizada`, the reason, the selection actually executed and its limits. A named risk can justify broader evidence, subject to sufficient authorization.
- **PC-3. Standalone feature:** The declaration schedules one ordinary full-suite run at closure, subject to sufficient authorization. Approval of an implementation or availability of a command does not confer that authorization. If authorization is missing, record `suite completa no realizada`, the reason, the selection actually executed and its limits. The omission is not a green result.
- **PC-4. Epic closure:** The declaration schedules one ordinary complete run, preserving the existing policy authorization and the requirement for an express owner dispensation, recorded with its reason for that closure, if omitted.

**Method:** Contextual review.

**Acceptance criterion:** Independent review can derive each of the four decisions from the declaration, including the distinction between standalone and epic-member features and the different authorization consequences.

**Expected evidence:** A reviewer comparison of PC-1–PC-4 against the approved plan, D1 and the general policy, citing the resulting declaration and any discrepancies.

**Limits:** Documentary review establishes what maintainers are instructed to do, not that every future execution will follow the instructions. It does not certify a future full-suite result.

### Promise B — Reuse avoids unnecessary reruns without concealing failures

**Property:** A maintainer can distinguish reusable evidence from a result that must be supplemented or replaced.

- **PC-5. Reuse:** The declaration directs maintainers to cite an equivalent registered run under `re-entry.md` §“Equivalence of a registered run”. A change of role or gate alone is not a reason to repeat it.
- **PC-6. Repetition:** A repeat requires a recorded named risk or invalidated evidence. The affected verification is repeated at the necessary breadth; complete repetition is justified only when the affected risk or invalidation warrants that breadth. Retry conditions and authorization remain applicable.
- **PC-7. Insufficient evidence:** An omission, failure, stale or non-attributable result cannot be presented as green. Relevant skips and instability remain visible. Missing evidence for a committed obligation blocks its acceptance rather than being excused by the cadence or budget.

**Method:** Contextual review.

**Acceptance criterion:** Review demonstrates that the declaration supports reuse of equivalent evidence, demands fresh affected evidence after invalidation and cannot reasonably be read as authorizing repeated attempts until green.

**Expected evidence:** A reasoned comparison with `re-entry.md:195–207` and `stage-3-tdd.md:81–116`, including the distinction between local correction and uncertain or shared impact.

**Limits:** No runtime enforcement, automatic equivalence detection or retry counter is promised. The declaration cannot establish equivalence for an individual run without its actual evidence.

### Promise C — Maintainers can plan and execute the complete suite

**Property:** A maintainer can identify the project's commands, execution environment, historical cost, operational budget and ordinary execution strategy without mistaking any of them for proof of execution.

- **PC-8. Commands and environment:** The declaration identifies the repository root as the execution context, the Python/pytest environment for this repository and an explicit focused selection using `python3 -m pytest -q` with the selected test paths or nodeids. It identifies the complete selection as `tests/`, with the existing documented single-process command:

  ```sh
  CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite python3 -m pytest -q tests
  ```

  This command identifies the complete selection; it is not the ordinary execution shape specified in PC-11. For the ordinary strategy, use the same environment and pytest invocation with each half's explicit file list in place of `tests`.

  Before execution, verify that the chosen temporary directory exists, is writable and searchable, has sufficient capacity, is outside Git worktrees and has no `version.txt` in its ancestors. An unusable override may silently fall back to another temporary location, including `/tmp`. Reference `docs/suite-maintenance.md` for the operational details. Distinguish structural inventory validation and collection-only inspection from test execution.

- **PC-9. Cost and provenance:** The declaration reports the attributable historical measurement of **73 min 47 s for two sequential halves**, comprising **21 min 33 s** and **52 min 14 s**, covering **255 files, 2,211 passed, 5 skipped and 0 failed** on 2026-11-22. Cite the `020-002` closure. Also identify the separately documented **46–103 minutes** for non-parallel complete runs under varying host load (`docs/ci-gate.md:69`). Neither measurement guarantees present duration or establishes a speedup between different revisions or execution shapes.

- **PC-10. Budget:** The declaration specifies a finite planning budget for one ordinary complete run. The proposed budget is **120 minutes of wall-clock execution for both halves together**, allowing headroom over the cited measurements, including the higher recorded CI cost. This is an operational allocation, not an observed duration, a command timeout or authorization for additional runs. If the environment or budget is insufficient, the maintainer records the limitation and resolves it or escalates before claiming completion.

- **PC-11. Execution strategy:** The ordinary complete run uses **two sequential halves**, because previous single-process runs have exhibited load-dependent failures in concurrency and kill tests. Derive and record two disjoint file lists from the current complete collection. Together they must cover that collection exactly once. Execute them sequentially against the same candidate and equivalent environment, avoid competing load where practicable, and retain attributable commands, selections, outputs, outcomes and aggregate duration. The halves constitute one logical complete run only when completeness and attribution are established. An interrupted or incomplete execution remains identified as such.

  The single-process command remains available, with its known load limitation disclosed. `scripts/cdad-suite.py parallel` is an alternative when parallel execution is deliberately selected under its documented conditions. The CI gate applies when an attributable CI verdict is required and uses its own `cdad-suite.py close --all` route. Neither is the ordinary local strategy, nor does either justify an automatic additional complete run.

**Method:** Contextual review.

**Acceptance criterion:** The declaration supplies an actionable command and environment, a traceable measurement tied to its actual execution shape, a finite budget and one unambiguous ordinary strategy consistent with the admitted sources. A maintainer can determine how to account for complete coverage and distinguish the alternative routes. Inspection or collection cannot be mistaken for complete execution.

**Expected evidence:** Independent comparison of the command and environment with the existing maintenance instructions and temporary-base implementation; the figures and load limitation with the historical closures and CI documentation; and the budget and strategy with the approved specification. The reviewer establishes that the two recorded selections would have to cover the current collection exactly once, rather than relying on historical file counts.

**Limits:** No new benchmark, host-capacity measurement, runner modification, parallel-mode guarantee or actual full run is required to verify this documentary promise. Historical duration does not establish present performance, and splitting execution does not guarantee freedom from instability.

### Promise D — The project has one discoverable declaration without changing other projects

**Property:** Maintainers can locate CDAD's evidence decision through the usual project documentation without confusing it with the general methodology or encountering conflicting operational instructions.

- **PC-12. Ownership and discovery:** `README.md` §“Maintaining CDAD itself” contains the single identifiable, concise project declaration. Its scope is explicit, and it points to the methodology owner, equivalence owner and relevant project maintenance instructions. The general README guidance remains distinguishable from this local declaration. At closure, `docs/systemPatterns.md` directly points to that declaration as CDAD's specific choice, without reproducing it. The Stage 5 scribe drafts the pointer and the orchestrator materializes it under the applicable approval.
- **PC-13. Consumer compatibility:** The README explicitly distinguishes the methodology's general feature-closure recommendation from CDAD's project-level choice, including the permitted recorded omission for an epic feature. Independent review checks the actual instruction a maintainer obtains from the README, `systemPatterns.md`, suite-maintenance and CI guidance, role sources, common packet instructions, stage references and epic references. It verifies the dispositions in §2.2 and finds no unresolved contradiction about when to run, omit, authorize or repeat the complete suite. General wording is neither automatically a conflict nor automatically exempt from this check.
- **PC-14. Preserved boundaries:** GREEN changes only the declared README maintenance section. The required project-discovery pointer is delivered separately through the Stage 5 Memory Bank process. Shipped skills, role sources, generated agents, packet instructions, project policy, runners, tests and historical records remain unchanged. No existing mode, inventory obligation, CI distinction or committed verification disappears.

**Method:** Independent contextual review, supported by repository diff inspection and applicable existing regression checks.

**Acceptance criterion:** The reviewer identifies exactly one project owner and establishes that maintainers following the ordinary documentation route can find it. Review confirms the reach and compatibility of the relevant consumers and reports no unresolved conflicting instruction or out-of-scope change. Final acceptance requires the actual materialized `systemPatterns.md` pointer; a proposed pointer alone is insufficient.

**Expected evidence:** A scoped implementation diff, a consumer comparison with source locators, applicable focused regression results, the independent reviewer's explicit conclusion on D1, and closure evidence identifying the materialized pointer and confirming its target and meaning.

**Limits:** The review establishes consistency of the examined repository surfaces. It does not demonstrate behavior of external installations, deployed agents or every possible future consumer.

If a genuine contradiction cannot be resolved within the declared product and the existing Memory Bank responsibility, this promise blocks. The implementer reports the conflicting sources for disposition rather than modifying shipped methodology or protected inputs.

## 4. Invariants

The preservation requirements are verified through the postconditions above, not through a duplicate acceptance checklist.

| Invariant | Verification |
|---|---|
| No required evidence, approval, role separation or existing gate is replaced by a cadence statement. | PC-1–PC-7 and PC-14; compare the declaration with the applicable evidence and gate requirements. |
| Historical measurements, proposed budgets, structural inventory integrity, test execution, complete-suite results and CI outcomes remain distinct. | PC-8–PC-11 and PC-14; trace numerical claims and compare the operational instructions with their sources. |
| The methodology defaults for adopting projects remain unchanged, and CDAD has exactly one local declaration. | PC-12–PC-14; inspect ownership, consumer instructions and the scoped diffs. |

A reviewer may establish these invariants in the corresponding promise assessment without producing separate duplicate evidence.

## 5. Verification and delivery

This is a semantic documentary product. All four promises require independent contextual review. No new executable behavior is introduced; no artificial wording tests, property-test quota or new E2E journey is required.

The existing verification obligations remain in force:

1. Inspect the product diff and confirm the exact GREEN write boundary.
2. Select existing focused regressions relevant to the README and evidence-policy consumers. Record the actual selection, results and limits; expand it when a named dependency or risk warrants expansion.
3. Preserve the existing live-inventory controls at their applicable gates, using `python3 scripts/cdad-suite.py validate` with the existing responsibilities.
4. Independently contrast the resulting declaration against PC-1–PC-14 and the protected sources. Record omissions, contradictions, unsupported claims and verification limits.
5. During Stage 5, obtain the scribe's Memory Bank pointer draft and have the orchestrator materialize the approved update. Verify the resulting pointer against PC-12 and the consumer assessment before final acceptance. If independent review preceded materialization, complete the focused independent check of that remaining documentary promise.
6. Keep structural/executable evidence separate from the independent semantic conclusion.

The focused regression candidates identified by draft review are:

- `tests/test_014_001_suite_evidence_defaults.py`
- `tests/test_013_002_live_inventory.py`
- `tests/test_013_001_criterion_coherence.py`
- `tests/test_005_006_t4_readme.py`
- `tests/test_005_006_t6_owner_reviewfix.py`

The prior review's successful baseline is not evidence for the changed product. Select or reuse evidence only under the applicable equivalence requirements.

This feature is itself part of an epic. Its ordinary evidence is therefore proportional integration, with the full-suite omission and its justification recorded. This specification neither requests a complete run for this feature nor credits the future epic-closure run.

## 6. Acceptance criteria

- [ ] Independent review accounts for PC-1–PC-14, including the preservation requirements mapped in §4.
- [ ] The short README declaration and the materialized `systemPatterns.md` pointer establish one recoverable project decision.
- [ ] The consumer review supports the dispositions of `docs/suite-maintenance.md` and `docs/ci-gate.md`, with no unresolved contradictory instruction.
- [ ] The full-suite command, environment, sourced cost, adopted budget and ordinary two-half strategy are operationally clear.
- [ ] Applicable focused and structural checks have attributable outcomes; no committed obligation lacks sufficient evidence.
- [ ] The closure distinguishes executed checks from omissions and makes no unsupported green claim.
- [ ] The implementation and Memory Bank diffs respect their separate responsibilities and write boundaries.
- [ ] No blocking finding or unclassified uncertainty remains.

Approval belongs to the competent approver under `execution.md`. The architect does not approve this draft.

## 7. Maximum correction rounds

**Maximum: 2 per family — provisional until adopted.**

The maximum applies independently to draft, audit and result where applicable.

The implementation is confined to one documentary section, with a separate discovery pointer through an existing Memory Bank responsibility. The historical evidence and commands already exist. The consequential risks are semantic and cross-document: changing the meaning of the shipped recommendation, confusing authorization with evidence, making a local decision undiscoverable, or allowing an incomplete execution to count as complete. Two rounds allow correction and verification of these coupled interpretations without treating the bounded documentary change as an open-ended redesign.

The orchestrator records and adjudicates consumption under `skills/cdad-cycle/references/bounded-review-cycles.md`. This proposal grants no extra rounds.

### Current correction

**Draft family, round 1 of 2 — corrective batch following `plan-review.md`.**

| Finding | Correction | Required focused verification |
|---|---|---|
| B1 | PC-8–PC-11 distinguish the complete command from the ordinary two-half strategy, disclose load failures, attribute the historical measurement and identify alternative routes. | Compare with both epic 020 closures, the maintenance command, CI guidance and the approved plan. |
| B2 | §2.2 and Promise D require a materialized `systemPatterns.md` pointer, assign responsibilities and give reasoned dispositions for the other two consumers. | Confirm discoverability, compatibility, acceptance timing and separate write boundaries. |
| O1 | PC-8 requires an eligible temporary directory and discloses silent fallback. | Contrast with `tests/product_staging.py:43–52`. |
| O2 | PC-9 and PC-10 include the recorded CI cost range in the budget rationale. | Check provenance and distinguish the measurements from the proposed allocation. |
| O3 | PC-3 states the outcome when standalone authorization is missing. | Compare with the general authorization and omission policy. |
| O4 | §2.1 requests a short declaration; §4 maps preservation requirements to existing postconditions instead of duplicating acceptance work. | Confirm that no distinct committed behavior was removed. |
| O5 | §2.3 uses the recoverable approved plan and D1 rather than an unlocated packet digest. | Confirm source traceability. |

The focused independent re-review is still required to close this corrective batch. It must check both blocking closure conditions and regressions in the affected promises. This draft records no approval, adjudication or authorization for an additional round.

## 8. Out of scope

- Changing methodology defaults, installed agents, packet format or project policy.
- Creating an automatic cadence selector, new gate, role or evidence ledger.
- Implementing the focused route or administrative reductions assigned to `021-002` and `021-003`.
- Changing runner behavior, fixing known suite instability or optimizing execution performance.
- Performing the epic-wide efficiency comparison or certifying epic closure.
- Installation, publication, deployment and the other exclusions of the approved epic.

## 9. deferred-hardening

- **Automatic cadence enforcement:** Deferred because the committed product is an operational declaration, not a scheduling mechanism.
- **Fresh timing benchmarks and parallel-run optimization:** Deferred because the requested cost declaration is supported by attributable historical evidence; a new comparative performance claim is not promised.
- **Host-specific reliability improvements:** Deferred because temporary storage and load-dependent instability are existing execution concerns, not defects introduced by this declaration.

No committed postcondition is deferred.

---

### Draft provenance and read-only evidence

**Intake:** Route C. Native verbatim capture of the received message was unavailable, so automated received-dispatch `intake` validation is not claimed. The original identification was manually compared with the canonical Route C render. The request and published packet validated successfully, and the complete canonical render was byte-identical to `PACKET.md`. The execution context has schema version 2.

**Validation commands and outputs:** The following use the supplied installation and product root.

```sh
r=<repo>
cd "$r"
p=.cdad-execution/packets/021-001-evidence-cadence-architect-draft-002
cli=<home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py

python3 -B "$cli" validate-request \
  --project-root "$r" --request "$p/REQUEST.json"

python3 -B "$cli" validate-packet \
  --project-root "$r" --request "$p/REQUEST.json" \
  --packet "$p/PACKET.md"

python3 -B "$cli" render \
  --project-root "$r" --request "$p/REQUEST.json" \
  --route C

python3 -B "$cli" render \
  --project-root "$r" --request "$p/REQUEST.json" \
  | cmp - "$p/PACKET.md"

sha256sum "$p/UNIT-CONTRACT.md"
sha256sum docs/epics/epic-021-cycle-efficiency/plan.md
```

- `validate-request`: rc 0.
- `validate-packet`: rc 0.
- Route C render: identification matched.
- Canonical packet comparison: identical, no differences.
- Unit contract SHA-256: `c748d311695075d6f55cbfbcba31c676ef41be1fb96b37c947bf417901a2d878`.
- Approved plan SHA-256: `44e00fed5f248dcd24e03e66b565d441704b6752d40ee09415d5c506b9583e28`.

**Repository evidence:**

```sh
git rev-parse HEAD
git status --short
git diff --stat
```

```text
1b609fd552e07aa83368146e55f7f944239903dc
 M docs/.cdad-state.json
 docs/.cdad-state.json | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
```

The state-file change was present during read-only inspection; this architect made no changes.

- **Modified files by this role:** None.
- **Tests:** Not executed during architectural drafting.
- **Full suite:** `suite completa no realizada`; this task was a documentary draft correction, not product verification.
- **Commit:** None.

**Status: Approved (agent-delegated by <owner>, epic-021) on 2026-12-22.** The draft provenance above describes the state at drafting time.