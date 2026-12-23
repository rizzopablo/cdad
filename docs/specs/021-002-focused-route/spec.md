# 021-002 — Focused route for maintaining CDAD

**Epic:** `epic-021-cycle-efficiency`  
**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md`) on 2026-12-22. Independent re-review: `plan-review-2.md` (no blocking finding). Adopted correction maximum: 2 per family.  
**Delivery:** Documentary, one implementation unit; no separate plan.  
**Correction:** Draft family, round 1 of 2 (provisional maximum).

## 1. Functional description

A maintainer can identify a small, contained correction, use the shortest applicable existing CDAD procedure and know when to return to the full cycle. The route reduces preparation and unnecessary handoffs, not verification.

## 2. Contract and technical context

**Product:** one short declaration in `README.md`, under “Maintaining CDAD itself”, beside “Evidence cadence for this repository”. Apply it only to development of CDAD itself. Reference the existing cadence rather than duplicating it.

**Admitted sources:** the approved unit contract, epic plan and execution authority, and the repository sources below at `5fb00ec1`, except where a historical revision is specified. Stage references are relative to `skills/cdad-cycle/references/`.

| Existing mechanism | Applicable boundary |
|---|---|
| Trivial calibration (`stage-2-specification.md:163–169`) | Compact specification and dialogue; consultation only when warranted. Approval remains. |
| Draft-review exemption (`stage-2-specification.md:85–90`) | Explicit owner decision registered with approval; not an executed review. |
| Verification routing (`stage-3-tdd.md:148–173`) | Executable, semantic-only and mixed promises retain their respective obligations. |
| Maintenance precedent (`docs/specs/019-007-suite-selector-maintenance/closure.md:1–11`) | A bounded repair to a verification instrument still had a contract, approval and review. |
| Delegation (`sources/roles/orchestrator.md:139–147`; `docs/systemPatterns.md:211–212`) | Inline execution is a last resort with an isolation caveat, not an efficiency shortcut. |

**Design choice:** determine eligibility by containment, not by product type. The existing Trivial calibration and verification routing already distinguish the obligations of code, tests and documentary work. A documentary-only shortcut would exclude legitimate point fixes; a new execution mode would duplicate existing machinery.

**Authorization:** approve the proposal before applying it. For each use, the owner or expressly authorized delegate approves the choice and specification. This epic’s delegation is bounded by `docs/epics/epic-021-cycle-efficiency/execution.md:8–19,23–32`. It does not carry over automatically or confer an implicit exemption.

## 3. Observable promises

### A. A maintainer can decide when to enter and leave the route

**PC-1.** Admit one bounded outcome with a known cause or authoritative source, identified affected consumers, settled design decisions, sufficient discovery and an available verification method. Executable, semantic-only and mixed corrections qualify on the same terms, including contained tooling or test maintenance. Unknown impact, conflicting sources, multiple independently deliverable outcomes, changes to methodology defaults, permissions or shared contracts exclude entry. Ineligibility for this route does not withdraw the existing Trivial calibration or any other mode.

**PC-2.** Record scope, eligibility evidence, applicable checks and the competent decision in the existing unit and approval records. A discovered exclusion, expanding scope, unavailable verification or lost authority stops focused execution. Record the trigger, preserve valid evidence and outstanding obligations, and resume the ordinary cycle at the earliest affected stage. Renew approval when the contract changes; do not resume without sufficient authority.

**Verification — contextual review.** Property: admission and escalation are decidable without estimating effort. An independent reviewer must trace these illustrative decisions to the declaration:

- **Eligible:** a local executable defect with a known cause, identified consumers, unchanged contract and reproducible failing behavior.
- **Excluded:** an apparently small executable change that alters a shared permission rule.
- **Eligibility lost:** the first fix reveals an unidentified consumer requiring a changed contract. Stop, record the discovery, preserve attributable evidence and pending checks, return to discovery to establish impact, revise the specification and renew approval before resuming.

Accept when the reviewer establishes each decision, including the trigger, record, retained obligations, resumption stage and approval consequence of the third case. Evidence: worked decisions with source references and findings. Limit: guidance is verified, not future operator compliance.

### B. A maintainer can shorten preparation without losing safeguards

**PC-3.** State exactly what the route saves relative to standard or complex execution:

- Reuse still-valid discovery; perform any required missing investigation.
- Settle scope in a short dialogue, without a separate brainstorm dispatch when consultation is unwarranted.
- Obtain one compact Trivial specification, plus corrections within the bounded rounds, rather than a standard-length specification or separate complex-feature plan.
- Retain independent draft review by default. Omit it only with an explicit owner exemption recorded in the approval’s `stage_history` entry with `exempted_by`, `delegated`, `requested_by` and `reason`. Never credit an exempted review as performed.

For an eligible executable fix, these savings concern preparation, documentation and conditional consultation. They do not remove the independent failing test, implementation or result review. No additional saving over an already correctly calibrated Trivial execution is guaranteed.

**PC-4.** Reference `stage-3-tdd.md` §“Routing by verification method” and retain its applicable responsibilities:

- **Pending executable behavior:** independent test-writer, AUDIT / POST-AUDIT where applicable, genuine RED, then GREEN by a separate implementer who cannot edit tests.
- **Semantic-only:** scoped production against approved sources and independent contextual review; no fabricated RED.
- **Mixed:** both routes, each on its own part. Neither substitutes for the other.

The competent test-writer may add or legitimately adapt tests under the existing rules. Maintenance of existing protection follows its applicable audit route without manufacturing pending behavior or unnecessary implementation. The producer never changes its acceptance oracle.

**PC-5.** Retain proportional regression under the repository’s `021-001` cadence, independent result review, applicable correction verification including contextual re-review, competent acceptance and ordinary closure with applicable Memory Bank work. Preserve required packets, receipts, re-entry and state registrations, findings, dispositions, correction history and attributable evidence for work performed. Reference `bounded-review-cycles.md`. Neither inline execution nor a draft exemption replaces independent result verification.

**Verification — contextual review.** Property: every reduction removes only conditional work. Accept when an independent reviewer maps PC-3–5 to their canonical sources, traces an executable fix and a mixed correction through their applicable gates, and confirms that test ownership, regression, contextual verification and approval remain intact. Evidence: responsibility mapping, findings and limits in the review report. Limit: procedural compatibility, not mechanical enforcement, proof of isolation or measured savings.

### C. The administrative comparison is reproducible and honest

**PC-6.** Record the comparison in this unit’s `closure.md`, **not in README**. At `c99c091a`, `docs/.cdad-state.json:51158–51743` records **10 distinct packet IDs** for `021-001`: two architect drafts, two draft reviews, one production, one result fix, three result reviews and one scribe assignment. Its specification directory contains **seven tracked files**: specification, two draft reviews, three result reviews and closure. The review history is supported by `docs/specs/021-001-evidence-cadence/closure.md:13–20`.

Contrast that baseline with a hypothetical eligible semantic correction requiring no separate discovery or brainstorm, no corrective batches and one scribe assignment: five dispatches (draft, draft review, production, result review, scribe) and four unit-directory artifacts (specification, draft review, result review, closure). An expressly exempted draft review removes one dispatch and one review artifact, not the approval record.

**PC-7.** Distinguish observed records from illustrative counts. `021-001` established a policy application and involved an additional surface; it is not retrospectively eligible. Separate the effects of corrections, added scope and the exemption scenario. Do not extrapolate the semantic example to executable work or claim measured time, token, read, retry, total-record or causal savings.

**Verification — combined.** Property: reproducible baseline and qualified comparison. Accept when Git records reproduce the observed counts and independent review confirms the scenario arithmetic, scope distinction and qualifications. Evidence: commands and outputs for distinct packet identities and tracked filenames, plus contextual findings on the comparison prepared for closure. Limits: packet identities do not count every runtime attempt; directory files exclude state, packet internals and other project records.

## 4. Invariant and acceptance

**Invariant:** the implementation product diff is confined to the README addition. The existing cadence, shipped methodology, modes, role sources, packets, tooling, tests and acceptance inputs remain unchanged. The comparison belongs to the ordinary closure record, not the implementer’s editable product. The immutable baseline and verification inputs remain protected.

**Structural verification:** inspect the product diff and apply the focused regression selection identified in `docs/specs/021-001-evidence-cadence/spec.md:179–185`:

- `tests/test_014_001_suite_evidence_defaults.py`
- `tests/test_013_002_live_inventory.py`
- `tests/test_013_001_criterion_coherence.py`
- `tests/test_005_006_t4_readme.py`
- `tests/test_005_006_t6_owner_reviewfix.py`

Select or reuse evidence only under the applicable equivalence requirements. Record actual execution and limits under `021-001`. Structural success does not establish semantic fidelity.

**Accept** when all seven postconditions are established, the invariant is confirmed, applicable structural checks pass, the comparison is independently verified for closure and no blocking finding remains. Keep structural results separate from semantic findings.

## 5. Correction maximum

**Provisional: 2 correction rounds independently per draft, audit and result family**, subject to competent adoption under `bounded-review-cycles.md`.

The edit is local, but eligibility and escalation interact with test ownership, existing calibration and approval boundaries. A mistaken shortcut could remove independent verification, while a misleading comparison could overstate the benefit. Two rounds allow correction and verification of those coupled distinctions without an open-ended editorial cycle.

**Current correction:** draft family, round 1 of 2. Focused independent re-review is required for B1 (containment, executable and mixed routing, retained safeguards and practical savings), B2 (mid-execution escalation), and O1–O4 (structural selection, comparison placement, bounded redrafting and citation precision).

## 6. deferred-hardening

- **Automatic eligibility enforcement or abbreviated packet/state formats:** would change distributed tooling or methodology.
- **Removal of existing administrative records and measured read reductions:** assigned to `021-003`, following consumer analysis.
- **Runtime cost benchmarks:** no comparable executed focused unit is available in this baseline.

---

**Architect role report — evidence**

- Intake: manual Route C identification comparison; execution context schema 2; canonical render matched the published packet byte-for-byte. Automated received-message intake was unavailable without verbatim capture.
- Validation commands, from the product root:

```sh
p=.cdad-execution/packets/021-002-focused-route-architect-draft-002
cli=<home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py
python3 -B "$cli" render --project-root "$PWD" --request "$p/REQUEST.json" --route C
python3 -B "$cli" render --project-root "$PWD" --request "$p/REQUEST.json" | cmp - "$p/PACKET.md"
sha256sum "$p/UNIT-CONTRACT.md"
sha256sum docs/epics/epic-021-cycle-efficiency/plan.md
git rev-parse --short HEAD
git show c99c091a:docs/.cdad-state.json | grep -n '"packet_id": "021-001-'
git ls-tree --name-only c99c091a:docs/specs/021-001-evidence-cadence
git diff --stat
```

- Output: canonical identification matched; `cmp` succeeded with no differences. Contract SHA-256 `a9094b0e805aa0125edffda0f1854b1c92fde758b5fd439cdfe964c41f83cc6f`; plan SHA-256 `44e00fed5f248dcd24e03e66b565d441704b6752d40ee09415d5c506b9583e28`.
- HEAD: `5fb00ec1`. Historical baseline: ten distinct packet IDs and seven tracked filenames as detailed in PC-6. Existing working-tree delta: `docs/.cdad-state.json`, six insertions and six deletions.
- Modified files by architect: none. Commit: none. No product tests executed or claimed.

**Status: Approved (agent-delegated by <owner>, epic-021) on 2026-12-22.** The report above describes the state at drafting time.