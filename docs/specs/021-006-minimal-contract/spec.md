# Specification — 021-006-minimal-contract

**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md` D14) on 2026-12-26. Independent review: `plan-review.md` (draft round 1 of 2; B1 closed in `plan-review-2.md`, no blocking finding). Adopted correction maximum: 2 per family.  
**Authority:** Epic 021, approved amendment D14 (`docs/epics/epic-021-cycle-efficiency/execution.md:107–118`).  
**Baseline:** `a33b0a5c43132befef1260696d37e126e1c7a424`.

## 1. Functional description

CDAD should produce contracts that state what is indispensable to establish each observable promise, rather than describing every possible implementation case or coverage opportunity.

The architect writes that contract. The independent reviewer evaluates its minimality and sufficiency before approval. Additional hardening remains visible, with its reason, without becoming an implicit requirement or postponing a committed guarantee.

This is a methodology default for adopting projects. This repository declares that it applies the same default.

## 2. Discovery and design decision

The existing methodology already distinguishes promises, postconditions, tests and deferred work. The gap is that eliminating equivalent scenarios does not prevent an architect from specifying unnecessarily detailed, technically distinct conditions that add no indispensable guarantee.

| Consumer | Finding and decision |
|---|---|
| `sources/roles/architect.md:182–193` | R1 already owns specification grouping, equivalent scenarios and deferrals. Extend this owner, not the test-selection rule. |
| `sources/roles/reviewer.md:42–44,108–118` | Draft review already evaluates verification sufficiency. R3 owns finding treatment. Extend R3 with the draft assessment and reference it from the draft duty. |
| `skills/cdad-cycle/references/stage-2-specification.md:49–74,104–120` | Route drafting to R1 and independent draft assessment to R3. Preserve the existing verification strategy. |
| `skills/cdad-cycle/references/stage-4-review.md:92,120` | Reference R3 at the review boundary without reopening the approved specification or replacing test↔postcondition audit. |
| `skills/cdad-cycle/assets/spec-template/spec.md:43–48,80–87` | Keep a short operative application of R1 usable without the role source or generated agent. Preserve grouping, equivalent-scenario treatment, distinct committed outcomes, promise and PC placeholders, reasoned deferral and the R7 reference. |
| `skills/cdad-cycle/packets/substages/{architect-draft,reviewer-plan-review}.md:1–2` | Add operational pointers to R1 and R3 respectively, naming the generated role instructions that carry them. Do not require access to a methodology checkout or loading the full cycle skill. |
| `skills/cdad-cycle/references/handoff-prompts.md:360–369`, Draft prompt | The manual handoff supplies the specification template. Add a short pointer to its R1 application so drafting remains actionable when generated agents are unavailable. |
| `skills/cdad-cycle/references/re-entry.md:261–274`, Architect — spec draft | The checklist already verifies numbered postconditions and promise verification. Add a short R1 pointer alongside that check, referring to the template application rather than duplicating the rule. |
| `skills/cdad-cycle/references/re-entry.md:290–296`, Reviewer — draft review verdict | The checklist verifies sufficiency but could accept a verdict silent on minimality. Require the existing verdict to address the R3 assessment against R1, without a new gate or artifact. |
| `skills/cdad-spec-and-test/SKILL.md:9,23,64` | Its legacy minimal format concerns the concise completion statement. Add a pointer for CDAD unit specifications to the R1 application in the shipped template; do not convert the legacy format into another detailed specification standard. |
| `README.md:91,182–197,267–300,408–423` | The repository already declares local applications separately. Add a short application statement pointing to the role owners, not another definition. Account for skills-only activation when reviewing shipped guidance. |
| `sources/roles/test-writer.md:84–127`, `skills/cdad-cycle/references/stage-3-tdd.md:17–38,150–164,330–340` | R2, R7, verification routing and closure remain unchanged. |
| `sources/roles/orchestrator.md:342–349`, `sources/roles/scribe.md:30,70`, `docs/systemPatterns.md:545,850` | Existing gate, closure and historical record consumers need no normative change. |
| `Makefile:2–18`, `scripts/cdad-generate.py:6`, `tests/test_cdad_generate.py:55` | Existing generation supports both runtimes. Regenerate the affected agents using the existing machinery. |

**Decision:** extend the two role owners and route their consumers by reference, preserving a short operative application in the shipped template. A repository-only convention would not reach adopting projects. A source-only pointer would leave some shipped routes without usable guidance, because adopters need not receive `sources/` or activate generated agents. The template application preserves usability without becoming another normative owner.

A numerical ceiling or automatic text classifier would confuse brevity with sufficiency. A separate minimality gate would duplicate the independent draft review.

### Product surfaces

Editable methodology sources:

- `sources/roles/architect.md`
- `sources/roles/reviewer.md`
- `skills/cdad-cycle/references/stage-2-specification.md`
- `skills/cdad-cycle/references/stage-4-review.md`
- `skills/cdad-cycle/references/handoff-prompts.md`
- `skills/cdad-cycle/references/re-entry.md`
- `skills/cdad-cycle/assets/spec-template/spec.md`
- `skills/cdad-cycle/packets/substages/architect-draft.md`
- `skills/cdad-cycle/packets/substages/reviewer-plan-review.md`
- `skills/cdad-spec-and-test/SKILL.md`
- `README.md`

Generated outputs, never edited by hand:

- `agents/cdad-{architect,reviewer}{,-odoo}.md`
- `agents/claude-code/cdad-{architect,reviewer}{,-odoo}.md`

The eight outputs above are the tracked agents currently containing R1 or R3. Use `make agents` (`Makefile:12–18`); inspect any additional generated delta before accepting it.

Tests belong to the test-writer, under `tests/`. Existing generator and packet-consumer tests are regression inputs, not editable acceptance oracles for the implementer.

No generator, installer, policy, state schema or deployment change.

## 3. Contract

### R1 — architect

For each observable promise, retain only the principal conditions indispensable to establish that promise.

**Decision test:** a condition is principal when, without it, the promise could be accepted while the user does not receive what was promised. Otherwise, it is detail or hardening.

Equivalent scenarios with the same observable result do not create a quota of postconditions. Distinct committed outcomes remain explicit when losing them would weaken the guarantee. Implementation detail, variants and coverage objectives that do not establish an additional indispensable condition are not ordinary postconditions.

Record excluded hardening in `deferred-hardening`, with the reason for each substantive exclusion. Equivalent exclusions may be grouped by reason. `None` remains valid when there is no deferred work.

Minimality is not a quota. It never authorizes weakening acceptance, omitting a committed outcome or reducing its required verification.

### R3 — reviewer

During independent draft review, evaluate the proposed postconditions against R1 and the declared intention. Identify both unnecessary detail and missing indispensable conditions. Explain the affected promise and why the condition can be deferred or must remain.

An omission that leaves a committed promise insufficiently specified or unverifiable is blocking under the existing sufficiency rule. Excess detail is optional by default and blocks only when it meets the existing evidence, consequence and closure requirements for a blocking finding.

Apply existing finding classification, disposition and approval authority. Do not invent a new verdict category, require a particular number of postconditions or turn optional hardening into a blocker without the existing grounds. Preserve the existing treatment of missing-test findings and the R4 promotion boundary.

During result review, retain the approved contract as the acceptance baseline. Minimality is not permission to discard approved obligations.

### Consumers

R1 and R3 remain the only normative owners. Stage references, templates, packet instructions, handoffs, re-entry checklists, the legacy skill and repository declaration apply or reference those owners without independently defining a competing criterion.

Shipped pointers identify R1 or R3 by name and the generated architect or reviewer instructions carrying the rule, not solely by a `sources/` path. Where a role agent is unavailable, the shipped guidance must remain actionable through the specification template and applicable stage references.

The template retains a one- or two-sentence operative instruction, explicitly marked as an application of R1, equivalent to:

> **Application of R1:** Keep only the principal conditions each observable promise needs; equivalent scenarios do not require separate postconditions, and distinct committed outcomes stay. Put the remaining hardening in `deferred-hardening` with its reason.

The effective instructions of both supported runtimes must carry the respective role duty. Manual drafting through the shipped template must not depend on either a generated agent or the methodology source checkout.

## 4. Observable promises and verification

### Promise A — The architect produces a minimal but sufficient contract

**PC-1.** The effective architect instruction makes indispensable principal conditions the default for each observable promise, retains distinct committed guarantees and routes other hardening to reasoned deferral.

- **Property:** a contract can become shorter without becoming weaker.
- **Method:** combined.
- **Acceptance:** independent contrast of R1, stage 2, the specification template, the Draft handoff, architect re-entry checklist, architect draft packet and legacy skill establishes a coherent instruction. The shipped template contains the operative application of R1 and remains usable without `sources/` or generated agents. Applying the decision test excludes a coverage-only variant but retains a distinct promised failure outcome. Equivalent scenarios do not become a quota.
- **Expected evidence:** focused structural checks for owner and consumer routing, including the shipped template and its manual drafting route; independent contextual report contrasting the two decisions above against R1 and R7 and verifying that the template still supports them without source access.
- **Limits:** structural checks cannot prove semantic adequacy or universal future agent compliance. The contrasting decisions are review witnesses, not a mandatory scenario quota.

### Promise B — Independent review detects both excess and omission

**PC-2.** Draft review explicitly assesses minimality against R1 alongside verification sufficiency, without weakening existing finding treatment, independent review or subsequent acceptance against the approved contract.

- **Property:** the reviewer can distinguish a superfluous condition from an indispensable missing guarantee and explain the consequence.
- **Method:** combined.
- **Acceptance:** R3, reviewer draft duty, stage 2, stage 4, reviewer plan-review packet and draft-verdict re-entry checklist agree on the assessment and retain the existing authority boundaries. An otherwise complete verdict silent on minimality does not satisfy the checklist. Independent review confirms that removing an indispensable guarantee is not accepted as simplification, that coverage alone does not justify a new requirement and that excess detail is optional unless the existing blocking requirements are met.
- **Expected evidence:** focused structural checks for reviewer routing, verdict re-entry and retained review obligations; contextual findings against the role sources, stage references, packet and checklist, including finding classification and the approved-contract boundary.
- **Limits:** no textual marker establishes the correctness of a future judgement. The change does not install an automatic semantic evaluator.

### Promise C — The same default reaches supported runtimes and this repository

**PC-3.** Both runtime families, generic and Odoo variants, carry their corresponding canonical role instruction; the shipped skill guidance remains usable without undeployed sources; this repository explicitly applies the same default by reference without creating a competing definition.

- **Property:** selecting a supported runtime, following the shipped manual drafting guidance or developing CDAD itself does not change the default.
- **Method:** combined.
- **Acceptance:** generated architect and reviewer outputs agree with fresh generation for both runtimes; effective role instructions retain the applicable duty. README points to the owners. Inspection of the shipped skill files identified in §2 confirms that no route depends solely on an undeployed `sources/` path for the new criterion. The specification template remains operative without generated agents, the handoff and legacy routes reach that application, and review consumers identify the applicable R3 duty and R1 assessment. Consumer review finds no conflicting or independently maintained definition of the new criterion.
- **Expected evidence:** comparison of tracked outputs with fresh generation, generator and packet-consumer regression results, focused repository-pointer and shipped-route checks, and independent semantic inspection of shipped consumers using only the guidance available to each route.
- **Limits:** skills-only drafting guidance is included; reproducing the complete generated-agent environment or establishing autonomous role execution on a skills-only platform is not. Checkout generation and staged regression do not demonstrate installation on a user's machine, model behavior or adoption by external projects.

## 5. Invariants and protection map

All test filenames below are relative to `tests/`. Existing guards protect adjacent obligations; they do not replace the new focused checks or independent semantic review.

| Protected surface | Required check |
|---|---|
| Architect source, stage 2 drafting and existing review routing | PC-1 owner/consumer checks and contextual contrast; `test_006_006_u3_review_route_and_gate.py`, `test_005_007_t1_progressive_detail_rule.py`. |
| Specification template and retained drafting guidance | PC-1 shipped-template and usability checks; `test_005_007_t6_templates.py`. |
| Architect packet, manual Draft prompt, architect re-entry checklist and legacy skill | PC-1 and PC-3 focused routing checks, including operation without undeployed source paths; contextual inspection. |
| Reviewer source, generated reviewer instructions and finding treatment | PC-2 owner and classification checks; `test_006_006_u4_reviewer_role_agents.py`. |
| Reviewer packet, existing procedure and packet size constraint | PC-2 routing checks; `test_006_006_u2_review_procedure.py`, `test_004_003_t2_plan_review.py`. |
| Stages 2 and 4, draft-verdict re-entry and independent sufficiency assessment | PC-2 contextual review and focused checklist checks; `test_006_006_u3_review_route_and_gate.py`, `test_006_004_u3_principle_single_source.py`. |
| Generated agents | PC-3 separate fresh-generation comparison and `test_cdad_generate.py`. |
| Packet delivery and existing role boundaries | `test_role_packet_consumers.py`, focused packet routing checks and contextual inspection. |
| README application and shipped consumer references | PC-3 reference-resolution checks and semantic review for competing prescriptions or inaccessible guidance. |
| R2, R7, R4, evidence policy, test↔PC traceability | `test_014_001_suite_evidence_defaults.py`, `test_006_004_u3_principle_single_source.py`, diff inspection against the baseline and independent review of the unchanged boundaries. |
| Existing modes, permissions, approvals, generator and installation | Changed-path review plus applicable generator/consumer regression; no new operational interface. |

The following remain invariant:

- Selection of tests remains by observable promise under R2, not by PC count.
- Every committed guarantee retains the verification required by R7, including applicable security, integrity and data preservation obligations.
- A test may protect several PCs; an indispensable behavior may require several tests.
- Existing verification methods, independent sessions, draft-review exemption rules, gates, correction accounting and approval authority remain intact.
- R1 and R3 retain single normative ownership. The template is an operative application, not an independent rule.
- No new role, mode, stage, gate, CLI command, schema field or installation requirement.
- No retrospective rewriting of previously approved contracts.

## 6. Acceptance and evidence cadence

Accept only when:

1. PC-1 through PC-3 have both their executable and contextual evidence, with no unresolved blocking finding.
2. The focused protective checks and proportional regression pass against the attributable revision; generated outputs match the role sources.
3. Independent review confirms the single-owner design, shipped guidance usability and the invariants above. Mechanical checks alone are insufficient.
4. The feature record identifies the actual commands, results, revision, selection and limitations. A missing or stale result is not green evidence.

Use the existing test runner and established generator workflow. The focused regression selection comprises the test-writer's applicable checks and these existing guards under `tests/`:

- `test_cdad_generate.py`
- `test_role_packet_consumers.py`
- `test_006_006_u2_review_procedure.py`
- `test_004_003_t2_plan_review.py`
- `test_006_006_u3_review_route_and_gate.py`
- `test_005_007_t1_progressive_detail_rule.py`
- `test_006_006_u4_reviewer_role_agents.py`
- `test_005_007_t6_templates.py`
- `test_006_004_u3_principle_single_source.py`
- `test_014_001_suite_evidence_defaults.py`

Compare tracked agents with fresh generation separately: the generator regression alone does not establish that the tracked outputs match. Extend the selection only for a named affected consumer or risk.

**Suite completa no realizada:** this unit is inside epic 021. The approved cadence selects focused verification and proportional integration rather than routine repetition of the full suite. This selection does not establish repository-wide integration. Epic closure and its full-suite evidence remain separate and unauthorized by this task.

## 7. deferred-hardening

- **Automated semantic classification of arbitrary specifications:** natural-language indispensability depends on the promise and its context; independent review is the committed verification.
- **Quantitative PC ceilings, coverage metrics and model-output benchmarks:** they measure proxies rather than whether a guarantee is necessary.
- **Retrospective migration of historical specifications and external installations:** not required to establish the default in shipped instructions.
- **Broader cleanup of historical guidance unrelated to this criterion:** would expand the change without protecting an additional committed outcome.

None of these deferrals postpones the three promises or their required verification.

## 8. Correction ceiling

**Maximum: 2 correction rounds per family — provisional until adopted.**

The change uses existing role and generation mechanisms, but the same instruction crosses two role sources, isolated packets, templates, stage references, manual handoffs, re-entry checklists and both runtime families. A first assessment may identify a semantic conflict or missing consumer; a second allows verification of the corrected interpretation and its generated propagation. The primary risk is accidentally weakening acceptance while simplifying the contract or removing guidance used by adopters without access to the role sources.

The maximum applies independently to draft, audit and result under `skills/cdad-cycle/references/bounded-review-cycles.md`. Specification and plan share the draft allowance. No additional round is authorized here.

