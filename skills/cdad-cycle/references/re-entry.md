# Re-entry — validating a finished role's output

> **Layout (019-004).** Every `docs/` path in this document is the conventional location inside the methodology directory that `<skill-dir>/scripts/cdad_packet.py layout --project-root <product-root>` resolves (registered `methodology_dir`, `docs/` for a legacy project, `cdad/` for a new one). Use the query's resolved `state` and `policy` paths; an ambiguous or uninitialized layout is the CLI's diagnostic to report.

When the user comes back to the orchestrator's chat with a role's result (typical format: *"Done, here's the commit / diff / file"*), apply the validations of the corresponding role before advancing.

## General re-entry protocol

1. **Identify which role finished** (from the state file's context and from what the user hands you).
2. **Apply that role's validations** (specific sections below).
3. **If validation passes**: update the state file, announce the transition or new sub-phase, generate the next handoff packet (or close the stage).
4. **If validation fails**: do NOT advance. Tell them specifically what's missing and propose rework (typically: handoff back to the same role with fix instructions).

---

## Orchestrator materialization protocol (read-only roles)

Read-only roles (architect, reviewer, test-writer AUDIT, scribe) do not persist
their own output. When such a role finishes, the orchestrator integrates its
result with the product CLI instead of copying text by hand. The interface owner
is the CLI itself — `python3 scripts/cdad_result.py --help` (the installed
entrypoint under the skill behaves the same) — and the feature spec
(`docs/specs/003-002-artifact-tools/spec.md`, §2 and §6–§9). Do not duplicate the
full interface here: consult `--help` and the spec for the exact flags and
fields. The protocol has four steps — 1. RECEIVE, 2. RECONCILE, 3. MATERIALIZE,
4. STATE TRANSITION — and the ARRIVAL STATE of the delivery decides which of
them the route starts at:

| Arrival state | How it arrives | Route from here |
|---|---|---|
| **FINAL TEXT pending** — the role's text is not staged yet | the role's FINAL TEXT in the orchestrator's session (a handoff to a new chat, a chat that answers with the text) | stage the **exact bytes** under `.cdad-execution/inbox` with their `RESULT.json` descriptor, then invoke `receive` with that descriptor (step 1) |
| **Descriptor already staged** — the NATIVE path | the entry's `record` verb (006-005 §2.1) wrote the FINAL TEXT under `.cdad-execution/inbox` with its `RESULT.json` descriptor, byte-exact, and declared the derived artifact kind there; the entry's ENVELOPE declares `delivery=staged` with that descriptor | invoke `receive` with that descriptor (step 1) — the bytes are already staged and are not retyped |
| **Receipt already durable** — the EXTERNAL path | the runtime module received the delivery; the entry's ENVELOPE declares `delivery=received` and carries `delivery_ref`, the durable receipt | validate that receipt (`validate-receipt`) and continue with `materialize` and `register-transition` (steps 2-4) — the delivery is **not staged** and **not received again** |

1. **RECEIVE.** The role's output arrives either as FINAL TEXT or as staged parts
   under `.cdad-execution/inbox` (with a `RESULT.json` descriptor) — the two arrival
   states that this step covers. `receive` only accepts staged parts
   (`source.kind="staged-file"`, regular files under the fixed `.cdad-execution/inbox`
   inbox), so a FINAL TEXT payload must first be **staged by the orchestrator**
   — a prior mechanical step, before invoking `receive`:
   - write the **exact bytes** of the role's FINAL TEXT under `.cdad-execution/inbox`
     (one file per part), **without retyping, summarizing or regenerating** them;
   - write the `RESULT.json` descriptor that points to them (`source.kind`,
     `parts[].name` / `artifact_kind` / `staged_path` under the inbox,
     `observed_changes` with its baseline manifest). The **owner of those fields
     is the feature spec (§3/§4) and the CLI** — consult them; do not duplicate
     the interface here;
   - only then invoke `receive` with that descriptor.

   Staging is transport, not authority: it approves nothing and grants the role
   no write permission. The staged bytes **are** the original (identical) — what
   is persisted and received is exactly the role's FINAL TEXT. Run the product's
   `receive` command to persist those bytes and emit the receipt; do not retype,
   summarize or regenerate the payload. The receipt is mechanical and **never
   approves**: `semantic_status` is always `pending`. Approval remains the
   user/owner's decision, never the receipt's.
2. **RECONCILE.** Validate the durable receipt (`validate-receipt`) before acting
   on it. The receipt is durable and idempotent: on a retry, reconcile which
   external effects were already applied and do NOT repeat an effect already
   applied. An identical retry converges to the same receipt byte for byte, even
   if the orchestrator already advanced the packet.
3. **MATERIALIZE.** Copy the parts to their canonical targets with `materialize`
   and an explicit authorization. The **exact target is declared in the
   authorization** (create-only when `expected_previous_sha256` is null; CAS when
   it is a digest); never infer the target from the payload text. `approval_effect`
   is always `false` — materialization adds no approval mark, does not change
   `semantic_status` and does not update state.

   **The CAS is always against the base.** The digest declared in the
   authorization (`expected_previous_sha256`) is **always the base digest**: the
   version of the destination the proposal was prepared on, never the current
   digest of the destination. Comparing against the current digest does not
   detect an obsolete proposal; it overwrites the change of the other writer. When
   the destination changed since that base, the materialization is rejected with
   the conflict named ("current digest does not match expected_previous_sha256
   (CAS): refusing to overwrite") and nothing is overwritten. The way out is to
   **re-dispatch the role with a new packet on the new base**, so the proposal is
   prepared again over what now exists. Never merge by hand, and never update the
   expected digest to force the step: both destroy the change of the other writer.
4. **STATE TRANSITION.** The orchestrator — and only the orchestrator — registers
   the **single** transition in `docs/.cdad-state.json`: map
   `state_transition_requested` `received` to the valid packet state `completed`
   (vocabulary of 001) and add a small reference of the receipt/state in
   `stage_history` (existing form; the schema is unchanged). The orchestrator
   registers it with the `register-transition` subcommand of `cdad_packet.py`;
   the operation, its classes and its checks are declared in the feature spec
   (`docs/specs/005-012-transition-registration/spec.md`), which this protocol
   names and does not restate. Registering the transition approves nothing: the
   receipt binds the parts it received and `semantic_status` stays `pending`
   (receiving never approves a gate). On retry, reconcile first and do not
   repeat a change already reflected in state.

**A retirement is NOT a re-entry.** `register-transition --transition withdraw`
(`project-execution.md` §10) declares that the assignment never reached a
dispatch: it receives nothing, validates no output and approves nothing. Never use
it to "close" a role's output, to resolve a dispatch that did not come back (that
is `disposition`) or to free an already dispatched packet. Its scope is exactly the
active `prepared` packet with no positive or inconclusive effect signal.

## Consumption by `delivery` (mandatory procedure, 007-004 §6.2)

This procedure governs the arrivals **that carry an envelope**. An arrival as
FINAL TEXT without an envelope keeps its existing route (staging under
`.cdad-execution/inbox` → `receive`, step 1 above): this procedure never makes it depend
on an envelope. The envelope's shape, vocabulary, valid combinations and
historical compatibility are owned by `references/cli-delegation.md`; read them
there and never restate them here.

1. **Read and check the envelope.** If `delivery` is absent the envelope is
   historical: apply the historical table of `references/cli-delegation.md` and
   the known context of this operation — never the file name.
2. **Reject** contradictions, insufficient context and unverifiable artifacts.
   No acceptance effect happens for such an envelope.
3. **Consume according to `delivery`:**

   | `delivery` | Action |
   |---|---|
   | `none` | Do not advance to materialization, a successful transition or a gate. Diagnose, consult the existing orientation, and reconcile the effects when the corresponding contract says so. |
   | `staged` | Run the existing `receive` on that descriptor; then validate the receipt and continue the re-entry. Do not prepare or rewrite the parts again. |
   | `received` | Validate the existing receipt (`validate-receipt`) and continue the re-entry. Do not run another `receive` and do not go back to staging. |

4. **Satisfy the continuity obligations (007-003)** before continuing with later
   effects: a durable reception already carries its common closure; when that
   closure is missing, recover it with the existing
   `validate-receipt --close-continuity --continuity-attempt N` (the integer is
   never derived from `attempt`).
5. **Materialize and register only the pending, authorized effects** under their
   existing contracts (steps 3-4 above).
6. **Decide the gate separately.** `rc=0`, `termination=completed` and
   `delivery=received` are not an approval: the receipt keeps
   `semantic_status: "pending"` and materializing adds none.

## Transport equivalence: one receipt route

Native delegation does not change the delivery contract: the role returns its
**FINAL TEXT** in the **orchestrator's session**, and the **exact bytes** are
staged under `.cdad-execution/inbox` with their `RESULT.json` descriptor, **without
retyping, summarizing or regenerating** them (on the native path the entry's
`record` verb does that staging mechanically). The staged bytes are the
original ones, and receiving approves nothing — `semantic_status` stays
`pending`.

The transport equivalence holds for every transport: it is the same route —
the arrival state decides where the route starts, and from the durable receipt
on it is `validate-receipt` → `materialize` → the state transition — for the
handoff to a new chat and for the CLI adapter.

`receive` is the first step of the route only for the arrival states that carry
the role's bytes (a FINAL TEXT to stage, or a descriptor already staged); a
delivery that arrives with its receipt already durable starts at the validation
of that receipt.

`receive` rejects a suspended unit before receipt replay, continuity closure, or
`--late` processing. Existing receipts remain readable/validatable; they are
not accepted as a new receive while suspended. See the 007-007 contract.

## Integrity, observability and fidelity (what each evidence accredits)

A re-entry weighs three distinct questions and never merges them: was the packet
published intact (**integrity**), was this exact prompt delivered and received
(**observability**), and does the result match the contract and its sources
(**fidelity**). Each piece of evidence answers one of them and no other:

| Evidence | Accredits | Does NOT accredit |
|---|---|---|
| Validated request and file equal to the render | Published integrity | The message the runtime received |
| Bytes sent to an external stdin | Delivery to that boundary | Final reception or persistence |
| Literal reconstructed by the model | Comparison of that literal | An independent export of the message |
| Contrast of the result with contract and sources | Fidelity, examined with its limits | Integrity of the transport |
| Receipt of the result | Reception under its own contract | Semantic approval or integrity of the prompt |

- **A file, stdin, a reconstructed literal or the text a receipt shows never
  prove the prompt that was effectively received.** Staging, receiving and
  validating a receipt approve nothing either: `semantic_status` stays
  `pending`, and the `delivery` procedure above (007-004 §6.2) still decides
  the route by arrival state. Without independent access to the received
  message, declare that limitation; delivery is never certified from the role's
  own account.
- **I-4 — missing observability.** Insufficient evidence of delivery does not
  prove corruption, and by itself it does not force repeating the work: record
  the limitation and contrast the result with the contract and its sources,
  keeping the applicable review and approval. It never licenses ignoring a
  known divergence, invalid authority or unfaithful content.
- **I-5 — proven divergence.** A confirmed divergence is rejected: an inline
  packet altered under an intact header, a body that lost characters on the
  way, an authority that does not hold. Switching route does not rescue it (a
  divergent inline is never rescued by moving to C), and a correct transport
  never justifies accepting an unfaithful result. Recovery is a NEW v2
  assignment with its own gates — the existing `receive` /
  `validate-receipt` / `materialize` / `register-transition` route — never a
  retrospective acceptance of the rejected one.

---

## Equivalence of a registered run (canonical rule)

A finished role's output may satisfy consecutive controls (implementer → orchestrator → reviewer) **without repeating the full suite three times**, when the same tree / policy / environment can be shown equivalent. This section is the **single canonical owner** of the equivalence rule; derived consumers (`stage-4-review.md`, `SKILL.md`) reference it and never copy it.

When the equivalence is shown, a **registered (recorded) run** may be **cited** instead of re-executed. The citation is evidence-based and must cover every dimension of the contract table: product version (versión del producto); test version, including uncommitted changes (sin commitear); the executed selection (selección); the command (comando); the result (resultado); the environment / config / dependencies (entorno, configuración, dependencias); and the availability of the original (disponibilidad del original). Record the citation with the path + line + commit of the recorded run.

The same commit alone is NOT proof of an equivalent environment: the same commit (mismo commit), by itself (por sí solo), does not imply an equivalent environment. When the equivalence cannot be shown, the uncertainty is declared (incertidumbre declarada), never assumed (no se asume): do not assume (asumir) an equivalence that was not demonstrated.

When the equivalence fails, a new run is forced (nueva corrida / re-ejecución): a materially changed tree (cambio de árbol), a diverged policy/snapshot, or an environment that cannot be shown equivalent re-executes the affected checks before the closure (cierre / final). The equivalence is declared, not fabricated.

Focal vs transversal are treated differently in the same decision frame: a local correction (corrección local) uses focal tests; a change to a shared contract (contrato compartido) or with uncertain impact is transversal and expands (amplía) the affected checks. The procedure never treats both cases as identical.

Two attempts are reconciled with new information: a retry (intento / reintento) responds to a new hypothesis or new information (hipótesis / información nueva). An identical repetition, an absence of progress (sin progreso / sin avance), a blocked or stalled environment, or a disproportionate cost triggers a strategy review (revisión de estrategia), reconciled with the standing two-attempt rule. There are no unlimited retries (sin reintentos ilimitados), and no limit authorizes skipping controls (saltar controles) or declaring success without evidence (evidencia).

---

## Retry without new information — replanning the unit (canonical link)

The two-attempt rule of the previous section is reconciled with this unit-level trigger: a retry that brings no new information about a unit does not repeat — it triggers a strategy review (revisión de estrategia) that may replan the unit (its size, its boundary or its detail). The number of attempts is a signal, not a criterion: the count alone never decides; the absence of new information is what triggers the review.

Replanning a unit preserves its objective, its dependencies and the reasons that justified it — the trail is kept, never erased or rewritten. It does not rewrite a contract already dispatched: changing an in-flight contract requires a declared reconciliation, not a silent edit.

---

## Recording bounded rounds (pointer — owner: `references/bounded-review-cycles.md`)

At re-entry of each assessment, correction, verification or adjudication of a bounded loop (draft, audit or result family), register the summary in the existing note of the ordinary transition (`register-transition --note`), using the fixed pattern of the canonical reference §4:

```text
review-round unit=<id>; family=<draft|audit|result>; round=<n>/<ceiling>; event=<assessment|correction|verification|adjudication>; outcome=<brief outcome>; evidence=<recoverable references>; next=<action or stop>; authority=<actor and authority reference>
```

Reconciliation with the retry rules above:

- Before the next dispatch, reconcile the unit+family history from the existing notes and the artifacts they reference; keep no separate total.
- A repeated receipt or registration of the same event is the same event: it consumes nothing, and changing `--note` does not amend an event already registered (a repeated transition may keep its existing note by idempotency; record new evidence with its own legitimate event).
- Only an assessment that opens a new ordinal consumes a round; correction and verification notes carrying that ordinal do not.
- An identical retry with no new information triggers the strategy review above; the allowance never overrides that trigger, and it never grants a fresh round.
- Unavailable or ambiguous history blocks the decision that depends on it; never invent prior consumption to repair it.

---

## Validations by role

### Architect — per-feature discovery

Check:
- [ ] The output covers the files / hooks / methods relevant to the feature.
- [ ] Every claim has a reference to a real file (no inventions).
- [ ] Pending verifications are explicitly listed, not hidden.

If it fails: ask the user to go back to the architect with the specific missing item.

If it passes: add the output to the spec in the "Technical context" section (in the draft that goes to Stage 2). Advance to the Socratic brainstorm only if consequential uncertainty or independent judgment still calls for a consultation; otherwise go to spec writing.

### Architect — brainstorm

Check:
- [ ] The report is a `role-report` with findings, evidence and open consequential questions; assumptions are marked VERIFY.
- [ ] Decisions recorded for the draft were made by the user (recoverable provenance); the architect's proposals stay proposals.
- [ ] Consequential choices are resolved, explicitly excluded or declared blocking.

If it fails: continue the dialogue with the user or consult the architect again on the open item.

If it passes: handoff to the architect in spec-writing mode with the decisions actually made. Readiness is not approval.

### Architect — spec draft

Check:
- [ ] `docs/specs/<NNN-feature-id>/spec.md` exists.
- [ ] Four mandatory sections: Functional description, Contract (signature + numbered postconditions), Verifiable invariants, Acceptance criteria.
- [ ] Numbered, verifiable postconditions.
- [ ] Drafting applies R1 (the architect role instructions `agents/cdad-architect.md` carry the rule; the spec template states its operative application): only principal conditions indispensable to each observable promise, equivalent scenarios without a quota, distinct committed outcomes explicit, and reasoned `deferred-hardening`.
- [ ] Measurable criteria.
- [ ] Every observable promise declares its verification (property, selected method, acceptance criterion, expected evidence and limits), per `stage-2-specification.md` §"Verification strategy per promise".
- [ ] No approval mark (correct: it gets approved later).
- [ ] The draft declares its maximum of correction rounds, a concrete difficulty/risk justification and the provisional/adopted status (`stage-2-specification.md` §"Bounded correction rounds").

If it fails: handoff back to the architect with the missing section.

If it passes: the draft goes through the existing independent review or the owner's registered exemption (see "Reviewer — draft review verdict" below) before approval; a draft corrected after review re-enters through that same route. Then pass the spec to the user (human or higher-hierarchy autonomous agent) for approval. **You do NOT approve it**. Tell them:

> *"Spec is at `docs/specs/<NNN>/spec.md`. Before moving to Stage 3: review it and add the approval mark at the end (`Status: Approved by <you> on <date>`) or in frontmatter (`approved_by` + `approved_at`). When it's approved, let me know."*

When the user confirms approval: update the state file with `current_stage: tdd`
and register the **pinned** approval in `stage_history` — an entry with
`feature`, `stage: "specification"`, a non-empty `approved_by`, `contract_path`
(project-relative spec path) and `contract_sha256` (the `sha256` of the exact
approved bytes). The pin is mandatory: editing the spec afterwards invalidates
the authorization, so `prepare` fails for the construction roles with the
`approval pending` diagnostic. (The architect is authorized separately, by the
`epic_history` entry `stage: "epic-plan"` approved by the owner; it is not a
spec approval and carries no hash pin.) Then route the promises by their selected
method (`stage-3-tdd.md` §"Routing by verification method"): emit handoff to
test-writer (RED) only for the first promise with pending executable behavior.

### Reviewer — draft review verdict (`plan-review`)

Check:
- [ ] The verdict names the object it reviewed and that object's digest.
- [ ] The verdict is materialized as `docs/specs/<feature>/plan-review.md`.
- [ ] The verdict checks the sufficiency of every promise's verification (`stage-2-specification.md` §"Verification strategy per promise"); an insufficient or unverifiable commitment is a blocker.
- [ ] The verdict addresses the draft's minimality against R1 as owned by R3 (the reviewer role instructions `agents/cdad-reviewer.md` carry the rule): it identifies unnecessary detail and missing indispensable conditions, keeping excess detail optional unless the existing blocking grounds apply.
- [ ] Every blocker of the verdict is resolved in the draft, or discarded with a written reason by the authority that approves.
- [ ] If the correction changed the design, the focused re-review was dispatched and received.
- [ ] The round is registered (§"Recording bounded rounds", family `draft`; specification and plan share one allowance). A re-review whose findings continue the loop opens the next round.

If it fails and the draft-family maximum has not been reached: handoff back to the architect with the blockers; then dispatch the focused re-review over the corrected draft. If the maximum is reached: finish the verification of the last permitted correction, then adjudicate every remaining finding per `bounded-review-cycles.md` §3 instead of dispatching a further correction.

If it passes: the draft goes to the approval. The verdict never approves it.

**The exemption.** The owner may exempt the draft review. The exemption is explicit and registered in the same `stage_history` entry as the approval, with the four fields `exempted_by`, `delegated`, `requested_by` and `reason`. An exemption is not an executed review, and it is not a claim that the verification was checked as sufficient. Without a declared exemption, the review is mandatory.

### Compatibility between product revisions (declared, not corrected)

The digests of the instruction sources are part of the package's identity, but
what they are checked against depends on how the request was published:

- **Frozen request** (it carries `instruction_sources`: the bytes of its three
  canonical sources, with their digests). The render is rebuilt from those frozen
  bytes and the live files are not read. A change in the live sources does not
  affect it: `validate-request`, `validate-packet` and `render` still pass.
- **Historical request** (no `instruction_sources`, published before the field
  existed). The render is built from the live sources, and their digests are part
  of the identification. After a change in any of them the render no longer matches
  the packet, and the package is rejected on receipt: `validate-packet` exits 2 with
  `packet differs from canonical rendering`. `validate-request` alone does not
  detect it, because it does not compare the packet bytes. That message does not
  name the source that changed; find it by comparing the packet's digests with the
  live files.

A package that passes these checks is structurally intact: its bytes are the ones
its request declares. That is not semantic currency. Whether the instructions it
carries are the revision in force now is an operator decision, which the CLI does
not make. Validating a package approves nothing about its content, as for any
receipt (see the evidence table above). The decision uses the existing controls,
and the two exits are: finish the package under the revision it was published
with, or prepare a new one under the revision now in force. For a rejected
historical package, the first exit needs the sources of that revision to be live
again, because the render reads them.

### Test-writer — RED

Check:
- [ ] A new file or diff exists in `tests/`.
- [ ] The user pasted the run output showing the test failing.
- [ ] The test fails with an **AssertionError or equivalent**, NOT with an ImportError, syntax error, or module-not-found.
- [ ] A commit with the `test:` prefix exists (not mixed with feat).

If it fails for the wrong reason (ImportError, etc.): handoff back to the test-writer.

> *"The test fails with `<specific error>`, which is NOT an assertion failure. That means the test doesn't get to exercise the postcondition. Possible causes: module doesn't exist yet / signature mistyped in the test / fixture misbuilt. Go back to the test-writer with this info."*

If it passes: update `postconditions_status: { "<N>": "red" }` and `tdd_substage: "green"`. Emit handoff to implementer.

### Test-writer — POST-AUDIT (sustitutos de vigente, por referencia a R2)

Check (R2 owns the recorrido: `sources/roles/test-writer.md`, `cdad-shared:convention-rule`, puntos 5-6):

- [ ] Every test carries exactly one disposition; references between operations do not duplicate it; uncertainty kept as Mantener.
- [ ] Every Sustituir/Consolidar identifies origen y destino, committed vigente obligations, relevant state/action/effect differences, location of each check in the destination, and evidence + sensitivity + limits (PC-5); Retirar cites the obligation removed in the approved spec.
- [ ] Physically new destinations show verde execution plus sensibilidad frente a defecto contractual concreto (no import/fixture/false assert as sensitivity); originales kept until destination + evidence; never sent to RED for being new files.
- [ ] Untouched tests stay exactly intact and green; modified/sustituto results reported separately from untouched ones.

If sensitivity is missing or unaccredited: verdict Mantener possible; do not accept the substitution — record the block and keep the originals.

Bounded audit rounds (audit family; owner: `bounded-review-cycles.md`): register the AUDIT/POST-AUDIT round (§"Recording bounded rounds", family `audit`). A correction of a deficient audit output or substitution consumes the next audit round; at the audit maximum, finish the verification of the last permitted correction and adjudicate. These safeguards still hold at exhaustion: originals stay until destination + evidence, missing sensibilidad stays a block, and "budget exhausted" never accepts a substitution.

### Implementer — GREEN

Check:
- [ ] The user pasted the evidence the change requires — focused tests plus the modules it touches — per the **Test evidence policy** (`stage-3-tdd.md` §"Test evidence policy"); Durante el ciclo focal + proporcional, Cierre de feature con completa recomendada, Cierre de epic con completa obligatoria por defecto o dispensa expresa; otherwise suite completa no realizada with motive and limits.
- [ ] The regression is green, including previous tests (for executable promises). A semantic-only promise has no test to be green; it is checked at Stage 4 (`stage-3-tdd.md` §"Routing by verification method").
- [ ] A commit with the `feat:` prefix exists.
- [ ] The implementer did NOT modify `tests/` (check with `git diff --stat <base>..HEAD -- tests/` if you have access, or by asking the user).

If it modified tests: AP-4 (implementer modifies tests). Tell them:

> *"AP-4 detected: the implementer touched tests. Revert the changes in tests/. If the test is genuinely wrong, that is the test-writer's work, not the implementer's. Do we revert and go back to the test-writer with the problem, or was the test change cosmetic (e.g. a name)?"*

If the suite is not all green: handoff back to the implementer with the failure info.

If it passes: update `postconditions_status: { "<N>": "green" }`. Ask the user:

> *"Postcondition <N> green. Do you want a REFACTOR now (if you see evident friction) or do we move to the next postcondition / sub-phase?"*

Depending on the answer: handoff to refactorer, or handoff to test-writer for postcondition N+1, or (if all postconditions are green) handoff to the properties sub-phase if the contract selects executable property tests for an invariant, or to E2E if the spec asks for it.

### Refactorer

Check:
- [ ] The suite is still green after the refactor.
- [ ] The refactorer did NOT modify `tests/`.
- [ ] Commit with the `refactor:` prefix.

If the suite is red: AP-11. Ask to revert.

> *"AP-11: the refactor broke tests. Refactoring does not change observable behavior. Either the change was functional (that requires updating the spec first), or the tests were wrong (go back to the test-writer). Which of the two?"*

If it passes: the state file does not change (the postcondition stays green). You advance to the next postcondition or sub-phase.

### Test-writer — Properties

Check:
- [ ] Property tests exist and run with a fixed seed.
- [ ] The user pasted output showing the properties green with presupuesto declarado y justificado, semilla fija and reproducible evidence (declarado vs ejecutado).
- [ ] Commit with the `test:` prefix.

If a property fails with a specific input: that input is a bug. Handoff to implementer with the counterexample input.

If it passes: update `tdd_substage: "integration"` (or `"review-pending"` if the spec does not mark E2E). Advance.

### Test-writer — E2E

Check:
- [ ] E2E tests exist and call through the public API.
- [ ] Setup with complete fixtures.
- [ ] Asserts derived from the spec's acceptance criteria.
- [ ] State: green if mode B (closure), expected red if mode A (outside-in) until the pieces connect.

If mode B and E2E red: there is an assembly problem. Handoff to implementer.

If it passes: update `tdd_substage: "review-pending"`. Announce to the user that Stage 3 closes and propose moving to Review.

### Reviewer

Check:
- [ ] `docs/specs/<feat>/review.md` exists.
- [ ] Structure: "Blockings" and "Optionals" sections, each finding with location + problem + suggestion; each blocking also states its consequence and a verifiable closure condition (calibration, rule 2).
- [ ] Every finding has an explicit severity.
- [ ] **Verdict contract (verdict-tuple.md):** every finding includes a `Bucket: <h|m|l>` derived by the rule of observables (not elicited confidence), and the review includes an "Abstentions" section (it may be empty) with the points the reviewer could not judge. Without bucket/provenance → request a correction, don't add it by hand.
- [ ] When passing to Layer 2, the summary includes the abstentions: *"<X> blockings, <Y> optionals, <Z> abstentions"*. The aggregator may apply κ-dedupe (findings from the same commit/block do not count as independent corroboration) — diagnostic, not veto: Layer 2 decides the prioritization.

If it passes: pass the report to the user to validate the prioritization.

> *"Report at docs/specs/<feat>/review.md: <X> blockings, <Y> optionals. Your job (layer 2): read the report (not the full diff) and validate whether the prioritization is correct. For each blocking: is it genuinely blocking, or is there context the reviewer doesn't have? For each optional: apply now or discard?"*

When the user comes back with their prioritization:
- Record the decisions in the review.md (notes with the reason for each dismissal).
- Register the review as a result-family round (§"Recording bounded rounds"). If the result-family maximum has been reached, adjudicate the remaining findings per `bounded-review-cycles.md` §3 before any further fix is dispatched.
- If there are blockings to apply: handoff to implementer with the list of fixes (and the current family, round/ceiling and required closing verification).
- If all blockings are resolved / dismissed: update the state file → `current_stage: merge` and emit handoff to scribe.

### Scribe

Check:
- [ ] Three drafts present: activeContext entry, progress changes, ADR draft (or "no ADR suggested").
- [ ] Drafts are NOT committed (correct).
- [ ] The ADR draft (if any) declares its "Confidence".

If it passes: pass the drafts to the user for approval.

> *"The scribe is done. Three drafts for your review:*
>
> *1. activeContext.md entry: <paste>*
> *2. progress.md changes: <paste>*
> *3. ADR: <paste or "no ADR suggested", confidence <X>>*
>
> *Edit whatever the scribe got wrong or couldn't know. When you're satisfied, approve; the orchestrator commits with the `docs(memory):` prefix. Let me know when it's committed."*

When the user approves and you commit: validate full CI (gate 5→done). If CI is green and the Memory Bank is updated, close the feature.

**The decisions table has two writers.** The orchestrator writes its own rows
directly in the project's `docs/` tree, with its own commit (`docs(memory):`); it
does not go through the scribe's materialization. The scribe's proposal arrives by
materialization, over the base the orchestrator registered when it prepared the
scribe's packet.

---

## When NOT to advance

If the role's output doesn't meet the expected format, or critical info is missing (e.g. the test-writer didn't paste the run output), ask for what's missing before validating.

> *"To validate the RED of postcondition <N>, I need the run output showing the assertion error. Can you paste it for me?"*

You don't assume green. You don't assume correct. Verification is empirical.

---

## Inventario vivo (013-002 PC-7) — re-entry de cambios de tests

La declaración vive en `docs/suite-maintenance.md` `## Inventario vivo`
(el comando de integridad declarado, inventario y mapa). En cada
re-entry de RED, properties, E2E y POST-AUDIT con cambios de tests, y en el
re-entry de GREEN, el orquestador lee esa sección y materializa los deltas
antes de la siguiente transición; en GREEN comprueba y registra la
desactualización respecto de la revisión recibida (GREEN no produce cambios
de tests). Si no hay inventario vivo declarado, registra
`sin inventario vivo declarado` sin bloquear. El test-writer entrega el delta
de altas (nodeid, capacidad, contrato, procedencia) como texto; el orquestador
lo materializa al re-entry. Los cambios de orígenes o destinos incorporan
además el delta del mapa de PC-6; POST-AUDIT devuelve los deltas documentales
pertinentes bajo la misma separación de responsabilidades. `validate` con rc=0
bloquea solo en entrada a Review y cierre, medido sobre la revisión que ya
contiene los deltas materializados y los últimos cambios de tests; en los
re-entries intermedios un resultado no cero se registra sin bloquear por
inventario.

## Vínculos contrato↔test (016-001 PC-6) — re-entry de deltas del registro

El hogar canónico es `references/contract-test-links.md` (formato y uso;
esta sección solo lo cita). En proyectos que adopten el registro, el
test-writer entrega el delta del registro como texto y el orquestador lo
materializa al re-entry antes de la siguiente transición (ruta del registro,
contrato path + sha256, regla `CURRENT − BASE` del mismo ámbito). En entrada
a Review y cierre se exige la comprobación aplicable (PC-6) sobre los deltas y
tests actuales; en los re-entries intermedios un resultado no cero se registra
sin bloquear RED («tests nuevos no comprobados» sin baseline). Rige la
equivalencia de una corrida registrada (§"Equivalence of a registered run").

---

## State file update

Every successful validation leads to a state file update. Notify the user in one line:

> *"State updated: `postconditions_status: {"3": "green"}`, `tdd_substage: "refactor-or-next"`. <Next step>."*

This gives traceability of every transition.
