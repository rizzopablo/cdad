# 021-005 — Minimal verified fix cycle

**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md` D12) on 2026-12-23. Independent review: `plan-review.md` (draft round 1 of 2; B1/B2 closed in `plan-review-2.md`, no blocking finding). Adopted correction maximum: 2 per family.  
**Epic:** `epic-021-cycle-efficiency`  
**Authority:** `docs/epics/epic-021-cycle-efficiency/execution.md`, D12.  
**Baseline examined:** `80814be904cfd82baf2c1773d9f6a93c3e9f680d`.

## 1. Functional description

When a maintainer reports a defect after a feature has closed, the orchestrator first evaluates whether it can be corrected through the existing focused route. A closed originating feature is neither a reason to require a full investigation nor permission to bypass verification.

For an eligible defect, reuse the established diagnosis, approved scope and existing reliable test. Carry the compact contract in the ordinary dispatch, obtain the correction from an isolated implementer, verify the result and obtain independent review. Preserve the existing approval, evidence, reception, state and closure requirements without duplicating their contents.

The first real application is the missing skill-derived CLI path in the README's orientation example, reported at baseline line 349. It must remain unfixed until the approved procedure is exercised.

## 2. Discovery and design decision

### Consumers and existing responsibilities

| Consumer | Evidence at baseline | Decision |
|---|---|---|
| CDAD maintainers and orchestrator | `README.md:265–327`; `docs/specs/021-002-focused-route/spec.md`, PC-1 onward | Extend the existing repository-only focused-route declaration. |
| Orchestrator consulting repository conventions | `docs/systemPatterns.md:849–852` | Add one pointer to the focused-route guidance beside the existing evidence-cadence pointer through the ordinary Stage 5 Memory Bank update. |
| Operators recording delivery and closure | `README.md:329–354`; `docs/specs/021-003-lean-administration/spec.md:35–52` | Reuse existing records and pointers; no new administrative artifact. |
| Orchestrator selecting the verification method | `skills/cdad-cycle/references/stage-3-tdd.md:138–175,179–205` | Preserve executable, contextual and combined routing, including genuine RED where applicable. |
| Test-writer and reviewer | `sources/roles/test-writer.md:93–106`; `skills/cdad-cycle/references/stage-3-tdd.md:46–48` | Reuse existing protection with an explicit mapping and independent assessment. |
| Native dispatch operator | `skills/cdad-cycle/references/handoff-prompts.md:115–150`; `cli-delegation.md:67–101` | Refer to existing native recovery; no new command or delivery semantics. |
| README readers and wiring verifier | `skills/cdad-cycle/references/orientation.md:25`; `tests/test_005_006_t6_owner_reviewfix.py:89,144–165` | Correct the actual invocation through the first application, without changing its oracle. |

The focused route delivered by `021-002` is already repository-specific (`docs/specs/021-002-focused-route/closure.md:6–13`). The lean administration convention is adjacent to it and has the same applicability (`docs/specs/021-003-lean-administration/closure.md:8–24`). Native recording is already implemented, with other delivery modes retained (`docs/specs/021-004-native-result-record/closure.md:9–16`).

### Proposed design

**Implementation product: `README.md` only**, in two separately attributable changes:

1. Extend “Focused route for contained corrections” with a concise operational rule for post-closure findings, referring to the existing verification and native recovery owners.
2. Apply that procedure to the existing defective invocation under “Lean closing evidence for this repository”.

A new mode, packet type, command, state transition, role or general-purpose shipped workflow would expand the change beyond the authorized repository convention. A correction confined to the defective example, on the other hand, would not deliver the reusable decision rule requested in D12.

The README is therefore the smallest coherent implementation surface. The shipped references remain authoritative for their respective operations and are not rewritten. Existing installed workflows are not changed.

To make the repository-specific rule discoverable without changing shipped role instructions, the ordinary Stage 5 Memory Bank update adds one pointer in `docs/systemPatterns.md` beside the existing evidence-cadence pointer. It directs the orchestrator to the README's focused-route section for post-closure findings without reproducing the rule. The independent focused post-scribe/closure review checks that pointer.

## 3. Contract

### 3.1 Eligibility

The orchestrator evaluates the focused route first for a reported post-closure defect. Entry requires **all** of the following:

- The cause is known and supported by recoverable evidence.
- The affected consumers and correction scope are identified and bounded.
- The required observable result is unambiguous.
- No new design decision is necessary.
- No sensitive risk is introduced.
- A reliable existing test can demonstrate the reported defect and its correction.

The exclusions and competent approval requirements of the existing focused route still apply. The additional conditions govern this post-closure shortcut, not every other use of the focused route.

If any condition is false, unknown or becomes invalid, stop the shortcut, record the reason and continue through the existing applicable route at the earliest affected stage. Preserve valid evidence and renew approval when required.

The originating feature remains closed. Record its identity as provenance, not as a reopened unit or a new authorization.

An active unit may carry the correction **only if its approved contract covers it**. Otherwise, whether there is no active unit or the active unit does not cover the correction, open a competently authorized unit through the existing mechanisms before dispatching the correction. If no such unit is available, stop the shortcut and escalate. Eligibility alone never supplies authorization.

### 3.2 Compact dispatch

The compact contract is the carrying unit's **one approved compact specification**, using the existing focused-route Trivial calibration. The ordinary correction dispatch pins that specification by path and digest and carries it through the existing packet machinery. It is not a second specification, a replacement for approval or an informal supplement to an unrelated unit's contract.

The dispatch must make the following recoverable without a separate duplicate diagnosis or parallel specification:

- Originating finding and evidence.
- Eligibility decision, carrying unit and competent authorization.
- Exact correction boundary, affected consumers and exclusions.
- Expected observable result and protected verifier.
- Existing failing evidence, or the required pre-fix reproduction.
- Assigned role, verification obligations and stop conditions.

The approved contract remains available in its canonical form. Integrating the compact contract into the dispatch does not permit altering a rendered packet, inserting instructions into an inert preamble, omitting required inputs or substituting an informal message for a required packet.

Reuse valid investigation rather than dispatching another discovery or brainstorm solely to restate it. Retain the applicable specification, draft review, approval and correction-round requirements.

### 3.3 Verification and implementation

For an existing test that demonstrably exposes pending executable behavior:

1. Map the existing verifier to the promised result. Apply the existing independent test-writer, AUDIT and RED obligations wherever required. A suitable existing failing test is reused unchanged; no equivalent test is written merely to manufacture RED.
2. Establish that the failure is attributable to the promised defect. Reuse an accredited run only under the existing equivalence rule; otherwise reproduce it before correction.
3. Dispatch the bounded correction to an isolated implementer who cannot modify the protected verifier.
4. Run that same verifier against the correction, followed by proportional regression.
5. Obtain independent result review of the product, its evidence and its adherence to the approved boundary. Apply the existing correction and re-review rules.

A passing baseline, unrelated failure, ambiguous diagnosis, unavailable test or inadequate oracle invalidates this shortcut. It does not justify fabricating failure, weakening the assertion, extending the scope silently or treating contextual review as executable evidence.

Semantic-only work continues through its existing route. This feature's procedural text is such work; its real acceptance case additionally has an executable obligation.

### 3.4 Native recording and traceability

For eligible native child dispatches, use the existing `record --recover-native` procedure from `021-004` when applicable. Retain its correlation data before dispatch and recover the completed result while its packet is active.

Staging is not reception. Complete ordinary reception and its applicable checks before advancing. Record refusals accurately; use an existing legitimate alternative when available, without claiming automatic recovery or fabricating attribution.

Keep the finding, authorization, applicable test evidence, implementation revision, independent review, disposition and closure recoverable through the normal records. Cite existing evidence instead of retranscribing it. No additional permanent tracking file or independently editable ledger is introduced.

## 4. Observable promises and verification

### Promise A — The orchestrator recognizes a contained post-closure correction

**Property:** A maintainer can locate the rule, determine whether a reported defect qualifies, identify which unit may carry it and determine what happens if the shortcut is unavailable.

- **PC-1.** The README expressly directs the orchestrator to evaluate the focused route first for post-closure findings and requires all six eligibility conditions in §3.1. The ordinary Stage 5 Memory Bank update adds one pointer to that section in `docs/systemPatterns.md`, beside the existing evidence-cadence pointer.
- **PC-2.** The guidance preserves existing exclusions, competent authorization and ordinary alternatives. An active unit is used only when its approved contract covers the correction. Otherwise, a competently authorized unit must be opened through the existing mechanisms before correction dispatch; if none is available, the shortcut stops and escalates. Uncertainty, changed scope or lost verification stops the shortcut without reopening the originating feature.
- **PC-3.** The rule remains specific to development of CDAD itself and does not displace any existing focused, standard, complex, light, legacy, packet, documentary, native or external execution option.

**Method:** Contextual review.

**Acceptance:** An independent reviewer applies the text to the reported README defect, an otherwise similar finding with unresolved impact or an unreliable test, and an eligible finding with no active unit. The first is eligible subject to evidence and approval; the second is escalated; the third requires a competently authorized unit before correction dispatch and stops if none is available. An unrelated active unit does not supply authorization. No contradiction with the existing focused declaration is found.

The independent focused post-scribe/closure review confirms that the Memory Bank pointer is adjacent to the existing evidence-cadence pointer, identifies post-closure findings and leads to the correct README section without duplicating the rule.

**Expected evidence:** Independent review identifying the examined README revision, the decisions, supporting passages and any limitations; the ordinary Memory Bank diff and independent focused post-scribe/closure review of the pointer.

**Limits:** This establishes the meaning of the operator guidance and its discoverability through the repository's Memory Bank, not automatic enforcement, automatic reading in every session or universal future compliance.

### Promise B — An eligible fix avoids duplicate work without losing safeguards

**Property:** A maintainer can carry a known defect through the existing delivery procedure without repeating its diagnosis or inventing a test.

- **PC-4.** The operational guidance identifies the carrying unit, its one approved compact specification pinned and carried by the dispatch, the compact dispatch content, reuse of accredited diagnosis and test evidence, and the circumstances requiring additional investigation or reproduction.
- **PC-5.** It retains the applicable independent test-writer and verification gates, isolated implementer, protected oracle, focal verification, proportional regression, independent result review, competent disposition and ordinary closure.
- **PC-6.** It directs applicable native results through the existing recovery and reception procedure without conflating staging with acceptance or removing alternative delivery modes.
- **PC-7.** Its traceability uses existing records. No new mandatory artifact, schema, CLI operation, role or exemption is introduced.

**Method:** Contextual review against the approved contract and the consumer inventory in §2.

**Acceptance:** The independent reviewer can reconstruct the route, identify which approved specification authorizes the correction, determine which repeated work is avoided and locate every retained obligation. No reduction depends on an ungranted exemption or missing evidence.

**Expected evidence:** Independent review with a mapping to the existing verification, dispatch and closure sources. An actual application record supports the assessment.

**Limits:** No runtime performance, token savings, automatic orchestration or general compatibility guarantee is made.

### Promise C — The known README defect is corrected through the new procedure

**Property:** The existing orientation example gives readers the correct skill-derived command and passes its unchanged wiring verifier.

- **PC-8.** After the procedural README extension and before the example correction, the independent test-writer runs the existing test `tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_a2_cli_invocations_derived_from_skill_dir`. It fails for the README invocation identified at baseline line 349. Evidence identifies the revision, actual offending line, assertion and command. The new procedural text does not introduce another violating invocation.
- **PC-9.** Only after the route has been approved and its procedural guidance produced, the orchestrator records the eligibility decision and dispatches the bounded example correction to an isolated implementer through that route. The approved `021-005` specification covers the correction and is pinned and carried by the dispatch. The verifier remains unchanged.
- **PC-10.** The corrected orientation example derives the CLI path from `<skill-dir>/scripts/`, preserves the intended `status` operation and agrees with `skills/cdad-cycle/references/orientation.md:25`. The unchanged focal test now passes.
- **PC-11.** Independent result review verifies the correction, before/after evidence, actual use of the compact route, applicable recovery/reception evidence and absence of unauthorized changes.

**Method:** Combined — executable verification and independent contextual review.

**Acceptance:** The same protected test exhibits the attributable failure on the revision containing the procedural extension before the example correction and passes afterwards. The reviewer confirms both the reader-facing correctness of the example and the actual execution sequence. A passing test alone does not accept the procedure.

**Expected evidence:** Initial test-writer mapping and baseline failure, attributable post-extension pre-fix and post-fix outputs, protected-test identity, product diffs/revisions, ordinary dispatch and reception records, eligibility decision and independent review.

**Limits:** The wiring assertion verifies textual invocation structure, not the availability of a particular installation, successful execution in every runtime or semantic fidelity of the surrounding instructions. The first application uses the already active and expressly authorized `021-005` unit; it does not exercise the no-active-unit case. That decision is verified contextually under Promise A.

## 5. Production sequence and protected boundaries

1. Obtain independent draft review and competent approval of this specification and correction maximum.
2. Through the applicable existing test-writer and verification route, establish the independent test-writer's mapping of the protected verifier to the defect and record the initial baseline failure. Preserve the original invocation.
3. Produce the README procedural extension as a bounded semantic change. Record its revision separately from the example correction. On that revision, the independent test-writer runs the unchanged focal verifier and records the attributable pre-fix evidence required by PC-8, confirming that the reported defect remains demonstrable and that the extension adds no new offender. The initial baseline failure does not substitute for this run.
4. Use the approved extension for the real correction within `021-005`. Record the decision, compact dispatch, applicable native recovery, implementation and focal evidence.
5. Verify the integrated README and submit both changes and the actual execution trace to independent result review.
6. Resolve findings through the competent roles, obtain competent acceptance of the reviewed result and complete the ordinary feature-level closure and Memory Bank obligations. Include the pointer specified in PC-1 in the ordinary Stage 5 update and obtain its independent focused post-scribe/closure review before closing the feature.

No separate reopening of `021-003` or speculative sixth epic feature is required. The first application is expressly part of D12's authorized `021-005` acceptance.

**Admitted sources:** The approved epic plan and execution authority, the approved specifications and closure evidence for `021-002` through `021-004`, the baseline README and shipped references identified in §2, the existing Memory Bank cadence pointer, the protected test and ordinary execution evidence.

**Editable implementation product:** `README.md` only, bounded per production dispatch. The first dispatch excludes the defective example; the second is confined to that example.

**Protected acceptance inputs:** The approved specification, prior evidence, original baseline snapshots, acceptance tests, shipped source references and independent review records. GREEN must not change them.

The orchestrator maintains the ordinary administrative records separately under its existing authority. The `docs/systemPatterns.md` pointer is an ordinary Stage 5 Memory Bank update, not an expansion of GREEN's implementation scope.

## 6. Invariants and acceptance

- No methodology default, permission, delivery protocol, state schema or installation changes.
- No direct orchestrator correction of the product.
- No skipped approval, independent role, applicable test gate, reception, state registration or closure obligation.
- No reopening, decentralization, worktree work, OpenChamber integration, publication, push, deployment, reinstall or epic closure.
- No suppression or relabeling of adverse, stale, interrupted or unattributable evidence.
- No correction of unrelated failures as part of this unit.

### Focused and proportional verification

Use the project's established runner for these selections:

1. The exact focal node in PC-8, before and after the correction.
2. `tests/test_005_006_t6_owner_reviewfix.py` — surrounding wiring protections.
3. `tests/test_005_006_t4_readme.py` — README regression.
4. `tests/test_021_004_native_result_recovery.py` — proportional protection of the recovery behavior being referenced, subject to valid recorded-run equivalence.
5. `tests/test_014_001_suite_evidence_defaults.py` — evidence-cadence regression.
6. `tests/test_013_001_criterion_coherence.py` — criterion coherence.
7. `tests/test_013_002_live_inventory.py` — live inventory consistency.

Also inspect the scoped product diff and run `git diff --check`. Apply additional checks only for a named affected risk or an existing mandatory obligation.

Record structural/executable outcomes separately from independent contextual findings. An adverse outcome remains visible with attribution and disposition; an unresolved effect on a committed promise blocks acceptance.

**Suite completa no realizada:** This is a feature inside epic 021. The authorized cadence uses focused verification and proportional integration at feature level. Record the actual selection, results and limits; no green claim extends to the rest of the suite. The ordinary epic-level run and epic closure remain outside this mandate.

**Feature acceptance requires:** PC-1 through PC-11 supported by the specified evidence, the first real correction demonstrably performed through the approved procedure, the required Memory Bank pointer independently checked, no unresolved blocking finding, and all ordinary approvals and closure requirements satisfied.

## 7. Correction maximum

**Proposed maximum: 2 correction rounds, provisional until adopted**, independently for draft, audit and result families.

The product change is confined to a single file and the concrete defect has an existing narrow verifier. However, the procedural wording couples focused eligibility with mixed verification, existing-test reuse, native recording and reception. An imprecise instruction could accidentally authorize bypassing a gate even while the example passes. Two rounds allow an initial substantive assessment and a further correction if the first verification exposes such a conflict.

The existing bounded-review rules govern consumption and adjudication. This proposal authorizes no extension.

## 8. deferred-hardening

- **Automatic eligibility detection or workflow enforcement:** Would require executable policy and broader orchestration design outside D12.
- **New packet formats, state fields and administrative automation:** Existing dispatch and recording machinery already provides the necessary evidence.
- **Runtime-wide recovery compatibility and performance measurements:** Not needed to verify the repository convention; the limits of `021-004` remain.
- **Intermittent SIGINT and unrelated suite failures:** Outside the bounded README correction. Preserve and report any observed adverse evidence; escalate any newly established impact on this contract.
- **Installation and publication validation:** Explicitly outside the owner's mandate.

No committed promise is deferred.