# Specification — 021-008-technical-debt

**Status:** Approved by the orchestrator (agent-delegated: HITL granted by <owner> for epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md` D14) on 2026-12-26. Independent review: `plan-review.md` (draft round 1 of 3; B1 closed in `plan-review-2.md`, no blocking finding; optional N1 and N2 recorded). Adopted correction maximum: 3 per family.  
**Epic:** `epic-021-cycle-efficiency`  
**Dependencies:** 021-006 and 021-007, both closed.  
**Authority:** `docs/epics/epic-021-cycle-efficiency/execution.md`, D14. The orchestrator holds delegated HITL for this feature, not for epic closure.

## 1. Functional description

Resolve the actionable debt recorded by epic 021 without making CDAD less recoverable, less verifiable or harder to operate.

This unit will:

1. Make the repository's lean closing convention discoverable through the ordinary Memory Bank route.
2. Establish what can safely be reduced in historical reading and administrative work, without deleting evidence or changing existing readers' contracts.
3. Correct two remaining weaknesses in native-result recovery: unclear encoding failures and observations assembled across separate database snapshots.
4. Produce a reproducible, source-backed efficiency comparison that distinguishes demonstrated improvements from unmeasured savings.

The feature does not promise that every historical file becomes smaller or that every operation becomes faster. It promises a supported disposition for each debt item and observable corrections where the existing contract permits them.

## 2. Discovery and consumer analysis

### 2.1 Sources examined

Repository snapshot: `90075d37b88aede5fc949d685c28a17dd8a3b284`, with an existing working-tree change to `docs/.cdad-state.json` associated with the current execution.

| Source | Finding |
|---|---|
| Epic plan, row 8 and acceptance criteria; execution D14 | Completion or reasoned re-scoping is permitted. Removing existing modes or checks is not. |
| `021-001` closure and spec §9 | Evidence cadence already delivered; automatic enforcement and new performance campaigns are not part of that delivery. |
| `021-002` closure, administrative comparison, and spec §6 | Administrative measurements are not runtime read counts, elapsed time or general efficiency measurements. |
| `021-003` closure:26–78 and spec §6 | Original debt list, pending permanent pointer and existing before/after comparison. |
| `021-004` closure:47–59 and review:41–46 | O4 and O5 remain actionable. The original observations found no durable effects from O4 and had not demonstrated a harmful interleaving from O5. |
| `021-008` independent draft review, B1 and O1–O2, O8 | Escaping only the adapter output can leave an attempt registered and exact text staged before an output-encoding crash. On the current code, a write committed between the message and part reads produced a successful recovery reporting `succeeded` with text from the later state in both journal modes. This demonstrates a real mixed observation and supports executable RED for PC-7. |
| `021-005` closure:103–115 and spec §8 | No permission to introduce automatic eligibility enforcement, new state formats or installation validation. |
| `021-006` closure:65–72,113–126 and spec §7 | Optional wording residue is distinct from excluded semantic automation, quantitative ceilings and retrospective migrations. |
| `021-007` closure:133–154 and spec §10 | General-manual inconsistencies are separately recorded documentary debt, not authorization for publication automation or rewriting history. |
| `README.md`:429–455 | Canonical repository convention for lean closing evidence and targeted reading. Earlier entries remain unchanged. |
| `docs/systemPatterns.md`:846–855 | Existing repository-specific cadence and focused-route pointers have a natural adjacent insertion point. The lean convention is missing there. |

All feature references above identify their corresponding directories under `docs/specs/`. The independent draft review is `docs/specs/021-008-technical-debt/plan-review.md`.

### 2.2 Memory Bank and state consumers

Measured working-tree sizes:

| File | Lines | Bytes |
|---|---:|---:|
| `docs/activeContext.md` | 6,567 | 654,170 |
| `docs/progress.md` | 1,982 | 256,668 |
| `docs/systemPatterns.md` | 1,734 | 162,146 |
| `docs/.cdad-state.json` | 56,231 | 2,892,876 |

The size establishes an opportunity for narrower reading, not permission to discard history.

- The repository's lean closing convention explicitly preserves earlier entries (`README.md`:429–435).
- Current and historical Memory Bank sections remain durable references. Moving them would require a link and reader migration, not merely a file split.
- `cdad_packet.py`:3035–3143 reads `stage_history` for approval discovery and provenance. Other operations append to the existing list (`:968,1139`).
- `re-entry.md`:280–306 and `bounded-review-cycles.md` §§2–4 depend on retained historical evidence.
- `orientation.md`:21 already provides a bounded operational view that does not emit the entire history.

**Design decision:** retain the existing authoritative documents and state representation. Measure the narrower view, rather than introducing a second historical store or an independently maintained summary.

### 2.3 Receiver validation and rendering

The existing implementation already consolidates important parts of this work.

| Consumer | Existing guarantee |
|---|---|
| Route A intake | Validates the request and compares the complete received packet with its canonical rendering (`cdad_packet.py`:11030–11049). |
| Route C intake and rendering | Share `_route_c_identification_document`, including canonical v2 context, request validation, published-packet verification and binding checks (`cdad_packet.py`:10823–10865,11200–11234). |
| Result receiver | Checks the actual published packet against canonical bytes (`cdad_result.py`:708–711,1442–1445). |
| Manual receiver | Requires the original received representation and cannot infer that its capture was faithful from a successful render. |

The checks overlap, but they are not interchangeable. In particular, rendering an internally valid request does not establish that the receiver received the same bytes. Nor may a received-dispatch check substitute for an independent result-registration check.

**Design decision:** consolidate the operator's ordinary path by recognizing the existing `intake` capability where the original message is available. Preserve the manual fallback and existing independent boundaries. Do not introduce a new command, alias or cache.

### 2.4 Native recovery

The encoding problem crosses several boundaries:

- The adapter emits recovery JSON with unescaped Unicode (`cdad_delegate_opencode.py`:2880–2887).
- Route A encodes the stored dispatch text for complete canonical comparison (`cdad_dispatch.py`:825–833). Route C admits inert surrounding text without making that text part of its identification.
- The recovery entry converts recovered final text to UTF-8 directly (`cdad_dispatch.py`:1325).
- The recovery path's own result output uses `_report_envelope`, whose JSON branch prints with `ensure_ascii=False` (`cdad_dispatch.py`:528–530). The success note contains an em dash (`:1412`). Under constrained output encoding, this can fail after registration and staging even when the recovered text itself is valid.

The independent draft review demonstrated that correcting only the adapter transport exposes this last failure. The correction must therefore cover the recovery operation through its observable result, not just the input to recording.

The observation opens one read-only connection with zero timeout but performs schema, session, message and content reads without an explicit shared read transaction (`cdad_delegate_opencode.py`, `_recovery_observation_document`, approximately lines 2760–2829). The interleaving demonstrated in the independent draft review shows why one connection alone is insufficient.

**Design decision:** correct encoding and snapshot consistency within the existing recovery path, including its own result reporting. Keep the read transaction confined to observation reads. A separate transactional ledger, new adapter protocol or runtime-wide locking facility would exceed the problem.

## 3. Debt disposition

These are proposed dispositions for approval, not findings already closed by this draft.

| Item | Proposed disposition | Reason and protective check |
|---|---|---|
| 021-003 O1 permanent pointer | **Complete** | Add a single pointer beside the existing repository-specific pointers. Check its target and absence of competing normative text. |
| Historical Memory Bank rotation | **Re-scope to measured targeted reading and migration assessment** | Current policy preserves earlier entries. Historical migration requires its own reference-preservation contract. Verify unchanged historical content and quantify the selected view. |
| `stage_history` partition/compaction | **Re-scope to existing bounded orientation and documented consumer analysis** | Approval, recovery and round reconciliation consume the authoritative list. Verify no schema/history migration and retain the existing status behavior. |
| Receiver validation/render consolidation | **Complete equivalence assessment; retain existing consolidated intake** | The existing command already implements the ordinary combined check. Demonstrate equivalent coverage and preserve the distinct checks and fallback. No new CLI surface. |
| Targeted reads | **Complete measurement of a bounded, reproducible reading task** | Measure necessary source sections for a defined question. Do not claim automatic enforcement or inferred runtime read savings. |
| 021-004 O4 | **Complete** | Diagnose non-encodable recovered final text without traceback or durable side effects. Preserve valid Unicode recovery and successful result reporting under constrained output encoding. |
| 021-004 O5 | **Complete** | Observe the eligible child through one consistent read transaction. Preserve bounded, read-only, fail-closed behavior. |
| Claimed savings | **Complete a feature-level comparison and handoff** | Use attributable historical records and the current unit's evidence. Declare incomplete or incomparable figures and leave epic-close figures pending. |

### Related residue

- **021-002 O2:** retain section density as a non-blocking optional edit, as recorded in its closure:12. It does not prevent verification of this unit's promises.
- **021-006 O1/O2/N1/N2:** retain the accepted non-blocking disposition. The recorded consumers agree with their owner; reopening the five-source wording cleanup does not protect an additional observable promise of this unit.
- **021-007 general manual:** re-scope the three recorded stale references (`CDAD_metodologia.md`:1609,1705,2890) to a separate documentary alignment decision. The operative owners already establish the current behavior. This feature must record the discrepancy and its disposition, not present the manual as aligned or silently rewrite the broader methodology.
- **021-005 optional wording:** retain its existing supported disposition; do not broaden the focused-route contract.
- Exclusions explicitly recorded in earlier approved feature specifications remain excluded. No debt of epics 019 or 020 enters this unit. Historical measurements from those epics may be cited solely as the already-approved comparison baseline.

## 4. Contract and product boundaries

### 4.1 Intended editable surfaces

| Surface | Permitted change |
|---|---|
| `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` | Recovery observation consistency and recovery JSON transport/error handling only. |
| `skills/cdad-cycle/scripts/cdad_dispatch.py` | Controlled handling of recovered final text and stored dispatch text at the existing recovery boundaries, and encoding-safe reporting of the recovery path's own result, including `_report_envelope` as needed for that operation. Preserve unrelated CLI behavior. |
| `tests/test_021_004_native_result_recovery.py`, or a dedicated `tests/test_021_008_*.py` | Focused executable verification owned by the test-writer. |
| `docs/specs/008-002-suite-by-capability/suite-inventory.json` | Ordinary suite inventory record reflecting the authorized test selection or additions, as applicable. |
| `docs/systemPatterns.md` | One repository-convention pointer through the existing Memory Bank materialization route. |
| `docs/specs/021-008-technical-debt/` | Ordinary specification, review, comparison and closure evidence. |
| `docs/activeContext.md`, `docs/progress.md` | Ordinary approved feature-closing entries only. |
| `docs/.cdad-state.json` | Ordinary authorized execution and transition records only; no migration or compaction. |

The specification does not authorize implementation edits to tests, source documents used as acceptance oracles, approval records or existing historical Memory Bank entries.

No change is expected to `cdad_packet.py`, `cdad_result.py`, the installed CLI, the renderer, generation machinery or installation scripts. A newly demonstrated missing equivalence obligation requires the ordinary contract-change decision before expanding those surfaces.

### 4.2 Protected inputs and verification

Protected sources are the approved epic plan and execution decisions, the approved unit contract, prior specifications and closures, the existing README convention, the existing intake and re-entry contracts, and the original historical records used for measurements.

The test-writer derives executable checks from the approved specification. The independent reviewer verifies the resulting behavior and documentary fidelity. The orchestrator materializes authorized records and the approved scribe drafts. The producer does not modify its oracle.

## 5. Observable promises and verification

### P1. Operators can find the repository's closing convention

**Property:** The ordinary Memory Bank route leads to the existing lean closing convention without creating a divergent definition.

- **PC-1.** The relevant repository-specific section of `docs/systemPatterns.md` points unambiguously to `README.md` §“Lean closing evidence for this repository”, beside the existing related pointers. The destination resolves and the pointer does not redefine the rule.

**Method:** Contextual review.

**Acceptance:** An independent reader following the normal Memory Bank source can locate the canonical rule without relying on an exceptional scribe input. No historical entry or pre-existing policy is rewritten.

**Evidence:** Scoped diff, resolved source reference and post-materialization independent review.

**Limits:** Discoverability does not prove that every agent will follow the pointer.

### P2. Operators retain complete recovery evidence while obtaining a smaller reading view

**Property:** A defined operational question can be answered from a measured subset of the existing records without weakening historical availability.

- **PC-2.** For the same fixed repository snapshot, document the sources required to answer “What was the last completed feature, what was its outcome and what is next?” Report the exact selected sections and their raw byte counts, demonstrate that the selected text supports the answer and give the full source as a size reference. Record the historical required-reading baseline as “not recorded” unless attributable evidence establishes it.
- **PC-3.** The delivery preserves earlier Memory Bank entries and the authoritative `stage_history` representation and ordering. The existing bounded orientation remains usable without emitting the accumulated history.

**Method:** Combined.

**Acceptance:** Reproducible measurements agree with the recorded values; the selected section supports the answer; historical content is preserved apart from ordinary authorized additions; bounded status and relevant approval/recovery regressions remain supported.

**Evidence:** Snapshot, measurement commands and outputs, scoped historical diff, status output and consumer review.

**Limits:** Source bytes are not tokens, tool invocations, physical reads or elapsed time. The selection applies to this question, not to an audit or an explicit complete-read requirement. The size of an entire file does not establish that reading it in full was previously required.

### P3. Receiver efficiency does not weaken packet integrity

**Property:** Operators can use the existing combined validation path without losing any independent admission or registration guarantee.

- **PC-4.** The equivalence assessment maps request validation, complete canonical comparison, route C context and publication checks, received-message comparison and result registration to their actual owners. It identifies which redundant operator invocations can be avoided when the original received bytes are available and which checks cannot be removed.

**Method:** Combined.

**Acceptance:** The existing admission regression selection confirms valid inputs and rejection of altered or ambiguous inputs at the relevant boundaries. The contextual assessment supports every claimed substitution and explicitly retains the manual fallback when faithful original capture is unavailable.

**Evidence:** Source-backed equivalence matrix, focused intake regression output and independent review of the operational conclusion.

**Limits:** A valid structural comparison does not establish message origin, faithful native capture or semantic correctness. No improvement in process startup time is claimed without measurement.

### P4. Native recovery reports encoding failures cleanly

**Property:** Valid final text survives recovery exactly and the operator receives a usable result. Unusable text is handled according to its role in the recovery contract, without an implementation exception.

- **PC-5.** Valid Unicode recovery preserves the exact final-text content through the adapter and recording boundary. Under constrained output encoding, including ASCII output, a valid recovery exits 0 with a readable result envelope. Output encoding must not cause a failure after registration or staging.
- **PC-6.** Recovered final text that cannot be encoded as UTF-8 produces a controlled non-success diagnosis identifying the text/encoding problem, without a traceback, lossy replacement, partial accepted delivery, staged result or new registration. Unencodable stored dispatch text must not produce a traceback: reject it with a controlled diagnosis and no new registration or staging where complete byte comparison requires encoding it, as in Route A; preserve otherwise valid Route C recovery when the unencodable character occurs only in inert trailing text.

**Method:** Executable.

**Acceptance:** Focused public-boundary tests demonstrate exact successful text recovery, including a zero exit and readable envelope under constrained output encoding, and controlled rejection with unchanged durable result/registration state. They distinguish recovered final text from stored dispatch text and preserve Route C's inert-text behavior. Existing correlation and fail-closed checks still pass.

**Evidence:** RED demonstrating the recorded weaknesses, GREEN results, relevant regression selection, captured exit status and result output, and before/after durable-state observations.

**Limits:** The guarantee applies to native recovery, including its adapter transport and its own result reporting under constrained output encoding. It does not extend to unrelated CLI diagnostics, broken output streams or general terminal configuration support.

### P5. Native recovery observes a consistent child result

**Property:** Recovery cannot combine the child's eligibility from one database state with the final content of another.

- **PC-7.** All reads contributing to one native recovery observation, from schema and session through messages and parts, share one consistent read snapshot. A controlled concurrent committed change cannot produce a mixed successful result.
- **PC-8.** Recovery remains read-only and bounded: it holds the transaction only for the observation reads, releases it on success or failure, does not poll or retry internally, and reports unavailable or locked storage without recording a delivery.

**Method:** Executable, with independent contextual review of the transaction boundary.

**Acceptance:** A deterministic, bounded interleaving check demonstrates a coherent observation rather than mixed data. Use WAL to allow a concurrent commit, or accept a concurrent writer's refusal in rollback-journal mode as a coherent outcome when the shared read transaction prevents that commit. The verification must distinguish these outcomes from a mixed successful recovery. Existing lock, incomplete capture, correlation and successful recovery behavior is preserved. No additional durable store writes or observation loops are introduced.

**Evidence:** Controlled fixture and interleaving, journal mode and writer outcome, RED/GREEN output, lock/failure regression evidence and review of observation lifetime.

**Limits:** A shared read transaction can cause a concurrent rollback-journal writer with zero timeout to receive `database is locked`; in the reviewed WAL scenario the writer committed normally. The live store's journal mode is not established. This establishes snapshot consistency for the supported recovery operation, not a live-runtime concurrency benchmark, a guarantee against later changes to the store or a transaction spanning the entire CDAD recording workflow.

### P6. The efficiency comparison is attributable and honest

**Property:** The operator can distinguish demonstrated savings, unchanged costs and unavailable measurements.

- **PC-9.** The unit's closure contains a reproducible comparison covering full-suite runs and minutes, the reading result from PC-2, administrative records and correction-caused re-dispatches. For records and re-dispatches, reuse the published 021-002/021-003 contrast and add 021-008 as a separate observation. Each figure identifies its source, revision or recoverable record, definition and comparison limits.
- **PC-10.** Every debt item in §3 has an explicit supported outcome, including retained exclusions and reasoned re-scoping. For the historical records, identify the consumers that prevent destructive migration and what evidence a future migration would require. The feature-level handoff identifies any missing epic-level measurements and does not claim epic closure or a completed epic-wide saving.

**Method:** Contextual review supported by reproducible counts.

**Acceptance:** An independent reviewer can reconstruct the reported numbers, identify the comparison population and distinguish missing data from zero. No unsupported causal, elapsed-time or runtime-read reduction is presented as fact.

**Evidence:** Comparison in the ordinary closure, reproducible counting commands, prior closure references, current verification records and independent review findings.

**Limits:** Historical observations from different units are not controlled experiments. A feature-level omission is not proof of the duration of a hypothetical suite run. The ordinary epic-close run remains outside this mandate.

## 6. Measurement baseline and method

### 6.1 Established historical baseline

The epic plan's “Baseline evidence” records a `020-002` full-suite run of **73 min 47 s** across two sequential halves, with 2,211 passed and five skipped. It also records a separate feature-level run for `020-001`. These are historical costs, not a rate to multiply by every subsequent omitted suite.

The existing `021-003` closure, comparison section, supplies the following contrast:

| Measure | 021-002 | 021-003 |
|---|---:|---:|
| Both new Memory Bank entries | 3,865 bytes | 3,333 bytes |
| Entries plus closure | 6,905 bytes | 7,101 bytes |
| Detailed verification narratives | 3 | 1 |
| Correction-caused re-dispatches | 2 | 2 |

The recorded result is narrower entries and fewer duplicated narratives, **not** fewer correction dispatches or less total closing text.

Reuse this published contrast for administrative records and correction-caused re-dispatches. Add 021-008 as a separately identified observation using the same definitions where supported. Identify any difference in measurement boundaries or comparability rather than silently treating the three units as equivalent.

The closures of `021-001` through `021-007` each record `suite completa no realizada`. The final comparison must verify that record against the relevant evidence and add the actual disposition of `021-008`, without treating unrecorded attempts as known.

### 6.2 Bounded reading measurement

A preliminary reproducible sample at the examined snapshot:

- Full `docs/activeContext.md`, size reference: 654,170 bytes.
- Latest completed-feature section, lines 13–22: 7,985 bytes.
- Latest corresponding `docs/progress.md` Done entry, line 15: 1,837 bytes.
- Full `docs/progress.md`, size reference: 256,668 bytes.

The first selected section includes the 021-007 outcome and the next-feature statement. The progress entry is a separate measurement, not an additional required read for a question already answered by the first source.

The historical required-reading baseline is **not recorded** unless an attributable source establishes it. Neither full-file size establishes a previous obligation to read the entire file. The section-to-file contrast demonstrates the available bounded view, not a measured before/after reduction in required reads.

The final record must identify the snapshot used and select sections by their semantic boundaries. The line numbers above are snapshot locators, not permanent implementation constants.

### 6.3 Counting rules

Use the existing records and ordinary commands, not a new telemetry subsystem.

- **Runs and minutes:** actual executed runs, with attribution and timing evidence. Omitted runs are reported separately.
- **Required reads:** minimum sufficient source sections for the named question, with full-source byte sizes as references. Runtime reads remain unmeasured unless directly evidenced.
- **Records:** distinguish tracked files, Memory Bank entries and duplicated narratives. Do not combine them into a single ambiguous count.
- **Re-dispatches:** distinguish correction-caused re-dispatches from planned verification, transport failures and identical retries. Packet identifiers alone are insufficient to establish runtime attempts.
- **Missing evidence:** record “not recorded”, “not comparable” or “pending epic closure”, as applicable.

## 7. Invariants

1. Preserve all supported modes, gates, role separation, approval authority and independent review.
2. Preserve every existing packet admission route and the distinction between request validation, received representation and published result registration.
3. Preserve exact recovered text; never silently normalize, truncate or replace invalid content to obtain a successful registration.
4. Preserve explicit child correlation, eligibility requirements, read-only observation and bounded failure behavior.
5. Preserve authoritative historical records and all existing state consumers. No new state field, history file, command, hook, installation requirement or independently editable accounting ledger.
6. Keep the README as the owner of the repository-specific lean convention. Consumers cite it.
7. Do not change excluded earlier work, create publication machinery, push, reinstall, deploy or close the epic.

Verify these invariants through the scoped diff, focused executable checks, actual operational evidence and independent contextual review.

## 8. Verification and acceptance

### Focused selection

The test-writer should select the smallest applicable existing regression coverage, supplemented by the new postconditions:

- `tests/test_021_004_native_result_recovery.py`
- Relevant cases from `tests/test_006_005_u2_opencode_module.py`
- Relevant native-selection coverage from `tests/test_006_005_u6fix4_native_selection.py`
- Relevant existing route admission tests from `tests/test_019_004_received_intake.py`, `tests/test_015_002_intake_guards.py` and `tests/test_005_006_t2_intake.py`
- Existing bounded-status and approval/recovery checks selected against the actual affected consumers.

**VERIFY:** Exact test node selection and the repository's authorized execution invocation must be established by the test-writer and orchestrator from the current test inventory. The filenames above identify existing candidates, not an assertion that individual test cases already cover the new contract.

### Acceptance criteria

The feature is eligible for acceptance only when:

- PC-1 through PC-10 have their declared evidence.
- The O4 and O5 corrections have attributable executable verification.
- Every proposed re-scope has its reason and competent disposition recorded.
- The permanent pointer has been verified after materialization.
- Independent review establishes documentary fidelity and evaluates the actual implementation diff.
- All material findings are resolved or disposed of under existing authority; missing evidence for a committed promise remains blocking.
- The feature closure records **`suite completa no realizada`** with the actual motive, selection and limitations, following the epic's evidence cadence. A separately authorized exception requires its actual evidence.
- Epic closure remains pending a new owner order.

## 9. Correction maximum

**Proposed maximum: 3 correction rounds, provisional until adopted**, independently applicable to draft, audit and result families. Specification and any accompanying plan share the draft allowance.

The primary uncertainty is not the size of the code change. It is the coupling between the adapter's text transport, the recording boundary, result reporting and durable effects, together with the difficulty of constructing a deterministic snapshot-consistency check. The documentary comparison also risks conflating structural reductions with actual execution savings.

Three rounds allow the initial assessment, a focused correction and a further bounded correction if verification exposes a genuine cross-boundary defect. A higher ordinary ceiling is not justified by the narrow implementation surface.

Application and adjudication follow `skills/cdad-cycle/references/bounded-review-cycles.md`.

## 10. deferred-hardening

| Deferred or excluded work | Reason |
|---|---|
| Physical archive or rotation of historical Memory Bank entries | Requires an approved migration and reference-preservation design; present repository convention preserves earlier entries. |
| Destructive history compaction or partition | Requires compatibility tooling and demonstrated approval, recovery and round-reconciliation equivalence. |
| Automatic read enforcement and runtime-wide telemetry | Would introduce instrumentation or new operational requirements beyond the selected measurement. |
| New receiver command, validation bypass or reusable validation cache | Existing combined intake covers the ordinary operation; different trust boundaries must remain independent. |
| Live-runtime concurrency campaign, exhaustive crash testing and additional adapters | The committed behavior is bounded recovery consistency in the supported path. |
| Automatic semantic classification, quantitative postcondition ceilings and historical specification migration | Earlier explicit exclusions remain binding. |
| Branch creation/publication automation, new hooks, scanner infrastructure and remote-provider simulations | Earlier explicit exclusions and the publication boundary remain binding. |
| General manual modernization and unrelated historical wording cleanup | Separate documentary alignment decision; no broader methodology rewrite authorized here. |
| New full-suite benchmark or epic-close timing | Epic closure is outside D14's feature authorization. |

No deferral substitutes for a committed postcondition.

