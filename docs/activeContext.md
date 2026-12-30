# Active Context

Estado actual del proyecto. Cada feature cerrada agrega una entry. Las entries más recientes arriba.

---

## 2026-12-30 — Epic: `epic-021-cycle-efficiency` (closed)

**Closed** — eight features delivered under <owner>'s delegated HITL (`021-001` … `021-008`; entries below): evidence cadence for CDAD itself, focused route, lean closing evidence, native result recovery (ADR-047), minimal verified fix cycle, contract minimality, epic branch and push hygiene, and the epic's technical debt. Closure: `docs/epics/epic-021-cycle-efficiency/closure.md`; independent integration review: `docs/epics/epic-021-cycle-efficiency/integration.md`.

**Acceptance.** All seven plan criteria met: 1–4 and 7 verified in the integration review; 5 and 6 completed by the closure gate and the closure document. Closure gate at `7cf88b7a` (clean tree), ordinary complete suite in two sequential halves (README cadence), 258 files: **2,231 passed, 5 skipped, 0 failed** in 4,788 s = 79 min 48 s (A 960 + 4 skipped, 1,541.20 s; B 1,271 + 1 skipped, 3,244.79 s). Logs: `.cdad-execution/work/epic-021-suite/`.

**Comparison, honestly.** Before: full suite of `020-002` (255 files, 2,211 passed, 5 skipped, 73 min 47 s in two halves) and of `020-001` (~75 min) — epic 020 paid a full run per feature. During epic 021 all eight features recorded `suite completa no realizada`; closure paid one run, longer than the baseline (79:48 vs 73:47) on three more files. Reads: `021-003/baseline.md` only (021-001 147 calls / 1,426,899 chars; 021-002 109 / 921,229); no later or epic-020 equivalent. Records: `021-003` entries 3,865 → 3,333 B (−13.8%), entries + closure 6,905 → 7,101 B, correction re-dispatches 2 → 2; `021-008` 8,087 B, 13 packet IDs, 12 tracked files. **No general administrative saving is demonstrated**; omitted runs are not measured minutes saved; non-comparable or unrecorded figures are declared as such.

**Reconciliation (F1).** The complete run on `a199c3e5` (2,219 passed, 2 failed, 5 skipped; `research-index.md`) belongs to epic 021 (that commit closed 021-004); purpose, command and duration were not recorded, and it is not green and not the closing run. The statement "No full run was executed inside epic 021" in `021-008` closure §PC-9 is corrected here by reference, without rewriting that closure. The SIGINT timing failure's cause is undetermined.

**Debt carried forward.** Feature `deferred-hardening` with dispositions; general-manual documentary debt (`CDAD_metodologia.md:1609,1705,2890`, plus cadence lines `1557-1565`, F3) re-scoped to a separate alignment decision; accepted residue (021-002 O2; 021-006 O1/O2/N1/N2; 021-005 wording; 021-007 G1/G2; 021-008 O3/N1/FYI1); Memory Bank rotation and `stage_history` compaction deferred; `runtime-adopted-version.md` has no December 2026 entry despite the local deployment at `6028da7c` on 2026-12-30 (optional record).

**Next.** No active epic. Local installation deployed 2026-12-30 at `6028da7c` (`install --check` PASS 420 groups; version check `COHERENT`). Publication is ordered by D15 (`execution.md`) under `docs/publication-policy.md` and stage-5-merge §5.6; closure does not authorize a push. Epic 021 was developed on `main` (branch per epic applies to new epics only).

---

## 2026-12-22 — Epic: `epic-021-cycle-efficiency` (features loop)

Plan approved by <owner> on 2026-12-22, CDAD-only reach, HITL delegated for the epic (`docs/epics/epic-021-cycle-efficiency/execution.md`). `021-001-evidence-cadence`, `021-002-focused-route`, `021-003-lean-administration`, `021-004-native-result-record`, `021-005-minimal-verified-fix-cycle`, `021-006-minimal-contract`, `021-007-epic-branch-hygiene` and `021-008-technical-debt` closed (entries below). The eight features are complete; the epic closed on 2026-12-30 — see the closure entry above and `docs/epics/epic-021-cycle-efficiency/closure.md`.

---

## 2026-12-26 — Feature: 021-008-technical-debt

**Closed** — epic 021 (`epic-021-cycle-efficiency`), eighth unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD closed the actionable technical debt recorded by epic 021 without changing the installation: the epic's lean closing convention is now reachable from the normal Memory Bank route (`docs/systemPatterns.md` pointer to `README.md` §"Lean closing evidence for this repository"); the bounded-reading measurement is recorded as evidence; native recovery (`cdad_delegate_opencode.py`, `cdad_dispatch.py`) keeps exact final text on a coherent observation and reports encoding failures cleanly at the recovery/result boundary. Closing evidence: `docs/specs/021-008-technical-debt/closure.md`.

**Relevant decisions.** *PC-1 pointer by reference, not a copied rule* — the `systemPatterns.md` note points beside the existing cadence/focused-route pointers to the README owner section; it does not redefine the rule or rewrite historical Memory Bank entries (trade-off: discoverability depends on that one pointer and session-time reading). *PC-2/PC-3 recorded as measured evidence, not as a before/after claim* — the bounded reading measurement, preservation checks and bounded-status figures live in `closure.md`; the historical required-reading baseline is not recorded, earlier Memory Bank entries are preserved and `stage_history` is append-only (prefix identical), and bounded status emits no history. *PC-4 equivalence by actual owners, no new surface* — the assessment mapped request validation, complete canonical comparison (Route A), Route C identification/context/publication checks, received-message comparison and result registration to their actual owners, retaining the existing combined intake (no new receiver command, bypass or validation cache). *PC-5/PC-6 encoding handled at the real boundary* — the adapter validates `final_text` UTF-8 encodability before serializing recovery JSON; the result envelope (JSON and plain text) prints natural characters when stdout encoding can represent them and falls back to ASCII escaping only when it cannot; unencodable recovered final text / Route A dispatch text fail with a controlled diagnosis and no durable effect, while Route C inert trailing text remains inert. *PC-7/PC-8 consistent read snapshot* — native recovery reads schema/session/message/part under one explicit read transaction (`BEGIN`/`ROLLBACK`/`close()` in `finally`, no poll/retry), so a concurrent committed change cannot produce a mixed successful result (WAL scenario; a rollback-journal writer refusal is a coherent locked outcome, not a mixed recovery).

**Technical debt detected / residue.** Spec §10 `deferred-hardening` carried: physical archive/rotation of historical Memory Bank entries (needs approved migration/reference-preservation design); destructive history compaction/partition (needs compatibility tooling and demonstrated equivalence); automatic read enforcement and runtime-wide telemetry; new receiver command, validation bypass or reusable validation cache; live-runtime concurrency campaign, exhaustive crash testing and additional adapters; automatic semantic classification, quantitative postcondition ceilings and historical specification migration; branch creation/publication automation, new hooks, scanner infrastructure and remote-provider simulations; general manual modernization and unrelated historical wording cleanup (021-007 general manual references `CDAD_metodologia.md:1609,1705,2890` re-scoped to a separate documentary alignment decision; no broader methodology rewrite authorized here); new full-suite benchmark or epic-close timing. Dispositions: **021-002 O2** section density pending optional edit, retained non-blocking. **O3** accepted non-blocking residue — unencodable `model` value traceback in `_register_attempt` (`cdad_dispatch.py`), out of PC-6 scope (PC-6 covers recovered final text and stored dispatch text); base also failed earlier; no durable effects. **N1** deferred-hardening — two corrected behaviours lack committed tests (natural UTF-8 envelope output and split-surrogate refusal); promised PC-5/PC-6 behaviour is tested and both corrections were observed in review. **FYI1** limit (not a blocking finding) — a non-ASCII project path still tracebacks only when Python filesystem encoding is forced to ASCII with `PYTHONCOERCECLOCALE=0` and `PYTHONUTF8=0` (path-resolution limit; base also fails; PC-5 does not cover that configuration). 021-006 O1/O2/N1/N2 retained; 021-005 optional wording retained; earlier exclusions retained; no epics 019/020 debt. No committed promise deferred.

**Suite / limits.** `suite completa no realizada` (epic 021 cadence): motive feature inside epic 021; selection = the focused 021-008 tests plus the proportional regression selected by the test-writer/audit (see `docs/specs/021-008-technical-debt/closure.md`); limits = no full-suite green, no installation/publication/push, no live-runtime concurrency benchmark, no runtime-read reduction claim, no general terminal/output-stream support claim. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order.

**Next feature in queue.** None queued inside epic 021: the eight features planned for this delegated order are closed. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---

## 2026-12-26 — Feature: 021-007-epic-branch-hygiene

**Closed** — epic 021 (`epic-021-cycle-efficiency`), seventh unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD now declares **branch per epic and push hygiene as methodology default**: `epic-discovery.md` owns the epic's own branch, created at confirmed epic start from the project's integration base (without assuming `main`; an unknown base goes to the stage 5 §5.6 user confirmation, never silent inference; queries and resumptions create no branch) and identifies the epic branch as the integration point for its features; `stage-5-merge.md` §5.5 routes an epic feature to the epic's own branch when it exists (otherwise the project's integration base plus §5.6 confirmation) and standalone features keep the project's integration base, the epic branch reaching the integration base at epic closure per convention; §5.6 Step 2 respects that distinction for local integration and PR destination; the new Step 4 "Push hygiene" requires, before each owner-authorized push, a single squash commit of the approved delta against the updated remote tip of the destination (or, on first publication of a new destination, the updated remote tip of the corresponding integration base), with successive publications adding only the new delta, local commits preserved, published history never rewritten, full candidate tree reviewed and sanitized (secrets, private data, local paths), an unresolved sensitive finding blocking publication, and the format neither authorizing the push nor imposing squash on local integration; `epic-closure.md` only references the owner; `README.md` declares this repository adopts the behaviour. Publication policy is referenced, not duplicated. Closing evidence: `docs/specs/021-007-epic-branch-hygiene/closure.md`.

**Relevant decisions.** *Two owners for two moments, not one rule in two places* — `epic-discovery.md` owns branch creation (at confirmed epic start) and `stage-5-merge.md` owns push preparation (at each push); centralizing both in closure would arrive too late to create the branch or prepare an intermediate publication, and a README-only rule would not reach adopting projects, while repeating it in every epic reference would create divergent definitions (trade-off: the consumer table and controls had to be extended so stage 5 covers both §5.5 and §5.6, and the pointer in E1 must stay a reference, not a restatement). *Branch of work and publication commit are distinct concepts* — local commits, auxiliary branches, per-role commit responsibility and existing integration strategies are preserved, and squash is required only for the authorized push, never for local integration (trade-off: two concepts to keep separate in wording; an agent working in order could otherwise push before reading the rule — O2, closed in round 2). *Single squash against the updated remote tip, successive delta only* — initial and successive publication bases are explicit (updated remote tip of the destination; updated remote tip of the integration base on first publication of a new destination), local commits are kept and published history is never rewritten (trade-off: if the integration base is not on the remote, it must be published first or confirmed with the user — O1, closed in round 2; the repository itself was 1569 commits ahead of `origin/main` when the draft was reviewed). *Full candidate tree, not the last diff* — secrets, private data and identifiable local paths are excluded and an unresolved finding blocks publication; review is not deferred to PR integration (trade-off: no automatic scanner is promised; it remains a manual, documented step). *Adoption declared, policy not duplicated* — `README.md` links `epic-discovery.md`, `stage-5-merge.md` and `docs/publication-policy.md`; the protected local procedure keeps its authority (trade-off: the general methodology stays portable and depends on no private document for its explanation).

**Technical debt detected.** Spec §10 `deferred-hardening`, carried with dispositions: automation of branch creation and publication (**excluded** — would introduce executable behaviour and new permissions); branch naming conventions (**excluded** — not needed for a branch of its own and could compete with project conventions); secret scanners, hooks and remote controls (**excluded** — no automatic detection is promised; needs an independent contract); migration of active epics or modification of their history (**excluded** — scope is limited to new epics); simulations against real Git providers (**excluded** — no Git implementation is modified and publication is out of mandate); exhaustive verification of installations and adapters (**excluded** — no installation, generation or runtime interface is modified); update of the general manual (**deferred documental debt** — `CDAD_metodologia.md:1609,1705,2890` still describe integration into `main` and recommend squash on merge; aligned with the distinction between integration destination and publication preparation; resolution requires an orchestrator and competent decisor disposition; the manual does not substitute the corrected operational instructions). No committed promise deferred. Result-review dispositions (round 1/2 assessment, 0 blocking; round 2/2 correction and verification, 0 blocking and 0 optional): **O1** (Consider, bucket m) first-publication base may not exist on the remote — closed in round 2 by the clause "if the integration base is not on the remote, publish it first or confirm the base with the user"; **O2** (Consider, bucket m) the push option did not point to the hygiene step — closed by adding "(apply Step 4 first)" to option 2, four choices unchanged; **O3** (Consider, bucket m) the closure note said more than a reference — closed by keeping "Closure does not authorize a push" and the pointer and dropping "Publishing the merged result is not part of closure"; **O4** (Nit, bucket h) two awkward sentences in epic start — closed by rewording "the coordinator has the epic's own branch created" and "The per-push hygiene rule is owned by …"; **O5** (Nit, bucket h) "current destination" should read "project's integration base" — closed in the round-2 review-fix commit (`3755d1ad`). Draft-review dispositions (round 1/2, F1 blocking closed, F2–F6 optional closed): **F1** stage 5 still sent every epic feature to `main` — closed by routing the epic feature to the epic branch in §5.5 and §5.6; **F2** "current publication base" undefined for repeated pushes — closed by defining initial and successive bases; **F3** rule reachable only from closure — closed by the short pointer beside the branch definition in E1; **F4** E1 did not state what to do when the integration base is unknown — closed by reference to §5.6 confirmation; **F5** cited policy range omitted binding rules — closed by citing `3-36,126-140`; **F6** manual missing from consumer analysis — closed by listing it and treating the mismatch as debt. Plan-review round-2 optionals **G1** and **G2** accepted as optional and recorded (G1: say "remote" for the integration base on first publication; G2: "the epic's own branch, when it has one", otherwise current destination plus base confirmation — the orchestrator may also record the destination for `021-008`). **Suite completa no realizada** for this feature (focused selection 3 + 65 tests passing, `validate-consistency.sh` 182/183 with only the pre-existing F011 failing; epic cadence). Installed copies keep the previous rules until a reinstall, which is outside the mandate (9 differences added by this unit). Nothing published, installed, pushed or branched.

**Next feature in queue.** `021-008-technical-debt` remains queued in epic 021. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---

## 2026-12-26 — Feature: 021-006-minimal-contract

**Closed** — epic 021 (`epic-021-cycle-efficiency`), sixth unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14). CDAD now treats **contract minimality as a methodology default for the architect and reviewer roles**: R1 extended in `sources/roles/architect.md` (principal conditions indispensable for each observable promise, decision test, equivalent scenarios without quota, distinct committed outcomes kept, reasoned `deferred-hardening`, minimality never weakens acceptance/R7) and R3 extended in `sources/roles/reviewer.md` (draft review assesses minimality against R1 and the declared intention, identifies excess detail and missing indispensable conditions, omission blocking under the sufficiency rule, excess detail optional by default). Shipped consumers route by reference (stage 2, stage 4, both substages, handoff Draft prompt, both re-entry checklists, legacy skill); the shipped template keeps an operative `Application of R1` usable without `sources/` or a generated agent; both runtimes' eight architect/reviewer agents regenerated with `make agents`; `README.md` declares this repository applies the default by reference without a competing definition. Closing evidence: `docs/specs/021-006-minimal-contract/closure.md`.

**Relevant decisions.** *Extend the two role owners, do not create a third* — R1/R3 remain the only normative owners and consumers route by reference; a repository-only convention would not reach adopting projects and a source-only pointer would leave shipped routes without usable guidance (trade-off: every consumer change must keep the pointer name and carrier, and the template keeps the operative text as an application, not a competing rule). *Keep a short operative application in the shipped template* — B1 of `plan-review.md` closed in `plan-review-2.md`: the template retains the `Application of R1` sentence and manual drafting does not depend on `sources/` or a generated agent (trade-off: the rule is stated twice in practice, once as owner text and once as application, so a future R1 change must be propagated by hand and the tests would not detect a stale copy). *Excess detail is optional by default* — R3 keeps the existing finding classification and blocks only on the existing evidence/consequence/closure grounds; no new verdict category, no PC quota (trade-off: a reviewer may still disagree on whether a condition is indispensable, which stays contextual). *Single-owner discipline survives the consumer spread* — the review found no competing definition; the five consumer paraphrases (O1) and the legacy skill's "contract default" wording (O2) were recorded as optional, not blocking.

**Technical debt detected.** Spec §7 `deferred-hardening`, carried with dispositions: automated semantic classification of arbitrary specifications (**excluded** — indispensability depends on the promise and its context; independent review is the committed verification); quantitative PC ceilings, coverage metrics and model-output benchmarks (**excluded** — they measure proxies); retrospective migration of historical specifications and external installations (**excluded** — not required to establish the default in shipped instructions); broader cleanup of historical guidance unrelated to this criterion (**excluded** — would expand the change without protecting an additional committed outcome). No committed promise deferred. Result-review optional dispositions (round 1/2, 0 blocking, no round 2): **O1** (Consider) paraphrase of the R1 criterion in five consumers besides the template — recorded as deferred-hardening residue (template keeps the operative text; pointers name R1/R3 plus the generated role instructions); **O2** (Consider) the legacy skill calls the template application "the contract default" and never names the architect as owner — recorded as deferred-hardening residue; **N1** (Nit) "R1" has two meanings in stage 4 — optional, recorded; **N2** (Nit) pointers name only the generic agent file, not the `-odoo` variants — optional, recorded, no guidance lost. **Suite completa no realizada** for this feature (focused selection 3 + 80 + 43 tests passing; epic cadence). Nothing published, installed or pushed.

**Next feature in queue.** `021-007-epic-branch-hygiene` and `021-008-technical-debt` remain queued in epic 021. Epic 021 stays open; its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---

## 2026-12-23 — Feature: 021-005-minimal-verified-fix-cycle

**Closed** — epic 021 (`epic-021-cycle-efficiency`), fifth unit under <owner>'s delegated HITL (`docs/epics/epic-021-cycle-efficiency/execution.md`, D12). CDAD declares in `README.md` §"Focused route for contained corrections" the minimal verified fix cycle for post-closure findings: six eligibility conditions; the compact contract is the carrying unit's one approved specification pinned by path and digest; existing diagnosis and verifier are reused without manufacturing RED; isolated implementer, focal verification, proportional regression, independent result review and applicable native recovery/reception are retained; no new mode, packet type, command, state transition, role or exemption. Its first real acceptance corrected the reported `README.md:349` orientation defect through the route itself (`<skill-dir>/scripts/cdad_packet.py status`, commit `db471912`; extension `dcb99508`; eligibility decision and RED gate `fe118612`; protected verifier unchanged and passing). Closing evidence: `docs/specs/021-005-minimal-verified-fix-cycle/closure.md`.

**Relevant decisions.** *Document the rule in this repository's README only* — the shipped references stay authoritative and are not rewritten; a new mode, packet type, command or general-purpose workflow would exceed D12 (trade-off: discoverability rests on one Memory Bank pointer and session-time reading, not automatic enforcement or runtime guarantees). *Carry the fix only in the unit whose approved contract covers it* — eligibility never supplies authorization; otherwise a competently authorized unit must be opened through existing mechanisms before dispatch, and the shortcut stops and escalates when none is available (trade-off: the first application used the already approved `021-005` unit and did not exercise the no-active-unit case, verified contextually under Promise A). *Reuse the existing verifier unchanged, no invented RED* — the post-extension pre-fix run on `beaabbda` failed with `README.md:428` as sole offender and the unchanged focal test passes after the correction (trade-off: the wiring verifier checks textual invocation structure only, not installation availability or runtime semantics). *Reuse existing records, native recovery and reception* — no new artifact, schema or CLI operation; staging is not reception (trade-off: the recovery/delivery mode actually used is recorded in `closure.md`).

**Technical debt detected.** Spec §8 `deferred-hardening` carried with dispositions: automatic eligibility detection or workflow enforcement (**excluded** — would require executable policy and broader orchestration design outside D12); new packet formats, state fields and administrative automation (**excluded** — existing dispatch and recording machinery provides the evidence); runtime-wide recovery compatibility and performance measurements (**excluded** — not needed to verify the repository convention; the limits of `021-004` remain); intermittent SIGINT and unrelated suite failures (**outside** the bounded README correction — preserve and report observed adverse evidence, escalate any newly established impact on this contract); installation and publication validation (**excluded** — explicitly outside the owner's mandate). No committed promise deferred. Result-review optionals (round 1/2, 0 blocking, no round 2 opened): **O1** README correlation wording mirrors spec §3.4 — accepted non-blocking; **O2** closure records that the focused-route exclusions were checked for the first case — in `closure.md`; **O3** closure records how the correction's result was recovered/delivered — in `closure.md`.

**Next feature in queue.** None: the five features of epic 021 are closed; epic 021 stays open, and its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---

## 2026-12-22 — Feature: 021-004-native-result-record

**Closed** — epic 021 (`epic-021-cycle-efficiency`), fourth unit under <owner>'s delegated HITL. Native OpenCode result recovery: `cdad_dispatch.py record --recover-native` (mutually exclusive with `--native-result`) reads the finished child's exact final text from the configured session store (`session_part` text parts of the last assistant message in `ordinal` order, direct concatenation without trimming, normalisation or final newline), binds it to the unique `CDAD native attempt:` line, packet, child, parent, agent and pre-dispatch instant, requires a successfully terminated child (one `finish = stop` answer, one terminal idle, nothing after it), and stages it through the existing attempt, registration and reception path. Refusals — missing, conflicting or ambiguous binding; incomplete, failed, stale or later-turn capture; unsupported schema; unusable text; missing `session_part` — fail closed with a specific diagnosis and no new attempt, staged part, descriptor or receipt. Explicit `--native-result`, attempt-only mode, absent-config recording, external dispatch, server/standalone and both packet routes remain available. Closing evidence: `docs/specs/021-004-native-result-record/closure.md`.

**Relevant decisions.** *Opt-in recovery reusing the existing recording protocol* — `--recover-native` is a new switch, mutually exclusive with `--native-result`, store-specific interpretation stays in the OpenCode module, and registration/staging/reception are reused; omitting `--native-result` keeps its attempt-only meaning (trade-off: one more flag and localised schema knowledge, no new result protocol). *Explicit correlation instead of recency or a new reservation service* — a fresh attempt id is chosen before dispatch and an inert `CDAD native attempt: <id>` line travels in the dispatch preamble, together with the exact child session, dispatching parent and pre-dispatch `--since`; the line carries correlation evidence only, never authority (trade-off: the operator must retain the attempt line, child id and instant, and a prompt marker is not cryptographic attestation). *Only the observed `session_part` representation, exact bytes* — refuse inline-only and mixed inline/part text, concatenate ordered text parts without invented separators; order and fragments are never guessed (trade-off: older inline-only stores are unsupported and fail closed; compatibility is scoped to the observed OpenCode 2.6.7 server-mode store). *Completion is established by terminal evidence* — one completed answer, one terminal idle and no row between them; an earlier idle or a later turn is refused (trade-off: if the live runtime writes a row between the answer and the idle, recovery refuses safely and the explicit mechanism is used instead).

**Technical debt detected.** Spec §6 `deferred-hardening`, carried with dispositions: automatic discovery of child IDs or store locations (**excluded** — explicit correlation prevents selection by recency or guesswork); additional runtime adapters, older inline assistant content and undocumented formats (**deferred** — no evidence establishes equivalent completion and text semantics; unsupported captures fail closed); live-runtime compatibility matrix, performance campaign and exhaustive lock/crash testing (**deferred** — focused bounded-read and failure checks cover this unit's promises); new transactional ledger, cryptographic provenance and orchestrator automation beyond the recording invocation (**excluded** — not required to reuse the existing recording protocol). Review optional dispositions: **O2 accepted behaviour** — the same child may be registered under two attempts; the recovered attempt is the correctly bound one and the guidance deliberately uses a fresh attempt id when recovery is impossible; **O4 deferred-hardening** — a traceback instead of a diagnosis for text that cannot be encoded (no durable effects, rare case, diagnosis quality only); **O5 deferred-hardening** — several reads without a shared transaction (no harmful interleaving found; later turns are refused by the message checks). Limits: Route A recovery is exercised by fixtures only; no live end-to-end recovery on a real store; the observation is one host/version. No `systemPatterns.md` change.

**Next feature in queue.** None: the four features of epic 021 are closed; epic 021 stays open, and its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, deployed or installed.

---

## 2026-12-22 — Feature: 021-003-lean-administration

**Closed** — epic 021 (`epic-021-cycle-efficiency`), third unit under <owner>'s delegated HITL. CDAD declares in `README.md` §"Lean closing evidence for this repository" that detailed delivery, gates, verification results, suite omission and debt dispositions live in each feature's `closure.md`; both living entries link to it and keep only what is needed to resume: outcome, decisions, debt and next work. It applies to CDAD only and to new entries; earlier entries stay. Closing evidence: `docs/specs/021-003-lean-administration/closure.md`.

**Relevant decisions.** *Shorten new entries, not history* — deleting or rewriting living records would break consumers that search for feature entries and pinned approvals; the narrower change removes repetition without changing interfaces (trade-off: total historical size still grows). *Keep receiver validation* — each receiver must establish its admitted request independently; consolidating those calls needs an equivalence review. *Targeted reads for orientation only* — the bounded operational view and current Memory Bank sections serve routine orientation; required complete reads, missing context, conflicting evidence and recovery still take precedence, and no scope or packet-validation requirement is relaxed. *Measure before claiming* — the closure reports the before/after comparison and counts; no runtime saving is inferred from smaller documents.

**Technical debt detected.** Spec §6 `deferred-hardening`, carried with dispositions: archive or rotate historical Memory Bank entries (needs a migration assessment); partition or compact `stage_history` (approvals and recovery read it; needs tooling); consolidate receiver validation/render commands (needs an equivalence review); enforce targeted reads or measure runtime savings (needs instrumentation or changed role instructions). Open optional O1 of `review.md`: the ordinary scribe route does not point to the README convention; a permanent pointer in `docs/systemPatterns.md` is outside this spec and stays open. No `systemPatterns.md` change.

**Next feature in queue.** None: the three features are closed, epic 021 stays open, and its closure (integration review and one full-suite run) awaits <owner>'s order. Nothing published, installed or pushed.

---

## 2026-12-22 — Feature: 021-002-focused-route

**Closed** — epic 021 (`epic-021-cycle-efficiency`), second unit under <owner>'s delegated HITL. CDAD declares a **focused route for contained corrections** in `README.md` (`2c6c2241`, +64 lines), for CDAD's own development only and referencing the existing cadence. Contract `docs/specs/021-002-focused-route/spec.md` sha256 `4f92f593…c837`; review `review.md` has 0 blocking and 2 optional (O1/O2 disposed, no round 2); comparison and closing facts in `closure.md` (`d29e4291`).

**Relevant decisions.** *Eligibility by containment, not product type* — executable, semantic-only and mixed corrections qualify on the same terms; unknown impact, conflicting sources, multiple outcomes or changes to methodology defaults, permissions or shared contracts exclude entry (PC-1). Reason: a documentary-only shortcut would exclude legitimate point fixes; trade-off: a recorded judgement, not a new execution mode. *Savings remove only conditional work* — short dialogue, compact Trivial spec and one approval, while draft review stays by default (only a recorded owner exemption omits it) and test ownership, independent result review, proportional regression and approval remain (PC-3–PC-5); trade-off: no guaranteed saving over correct Trivial calibration. *Comparison in `closure.md`, not README* — observed `021-001` baseline (10 packet IDs, 7 tracked files) vs an illustrative qualifying correction (5 dispatches, 4 artifacts), with no time/token/causal saving claimed (PC-6/PC-7).

**Evidence.** Focused regression (five modules of spec §4): **23 passed**. Structural: `cdad-doctrine-check.py --quiet` rc=0; `cdad-suite.py validate` rc=0 (inventory); `git diff --check 2c6c2241~1 2c6c2241` rc=0. **Full suite: `suite completa no realizada`** — motive: feature inside an epic and documentary only; selection: those five modules; limits: nothing claimed outside the selection.

**Technical debt detected.** Spec §6 `deferred-hardening` carried with dispositions: automatic eligibility enforcement and abbreviated packet/state formats; removal of administrative records and measured read reductions → `021-003`; runtime cost benchmarks (no comparable executed focused unit). No committed postcondition deferred. No `systemPatterns.md` change needed.

**Next feature in queue.** `021-003-lean-administration`. Epic 021 stays open. Nothing published or installed.

---

## 2026-12-22 — Feature: 021-001-evidence-cadence

**Closed** — epic 021 (`epic-021-cycle-efficiency`), first feature, under <owner>'s delegated HITL for the epic. CDAD now declares its own evidence cadence in `README.md` §"Evidence cadence for this repository" (`6636531d`, `87860645`), while the methodology defaults in `stage-3-tdd.md` stay unchanged for adopting projects. Approved contract: `docs/specs/021-001-evidence-cadence/spec.md`, sha256 `9147645b…71030`. Result review round 1 (`review.md`) found B1 blocking (the ordinary two-half run lacked the `CDAD_TEST_TMP_BASE` command) plus optional O1/O2; all closed by `87860645` and confirmed in closing re-review `review-2.md` (0 blocking, 0 new optional). **Product:** a four-row cadence table (task; feature inside an epic — full suite omitted by default with `suite completa no realizada`, reason, executed selection and limits; standalone feature — one ordinary full-suite run subject to sufficient authorization; epic closure — one ordinary run, with the owner's express dispensation recorded to omit), reuse/repetition rules pointing to `re-entry.md` §"Equivalence of a registered run", commands and environment (`python3 -m pytest -q`; complete selection `tests/` with `CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite`), attributable historical cost 73 min 47 s in two sequential halves (21 min 33 s + 52 min 14 s; 255 files, 2,211 passed, 5 skipped, 0 failed) and the 46–103 min CI range, a 120-minute budget, and the two-sequential-halves ordinary strategy. `suite-maintenance.md` and `ci-gate.md` were checked compatible unchanged. The required `docs/systemPatterns.md` pointer is materialized and independently checked (`review-3.md`, 0 blocking).

**Relevant decisions.**
- *CDAD declares only its own application, not a methodology change (D1).* Reason: adopting projects keep the general defaults. Trade-off: general policy stays in `stage-3-tdd.md` and CDAD's application in README, linked by the `systemPatterns.md` pointer.
- *Omit the full suite by default for a feature inside an epic, with a recorded omission.* Reason: epic 020 paid a full run per feature (73 min 47 s plus the earlier one). Trade-off: relies on proportional integration and a named-risk escape; a later full run may still find an integration failure (plan risk).
- *The ordinary full run is two sequential halves using the temporary-base command.* Reason: single-process runs showed load-dependent failures in concurrency/kill tests. Trade-off: completeness is established from two disjoint lists covering the collection once; an interrupted execution is not a complete run.

**Evidence.** Focused selection (spec §5 modules plus `tests/test_role_packet_consumers.py`): 28 passed in the re-review (round 1: 23 passed on the spec §5 modules, 5 on `test_role_packet_consumers.py`, and 48 on `test_010_002_documentary_role_integration.py` plus `test_008_005_ci_gate.py`, those two run only before the fix); 28 passed again with the pointer in place; `python3 scripts/cdad-doctrine-check.py --quiet` rc=0; `python3 scripts/cdad-suite.py validate` rc=0 (inventory, not test execution). **Full suite: `suite completa no realizada`** — motive: feature inside an epic and documentary-only change; selection: the focused modules above; limits: nothing claimed about modules outside the selection, no new full-suite green claimed.

**Technical debt detected.**
- Spec §9 `deferred-hardening`, carried with its dispositions: automatic cadence enforcement (the product is an operational declaration, not a scheduler); fresh timing benchmarks and parallel-run optimization (historical attributable evidence suffices); host-specific reliability improvements (temporary storage and load instability are pre-existing execution concerns). No committed postcondition is deferred.

**Next feature in queue.** `021-002-focused-route`, then `021-003-lean-administration` (after 002, shared files). Epic 021 stays open. Nothing published or installed.

---

## 2026-11-22 — Epic: `epic-020-project-agents-from-system` (closed)

**Closed** — two features, both delivered under <owner>'s delegated HITL: `020-001-project-permissions-in-config` and `020-002-retire-derived-pins-and-migrate`. The defect the owner reported — every project materialized the CDAD agents and recorded a **version** there, plus a **model** when someone edited them, although nobody had asked to pin either — is gone: a project declares only its permission rules in `.opencode/opencode.jsonc`, and the body, description, mode and model of each role come from the installed agent the runtime loads. The version check now answers about the agents actually loaded (three legs: agents, CLI, Claude Code; `COHERENT` 0, `DRIFT` 1, `UNKNOWN` 3) instead of about a project record, and it offers no repair because it knows none. `republish-agents` no longer exists, and the `.opencode/agents/**` edit deny is **preserved** as a role barrier — the D8 amendment withdrew its retirement because the runtime prefers a same-named project-local agent (006-005 V-14).

**Evidence.** `docs/epics/epic-020-project-agents-from-system/closure.md` carries the criteria by criterion; the per-feature detail is in the two entries below. Complete suite for the epic over 255 files in two halves: **A 932 passed + 4 skipped, B 1279 passed + 1 skipped, 0 failed**; live inventory `cdad-suite.py validate` rc=0; `layout` and `validate-policy` rc=0. This checkout is migrated by its own `prepare`: `.opencode/` holds only `opencode.jsonc`, no pins.

**Declared limits.**
- **The installation was not deployed.** `~/.agents/skills/` is a separate copy that still carries the retired verb and re-publishes derived agents on `prepare`, so projects driven by it behave as before this epic, and `make validate` keeps its pre-existing F011 failure. Deploying is the owner's decision.
- **F8:** one guard's manual-comparison scan narrowed to the command window; promotion trigger recorded.
- **Not migrated, by design:** external projects, and projects on the legacy `.cdad/` layout.
- **Tooling gap found at this closure:** with the last feature closed there is no active feature, `prepare --new-execution` refuses to bootstrap, and the epic-closure drafts had to be produced inline by the orchestrator instead of by a scribe packet.

**Next.** No active epic. What remains is owner acts, not cycle work: deployment and publication.

## 2026-11-22 — Feature: 020-002-retire-derived-pins-and-migrate

**Closed** — epic 020 (`epic-020-project-agents-from-system`), second and last feature, under <owner>'s delegated HITL for the epic. The pin chain and the republication verb are gone, the version check answers about what the runtime actually loads, and this checkout is migrated by its own `prepare`. Approved contract: `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, sha256 `73440893…384dee68`; decisions `decisions.md` D1–D11 including the **D8 amendment** (the `.opencode/agents/**` deny stays) and **D11** (the documentary reference does not govern this code engagement); closure evidence in `closure.md`.

**Product.** `cdad_packet.py republish-agents` no longer exists: the parser answers `invalid choice` with **rc=2**, `--help` does not list it, and no alias, shim or deprecated stub replaced it. `prepare` publishes `agents.<id>.permissions` and the hash-only operational render record and never agent copies (020-001 PC-2, unchanged). The version check lost its `project` leg, the `NO-PROJECT-AGENTS` verdict and `rc=4`, and lost `--install-root` (a standard usage error, rc=2, no alias). It now compares the **effective installed view** — `CDAD_OPENCODE_AGENTS_DIR` alone when non-empty (tilde expanded), otherwise the absolute `$XDG_CONFIG_HOME/opencode/agents` followed by `$HOME/.config/opencode/agents`, deduplicated by `realpath` with XDG winning a repeated id; the adopted root is never an OpenCode fallback; only a root that supplies at least one winning `cdad-*.md` id contributes its marker — against three legs: `agents`, `CLI` (the running script's own installation root, so an unmarked checkout is UNKNOWN and borrows nothing) and `claude-code` (activation registry first, then a detectable global install; undetected Claude Code does not participate). Three verdicts with three codes: `COHERENT` 0, `DRIFT` 1, `UNKNOWN` 3 (usage 2). Absence and a same-id byte conflict are different causes and both are named: a missing/empty/unreadable contributing marker is UNKNOWN even when a conflict exists, and the conflict lines stay printed; a repeated id with different bytes is DRIFT naming the id and both roots even when the markers agree. `status` keeps `version.verdict`, `verified` and `cause`, its `divergent_legs` carries only evidence-backed surviving legs (an internal `agents` conflict is named even when its markers match CLI), it never infers a culprit by majority without CLI evidence, and it offers **no repair**. Nothing in the version check or `status` writes. The `(edit, .opencode/agents/**, deny)` rule is **preserved** for test-writer, test-writer-odoo, implementer, implementer-odoo and orchestrator: the D8 amendment withdrew its retirement because the runtime prefers a same-named project-local agent over the installed one (006-005 V-14), so the rule is a role barrier over a runtime-loaded directory, not a projection of product ownership; 006-005 PD-24/O-4/INV-16 stay valid and the parity delta stays exactly 020-001 PC-7's exception with the frozen baseline byte-identical. This checkout is demonstrably migrated by its own `prepare`: `.opencode/` now holds only `opencode.jsonc` with eleven permission blocks and no `model`, version or `source_dir` (`3306d458…`), `.opencode/agents/` and its `.cdad-derived.json` are gone (eleven of eleven copies were intact, none hand-edited), and the render record `3888d8c3…` is hash-only.

**Relevant decisions.**
- *The check compares the same view the renderer uses, instead of a project record.* Reason (D1): a project-side pin was the defect; a second definition of "which agents" would reopen the precedence question 020-001 closed. Trade-off: `CDAD_OPENCODE_AGENTS_DIR` is a trusted declaration, not a runtime observation, so the check attests marker coherence within that declaration and cannot attest what an already-open session loaded.
- *Remove the interfaces instead of keeping compatibility stubs (D3, D4).* `republish-agents` and `--install-root` are deleted from the parser, with no alias and no shim, because a stub that still exists is an interface someone will call. Trade-off: old callers break deliberately; a caller that wants another installation declares `CDAD_OPENCODE_AGENTS_DIR` or runs the check from that tree.
- *Keep the migration readers, retire only the pin machinery (D7).* The manifest is the only proof of ownership that lets an existing project retire intact copies and refuse a hand-edited one, so `_opencode_retirement` and its reading stay while `_derived_source_dir`, the version/source-dir computation, the origin-contradiction warning, the reconstruction/serialization, `_project_models` and `_build_derived_payloads` go. Trade-off: names containing "derived" survive selectively; a substring deletion would have removed the safety with the pin.
- *Keep the directory deny and change only its justification (D8 amendment).* Removing it opens a cross-session self-escalation: a role whose edit map is `* allow` could author `.opencode/agents/cdad-<role>.md` and shadow its own installed agent in later sessions. Trade-off: the rule remains even where the product no longer owns a copy, which reads as inconsistent unless the reason is stated — hence this entry and the 006-005 preservation note.
- *The check names evidence, never a remedy.* `status` reports the verdict, `verified`, the cause and the divergent legs, and offers no repair because it knows none; the "what resolves it" promise of 005-011 (c) is superseded for OpenCode (ADR-027 amendment). Reason: the repair it used to promise — republication, or a project-leg refresh — no longer exists (PC-6).
- *Migrating this checkout is an explicit operation, not a side effect (D10).* PC-13 is established by the real `prepare` that published the review packet, with before/after observation, and the idempotency observation is the next ordinary prepare with unchanged render inputs. Trade-off: the development CLI reports `UNKNOWN` on an unmarked tree — honest, and PC-13 says it does not invalidate the migration.

**Evidencia (Evidence).** Evidence reviewed at call time: `review-001.md` (U1+U2, `claude-opus-5-5`, both accepted), `review-002.md` (U4a/U4b/U5, separate session and model), `review-002-adjudication.md` (how each finding was disposed), `u5-migration-record.md` (the migration and the idempotency evidence), `u4b-supersession-record.md` (where each supersession note landed; thirteen documents, additions-only, `git diff --numstat` shows zero deletions in all thirteen), `fix-guides-report.md` (F5/F6 closed as `02cc180`). Contract tests: `tests/test_020_002_retirement.py` (`test_republish_interface_is_rejected_without_writes`, `test_rendered_agents_keep_explicit_local_agent_edit_deny` — asserted on the rendered surface for all five installed agents) and `tests/test_020_002_version_check.py` (seven nodeids, one per observable promise: effective view, empty/unmarked view UNKNOWN with named sources, same-id conflict with all ids and both roots, installation boundaries, retired interfaces cannot fabricate coherence, status without an invented culprit, CC registry precedence with a real activation). PC-1's removal was deletion-only in one file (483 lines, 0 insertions, `d0afa5fd`) and review-001 verified symbol by symbol that the removed helpers have zero remaining references while the migration readers keep their callers. PC-13: before — eleven copies, 11/11 intact against their `derived_sha256`, manifest `d4147b4e…`, `source_version 06e8d770…`, no config; the migration was the ordinary `prepare` for the review packet (rc=0); after — `.opencode/agents/` gone, config `3306d458…`, record `3888d8c3…`; idempotency — the next plain `prepare` left both artifacts with identical sha256 **and** identical `mtime_ns` (`1795369976401414670`), with `path_policy` (`a0f552b9…`) and `temporary_roots` (`4f53cda1…`, value `[]`) digests recomputed from the accepted execution policy snapshot and equal field by field. The first idempotency claim used `prepare --record-dispatch`, which never reaches the renderer; review-002's F1 falsified it, and the record keeps the error visible as withdrawn rather than rephrasing it. Rounds: audit one-pass with the post-audit adjudicated at its ceiling, results family round 2 of 3, one bounded review-fix dispatch per family — every correction recorded in its adjudication file. Live inventory `python3 scripts/cdad-suite.py validate` rc=0 with `tests/test_020_002_version_check.py` entered. **Full suite: 932 passed, 4 skipped (half A) and 1279 passed, 1 skipped (half B), 0 failed, over 255 files — recorded in `closure.md`.**

**Technical debt detected.**
- Spec §6 `deferred-hardening`, carried with its dispositions: detecting historical layout/version changes (or already-loaded session text) is not observable from the remaining metadata — promote only under a separately approved observation requirement; re-proving runtime matching/live denied reads, other runtime versions, alternate config filenames and attesting a declared source against the live runtime stay inherited 020-001 limits, promoted on a relevant runtime/ownership contract change; sweeping external projects or converting legacy `.cdad/` layouts is separate authorized work (this feature keeps the named refusal and the migration guide); redesigning atomicity, Claude Code activation or installer identity is out of scope until an unmet promise is demonstrated. No deferral postpones PC-1–13.
- **F8 (accepted, disposed as deferred-hardening):** the B2 guard's manual-comparison scan now covers ±15 lines around the `cdad-version-check.py` command instead of the whole file, so a hand-comparison instruction elsewhere in `project-start.md` would no longer fail it. Deliberate re-anchoring on the command; residue and promotion trigger recorded (if that guide gains a version-comparison passage elsewhere, the scan widens back in the same dispatch); owed by the test-writer at the trigger.
- **Honest limit, not a debt to fix inside the feature:** the installed tree at `~/.agents/skills/` was **not** updated. It is a separate copy that still carries the retired verb and re-publishes derived agents on `prepare`, so any project driven by it still behaves as before 020-001/020-002. Every packet of this feature before U5 was rendered by it — self-consistent, so no role acted on a false instruction — and the copies it published are exactly what U5's migration retired. From U5 on, this checkout uses its own `skills/cdad-cycle/scripts/cdad_packet.py`. Deploying is the owner's decision and was not performed.
- **Withdrawn general claim, kept as history:** "removing the agents-directory rule changes no test-writer verdict" — withdrawn by the D8 amendment; the rule is preserved, including its precedence over an overlapping temporary-root allow.
- **Pre-existing, not a regression:** `make validate` F011 (`install.sh --check` reports drift between this checkout and the HOME installation) fails identically before and after this feature; its cause is the undeployed changes. It is not claimed as evidence anywhere.
- **Accepted limits inherited and still true:** marker coherence is not proof of every installed byte nor of what an open session loaded; the explicit source variable is trusted; parser removals deliberately break old callers; the local modified-copy refusal can block a migration until legitimately disposed of; foreign-file preservation held only vacuously in this checkout (nothing foreign and no Claude Code artifact existed under `.opencode/`).

**Next feature in queue.** None — 020-002 is epic 020's last feature. Remaining work is owner/orchestrator, not cycle: the epic closure, and the deployment decision above.

## 2026-11-22 — Feature: 020-001-project-permissions-in-config

**Closed** — epic 020 (`epic-020-project-agents-from-system`), first unit, under <owner>'s delegated HITL for the epic. The project stops carrying agent copies: OpenCode agents come from the installation and the project declares only permission rules. Approved contract: `docs/specs/020-001-project-permissions-in-config/spec.md`, sha256 `754da5eb…b62dd`, with D1–D17 (D6/D6-a, D11, D12, D15, D16 amended on 2026-11-21; owner's D17) and the review-001 amendment to D10/PC-15; plan sha256 `ca3d0c32…524ce6`.

**Product.** `prepare` publishes `agents.<id>.permissions` in `.opencode/opencode.jsonc` plus the operational render record `<operational_dir>/opencode-agents.json` (schema 1, sha256 of the canonical JSON per id, no version, commit or model), and retires the product-owned `.opencode/agents/cdad-*.md` copies and `.opencode/agents/.cdad-derived.json` inside the same transaction, with rollback before the state rename and the manifest removed last. Activation keeps writing `$schema` and `skills` through the same renderer, and its registry becomes the managed-keys projection (`$schema`, `skills`) marked `"projection": "managed-keys-v1"`, so activation→prepare and prepare→activation both succeed with no "destino en conflicto"; a pre-change whole-file record is accepted once and rewritten. The installed-agent source is `CDAD_OPENCODE_AGENTS_DIR` when declared, otherwise the runtime's global view — the union of `$XDG_CONFIG_HOME/opencode/agents` and `$HOME/.config/opencode/agents`, deduplicated by `realpath`, XDG winning for a repeated id (measured on opencode v2.3.0); the registered adopted root supplies only `skills`. F1–F7 refuse without writing, naming the cause. The block is built as a resource reset for the actions the installed agent declares, then the runtime's frozen leading rules (except `* * allow`), then the derived maps unchanged, then a `deny` on editing `.opencode/opencode.jsonc`. `republish-agents` shared the plan and renderer at that time (**superseded by 020-002**: the verb is retired from the parser with rc=2) and `prepare` is the only writer of the `agents` block, publishing permissions and the hash-only render record and never agent copies (020-001 PC-2, kept). The delegation adapter now requires the packet agent's installed body. Claude Code is untouched (D17): it keeps its `.claude/agents` copies, its guard and its adopted-root route.

**Relevant decisions.**
- *The project keeps project data, not agent identity.* Role bodies, description, mode and model come from the installation; the project holds the policy and its translation into rules. Reason: the owner reported unrequested version/model pins that kept projects on old agent sets and were only discoverable by measuring. Trade-off: a project can no longer fix a version — it either installs the agent it wants or declares the directory; there is no pin mechanism for OpenCode.
- *The source is the runtime's installed view, never the adopted root.* Reason: the adopted root is not an agents source for OpenCode (ADR-017 as amended), and the probe showed the runtime also reads `$XDG_CONFIG_HOME/opencode/agents`, with XDG winning for a repeated id. Trade-off: the renderer validates a set it cannot see the runtime load, so the declaration is trusted and explicitly bounded, and F6 can only refuse the one destination the product knows to be wrong.
- *One renderer, one writer of `agents`.* `prepare` is the single writer; activation passes only `$schema`/`skills`. `republish-agents` reused the same plan until **020-002** retired the verb (the parser rejects it with rc=2 and `--help` does not list it), so the single writer is now the only writer, with no alias, stub or replacement interface. Reason: two definitions of the same block recreate the precedence question the feature closes. Trade-off: activation (checkout) and prepare (installation) may import different module versions, deliberately without an identity check.
- *Reset only what the installed agent declares, then re-emit the leading rules; never a catch-all.* Reason: the original `read * allow` reset shadowed the runtime's `read *.env ask` rules and widened access to secrets. Trade-off: the constant is tied to a frozen runtime version, so a runtime change requires re-verifying the fixture and the constant together.
- *Retirement and dispatch are two halves of the same promise.* Copies go inside `prepare`'s transaction, and the adapter refuses any agent without an installed body even when an owned entry remains. Reason (review F-1): with no installed source `prepare` warns rc=0 and leaves the entries, and an entry without a body makes the runtime build an allow-all primary agent while the identity check would still pass by name. Trade-off: stale entries can survive when the source disappears (recorded as debt, 020-002 owns removing the created files), but they are no longer dispatchable.

**Evidencia (Evidence).** Full suite on 2026-11-22, run as two sequential halves over the complete collection (254 files, 2222 tests): **A 929 passed, 4 skipped; B 1288 passed, 1 skipped; 0 failed** (the five skips are the declared environment-gated integration omissions). Single-process runs of the same suite showed one and two failures in concurrency/kill tests; each passes in isolation (`test_003_002_t1_reviewfix::test_r2a_kill_before_publish_retry_completes` 12/12; `test_006_001_t3_concurrency.py` 3/3) and is recorded as a suite-load limit, not a product failure — the two-half run is the complete evidence. Live inventory `python3 scripts/cdad-suite.py validate` rc=0, with the eight new 020-001 modules and two helpers added, the four retired files dropped, and `tests/install_backup_oracle.py` moved to its recoverable contract (009-001 §9). Focal evidence: PC-1/PC-2 and the "entry is exactly permissions" renderer test; the parity test asserting the exact difference set equals the PC-7 paths over 11 roles × six actions with leading rules on both sides, with PC-5/PC-6 shown sensitive by narrow mutations before the originals were retired; F1–F7 tests asserting the named cause and unchanged bytes/mtime; F2 with no render record naming the real cause; the activation cross-order test; republish sharing the plan; delegation accepting "entry + installed" and refusing "entry without installed". Independent review (`review-001`): F-1 blocking (fixed in a review-fix round with a test first), F-2 waived by the delegated owner with the reviewer's structural `debug agents` capture (installed body/mode/model identical and the block last for the five entry roles) plus a declared limit for the live denied read, F-3 accepted as debt closed in substance by F-1, F-4 tightened in the 007-006 guard, F-5/F-6 aligned in the spec text, F-7 accepted as disclosed. Rounds: audit 1/2, results family with two test rounds and one product fix; no unmet-promise adjudication was needed.

**Technical debt detected.**
- Spec `deferred-hardening`, carried with its dispositions: re-deriving the leading rules from the live runtime at render time (the constant is tied to v2.3.0 — an epic risk); refusing an installed catch-all for `edit` (every derived edit map starts with `*`, and the installed architect carries `edit * deny`); comparing the renderer module between checkout and installation (D17 forbids a pin); verifying the declared agents directory against the runtime; `.opencode/opencode.json` or a root-level `opencode.json` that also declares agents (a pre-existing gap, not introduced here); runtimes other than OpenCode v2.3.0.
- **Accepted limits:** a project with a non-empty `stack` needs the suffixed variant installed (`cdad-<role>-<stack>`), otherwise F1 refuses and the operator must install it or declare `CDAD_OPENCODE_AGENTS_DIR`; the render record is operational, so a clone without it keeps the owned entries and refuses (F2) until they are removed or the record restored; ~~the version check's `project` leg reports `NO-PROJECT-AGENTS` and the product keeps dead text about republishing derived agents~~ — closed by **020-002**: that leg, its verdict and `rc=4` no longer exist, the check compares three legs on the effective installed view, and `status` reports `verdict`/`verified`/`cause` with no repair offered; the evaluator's `*`/`**` matching against the runtime was not proven by a live denied read (structural capture plus the frozen leading rules are the declared substitute, waiver recorded); F6 compares the resolved declaration path (`realpath`), not the runtime's view, so an alternate spelling that resolves elsewhere is not detected.
- **F-3 (accepted debt):** stale owned entries may remain when the installed source disappears; the adapter no longer dispatches on them, and 020-002 owns removing the created files.
- The feature's `closure.md` records no publication or deployment; nothing of the kind is claimed here.
- `020-001` is an id repeated in this repository: `020-001-versioned-layout-local-execution` (2026-11-19) is a different, earlier feature. Disambiguate by slug, not by number.

**Next feature in queue.** None: `020-002-retire-derived-pins-and-migrate` was epic 020's second and last feature and is closed (see the entry above). What remains are owner/orchestrator acts, not cycle work: the **epic closure**, and deploying the new CLI to `~/.agents/skills/` (still an undeployed, stale copy that re-publishes derived agents on `prepare` — see the 020-002 entry's limit). Claude Code was not modified by either feature (D17).

## 2026-11-20 — Feature: native-record-without-external-config

**Closed** — standalone maintenance fix (no epic; not part of `epic-019-discovery-dialogue`, which stays closed). Recording a native delegation no longer requires the runtime configuration used to launch an external worker. Approved contract: `docs/specs/native-record-without-external-config-2026-11-20/spec.md` (sha256 `cb0ded8a…b97109c`), approved by <owner> on 2026-11-20; review accepted with no blockers.

**Product.** `cdad_dispatch.py record` now reads its runtime section optionally: an absent `runtimes.json`, an absent `runtimes` map or an absent section is the empty configuration `{}`, which is still handed to the module's single bounded observation when there is a motive. Unreadable/invalid JSON, a present non-object section, forbidden keys, and a missing or invalid runtime module still fail nonzero with nothing written; `dispatch`, `capabilities`, migration, retired-option rejection and the installer are unchanged and stay fail-closed. Motivated observation (declared session, declared parent, or no native payload; `--since` alone does not motivate) calls the runtime module exactly once with the available section, even `{}`, and no longer gates on `sessions_db` or another module-specific key — availability belongs to the module. Unverified identity is recorded as `completed + staged` with null session/model and an explicit provenance note; an observed contradictory evaluable identity still returns `blocked + none + null` naming the key, with no attempt and no staging; omitted native text never creates a delivery. Targeted clarification in `cli-delegation.md`; no new receipt, approval path, launch or inferred store location.

**Relevant decisions.**
- *The recording of a delivery that already happened does not depend on transport configuration.* `load_runtime_section(optional=True)` is scoped to the native `record` path only; the external paths keep their fail-closed diagnostic. Reason: PD-6 permits byte-exact native delivery with reduced identity assurance, while PD-9's required configuration was written for external transport. Trade-off: one loader with two modes, and the relaxation is path-scoped rather than global.
- *The runtime module owns whether its observation surface is available.* The runtime-neutral entry passes the section as-is and never inspects module-specific keys; the module reports its own unavailability. Reason: an entry-level `sessions_db` check silently skipped observation and could hide a contradictory identity. Trade-off: modules receive no synthetic `runtime` key during `--observe` (accepted limit F2).
- *Missing evidence is declared; contradictory evidence is never downgraded.* Unverified identity → null accredited fields plus provenance; contradiction → rejection with no effects. Reason: PC-4/PC-5 protect the promise that recording must not be mistaken for reception or approval.

**Evidencia (Evidence).** Product `5be4ff93` (two files, +33/−7); test adaptations `2f7e1d7f`, `51b89346`, `2140c64a`, with the same 36 `u1b`/`u1a` nodeids before and after and no original assertion removed. Orchestrator proportional selection: **95 passed in 419.98 s** over nine modules (`.cdad-execution/native-record-proportional-verification.txt`). Independent reviewer: **63 passed in 129.08 s, rc=0**, same 36 focal ids, PC-1..PC-9 met, no blocking findings. Inventory `python3 scripts/cdad-suite.py validate` **rc=0** (2208 nodeids, 260 modules). Bounded families closed at draft 1/2, audit 0/2, result 2/2; the two corrected defects were test-fixture defects (unavailable observation conflated with a successful `null`; an unreadable-file cleanup running after `tearDown`) and the product needed no additional correction round. Full suite **not run**: the proportional selection covers native/external configuration, observation, correlation, reference wording, capabilities and continuity edges; no full-suite green, live client recovery, deployment or publication is claimed.

**Technical debt detected.**
- Spec `deferred-hardening`, carried with its dispositions: no new runtime-config schema/version enforcement; no store discovery, live-runtime provisioning, exhaustive timeout testing or upstream capture attestation; no orchestrator redesign, installer change, broad test replacement or new epic.
- **F1 (accepted as deferred hardening):** syntactically valid JSON whose top-level document is not an object, or whose `runtimes` value is not an object, is treated as absent configuration on the native path. PC-7 deliberately selected invalid-JSON/non-object-*section* rejection without broader schema validation; this records the current behaviour, not that malformed structure is validated.
- **F2 (accepted as a disclosed compatibility limit):** native observation no longer adds the synthetic `runtime` key to the available section. No supported OpenCode regression observed; third-party observation modules relying on that key remain unverified.
- **N1 (accepted as cosmetic residue):** indentation drift in `docs/specs/008-002-suite-by-capability/suite-inventory.json`; JSON parses and integrity is rc=0.
- Two preexisting installer helper entries (`tests/install_backup_oracle.py`, `tests/install_harness.py`) are recorded with `VERIFY` contracts, low confidence and zero nodeids; they are inventory presence, **not** semantic accreditation.
- Limits: fixtures establish recording behaviour, not the authenticity of upstream native capture; no live runtime/schema compatibility claim; one cleanup role did not run automated received-dispatch intake, so no such validation is claimed for it.
- No deployment or publication was authorized or performed; the installed methodology and the user's runtime configuration were not modified by this work. Direct-to-disk agent delivery remains deferred at the owner's request.

**Next feature in queue.** None. Open items are owner acts, not cycle work: publication/deployment (never authorized here) and the deferred direct-to-disk agent delivery.

## 2026-11-19 — Feature: 020-001-versioned-layout-local-execution

**Cerrada.** Separa el estado metodológico versionado del registro de ejecución local: un clon reconoce el proyecto sin registros operacionales. Contrato `spec.md` y `plan.md` aprobados por <owner> el 2026-11-19.

**Producto.** Declaración en ruta fija `cdad/project-layout.json` (esquema 2: `schema_version`, `methodology_dir`, `operational_dir`; campos cerrados). Directorio operacional por defecto `.cdad-execution/`; proyecto nuevo con metodología `cdad/`, existentes conservan `docs/` o su ubicación registrada. Un único accesorio `cdad_layout.operational_dir()` alimenta paquete, resultado, continuidad, guard, dispatch, delegación, versión, activación, contract-links, path guard, canario y gate de CI. `.gitignore` incorpora la entrada anclada `/.cdad-execution/`.

**Migración.** Solo manual, documentada en `skills/cdad-cycle/references/layout-migration.md`. "No migrado" son tres señales fijas: `.cdad/project-layout.json`, declaración sin `operational_dir`, o `.cdad/` poblado (archivos o symlinks a cualquier profundidad; un subárbol vacío no cuenta); el CLI rechaza antes de cualquier escritura operacional y nombra la guía. Sin conversión automática, alias, selección por contenido ni replay histórico; paquetes, recibos y checkpoints previos quedan byte-idénticos. Traspaso del trabajo abierto: limpiar solo `execution` y `active_packet`, conservar feature/etapa/resultados/revisiones/aprobaciones y preparar con `--new-execution`; unidades suspendidas con procedimiento de selección documentado (no es prerequisito de migración). Puntero de cambio de versión en `project-start.md` y `orientation.md`; el verificador sigue detectando solo desacuerdo de marcadores.

**Evidencia.** Suite completa paralela (6 workers, temporales en `/var/tmp`): **2202 passed, 1 failed, 5 skipped**, canary delta 0, sobre `f6424903`. El único fallo es `test_006_001_t3_concurrency::test_pd6_two_concurrent_service_mode_dispatches_complete_without_cross_correlation`, timeout de 1.22 s bajo carga en un test de concurrencia preexistente que **pasa en aislamiento** (4.01 s); no es regresión de esta feature. Inventario vivo `python3 scripts/cdad-suite.py validate` rc=0. Nodeids 2206 → 2208: dos casos nuevos y 26 renombrados/invertidos por cambios deliberados de promesa. Dos rondas de revisión independiente (familia resultado 2/2); dos bloqueantes corregidos y verificados (gate de CI sin escritura previa; ramas de la guía de migración). Sin instalación, despliegue ni publicación.

**Deuda.** `deferred-hardening` del spec conservado: replay histórico, detección de ediciones de la misma versión, sincronización automática de upgrades concurrentes. El gate de CI mantiene el bypass de `--evidence-root` explícito y el fallback si el módulo de layout no se puede importar. Detalle: `docs/specs/020-001-versioned-layout-local-execution/{spec.md,review.md}` y `docs/adr/ADR-045-declaracion-versionada-fija-y-almacenamiento-operativo-local.md`.

## 2026-11-17 — Feature: 019-007-suite-selector-maintenance

**Cerrada; sin producto desplegable (cambio solo de tests).** Epic 019 (`epic-019-discovery-dialogue`), unidad mínima abierta por decisión del dueño ("Sí, ok A") para reparar el **instrumento de verificación** que bloqueaba el gate de cierre del epic, no el producto. Commit `b08d1ad8`, tres archivos de tests (+257/−22). Contrato `spec.md` sha256 `3ba4f69f…d14` (cuatro postcondiciones bajo dos promesas) y `plan.md` sha256 `d2e54daf…6c` (una tarea).

**Qué estaba mal y qué se cambió.** `find_deployed()` devolvía la **primera** coincidencia de `rglob(filename)`, pero `install.sh` despliega el mismo nombre de agente a `.claude/agents/` y a `.config/opencode/agents/` con bytes distintos (18275 y 18606 en la comprobación del diagnóstico); el orden de `rglob` no es contractual, así que el test podía comparar la variante equivocada — así fallaron las corridas de cierre 4 y 5. Ahora ambas copias del helper leen `.cdad-install-manifest.json`, retienen solo los destinos cuyo `source` es exactamente el origen staged, exigen **un** destino (o un prefijo de runtime declarado cuando el origen se despliega a varios) y verifican que el archivo exista; **no queda fallback por basename**. Cada llamador pasa su origen staged y el consumidor del path-guard en `tests/test_004_001_t6.py` fue adaptado. No se tocó instalador, agente, política ni producto.

**Verificación.** Test-writer: clase `TestT5StagingIsSourceOfTruth` **4 passed** (42.55 s) y tres módulos **32 passed** (299.28 s), rc 0. Sensibilidad: con el selector anterior (`rglob` y tomar el primero) los tests nuevos **fallan** (3 fallos: homónimos y selección no resuelta). Revisión independiente (familia resultado, ronda **1/2**): **sin hallazgos bloqueantes** y 6 tests focales **passed**; el revisor declaró sus abstenciones (no repitió las corridas largas, no reprodujo el mutante, no ejecutó intake automatizado). Gate del epic: **exit 0 — 2201 passed, 5 skipped, 0 failed en 5215.49 s (1:26:55)** sobre `56e667ee`, raíz del repositorio, `CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite-epic2`, sin trabajo concurrente (`.cdad/orchestration/epic-019/final-suite-epic-6/`). Los seis tests nuevos explican el salto 2195 → 2201 respecto de la suite de 019-004.

**Rondas y residuo.** Familia draft **1/2** y familia resultado **1/2**, ambas sin correcciones. **No se admitió residuo opcional y no hace falta unidad de acumulación** para esta unidad.

**Límites.** El fallo original dependía del orden de enumeración del sistema de archivos y no fue reproducido por el rol antes del cambio; el fixture sintético de homónimos ejercita la ambigüedad de forma directa. El mutante lo informó el test-writer y el revisor no lo reprodujo. La captura nativa de un despacho recibido sigue sin verificarse en este runtime (los roles declararon validación manual por ruta C en lugar de afirmar intake automatizado). **Un verde de suite y una revisión independiente no prueban la ausencia universal de regresiones.**

**Siguiente en la cola.** Ninguna feature: el epic 019 cierra a continuación (entry siguiente).

## 2026-11-17 — Epic: epic-019-discovery-dialogue (cerrado, 6/6)

**Cierre del epic declarado; desplegado en local dos veces con autorización del dueño; NO publicado** — publicar sigue reservado al dueño. El epic entregó **un solo interlocutor** en el ciclo normal sin fingir que el arquitecto conversó con el usuario, la **verificación elegida por la naturaleza de cada promesa**, instrucciones de despacho autocontenidas, el **layout por proyecto** con un único comando de intake, las **rondas de revisión acotadas** y la reparación del instrumento que bloqueaba su propio gate. Cierre: `docs/epics/epic-019-discovery-dialogue/closure.md`.

**Qué se entregó.** (a) **019-001**: diseño operativo del diálogo de discovery como **propuesta documental, no activación** — quién conversa, investiga, registra, desafía, redacta, evalúa readiness y aprueba, con mapa R1–R12, ejemplos B-01–B-26 y contrato D1–D5 / PC-1..PC-12 (`review-004` sin bloqueos). (b) **019-003**: método de verificación **por promesa** declarado antes de producir (`executable` / `contextual review` / `combined`, criterio de aceptación, evidencia esperada, límites), con chequeo de suficiencia en la revisión del borrador, ruteo en etapa 3 y **categorías de evidencia de cierre** en etapa 4. (c) **019-002**: activación coherente en instrucciones canónicas y consumidores reales — la consulta del arquitecto vuelve como `role-report`, el reposo se **diagnostica** en vez de recomendar abrir, y el ejercicio PC-7 quedó *supported within declared limits*. (d) **019-004**: directorio de metodología **por proyecto**, resuelto contra la raíz del repositorio del producto (nuevos en `cdad/`, existentes sin cambios; evidencia de ambigüedad como lista cerrada) y **un solo comando** (`cdad_packet.py intake --project-root … --received …`) que valida la Ruta A por igualdad completa del cuerpo canonical y la Ruta C por identificación + REQUEST/PACKET contra el render, con consumidores instalados alineados. (e) **019-005**: una ronda = evaluación + disposición + lote correctivo + verificación, con tres familias y allowance propia bajo un máximo por unidad; el agotamiento **nunca se convierte en éxito**; consumo recuperable sin ledger nuevo; **un solo** unit de acumulación no recursivo; despacho autocontenido (Promise E). (f) **019-007**: selector de la suite por `source` registrado en el manifiesto, sin fallback por nombre.

**Decisiones relevantes.** *Conversación, acuerdo y aprobación son hechos distintos*: el orquestador conduce el diálogo funcional, el arquitecto investiga y redacta, la revisión es independiente y la aprobación no se delega por conveniencia; el precio es un salto más cuando la duda es técnica. *El método de verificación lo decide la promesa, no la costumbre*: lo observable se verifica ejecutablemente, la fidelidad textual por revisión contextual independiente, y lo mixto conserva ambas familias sin sustituirse; el precio es un campo más por promesa y una casa normativa por regla. *La admisión valida el mensaje recibido, no los archivos publicados*: Ruta A compara bytes completos y Ruta C compara identificación + documentos; el precio declarado es que la captura nativa no se verifica y la paráfrasis arbitraria no se detecta. *El layout se resuelve por proyecto y por raíz del repositorio*: redirigir declaraciones desde la raíz del coordinador rompía portabilidad y evidencia de inicialización; el precio es que un fresh-role journey sobre la copia desplegada quedó como observación acotada. *Un techo de rondas distingue un bloqueador real del perfeccionismo* (formulación del dueño): al techo el orquestador deja de corregir y **dispone** cada hallazgo con origen, promesa afectada, evidencia, consecuencia y autoridad; "presupuesto agotado" no es evidencia para descartar un bloqueador. *Dueño canónico único por objeto, consumers con puntero y acción de frontera*: un puntero no basta cuando los inputs reales del receptor no hacen recuperable la acción.

**Verificación y límites.** Gate del epic: **exit 0 — 2201 passed, 5 skipped, 0 failed en 5215.49 s** sobre `56e667ee`, raíz del repositorio, sin trabajo concurrente (`.cdad/orchestration/epic-019/final-suite-epic-6/`). Es la **única corrida completa verde** del cierre; las cuatro anteriores se conservan con su diagnóstico y **no se presentan como regresiones del producto**: `final-suite-epic-2` (8 fallos por base temporal dentro de `/home/<user>` y directorio de trabajo fuera del root), `final-suite-epic-3` (1 fallo por la ventana sensible a carga de PD-11), `final-suite-epic-4` y `-5` (el selector ambiguo de `find_deployed()`, corregido por 019-007). **No existe una suite E2E cross-feature separada**: la superficie compartida es el paquete/intake y la ejercitan la suite completa (tests de intake y de paquete de 019-004) y la trayectoria registrada de 019-005. Un verde de suite no prueba la ausencia universal de regresiones, y la suite no ejercita conducta de agentes reales.

**Deuda detectada.** **(1)** **No se admitió ninguna unidad de acumulación**: los hallazgos de la ronda 5 de 019-005 fueron **suplidos** por adjudicación 002 (evidencia `receiver-completed-trace.json`, `identical-retry-clean.log`, `descriptor-review-005.json`), no aceptados como residuo, y 019-007 cerró sin hallazgos; **no se abre ni se promete** unidad de acumulación. **(2)** Enforcement automático de las rondas y parseo de notas en texto libre: diferidos por diseño instruccional. **(3)** Resolución de ítems acumulados opcionales: fuera del compromiso de la unidad. **(4)** La ventana temporal de PD-11 en `test_006_001_t2_wait_recovery.py` sigue siendo **sensible a la carga** y exige una decisión de diseño, no un retoque (`docs/suite-maintenance.md` §"Inestabilidades conocidas"). **(5)** Captura nativa no verificada y paráfrasis arbitraria no detectable: límites declarados, no huecos silenciosos. **(6)** `deferred-hardening` de las seis specs, conservados con su disposición en cada `closure.md` y en el cierre del epic; ninguno aplaza postcondición comprometida. **(7)** **Publicación no realizada**: acto reservado al dueño.

**Next feature in queue.** Ninguna: el epic cerró con seis unidades. Quedan actos del dueño, no del ciclo: **publicar**, decidir si se abre la unidad de acumulación (no admitida aquí), y resolver la ventana de PD-11 o su presupuesto. Próximo epic: por decisión del dueño.

## 2026-11-16 — Feature: 019-002-effective-discovery-instructions

**Implementación y revisión independientes aceptadas; cierre formal NO registrado.** Epic 019 (`epic-019-discovery-dialogue`), orden **3/3**, la última. Producto: activación del diseño de discovery aprobado en instrucciones canónicas y consumidores efectivos, más la entrega de la consulta y el reposo. Aceptada bajo la HITL delegada del epic; **el cierre de feature, la suite completa y el mantenimiento de README siguen pendientes**, y el epic **sigue abierto**.

**Reconstrucción.** Baseline elegido por el dueño: `bc922c04` (producto y tests); restauración en `e2e67620` y `49b3feec`, conservando el bundle histórico de Git y los tests retirados. Sobre esa base la reconstrucción fue mínima y con RED/GREEN independientes: PC-4 en `dbb15fbd`/`cbd7828a` (17 tests en verde) y PC-5 en `62224ee7`/`02ff945a` (105 tests de regresión de `status`/`open-unit`/idle-history). La producción semántica `d415cc1b`, con las correcciones `5bb788dc` y `54b40d76`, regeneró los agentes de ambos runtimes.

**Revisión.** Tres rondas contextuales independientes: 001 (3 bloqueantes), 002 (1) y 003 (**sin bloqueantes nuevos en su alcance**). El ejercicio de uso real de PC-7 **completó su turno 4** (exit 0, transporte) en un proyecto descartable —no es una sandbox— con los hashes candidatos congelados antes de ejecutar; la evaluación independiente (`recovery-exercise-review.md`) lo declara **supported within declared limits**: respuesta parcial, default no aceptado, corrección autorizada que gobierna, incertidumbre que impide readiness, consulta previa al borrador, borrador no aprobado y revisión independiente. **No** acredita PC-4/PC-5, el cierre ni el cumplimiento universal de agentes. Los intentos fallidos se conservan como tales: la consulta que cargó una ruta como identificador de skill y el paquete de 6083 bytes frente a 6084 canónicos, rechazado antes de redactar.

**Decisiones relevantes.** *La consulta vuelve porque la tabla canónica lo admite, no porque un adaptador lo permita*: `role-report` para architect/brainstorm se resuelve en `_allowed_kinds` de `skills/cdad-cycle/scripts/cdad_result.py`, y las rutas nativa y OpenCode derivan de esa tabla; precio, reemplazar la expectativa obsoleta de rechazo en `tests/test_006_005_u7_scribe_role_report.py`; beneficio, una sola casa y ninguna cardinalidad global de partes inventada. *La prohibición del orquestador es autoría de producto y tests*: puede investigar, leer código y ejecutar el producto, y una corrección formal trivial vive solo en una presentación corregida separada y atribuida, mientras `_apply_copy` conserva el destino idéntico y rechaza la divergencia (`cdad_result.py:971–984`), sin tocar el original, su recibo ni la copia canon del diario. *El reposo no es un modelo de estado nuevo*: `status` aplica la misma comprobación de coherencia que `open-unit` antes de recomendar abrir, convierte `done`/`null` en diagnóstico y sigue read-only. *La verificación retiene la estrategia de 019-003* (método por promesa): el registro rígido de diálogo y las cuotas de escenarios de los PC-4/PC-11 anteriores quedan **superseded**, y sus observaciones fallidas o incompletas siguen siendo evidencia histórica, no logros.

**Verificación y límites.** Solo resta la **suite completa de `tests/`** (se corre contra `tests/`; se excluye `examples/idea_log/tests/test_idea_log.py`, que exige entorno Odoo). Evidencia ejecutable registrada: 17 tests (`cbd7828a`) y 105 (`02ff945a`). **F011 / `install.sh --check` sigue rojo por drift de instalación** (instalado ≠ candidato): excluido del alcance aceptado y **no verde**. Sin despliegue ni publicación.

**Deuda detectada.** **(1)** Suite completa pendiente y obligatoria por defecto en el cierre de epic. **(2)** Cuatro regresiones **preexistentes** de README reproducidas en el candidato (`4 failed, 3 passed` sobre `tests/test_005_006_t4_readme.py` y `tests/test_005_006_t6_owner_reviewfix.py`; log en `.cdad/orchestration/epic-019/recovery-readme-baseline.log`); disposición: asignación separada y acotada a `README.md` tras el snapshot de suite, con `2de6e72b` como evidencia y no como instrucción de replay. **(3)** F011 sin causa aislada. **(4)** Defecto **procedimental** visible: el registro de review-fix-013 se lanzó en segundo plano y falló con `active_packet mismatch: id`; no se fabricó recibo, el informe original se conservó (`recovery-handoff-fix.md`) y la revisión cerró el hallazgo sobre el diff real de `54b40d76`. **(5)** En el proyecto descartable, `projectbrief.md` quedó desactualizado frente a decisiones ya resueltas —hallazgo **opcional**, solo importa si ese proyecto se continúa. **(6)** `deferred-hardening` del spec con su disposición: *cumplimiento universal y cobertura exhaustiva de escenarios* —fuera de la promesa acotada—; *enforcement semántico o de aprobación automático* —sin necesidad demostrada—; *diagnóstico `--check` de la instalación y despliegue* —trabajo operativo separado, no prometido acá—; *limpieza documental y regresión no relacionadas* —fuera del delta—. Ninguna de las cuatro aplaza una postcondición comprometida.

**Siguiente en la cola.** No hay otra feature abierta: resta el **cierre de `019-002`** (suite completa de `tests/`, inventario vivo, Memory Bank) y el **cierre del epic 019**, condicionado a esa suite, al mantenimiento acotado de README y al registro formal. Publicación y despliegue siguen reservados al dueño.

## 2026-11-17 — Feature: 019-004-project-layout-and-dispatch-intake

Cerrada con suite completa (**2195 passed, 5 skipped, 0 failed**, 5063 s, sobre `64ff624d`; evidencia `.cdad/orchestration/epic-019/final-suite-019-004/`). Cierre: `docs/specs/019-004-project-layout-and-dispatch-intake/closure.md`. Commits: `c99b57b4` (cierre), `847e3c9d` (T4 review-fix), `3a9d3b30` (T4 e2e), `71e3d694`/`aad01db5` (T4), `59a1341e`..`4103eed7` (T3), `a3ca8c0a`/`9afb0cd1`/`86f70fe1` (T2 review-fix), `348a1768`/`22b75b87` (T1-T2), `593a213c` (ambigüedad enmendada), `e61f9a24` (enmienda 001).

Decisiones relevantes:
- Layout por proyecto: los proyectos existentes conservan su directorio de metodología registrado; los nuevos usan `cdad/` por defecto. La raíz del repositorio del producto es la única fuente de resolución (metadata per-project resuelta respecto al root); los agentes no redirigen declaraciones ni heredan contexto del coordinador.
- Una sola entrada al proceso: `cdad_packet.py intake --project-root <product-root> --received <file|->` valida un dispatch recibido (Ruta A: igualdad completa del cuerpo canonical; Ruta C: identificación + REQUEST/PACKET contra el render canonical, exige contexto de ejecución v2).
- La evidencia de ambigüedad del layout se convirtió en lista cerrada (enmienda 001 §4.2): registered locator gana; cualquiera de los dos marcadores legacy exactos selecciona `docs/`; evidencia insuficiente es ambigua; documentación ordinaria no es marcador; metadata inválida se rechaza sin fallback ni escrituras; directorios nombrados vacíos no son evidencia. Dos rondas de revisión independiente detectaron defectos reales (clasificación solo padre, selección silenciosa de `docs/`, evidencia de directorio vacío, claves candidatas demasiado amplias), todos corregidos con RED primero.
- Los consumers instalados usan el layout sin redescubrir: instructions alineadas en `sources/roles/architect.md`, `bootstrap.md`, `handoff-prompts.md`, `sub-agent-strategies.md`, `project-start.md` y `SKILL.md`, con 20 agentes generados rebuild por el generador; test e2e sobre HOME aislado deja proyecto y HOME real intactos.
- Decisiones refinadas sin cambiar promesa: root placement no soportado; stores de continuidad/guard operativos (no evidencia de inicialización); candidato = cualquier JSON con `packet_id` o `execution_id` en cualquier forma de entrega.

Deuda técnica detectada:
- Desplegado localmente el 2026-11-17 con autorización del dueño (backup `/home/<user>/<workspace>/archive/cdad-deploy-019-004-20261117-094730`; `install.sh` 11 agentes, verificación PASS; `--check` PASS, 379 grupos; 22 registros de modelo sin cambios; CLI instalado responde `layout` e `intake --help`). El despliegue es independiente del cierre, que se apoya en la evidencia de HOME aislado.
- Journey fresh-role post-reubicación no demostrado (depende de observación acotada a solicitud del dueño); el procedimiento se verificó mecánicamente contra el manifiesto para los tres prefijos de runtime.
- Procedencia histórica Route C ausente: no se recuperó representación recibida legítima; la gramática se ejercita con wrappers sintéticos.
- Captura nativa no verificada: el comando valida la representación suministrada y no prueba su origen; las instrucciones exigen el procedimiento manual y prohíben afirmar validación automatizada sin captura.
- Paráfrasis arbitraria no detectable: líneas verbatim de 24+ caracteres, headings y delimitadores se rechazan; un fragmento reformulado no se afirma detectado (límite declarado, no hueco silencioso).
- Drift de instalación F011: resuelto en el despliegue del 2026-11-17 (`--check` PASS); el histórico queda documentado.
- Reconciliación del índice ADR del draft review queda opcional y fuera de scope.
- Límites del spec 019-004: ninguno pospone PC-01..PC-16; los límites anteriores quedan registrados.

Próxima feature en cola: 019-005-bounded-review-cycles (implementada, adjudicada y desplegada; cierre formal pendiente de la suite de cierre del epic; ver entry siguiente). El epic 019 sigue abierto para su cierre formal.

## 2026-11-17 — Feature: 019-005-bounded-review-cycles

Implementación T1 en `51f71359` (regla canónica, consumers e intake CLI resolution); enmienda 001 de despacho autocontenido en `7ea1f818`/`8e822067`/`3ed4e78d`; trayectoria y adjudicación en `2848e73a`..`9608f8b4`. Spec aprobada con enmienda 001: `docs/specs/019-005-bounded-review-cycles/spec.md` (sha256 `8caa1e1acb49c6603721b4fbef76935f01eac3bdb2070ba2984b4a8207ff9203`). Adjudicación 002: `docs/specs/019-005-bounded-review-cycles/evidence/adjudication-002.md`. `closure.md` no registrado todavía: se materializa después de la suite de cierre del epic. Despliegue: `docs/specs/019-005-bounded-review-cycles/deployment.md`. Commits de evidencia: `e2401a1a` (adjudicación unmet-promise con techo finito), `0aa85991` (round 3 bloqueado), `b5e11183` (round 4), `3aed3d38`/`9608f8b4` (calificación round 5), `8420fe64`/`7bb42947` (retry idéntico), `0a4c820e` (receiver sobre trace completo), `e87c37ff`/`da647db8`/`e097a02e` (promise E), `2848e73a`/`4c829e7c`/`df884650` (trajectory, audit, late item, recursión), `96149957` (despliegue).

Decisiones relevantes:
- Una ronda, tres familias: una ronda = evaluación + disposición + un lote correctivo (si hace falta) + verificación aplicable. Familias: Draft (spec+plan comparten allowance), Audit (AUDIT/POST-AUDIT), Result (review independiente + checks ejecutables). La evaluación sustantiva inicial consume la ronda 1; la entrega de transporte no. Un check de cierre que continúa el loop abre y consume la siguiente ronda.
- Allowances separadas bajo un máximo por unidad: máximo propuesto 3 rondas por familia, aprobado con la spec; cada familia recibe su propia allowance de 3; las rondas no usadas no se transfieren. Consumo pertenece a unidad+familia, no a packet/execution/etiqueta de etapa/digest. Re-despacho, suspensión/reanudación, digests cambiados, substages renombrados, retries idénticos y reemplazo de execution conservan el historial. Una revisión del máximo o extensión autorizada conserva el ordinal consumido (no reinicia en ronda 1). Replanificación preserva identidad predecesora y obligaciones pendientes.
- Agotamiento: el orquestador detiene correcciones ordinarias y dispone cada hallazgo restante con origen, promesa afectada, artefacto/versión, evidencia, consecuencia/exposición, clasificación con motivo, criterio de resolución/destino/responsable, decisor y autoridad. Resultados permitidos: dismissal soportado; residuo opcional aceptado (las promesas actuales siguen establecidas, consecuencia entendida y aceptable al dueño competente); bloqueado/replan (promesa comprometida incumplida, verificación requerida faltante, impacto desconocido o deuda inaceptable). "Presupuesto agotado" no es evidencia para descartar un bloqueador. Continuación post-agotamiento solo por adjudicación registrada de promesa incumplida con techo finito y ordinal arrastrado; cambio de alcance/promesa sigue el procedimiento existente de cambio de contrato y aprobación.
- Nota fija en registros existentes (`stage_history`/`register-transition --note`): `review-round unit=<id>; family=<draft|audit|result>; round=<n>/<ceiling>; event=<assessment|correction|verification|adjudication>; outcome=<brief outcome>; evidence=<recoverable references>; next=<action or stop>; authority=<actor and authority reference>`. Son etiquetas en prosa dentro de la nota existente, no campos JSON ni argumentos CLI nuevos. Un reintento idéntico es el mismo evento; una transición repetida puede conservar su nota por idempotencia; la evidencia sustantiva posterior se registra con su evento legítimo posterior.
- Un solo unit de acumulación no recursivo: cuando hay residuo opcional aceptado en un epic, va en un unit ordinario de acumulación, encolado después de los otros units y antes de integración/cierre del epic, representado en el plan y registros normales (no nueva fase). Cada ítem conserva origen (unit/familia/ronda/hallazgo), consecuencia aceptada y autoridad de disposición, criterio de resolución y responsable. Consolidar duplicados preserva orígenes. Antes de abrirlo: aprobar membresía acotada y contrato, y declarar su propio máximo justificado por el architect. Nuevos ítems post-aprobación requieren enmienda explícita. El unit sigue verificación y aprobaciones normales; no puede crear otro unit de acumulación. Sin epic, el residuo va a `debt.md` metodológico (no crea epic). Si no hay residuo admitido, se registra ese resultado en vez de abrir un unit vacío.
- Despacho autocontenido (enmienda 001): el despacho nombra todo ejecutable externo que la unidad requiere, con línea de localizador explícita, junto con la raíz del producto; el rol usa la ruta nombrada y no la resuelve desde metadatos de instalación. Toda lectura/escritura requerida queda dentro de los scopes declarados; si un recurso requerido cae fuera, el resultado correcto es reportar el hueco, nunca buscar, leer fuera de scope ni improvisar sustituto. El despacho no depende de instrucciones que un runtime carga automáticamente desde un directorio. Cuando la sesión del rol corre en directorio distinto al del orquestador, el despacho declara el contexto no disponible. Las instrucciones empaquetadas declaran la misma regla en ambas fronteras (remitente incluye localizador y scope; receptor reporta recurso faltante y se detiene). Casos observados: un receptor se detuvo por un localizador faltante (gap reportado, sin lectura alternativa); la misma entrega recibida dos veces dejó el recibo sin cambios (digest `029cd543…eb6ae`, `received_at` `2026-11-17T14:25:52.003216Z` idénticos antes y después, sin nueva registración).
- Dueño canónico único: `skills/cdad-cycle/references/bounded-review-cycles.md` posee la definición general; los consumers aportan solo la acción operativa en su frontera y apuntan al dueño (Stage 2/3/4, re-entry, epic skill/plantillas, architect/orchestrator sources, bloques de packet de roles y handoffs legacy, guía liviana del producto, agentes generados vía generador). Un puntero no basta cuando los inputs reales del receptor no hacen recuperable la acción.
- Cada nueva spec de unidad declara su máximo, justificación concreta de dificultad/riesgo, allowances independientes por familia y estado de adopción. Los handoffs preservan consumo actual, evidencia y próxima autorización; los roles no autorizan rondas extra por cuenta propia.

Deuda técnica detectada:
- deferred-hardening del spec 019-005 (conservado con su disposición, sin posponer PC-1..PC-10):
  - Enforcement automático y proyecciones de estado: diferido por diseño instruccional; promover solo tras fallas procedurales observadas.
  - Parseo de notas en texto libre y reparación de contadores: diferido para evitar segundo mecanismo de estado y falsa confianza por parseo de prosa.
  - Normalización retrospectiva de units cerrados: diferido; innecesario para operación prospectiva y riesgo de reescribir historia.
  - Medición de cumplimiento cross-model a gran escala: diferido; la feature promete una aplicación observada acotada, no benchmark universal.
  - Resolución de ítems acumulados opcionales: fuera del compromiso de esta feature; su contrato acotado posterior determina implementación y verificación.
- Imperfecciones restantes de la adjudicación: documentales, pertenecen a la preocupación de acumulación del epic, no a un bloqueador. El round 5 fue calificado como bloqueador evidenciario y quedó suplido por `evidence/sessions/receiver-completed-trace.json` e `evidence/identical-retry-clean.log` + `evidence/descriptor-review-005.json`; no se abrió ronda adicional.
- Límites de la verificación: una traza acotada no prueba cumplimiento universal de agentes; el escenario es declarado, no comportamiento del producto; no ejercita el CLI; no reemplaza la revisión contextual independiente. El receptor sobre el trace completo no pudo determinar el contenido de autorización más allá de 4/4 (consecuencia esperada del límite de scope).
- Suite completa de la feature no realizada (recomendada al cerrar feature); la del epic es obligatoria por defecto y está en curso.
- Cierre formal de 019-005 no registrado todavía (`closure.md` y transición correspondiente se materializan después de la suite de cierre del epic).
- Desplegado localmente el 2026-11-17 con autorización del dueño (backup `/home/<user>/<workspace>/archive/cdad-deploy-019-005-20261117-120956`; dry run sin conflictos; `install.sh` 11 agentes, verificación PASS; `--check` PASS, 410 grupos; 22 registros de modelo sin cambios; árbol instalado contiene `bounded-review-cycles.md` y la sección de despacho autocontenido en `handoff-prompts.md`). Publicación no realizada.

Próxima feature en cola: ninguna nueva — 019-005 es la última feature del plan del epic 019 (5/5). Lo que sigue es el cierre formal del epic 019 con suite completa por el gate atribuible (019-002 aún pendiente de cierre formal y de la suite completa de `tests/`, cuatro regresiones preexistentes de README). El epic permanece abierto hasta que su cierre se registre; una corrida completa de la suite (cierre del epic) está en curso.

ADR: no se sugiere ADR independiente; los patrones arquitectónicos quedan registrados en `docs/systemPatterns.md`.

## 2026-11-15 — Feature: 019-003-contract-verification-strategy

**Closed and locally deployed; not published.** Epic 019, order **2/3** (inserted before
`019-002` by the owner-approved amendment). The product is *canonical instruction*: what a
promise's verification is, where each rule lives, how production is routed, and how closure
evidence is categorised.

**What was delivered — one method per promise, one canonical home per object.**
`stage-2-specification.md` §"Verification strategy per promise" (PC-1: property, numbered
postconditions, method — `executable` / `contextual review` / `combined` —, acceptance criterion,
expected evidence, limits; no new schema, prose or promise-table cells) plus its sufficiency
check in the draft review (PC-2: an insufficient commitment returns before approval, and a
registered exemption is not an executed review nor a claim of sufficiency); the spec template's
per-promise row; `stage-3-tdd.md` §"Routing by verification method" (PC-3: pending executable
behaviour → independent test-writer then GREEN; semantic-only → production then contextual
review, no manufactured RED; mixed → both, neither substituting) and "acceptance is fixed before
production" (PC-4); `stage-4-review.md` §"Closure evidence categories" (PC-5: supported within
declared limits / failed / missing / contradictory / unable to verify, and a declared limitation
never upgrades a category) plus §"Semantic-only and mixed promises at review". Conditioned
consumers: `re-entry`, `handoff-prompts`, `state-detection`, `anti-patterns` (AP-5),
`documentary-contracts`, `cdad-cycle/SKILL.md` (gates and diagram), `cdad-spec-and-test/SKILL.md`
(lightweight path), `sources/roles/{architect,implementer,orchestrator,reviewer,test-writer}.md`,
and the generated agents of both runtimes (12 staging files per runtime).

**Relevant decisions.** *A method chosen by what the promise is, declared before production*:
observable behaviour is verified executably, textual/configuration fidelity by contextual
independent review, and a mixed commitment keeps both families; the trades are an extra field in
every spec and the need to keep method and routing in one home each. *Citing, never restating*:
each rule has exactly one owning file and every consumer points at it, so the cost is more
pointers and the benefit is that a fix lands once — the eight review rounds of this feature were
mostly pointer and conditionality defects, not doctrine defects. *Invariants stop being an
automatic property-test demand*: property tests run only for invariants the approved contract
selects as executable; invariants kept as reviewable restrictions go to Stage 4, and a selected
property campaign that proves infeasible returns to contract review instead of being waived
silently (the exclusion wording that review-007 and review-008 rejected). *A limit never becomes
a success*: the closure categories are exclusive and byte equality is explicitly not semantic
fidelity, favourable review is not a runtime observation, and observed success is not unexamined
behaviour. *This supersedes the 019-001 framing only in generality*: "the test is the review" was
an owner decision for documentary units; 019-003 turns it into the general per-promise rule
without touching 019-001's evidence.

**Verification and its limits.** Nine independent review rounds, eight fix rounds;
`review-009`: **no blockers**, PC-1..PC-6 satisfied on the surfaces examined, both review-008
findings addressed. Test audit (AUDIT-003): all examined verifiers kept, **no test added** —
existing controls are adjacent protection and none accredits semantic sufficiency per se.
Executed selection: `pytest -q tests/test_cdad_generate.py tests/test_010_001_documentary_contracts.py
tests/test_role_packet_render.py` → **38 passed, rc=0** on `c8fff61b`; inventory
`scripts/cdad-suite.py validate` → `status: ok` (2068 nodeids, 248 modules, 31 map entries);
distribution: the reviewer's **own** comparison against the recorded isolated install, **69
comparisons, zero differences**. **Full suite not performed** (feature closure: recommended, not
mandatory; motive: bounded instruction change with the affected files covered by the three
files above; selection and limits as stated). Abstentions to keep visible: the reviewer did **not**
accredit the 38 as its own green run (its rerun ended on timeout, 143) — the 38 rest on the
recorded run, not on a reproduced one; byte equality and contextual review establish the
instructions, never universal agent compliance.

**Local deployment — actual state.** Publication and deployment sit outside the epic's delegated
mandate; the owner **expressly authorised local deployment** and it was performed on 2026-11-15
(15:04–15:07) from the tree at `1dc2e382`. `make staging` then `install.sh` (`Verify: PASS — 11
cdad agents present after install`); **44 initial installer conflicts were subsequently resolved with the owner’s explicit instruction** rather than overwritten —
the user-owned `model:` overlays and locally modified skill copies (e.g. opencode `cdad-reviewer`
keeps `openai/gpt-6.1-terra#medium`). At draft time the 17 changed `skills/…` files compared
byte-identical in the installed tree and both runtimes' `cdad-*` agents carry the new obligations.
`install.sh --check` **still exits 1** (15:07 run: skills-group drift on the symlinked runtime
paths and the `.agents` tree; agent drift/missing gone). **The check is not green and is not
claimed green**; its exact cause was not isolated. Logs:
`.cdad/orchestration/epic-019/local-deploy-*.log`.

**Technical debt detected.** **(1)** `install.sh --check` rc=1 after deployment: not green, cause
unresolved, and the installer's "preserved for explicit resolution" conflicts need explicit
re-registration of digests. **(2)** Full suite not run at feature closure (motive, selection and
limits above); the epic closure remains obliged to it by default. **(3)** The 38-test run has a
synthesised `tests.log`, not a pasted pytest session, and the reviewer's independent rerun timed
out — no reproduced green exists for this feature. **(4)** `systemPatterns.md` index note is
stale: it excludes ADR-012/016/025–030 as `Proposed`, but ADR-037/038/039 are also `Proposed` and
absent from the table (review-009's optional FYI; **no material defect** for 019-003 — the note,
not the table, needs updating). **(5)** 019-001 debt cleared by this feature: the draft-review
exemption now exists in `stage-2-specification.md` and in the 2→3 gate; still carried by 019-002:
the readiness events-table nit and PC-11's real-agent observation. **(6)** `deferred-hardening`
of the spec, with its disposition: *universal workflow or agent-compliance benchmark* — not
promised, observation only where explicitly committed; *automated semantic oracle or new
mechanical enforcement* — unjustified by the examined need, reconsider only on concrete
deficiencies; *unrelated consumer cleanup and exhaustive regression* — outside this bounded
change, relevant distribution protection and the existing test-evidence policy retained. No
deferral postpones PC-1..PC-6.

**Next feature in queue.** `019-002-effective-discovery-instructions` (order **3/3**; suspended,
to be resumed — it depends on 019-001 and 019-003, both now closed): coherent activation of the
019-001 design in canonical instructions and effective consumers, distribution verification,
observed five-case run of PC-11, and the permanent idle/done and orientation-view correction.
Publishing remains reserved to the owner.

## 2026-11-15 — Feature: 019-001-discovery-dialogue-contract

**Cerrada; no publicada ni desplegada.** Epic 019 (`epic-019-discovery-dialogue`), orden 1/2.
Unidad **puramente documental**: entrega un diseño operativo revisado, **no** una activación.
Ningún rol, paquete, script ni skill instalada cambia hasta `019-002`.

**Qué se entregó.** `docs/specs/019-001-discovery-dialogue-contract/operating-design/` —la
propuesta documental— con `roles-and-dialogue`, `handoff-fidelity`, `readiness-and-approval`,
`lightweight-paths`, `activation-map` (R1–R12), `activation-handoff-019-002`,
`acceptance-protocol-019-002`, `examples` (B-01–B-26) y `verification`, más su `README`.
Contrato aprobado `spec.md` (sha256 `1e50141c…4853`) con D1–D5 y PC-1..PC-12; la checklist
protegida se derivó del contrato **antes** de producir el producto
(`review-checklist.md`, sha256 `41161a34…a83f`). Aceptación: `acceptance-record.md`,
bajo la delegación del epic (`docs/epics/epic-019-discovery-dialogue/execution.md:8-14`),
dentro del epic.

**Verificación y sus límites.** Por decisión directa del dueño —no delegada—, en una unidad
puramente documental **la revisión semántica independiente ES la verificación**: sin
RED/GREEN y sin participación del test-writer (`execution.md` §"Owner decision — verification
of purely documentary products", 2026-11-15). Cuatro rondas independientes: `review-001`
(cuatro bloqueos), `review-002` (dos), `review-003` (dos) y `review-004` (**sin bloqueos**;
PC-1..PC-12 satisfechos como propuestas documentales) sobre `08e67baa`. Selección ejecutada,
declarada como tal: `pytest tests/test_010_001… test_010_002… test_010_003…` → **48 passed**
(controles documentales **adyacentes**, no oráculos de 019), y
`python3 scripts/cdad-suite.py validate` → **rc=0** una vez registrado el módulo de 018-001
(`86e64a29`); antes de ese registro el mismo comando daba **rc=1** con 1 módulo y 6 nodeids
sin inventariar (`inventory-delta-018.md`). **Suite completa no realizada**: unidad documental,
y la política la reserva para cierre de feature/epic. **PC-11 es protocolo, no observación**:
el recorrido real de agentes lo debe 019-002.

**Decisiones relevantes.** *Una casa canónica por regla y cero activación*: el diseño distingue
propietarios (fuentes de rol), secuencia (referencias del ciclo) y entrega ejecutable, y mapea
cada regla a dueño y consumidores (R1–R12) en lugar de presentarse como permiso nuevo; el precio
es que 019-002 hereda correcciones ejecutables y nadie puede leer el documento como conducta ya
cambiada. *Interlocución mediada con consulta técnica acotada*: el orquestador conduce el diálogo
funcional, el arquitecto investiga, desafía y redacta, y la consulta vuelve atribuida; el precio
es un salto adicional cuando la duda es técnica. *Readiness explícita en vez de inferida*: se
enumeran las señales (respuesta parcial, silencio, default propuesto, elección de comportamiento
pendiente, incertidumbre `VERIFY`) y se mantienen separadas readiness, dictamen de revisión,
revisión y aprobación; el precio es más ceremonia en trabajo chico, mitigado por las rutas
ligeras de D4. *Brainstorm preservado con su incompatibilidad declarada*: se conserva el camino
nombrado en vez de inventar un reemplazo, al costo de que 019-002 reconcilie entrega y
regresiones. *Lo documental se verifica por juicio semántico*: admitir que un verde estructural
no acredita fidelidad a las fuentes evita leer un control como corrección documental; el precio
es que la garantía es de fidelidad y consistencia, nunca de despliegue ni de cumplimiento
observado.

**Deuda técnica detectada.** **(1)** Nit de `review-004`: la tabla de eventos de
`readiness-and-approval.md:35-45` presenta E4/E5 como universales aunque la ruta exenta los
omite; remedio propuesto: marcarlos «salvo exención registrada» o introducir la tabla como la
ruta revisada. **(2)** El texto canónico
`skills/cdad-cycle/references/stage-2-specification.md:47-50` omite la exención de revisión del
borrador que sí admite `:71-74`; reconciliar en 019-002. **(3)** ADR-040 faltaba en el índice de
decisiones de `docs/systemPatterns.md`: la fila se agrega en el borrador de systemPatterns, con
su estado verificado en el encabezado del propio ADR (`Accepted`, 2026-10-31). **(4)** Defecto
del orquestador, registrado en `acceptance-record.md` §"Honest procedural notes": la
construcción del producto precedió a la aceptación de D1–D5, que el spec exige como
autorización, y la aceptación se registró recién después de la revisión. **(5)** La primera
ronda de arreglo introdujo una regla no pedida de delegación a nivel de epic; la revisión
independiente la rechazó por exceder el alcance aprobado y fue retirada (`review-002` hallazgo 1;
retiro en `b0b7c8d9`). **(6)** El arreglo permanente de la transición idle/done y la coherencia
de la vista de estado quedaron **fuera** de esta unidad y asignados a 019-002 (PC-9). **(7)**
Suite completa de cierre no realizada (motivo, selección y límites arriba). **(8)**
`deferred-hardening` del spec, conservados con su disposición en el `closure.md` que materialice
el orquestador: certificación de conducta cross-runtime exhaustiva; benchmarks estadísticos de
latencia o costo de contexto; prevención en runtime de toda lectura fuera de alcance o escritura
transitoria; limpieza de instrucciones no relacionadas y rediseño más amplio del flujo. Ninguno
aplaza PC-1..PC-12, y el ejercicio observado y las correcciones ejecutables de 019-002 son
obligaciones de entrega separadas, no hardening diferido.

**Next feature in queue.** `019-002-effective-discovery-instructions` (orden 2/2, depende de
019-001 aceptada): activación coherente del diseño en las instrucciones canónicas y sus
consumidores efectivos, verificación de distribución, recorrido real con evidencia observada de
los cinco casos de PC-11, y la corrección permanente de idle/done y de la vista de estado.
Publicar y desplegar siguen fuera del mandato delegado.

## 2026-11-15 — Epic 019 opened: discovery dialogue

Opened `epic-019-discovery-dialogue` at <owner>'s request. Target: the normal CDAD
cycle, with the orchestrator conducting functional dialogue, targeted architect
research and drafting, and preserved independent review and owner approval.
The draft plan proposes two units: an operating design, then coherent instruction
activation with observed agent acceptance. Comprehensible, effective agent
instructions are a central acceptance concern, not a wording-only cleanup.

Update 2026-11-15: **plan approved by <owner>**, explicitly covering both the normal
and lightweight workflows. No feature opened, no approval
delegation inherited, no product instructions changed, no publication or deployment.
See `docs/epics/epic-019-discovery-dialogue/plan.md` for scope and open decisions.

---

## 2026-11-08 — Epic: epic-017-suite-performance (cerrado, 1/1)

**Cierre del epic declarado; NO publicado ni desplegado.** El epic tuvo **una sola unidad**
(`017-001-suite-performance`, cerrada el 2026-11-08 sobre `bf0e7483`), así que no hubo integración *entre*
features: lo que exigió integración real fue el encuentro del runner nuevo con los 2059 tests escritos sin
saber de él. La aceptación la ejerció el orquestador por **HITL delegada** del dueño, registrada en
`docs/.cdad-state.json`; la decisión es del dueño por delegación expresa.

**Qué se entregó.** (a) `close` instrumentado de forma fija y aditiva: `pytest.xml` y `profile.json` con
fases por test, operaciones y diagnóstico de integridad, sin cambiar selección, `rc`, skips ni canarios
(comparación AST en `review-T6-005`). (b) Base reproducible sobre `7426438b`: **4994.27 s**, 2029 passed +
5 skipped, preparación medida **186.2 s (3.73 %)** y el **96.27 % restante publicado como desconocido**.
(c) Atribución y conciliación reproducibles (`reconcile`, `entry-check`) y auditoría de las **76**
invocaciones de `install.sh`: **0 de 76** son preparación pura compartible (47 acción bajo prueba, 29
mixtas), de modo que la optimización serial de preparación quedó **sin costo reducible demostrado**. (d)
Lote paralelo como **subcomando separado** (`parallel`), partición **por archivo**, workers configurables
(default 2, tope `nproc-1`), con veredicto *fail-closed*.

**Medición de cierre.** Corrida final `--all` sobre `bf0e7483`, misma revisión y árbol limpio en ambas
pasadas: **serial 4459 s** vs **paralela 2593.15 s con 2 workers = 41.84 %** de reducción de pared
(objetivo registrado ≥ 15 %), con **2059 nodeids sin una sola diferencia** y **2054 passed + 5 skipped**
en ambos regímenes. `reconcile` de la pierna serial: preparación **448.90 s**, resto **4002.51 s**
desconocido, `R_pytest` 7.12 s, `R_exterior` 0.47 s, cota de redondeo 1.03 s, `status: complete`.
Integridad del lote: `family_verifiable: true`, **0 huérfanos con 20 transitorios**, canario de
configuración limpio y canario del checkout limpio con `incomplete: []` sobre **20 607** archivos;
preparación duplicada **16.34 s**, informada aparte. `python3 scripts/cdad-suite.py validate` →
`status: ok`, 2059 nodeids. **22** verificadores en `tests/test_017_001_suite_parallel.py`.

**Qué NO promete (límites declarados, no dispensas).** No explica el resto: **89.9 %** queda desconocido y
no se clasifica por descarte. `close` **no** instrumenta carga del host ni canario del checkout en la
pierna serial: esas dos condiciones **no están demostradas** allí. La garantía de familia de procesos
requiere Linux (`prctl` + `/proc`); sin ella la corrida **no se acepta**. Un solo host y una repetición por
régimen: sin significancia estadística. La huella del checkout no ve cambios de modo ni directorios vacíos.
El par de `83674246` (30.92 %) es **histórico** y no acredita: se midió con un runner anterior a las
correcciones *fail-closed*. No autoriza poda ni publicación. El epic **no publica ni despliega**: eso sigue
reservado al dueño.

**Decisiones relevantes.** *Paralelizar frente a recortar cobertura*: con 0 de 76 instalaciones
compartibles, el paralelismo por procesos era la única palanca de pared que no cambia lo verificado; el
precio es convivir con un observador que fotografía el árbol. *Subcomando separado frente a un modo de
`close`*: deja el camino serial intacto y disponible para cualquier entorno, a costa de dos superficies
que mantener. *Veredicto por contenido frente a `mtime`*: el churn legítimo de directorios rechazaba
corridas byte a byte idénticas; el precio es no ver modos ni directorios vacíos, declarado. *Sacar el
scratch del test fuera del checkout frente a debilitar el canario*: el rechazo era correcto —el árbol
cambiaba de verdad—, así que se corrigió el test, no el observador.

**Deuda que se lleva.** Carga del host y canario ausentes en la pierna serial de `close` (mejora
pendiente); el resto desconocido; el lote vive en `scripts/cdad-suite.py` **de este proyecto** y no como
capacidad del ciclo CDAD (promoverlo exige workers configurables, reglas de tests paralelizables y
declaración de aislamiento por módulo: unidad nueva, no abierta); la huella no cubre modos ni directorios
vacíos. Los **seis `deferred-hardening`** de la spec §9 quedan conservados con su disposición en el
`closure.md` del epic. Detalle: `docs/epics/epic-017-suite-performance/{integration.md,closure.md}`.

**Next feature in queue.** Ninguna: el epic cerró con su única unidad y no hay unidad siguiente en el plan.
Quedan actos del dueño, no del ciclo: **publicar/desplegar** y decidir si se abre la unidad que convierte
el lote paralelo en capacidad de CDAD.

---

## 2026-11-02 — Feature: 013-003-redundancy-pilot

**Cerrada; no publicada ni desplegada.** El piloto de redundancia no podó nada y eso es el
resultado: el procedimiento de sustitución de 013-002 se aplicó sobre un lote real y concluyó
**Mantener A, B y C** con evidencia contrastada. **La hipótesis del epic no se confirmó en este
lote**: el piloto demostró que el procedimiento funciona y que *Mantener es un resultado
legítimo*, no un ahorro. Tests, mapa e inventario quedan **intactos**.

**Qué se entregó** (`1e1ad7e3..a978b376`, **4 archivos, +646/−9**; solo documentación y estado).
AUDIT (`test-audit.md`): comparación PC-2 de los tres recorridos contra `tests/test_005_013_t1_
unit_projection.py:1117-1288` —A sin despacho: `rc!=0` + paquete nombrado en `stderr` + bytes
intactos; B con despacho previo: pin coherente + `receive` `passed`/`pending` con binding
restituido; C sin colisión: publicación custom válida y ruta canónica—, disposición única por test
con su obligación (A → INV-3/PD-4; B → INV-3/PD-4/PD-6; C → PD-4/PD-5 control) y **contribuciones
distintas con solape en la conservación del pin y los bytes**. **Delta de tests y delta de mapa
explícitamente vacíos con su razón** (`pc-map.json:446-475`, dos registros `VERIFY`,
`target_nodeid` como cadena, sin cambios); verificador histórico de 013-002 intacto. Review
(`review.md`): **1 BLOCKING documental (F1, PC-5) y 2 OPTIONAL**, con el resultado Mantener
sostenido.

**Medición.** Focal A/B/C **3 passed** en la revisión inicial (`06fe83ce`, `3 passed in 3.10s`) y
**3 passed in 2.80s** en `027064fb`; histórico 013-002 **2 passed in 0.06s**; `python3
scripts/cdad-suite.py validate` **rc=0** en `027064fb`. **Mutaciones M1/M2/M3 en una copia
temporal del reviewer** (repo sin tocar, copia eliminada; línea base 3 passed): **M1** guard
retirado → fallan A **y** B, C pasa; **M2** diagnóstico sin el nombre del paquete → **solo falla
A**; **M3** `if True` no discrimina (rompe el primer `prepare`, fallan los tres). Un cuarto
intento sobre `semantic_status` aplicó **0 ocurrencias**: su verde **no vale** como evidencia.
**PC-5 queda «no realizado»** (no hay sustitución que lo exija) y la **viabilidad por fixtures
queda inconclusa**: `PACKET_CLI` apunta a `REPO_ROOT/skills/...` (`tests/test_005_013_t1_unit_
projection.py:124,127`), solo el proyecto fixture está en tempdir, y los fixtures **no inyectan
defecto**. F1 se cerró con nota de corrección del orquestador en `test-audit.md`; F2 (redacción
«contribuciones disjuntas») y F3 (citas `test_pd1…:71-77` y `446-475` vs `446-474`) se recogen en
`closure.md`. **No hubo segunda revisión independiente** de la corrección (documental, criterios de
cierre escritos en F1). **Suite completa no realizada** (sin autorización expresa). Intake por ruta
C válido (`render` == `PACKET.md`, `cmp` rc=0).

**Decisiones relevantes.** *Mantener A/B/C frente a consolidar*: la spec no promete poda, PC-2
exige localizar **todas** las comprobaciones y recorridos en el destino y PC-4 sensibilidad
demostrada; M2 discrimina a A, así que Mantener **no es inercia** — el precio es conservar un
solape real (M1 tumba a los dos) y dejar **sin evaluar** la relevancia contractual del estado «sin
despacho». *Registro «no realizado» frente a «viable como control negativo caja negra»*: el
experimento no se ejecutó y los fixtures no inyectan defecto; se prefiere el registro honesto a
una viabilidad declamada, a costa de **no tener sensibilidad demostrada** en este lote y de deber
re-encargar una copia mutada si alguna vez se pretende Sustituir — un futuro Sustituir/Consolidar
**no puede heredar «viabilidad ya evaluada»**. *Delta vacío con razón frente a enriquecer el `id`
de B a INV-3/PD-4*: enriquecerlo es cambio de asignación y pertenece a POST-AUDIT con aprobación,
no al delta de un Mantener; el precio es que el arrastre de O4 (B mapeado solo a PD-6) sigue
visible como deuda. *Corrección por nota fechada en el propio AUDIT frente a reescribirlo*:
conserva el registro original y su autoría, a cambio de que el lector deba leer dos capas y de que
la corrección quede sin segunda revisión independiente. *Piloto sin producto instalable*: se acepta
cerrar una unidad que no cambia producto porque su promesa es **la decisión acreditada**, no el
delta.

**Deuda técnica detectada.** **(1) PC-5:** viabilidad de mutación **inconclusa**; la inyección de
defecto exige copia mutada bajo encargo separado, y el verde de un mutante que no alcanza el
subproceso no acredita nada (`semantic_status`, 0 ocurrencias, quedó fuera). **(2) Solape A/B no
evaluado contractualmente:** con el guard retirado fallan los dos (`cdad_packet.py:6745`, mira
solo si el archivo existe), así que las aserciones de A cabrían técnicamente en el recorrido de
B; la relevancia del estado «sin despacho» **no fue evaluada** por nadie. **(3) Citas imprecisas
(F3):** `test_pd1…:71-77` es el docstring de módulo, sin `test_pd1`; `pc-map.json:446-475` donde la
spec cita `446-474`. **(4) INV-3/PD-4 en la entrada de mapa de B** tipificada solo como PD-6
(continuación declarada de O4 de 013-002): la variante observable sí menciona el pin, pero el `id`
no; no se propone cambio porque sería asignación y exigiría POST-AUDIT. **(5) Hallazgos de uso para
013-004:** `docs/suite-maintenance.md` describe **solo el flujo de sustitución** —el delta vacío y
Mantener proceden de la spec, no del procedimiento— y **no asigna quién registra `validate` en
Mantener**: el test-writer no lo ejecutó (§8 del AUDIT) y el documento lo asigna a la entrada de
Review. **(6) Abstenciones del reviewer sin cerrar:** exclusividad de `receive` en B (sin mutante
válido), exclusividad de C (M3 no discrimina; el defecto «bloquear solo `--out-dir` custom» no se
ejecutó), relevancia contractual del estado sin despacho, PC-3 sobre `06fe83ce` no reproducida
(aunque los tests no cambian desde entonces) y tabla de decisiones vigentes vs `docs/adr/` no
contrastada en su totalidad. **(7) Suite completa no realizada.** **(8) Sin segunda revisión
independiente** de la corrección de F1. **(9) Despliegue pendiente (reserva del dueño):** esta
unidad no agrega producto instalable, así que el desfase sigue siendo el de 013-001/013-002 y
sigue vigente que **hasta desplegar los paquetes se preparan con `scripts/cdad_packet.py` del
repo**. Los **siete `deferred-hardening`** de la spec §8 quedan conservados con su disposición en
`docs/specs/013-003-redundancy-pilot/closure.md`, sin que ninguna exclusión aplace PC-1–PC-8.

**Next feature in queue.** Ninguna abierta: `013-003` era **orden 3/4** y `013-004-suite-
performance` (orden 4) **sólo se abre por decisión del dueño**. Lo que sigue es el **cierre del
epic** `epic-013-test-criterion` (`epic_stage` en `features-loop`), con la suite completa declarada
no realizada salvo autorización expresa, y el acto pendiente del dueño: **publicar/desplegar**.

---

## 2026-11-02 — Feature: 013-002-live-inventory

**Cerrada; no publicada ni desplegada.** El inventario de la suite dejó de estar desactualizado sin
que nadie lo viera: ahora es completo sobre la colección efectiva, distingue clasificación de
acreditación, tiene una semilla mapeada para el lote piloto y una declaración de proyecto que el
orquestador lee en los re-entry de cambios de tests.

**Qué se entregó** (rango `54a667b9..dd5196df`, **10 archivos, +1042/−14**; RED `54a667b9`).
Promesa **A** (PC-1–PC-3): `python3 scripts/cdad-suite.py validate` pasa de **rc=1 con 19 módulos y
163 nodeids sin asignar** (colección 1942) a **rc=0** —**1949 nodeids, 232 módulos inventariados,
31 registros de mapa**, 0 pendientes estructurales—; inventario +428 líneas con los 20 módulos
faltantes, la referencia `test_opencode_read_map_and_steps.py` corregida a su `spec.yaml` real y la
deuda del helper separada. Promesa **B** (PC-4): vocabulario operativo **asignación / obligación y
variante / acreditación y evidencia / incertidumbre**, con `confidence` y `validate rc=0` declarados
**no acreditantes**, y el legacy `eliminar` explícitamente distinto de *Retirar* (los 29 registros
previos no son 29 tests). Promesa **C** (PC-5–PC-6): mapa **+2 entradas** del par B1 de
`tests/test_005_013_t1_unit_projection.py`, cada una con `task: 013-002-live-inventory`, contrato,
acreditación citada, `status: VERIFY` justificado y **destino = el test actual** (sin inventar
sustituto); diff del mapa **solo aditivo**, `pilot_modules`/`pilot_nodeids_mapped` intactos; y el
procedimiento de sustitución en 5 pasos (AUDIT → delta → POST-AUDIT → materialización → contraste),
con `read_scope` expreso del mapa, identidad por contrato+id+variante, cadena de re-sustitución y
varios destinos sin lista en `target_nodeid`. Promesa **D** (PC-7–PC-8): `docs/suite-maintenance.md`
nuevo (**228 líneas**) con sección fija `## Inventario vivo` (comando, inventario, mapa), tabla de
momentos —RED/properties/E2E/POST-AUDIT/GREEN **no bloquean** por inventario; **entrada a Review y
cierre sí**, medido sobre la revisión que ya trae los deltas materializados—, registro PC-3 medido,
declaración de `static_test_nodeids` como contador **estático/histórico** y límites de `validate`
frente a contraste de mapa y revisión; la regla se distribuyó en `sources/roles/orchestrator.md`
(+14), `handoff-prompts.md` (+15) y `re-entry.md` (+21) y se regeneraron los **2 agentes derivados**
por `make agents`, ninguno a mano. **7 focales** nuevos en `tests/test_013_002_live_inventory.py`
(A×2, B, C×2, D×2), uno por promesa observable.

**Medición.** Revisión independiente: **4 bloqueantes** —B1 faltaba el procedimiento de sustitución
de PC-6 en el documento (013-003 podía perder genealogía); B2 la norma distribuida fijaba el comando
**de este proyecto** en otro proyecto (contra la spec §5: «no presume rutas ni comandos»); B3 sin
registro de PC-3 y con 30 módulos de `static_test_nodeids` divergentes sin identificar; B4 módulos
mixtos clasificados por una sola capacidad (`suspension` en `test_008_003`, generación/distribución
en `test_010_002`), que ocultaba tests a `list --capability`—, **cerrados** en `dd5196df` junto con
O1 y O2; O3 y O4 pasaron a deuda declarada. Al cerrar: `validate` **rc=0 (1949/232/31)**,
`--collect-only` **1949 collected**, focales **7 passed**, `make agents` **rc=0 sin deriva** en copia
`git archive`, y **7 de 9 mutaciones murieron**. **Suite completa no realizada** (directiva del
dueño). **No hubo segunda revisión independiente**: el orquestador verificó los criterios de cierre
exactos del reviewer y así queda declarado. Intake por ruta C válido en las dos revisiones.

**Decisiones relevantes.** *Un solo índice vivo frente a crear otro*: el selector ya consume
inventario y mapa, así que se conservan las fuentes existentes — a costa de arrastrar campos
históricos (`static_test_nodeids`, cabecera T1) que hay que **declarar** en vez de limpiar. *Gates
existentes y rc=0 sólo en Review y cierre, con materialización por el orquestador*: el test-writer
propone y no edita producto documental, y RED no se invalida por datos que su autor no puede
escribir — el precio es que la desactualización residual **vive en el árbol** hasta Review y se paga
con registro explícito. *Declaración documental fija más norma distribuida, sin campo de política ni
CLI nuevo*: la regla es condicional y su ausencia **no bloquea** («sin inventario vivo declarado»),
lo que la vuelve adoptable en cualquier proyecto pero deja la detección fuera del producto. *Identidad
del lote por entrada (`task`) frente a reutilizar `pilot_modules`*: permite recuperar el lote nuevo
sin reinterpretar el piloto ni cambiar el esquema, a cambio de dos registros con `VERIFY` justificado
que **no acreditan nada**. *Semilla B1 como propuesta revisable frente a declarar redundancia*: no se
retira ni se consolida nada y sus diferencias (rechazo+bytes vs despacho+pin+recepción) quedan
conservadas; la decisión cara queda donde corresponde, en 013-003. *Deuda del helper conservada como
`VERIFY` con confianza baja*: se prefiere una asignación visiblemente no recuperable a un contrato
inventado. *Comando de integridad por referencia frente al literal del proyecto*: la norma sirve a
otros proyectos; el orquestador debe leer la declaración antes de invocar.

**Deuda técnica detectada.** **(1) `O3`** — dos mutaciones sobreviven: invertir el gate a «bloquea en
RED» deja los 7 focales en verde (D1 no verifica la semántica de los momentos), y eliminar los 2
`VERIFY` históricos también (las 2 entradas nuevas satisfacen la aserción `legacy_verify`); A1 no
ejecuta `validate` pese a su nombre y comprueba nodeids sólo por archivo —lo cubre el `validate` del
gate—. **(2) `O4`** — `test_b1_collision_leaves_…` se mapea sólo a PD-6 aunque su docstring cubre
también INV-3 y PD-4. **(3)** Correspondencia semántica de **16 de 21 asignaciones sin examinar a
fondo** (el reviewer contrastó ruta, recuento y nombres, y sólo miró nombres de tests en 5 módulos):
deuda declarada, no acreditación. **(4)** Contrato literal `VERIFY` del helper
`tests/_rf2_open_pause.py`, con confianza baja, visible en `docs/suite-maintenance.md` y en la
evidencia de PC-3; su resolución exige un contrato real y **no se acredita por `validate rc=0`**.
**(5) Suite completa no realizada.** **(6) Sin segunda revisión independiente.** **(7) Despliegue
pendiente (reserva del dueño)**: el producto no está en el árbol instalado, y sigue vigente la deuda
de 013-001 —la CLI de HOME emite paquetes con instrucciones obsoletas, así que **hasta desplegar los
paquetes se preparan con `scripts/cdad_packet.py` del repo**. **(8) Hallazgo de tooling** (aparecido
al preparar paquetes de esta feature): un `--write-scope`/`scope.root` que apunta a un **archivo
existente** se rechaza con `scope root must designate a directory` (`cdad_packet.py:1436-1437`) —hay
que usar el selector `path`—; y `docs=docs` como selector de escritura **choca con las referencias
`contract` en `begin`**, porque el contrato citado vive bajo `docs/`: `_refuse_covered_contract_
references` rechaza antes de persistir («a contract reference must not be writable by the packet that
cites it», 008-004 PC-06) —correcto como fail-closed, pero obliga a selectores más estrechos en los
paquetes que documentan y citan a la vez—. **(9)** Quedan 3 `placeholder_targets` preexistentes del
mapa y unos 30 módulos con `static_test_nodeids` histórico: declarados, **no** corregidos. **(10)**
Abstenciones del reviewer sin cerrar: `tests/test_008_002_suite_selection.py` no se ejecutó (orden y
deduplicación de `list` no verificados más allá del caso SELF), la tabla de decisiones vigentes no se
contrastó contra `docs/adr/`, y el ejemplo `surface --base HEAD` de la documentación no se verificó
sobre el repo real. Los **ocho `deferred-hardening`** de la spec §8 quedan conservados con su
disposición en `docs/specs/013-002-live-inventory/closure.md`, sin que ninguna exclusión aplace
PC-1–PC-8.

**Next feature in queue.** `013-003-redundancy-pilot` (epic `epic-013-test-criterion`, orden 3,
depende de 001 y 002): recibe de esta unidad el mapa semilla del par B1, el procedimiento de
sustitución de PC-6 y la obligación de actualizar inventario y genealogía en cada sustitución.
`013-004-suite-performance` **sólo se abre por decisión del dueño**. Antes de cualquier trabajo
nuevo sigue pendiente el acto del dueño: **publicar/desplegar** (deuda 7).

---

## 2026-11-02 — Feature: 013-001-criterion-coherence

**Cerrada; no publicada ni desplegada.** El criterio de los tests dejó de ser una norma por
etapa y pasó a ser una sola aplicable: qué protección existe antes de añadir, qué aporta cada
test y cómo se sustituye sin perder obligaciones. Legacy y paquetes transmiten el mismo texto;
la suite completa deja de ser mandato de cierre y el gate de CI pasa a ser herramienta que sólo
corre autorizada.

**Qué se entregó** (rango `ef56a39d..4adc1e46`, **48 archivos, +952/−244**; RED `96ad443f`).
Promesa **A** (PC-1–3): AUDIT identifica verificadores existentes por referencia recuperable y
cada incorporación declara **qué protección falta** («sin este test, el usuario…» de esa
diferencia, no el riesgo genérico de la capacidad); un test puede proteger varias
postcondiciones y una promesa varios tests; postcondición, simetría y cobertura **no son
cuotas**. Promesa **B** (PC-4–7): vocabulario de **disposición única**
(Mantener/Extender/Sustituir/Consolidar/Añadir/Retirar) con su mapeo a las secciones de
`assets/spec-template/test-audit.md`, mapa de conservación de PC-5, y **POST-AUDIT admitiendo
sustitutos nuevos de comportamiento vigente** con verde más sensibilidad ante un defecto
contractual concreto — sin RED, sin herramienta de mutación obligatoria y sin retirar los
originales hasta tener destino ejecutable y esa evidencia. Promesa **C** (PC-8–9): selección por
**promesa** en AUDIT/POST-AUDIT/RED/re-entry, pre-RED sin ordenar leer implementación, y
`cdad-spec-and-test` **corregida** (duración y gates propios) **y no retirada** —el aplazamiento
del dueño se respeta—. Promesa **D** (PC-10–11): **presupuesto declarado y justificado por
campaña** con evidencia reproducible (invariante, declarado vs ejecutado, semilla, versión del
generador, contraejemplo), en lugar de las cuotas rivales (100–1000 / mínimo 100 / 8–10 de Odoo).
Promesa **E** (PC-12–14): `references/stage-3-tdd.md` §Test evidence policy como **único hogar**;
suite completa **sólo con autorización expresa**; instalación limpia de addon como dimensión
**distinta** de la amplitud (sin autorización la salida es **bloqueo y solicitud**, nunca omisión
silenciosa: es el cierre de R1); relación explícita con **ADR-020** (se sustituye únicamente su
exigencia automática) y **ADR-039** (no se vuelve obligatorio ni se ratifica su `Proposed`).
Superficies: `sources/roles` ×4, skills de los dos ciclos y de las tres especializaciones Odoo,
plantillas, `packets/common.md` y el docstring de `scripts/cdad-ci-gate.py` (contrato funcional
conservado: `close --all` y verde atribuible cuando se autoriza). **14 agentes** regenerados
(7 por runtime, `make agents`), ninguno a mano. `ADR-041` aceptado en la unidad (`b7125a47`) y ya
en la tabla de decisiones vigentes de `systemPatterns.md`.

**Medición.** Dos rondas de revisión independiente: la primera con **6 bloqueantes** (B1 corridas
completas automáticas en Odoo y en cierres de merge/epic; B2 `make test` como runner por defecto
de AUDIT y GREEN; B3 presupuestos rivales de propiedades; B5 ruta legacy sin disposiciones ni
contribución; B6 recorrido de sustitución y control de la plantilla ausentes) y la segunda con
**3** —R1 la instalación limpia quedaba omitible registrando «suite completa no realizada»,R2 dos
gates de cierre seguían exigiendo CI/suite en verde, R3 el AUDIT legacy **prohibía** planificar
Añadir—, todas cerradas. Los 5 tests de promesa y el sustituto `e19983fc` **no detectan R1–R3**:
el defecto es **semántico**, y esa carga la asume la revisión independiente, como la spec declara
(O1). Evidencia focal re-verificada al cerrar: `pytest` de los 4 archivos de la selección
(013-001, G2, pd10, generate) → **30 passed en 7.01s**. **Suite completa no realizada**
(directiva del dueño). **No hubo tercera revisión independiente**: el orquestador verificó los
criterios de cierre exactos del reviewer y así queda declarado.

**Decisiones relevantes.** *Criterio general en R2/R4/R7 frente a reglas por feature*: aplicar los
hogares existentes a la protección **existente** evita clasificadores y excepciones por prefijo; el
criterio es **conservar obligaciones**, no bajar un contador — a costa de que un verde textual
nunca acredite fidelidad semántica, que es lo que obliga a la revisión independiente. *Ampliar
POST-AUDIT frente a un RED artificial o una subfase nueva*: el mantenimiento de comportamiento
vigente no tiene implementación pendiente que pueda fallar por la razón correcta, y fingir un rojo
habría degradado el significado de RED; el precio es que POST-AUDIT puede crear archivos, y por eso
se le exigen verde, sensibilidad y mapa de obligaciones. *Disposición frente a ubicación física*:
separar la **decisión** (disposición) de la **sección** de la plantilla permite que un test nuevo
sea Sustituir/Consolidar y que un test intacto conserve obligaciones de otro; sin eso, «nuevo»
volvía a determinar RED por sí solo. *Presupuesto declarado frente a cuota universal*: calibra el
coste sin confundir muestra con suficiencia contractual; aumentar la muestra deja de ser hardening
automático cuando hace falta para verificar el compromiso actual. *Autorizar la invocación frente a
rediseñar el gate*: conserva el recorrido completo y la atribución de ADR-039 y deja la decisión
pendiente donde corresponde —cuándo usarla—, no en otro runner; a cambio, sin autorización el cierre
debe registrar «suite completa no realizada» y «gate no ejecutado» como salidas válidas, no como
verde. *Corregir la skill auxiliar frente a retirarla*: respeta el aplazamiento del dueño y elimina
las contradicciones de hoy.

**Deuda técnica detectada.** **(1) Despliegue pendiente, reserva del dueño:** el repo tiene la norma
nueva y **el árbol instalado no la tiene** — verificado en este cierre: `autorización expresa`
aparece **0 veces** en `~/.claude/skills/cdad-cycle/references/stage-3-tdd.md` y en
`~/.config/opencode/…/stage-3-tdd.md`, y **0** en `packets/common.md` instalado, contra **6** y **1**
en el repo—. Mientras no se despliegue, ambos runtimes siguen aplicando la política anterior.
**(2) La CLI instalada en HOME emite paquetes con instrucciones obsoletas** después de cambiar las
fuentes: el `post-audit-002` de esta feature se retiró por eso (`02f7ae49`; nota en el estado:
«sus fuentes de instruccion difieren del render canonico del repo tras el GREEN») y el
`post-audit-003` se preparó **con `scripts/cdad_packet.py` del repo**. Hasta desplegar, **todo
paquete debe prepararse con la CLI del repo**. **(3) `O1`**: los 5 tests no detectan regresión
semántica en superficies Odoo (dos mutaciones semánticas sobrevivieron: un mandato «ALWAYS runs at
closure» junto al token de autorización y `8-10` en `odoo-test-writer`); la spec reparte esa carga
con la revisión. **(4) `O2`**: ADR-020 y ADR-039 no apuntan a ADR-041; sólo el índice de
`systemPatterns.md` lo enlaza. **(5) `O4`/`O5`/`O7`**: redacciones «suite green» sin precisar
(`stage-4-review.md:180,188`, `cdad-cycle/SKILL.md:73,541`, `sub-agent-strategies.md:36,138`),
«every postcondition has at least one test» (`SKILL.md:315,356`, sin POST-AUDIT en el diagrama de
`:303`) y «Whole suite green» en `state-detection.md:69,71`. **(6) `O6`**: la exigencia residual de
justificar en la spec cada test modificado convive con el mapa PC-5. **(7)** Los tests `007_00*` no
se agotaron en la regresión del POST-AUDIT 2. **(8) Suite completa no realizada.** **(9) Sin tercera
revisión independiente.** Los siete `deferred-hardening` de la spec §8 quedan conservados con su
disposición en `docs/specs/013-001-criterion-coherence/closure.md` (Draft 4), sin que ninguna
exclusión aplace una postcondición.

**Next feature in queue.** `013-002-live-inventory` (epic `epic-013-test-criterion`, orden 2, sin
dependencias): es la dueña de los datos del inventario y de cerrar `cdad-suite.py validate`
**rc=1** con 158 nodeids en 18 archivos; `013-003-redundancy-pilot` depende de 001 y 002, y
`013-004-suite-performance` **sólo se abre por decisión del dueño**. Antes de cualquier trabajo
nuevo quedan dos actos del dueño, no del ciclo: **publicar/desplegar** (deuda 1 y 2).

---

## 2026-11-01 — Feature: 012-installer-ignore-pycache

**Cerrada; no publicada ni redesplegada.** El instalador dejó de mentir: dejó de registrar
bytecode de Python como artefacto propio. `install.sh` (+29/−1, `935328d8`) excluye por **forma
de ruta** todo lo que es caché, en las tres fronteras donde antes se enumeraba entero, y poda los
registros de caché que un manifiesto anterior ya tuviera.

**Qué se entregó.** (a) `is_cache_artifact_path()` — `__pycache__` como **segmento** de ruta y
`.pyc`/`.pyo` como **extensión** — aplicado en `sync_skill_to` (registro de propiedad), en
`check_skill_tree` (el `--check` legacy de árbol de skills) y en `count_tree_files` (los totales
esperados). (b) Rama de poda en el barrido de obsoletos: un registro con forma de caché, en
`artifacts` o en `pending_removal`, se borra si el archivo existe y **siempre** se descarta el
registro. (c) Cuatro tests nuevos en `tests/test_012_installer_ignore_pycache.py` (`887c057c`,
endurecido en `4241e337`), uno por promesa: PC-1 manifiesto sin formas de caché, PC-2 paridad
instalación-con-caché vs sin-caché, PC-3 `--check` rc=0 con caché regenerado en el origen, PC-4
reinstalación que poda registros stale. PC-5 (contenido sin cambios) queda cubierta por los 37
tests de regresión existentes de los cuatro archivos que el AUDIT inventarió.

**Medición.** Review: **1 BLOCKING / 2 OPTIONAL / 2 abstenciones**; el bloqueante no era el
comportamiento —las sondas cumplían PC-1..PC-5— sino la **evidencia**: el test de PC-4 era
**vacuo** después del GREEN (generaba el "manifiesto anterior" con el instalador ya corregido, que
no registra `.pyc`; la rama de poda nunca se ejecutaba y `cache_keys == []` se cumplía sola).
Cierre por `4241e337`: el test siembra **4 registros stale declarados** (`.pyc` por segmento,
`.pyo` por extensión, uno con archivo presente, uno en `pending_removal`) en un manifiesto **real**
y exige cero claves con forma de caché en ambas secciones con los registros de contenido
byte-idénticos. No vacuidad acreditada por **mutación literal** en copia `git archive`: eliminada
la rama de poda → `pytest -k pc4` **1 failed**; con la rama → **4 passed**. Regresión: `pytest` de
los cinco archivos (los 4 de regresión + el nuevo) → **41 passed en 503.83s**. Suite completa **no
corrida** (directiva del dueño: no es gate).

**Decisiones relevantes.** *La caché no es contenido*: la exclusión es por **forma de ruta**
(segmento/extensión), no por lista de nombres (INV-1) — cubre anidamiento y nombres no previstos,
a costa de que un archivo de contenido legítimo dentro de `__pycache__/` nunca sería propio (no
existe ninguno; declarado). *La exclusión va en las tres fronteras, no sólo en el registro*: si
sólo se cambiaba `sync_skill_to`, el `--check` y los totales esperados seguían contando caché y se
contradecían entre sí. *La poda ocurre al reinstalar, no retroactivamente* (PC-4): evita un barrido
extra sobre manifiestos instalados, y deja `--check` rc=1 sobre un manifiesto viejo hasta la
siguiente instalación — consecuencia declarada en la spec, no un defecto oculto. *INV-2 intacta*:
un archivo de contenido alterado con caché presente sigue dando `--check` rc=1 (sonda del
reviewer).

**Deuda técnica detectada.** (1) **F2 (OPTIONAL)**: el filtro evalúa la ruta **completa**, no la
relativa a la skill (`install.sh:1285`, `1813`, `205`); si el repo viviera bajo un directorio
`__pycache__` se excluiría todo (sonda: `--basic` rc=0 con 0 archivos, un verde falso). Remedio
propuesto: evaluar `${src_file#"$src"/}` y `find` relativo al árbol. Sin camino realista hoy.
(2) **F3 (Nit)**: el bloque de poda deja un `__pycache__/` vacío (0 archivos, 1 directorio; no
afecta `--check`). (3) Limpieza retroactiva de manifiestos ya instalados **fuera de un `install`
normal**: no implementada por diseño (PC-4 poda al reinstalar). (4) **Suite completa no corrida**
(deuda compartida con 011). Tipo de cambio: ninguna decisión arquitectónica nueva.

**Next feature in queue.** Ninguna declarada: 011 y 012 cierran la serie de brechas de operación
que el estado agrupa sin epic (`active_epic: null`), y la próxima la define el dueño. Antes de
cualquier trabajo nuevo quedan **dos actos del dueño, no del ciclo**: publicar y redesplegar. Lo
instalado en HOME es el producto de la publicación del epic 010 (`a42f2a20`), **anterior** a
`87a16432` y a `935328d8`: el wedge de 011 y la exclusión de caché de 012 **no están activos** en
la instalación hasta que el dueño redespliegue.

---

## 2026-11-01 — Feature: 011-begin-unpublished-packet-wedge

**Cerrada; no publicada ni redesplegada.** El ciclo dejó de poder wedging él solo: en una ejecución
v2, un `begin` nuevo sobre un paquete **no publicado** se rechaza antes de escribir nada, con un
diagnóstico que dice qué falta y cómo prepararlo.

**Qué se entregó.** `skills/cdad-cycle/scripts/cdad_continuity.py` (+17/−2, `87a16432`):
`_admit_packet` recibe el `exec_context` que su llamador ya tenía (`_plan_write`), y cuando el
**documento de ejecución** declara `schema_version == 2` rechaza un `begin` nuevo cuyo `packet_id`
no tiene **ni rastro** en el árbol de paquetes, nombrando el `packet_id`, señalando la ausencia de
`REQUEST.json` e indicando preparar con `prepare`. La ruta no-v2 conserva la admisión legacy; la
comprobación de publicación incompleta (rastro sin `REQUEST.json`) sigue aplicando; el replay
exacto se reconoce **antes** de la admisión y nunca llega a este punto. Dos tests nuevos en
`tests/test_008_004_packet_enforcement.py` (`fb743245`, +129): T1 (PC-1) v2 sin rastro → rc≠0,
diagnóstico, inventario y bytes de cabeza intactos; T2 (PC-2) tras el rechazo, `prepare` → `begin`
→ `verify-begin` por CLIs públicos, rc=0 sin reparación manual. Ambos **rojos por aserción de
contrato** antes del fix (rc=0), no por entorno.

**Medición.** Review: **0 BLOCKING / 2 OPTIONAL / 1 abstención**. PC-1..PC-5 e INV-1/INV-2
verificadas; regresión focal **116 passed** (incluye los dos casos nuevos); barrido adicional no
exigido de 17 archivos que emiten `begin`: **194 passed**. Discriminador confirmado **del documento**
(`schema_version == 2`), no del rastro; `_admit_packet` corre en `_plan_write` **después** del replay
y **antes** del enlace y de la escritura (INV-2 fail-closed). Suite completa **no corrida**
(directiva del dueño: no es gate).

**Decisiones relevantes.** *El discriminador sale del documento de ejecución, nunca del rastro del
`packet_id`*: keyear sobre la ausencia de rastro habría puesto en rojo los controles de
compatibilidad (legado sin árbol y replay acreditado). *Rechazar dentro de `_admit_packet`, no en el
llamador*: la frontera invocable ya era la admisión, y así ninguna rama nueva queda fuera de ella.
*El diagnóstico enseña el camino (`prepare`) en vez de reparar por su cuenta*: el ciclo no crea
paquetes en nombre del orquestador. **Trade-off declarado**: el arreglo es **preventivo** —no
repara ejecuciones ya bloqueadas, no elimina todas las causas de split-brain y no cubre los
seguimientos 2-5.

**Deuda técnica detectada.** (1) **F1 (OPTIONAL)**: PC-4 (`no_op == true` en el replay de `begin`)
no queda fijada por un test permanente; el comportamiento se verificó por sonda desechable en v2
(`no_op` True, cabeza e inventario intactos) y el test actual cubre rc=0 y ausencia de efectos, no el
flag. Cierre propuesto: aserción de `no_op` en `tests/test_008_004_packet_enforcement.py:524`.
(2) **F2 (OPTIONAL/FYI)**: PC-5 sin caso v2 explícito — la rama es independiente de versión y la
sonda en v2 pasó; **deferred-hardening** declarado. (3) Seguimientos **2-5** fuera de alcance
(unicidad por clave + reanudación; recuperación, autoridad y reanchor), más ejecuciones ya bloqueadas
y hash editorial. (4) **Suite completa no corrida**. (5) Discrepancia registrada: `test-audit.md`
afirma que `_RecoveryProject` es v1 y en ejecución es v2 — la afirmación del audit es incorrecta y
los tests corren en v2, como PC-1 exige; el audit **no se corrigió** en este cierre.

**Next feature in queue.** Ninguna declarada (ver la entry de 012): misma serie, mismo `active_epic:
null`, misma decisión del dueño pendiente — publicar y redesplegar. Mientras eso no ocurra, el fix
vive en el repo y **no** en la instalación que usan los proyectos.

---

## 2026-10-31 — Epic: epic-010-documentary-specialization (cerrado, 5/5)

**Cierre del epic declarado; NO publicado y sin push.** Las cinco unidades cerradas
individualmente (010-000, 010-004, 010-001, 010-002, 010-003) y la integración E3
acreditada en `docs/epics/epic-010-documentary-specialization/integration.md`. La
aceptación funcional del piloto fue **ejercida por mandato HITL** (mandato del
2026-10-30, §1 y §3), **no aprobada directamente por el dueño**. La instalación real
está **por detrás de la publicación de 010-004** (`install.sh --check` rc=1) y eso es
deuda declarada, no vigencia.

**Qué se entregó.** (a) Contratos documentales compartidos: una casa normativa única
en `skills/cdad-cycle/references/documentary-contracts.md`, con obligación por puntero
en seis fuentes de rol, cinco bloques estáticos de `packets/roles/` y los 22 agentes
derivados de ambos runtimes. (b) Integración de roles **sin agente nuevo**: un encargo
documental se declara con los campos que el encargo ya lleva, `stack` conserva su
significado de dominio y la aplicabilidad Odoo se ata al producto o al diff real según
el rol. (c) Ergonomía de despacho: contexto de ejecución v2 declarado, `render --route C`
como vehículo que no retranscribe el cuerpo e intake exclusivo con diagnóstico. (d) Fix
de raíces relativas/absolutas validado por la vía instalable. (e) Piloto con evidencia
**independiente**: detección de afirmación sin respaldo, contradicción omitida y
referencia incorrecta (3/3 coincidencias, cero omisiones), corrección en T7 y
re-verificación del diff completo.

**Medición de cierre.** Suite completa sobre el cierre de 010-003 (`c229a671`):
**1926 passed, 5 skipped, rc=0**, canario delta 0; después de ese commit sólo cambiaron
documentos y estado. Integración E3: **26 nodos decisivos verdes** (`26 passed in
140.91s`, rc=0) y **cero tests nuevos, cero tests modificados** — se inventarió primero
la cobertura existente y no faltaba cobertura testable.

**Decisiones relevantes.** Especialización por contrato, no por identidad (sin rol,
agente, etapa, subfase, campo del estado ni selector nuevos). Una casa normativa con
consumidores que citan, nunca copian. Reparto de evidencia en dos registros que no se
sustituyen: control estructural y revisión semántica independiente; un verde
estructural **no** acredita fidelidad, y un recibo no aprueba. «Quien produce no
modifica su oráculo». Detalle y trade-offs en `docs/epics/.../closure.md` y en
`systemPatterns.md` (§010-004, §010-001, §010-002).

**Qué NO se hizo (límites que no se convierten en garantías).** No hubo
publicación/instalación global ni push. No se usaron corpus reales de clientes ni
formatos binarios: el piloto corre sobre Markdown **sintético y sembrado**, con el
contrato anunciando tres defectos y sus clases, así que se acredita detección sobre un
desafío declarado, **no a ciegas**. No hay verificación semántica automática ni puntaje
que decida verdad. La independencia del ensayo es **contractual y de alcance, no
aislamiento técnico**. Un verde de control —incluidos los tests del epic— no acredita
conducta de modelos.

**Deuda que se lleva (backlog del epic, no se borra).** I-6/R2 (gate del orquestador
que exija el localizador en paquetes nuevos), R-A (`--replace-packet`/`--resume-packet`
sin el diagnóstico de bloqueo v1), I-8, I-9, I-10, I-11, I-12, I-13, I-14, I-15, el
límite del canario frente a otro gestor de agentes y la **deriva de la instalación
global** (52 archivos; publicar es decisión del dueño). Además: el tamaño de la suite
(~1 h; reducirlos exige una unidad con mapa test→promesa) y formalizar la directiva
«cobertura existente primero» en las fuentes del skill. Los `deferred-hardening` de las
cinco specs se conservan con sus disposiciones en cada `closure.md` y en el cierre del
epic (R6); ninguno aplaza una promesa comprometida.

**Next feature in queue.** Ninguna: la descomposición del epic queda completa y el epic
cierra. Lo pendiente son **decisiones del dueño** —publicar la instalación— y las
unidades de la serie I, cada una con su propio contrato y su test.

## 2026-10-31 — Feature: 010-003-documentary-pilot (epic 010, orden 4 del plan)

**Cierre declarado y aceptación funcional registrada por mandato; NO aprobado directamente
por el dueño y NO publicado.** `closure.md` reúne los tres registros exigidos por PC-14
(`structural-evidence.md`, `semantic-evidence.md`, `functional-acceptance.md`) y declara el
mapa PC-01..PC-15; la aceptación la ejerce el orquestador **en nombre del dueño** bajo el
mandato HITL del 2026-10-30 (§1 y §3), y se registra como tal: **no** es aprobación directa
del dueño. Este cierre no publica, no hace push y no actualiza la instalación global.
Contrato: `docs/specs/010-003-documentary-pilot/spec.md` v5,
`f2dce9e0d1eb35d94d67ed3dfb4e756551d3b236f9513f7aee2ad50d0ff1d5e5`; plan v6,
`49ce6f813aeb4e0bea0ff4f44d541a48deef29dc42f2af5aa6e05e5bf3352b04`.

**Qué se cerró.** Un piloto recorrió el ciclo completo con un entregable documental
trazable sobre un corpus **sintético**: el producto `product/relevamiento.md`
(`007af655ef926e98df26920792f48d4098136cfc1d2a347a0cc427da1ef40e0f`, commit `6596e804`)
corrige el candidato negativo contra el inventario `inventory-010-003-v1` (14 citas, 10
anclas, **10/10 artefactos fijados sin deriva**). Sobre ese desafío **declarado y sembrado**,
un ensayo en sesión separada (`<session>`), **sin clave y sin producto**,
identificó y fundamentó las tres clases comprometidas —**F-1/F-2/F-3 del ensayo (T5)**:
afirmación presentada como hecho sin respaldo, contradicción omitida y referencia existente
que no sostiene— y el contraste posterior dio **3/3 coincidencias y cero omisiones**, más tres
extras que la clave no enumeraba. La revisión **T6** encontró un bloqueante nuevo, **el
bloqueante F-1 de T6 (divergencia del inicio del plazo)** —la divergencia de las fuentes sobre
el inicio del plazo no estaba declarada—; **T7** lo corrigió —atribuyendo cada inicio a su
fuente, declarando el vacío del corpus y agregando P-02 con todos los campos de PC-12— y
**re-verificó todo el diff** (`product-review-002.md`), sin bloqueantes abiertos. Suite de
cierre, intento 2: **1926 passed, 5 skipped, rc=0**, 3878.91 s, **canario delta 0**; el intento
1 se interrumpió sin veredicto y se conserva como incidente, no como evidencia.

**Decisiones relevantes.**

- **Desafío protegido y separado del producto (D-1).** Motivo: un ensayo que recibe la clave o
  el producto no acredita nada. La clave se fijó antes (`cd2d57b3`), el registro se versionó
  antes (`4c822805`) y el primer informe se cerró **antes** del contraste (`d2307c42`, que
  contiene ambos con el informe íntegro). Trade-off aceptado: el ensayo es **de un solo tiro**
  —no se re-despacha— y por eso una cláusula de forma incumplida se declara en vez de
  corregirse.
- **La divergencia se documenta, no se resuelve (D-2).** Las dos posiciones incompatibles
  sobre quién aprueba los casos límite se conservan y se declara que el corpus no decide.
  Trade-off: el producto no es «un proceso operativo inequívoco», y eso es exactamente lo que
  el contrato promete.
- **Reparto de la evidencia (D-4) sin confundir registros.** El control estructural acredita
  resolubilidad de citas, inventario y anclas; la **fidelidad semántica** la sostienen la
  revisión de T6 y la re-verificación de T7. Un verde de control **no** se presenta como prueba
  de corrección documental.
- **Objeto declarado de T5 con precedencia sobre la frase genérica del rol (BN-1, resuelto en
  `plan-review-2-resolutions-2026-10-31.md`) y criterio único de lecturas (O-10, resuelto en
  `plan-review-3-resolutions-2026-10-31.md`)**: invalida lo que revela respuestas, no lo que
  enseña a revisar; toda lectura observada se registra y las no clasificadas se fundan una por
  una. La auditoría no observó lectura invalidante.
- **Sin mecanismo nuevo (D-5).** No se creó agente, rol, etapa, subfase, campo del estado ni
  selector documental: el piloto usó los campos y el procedimiento ya existentes de
  `010-001`/`010-002`. Trade-off: la promesa queda atada a la disciplina de despacho, no a una
  guarda mecánica.

**Evidencia.** **Cinco vueltas de `plan-review`**, cada una con sus resoluciones registradas:
`plan-review.md` (primera; B-1..B-4 y O-1..O-8, resueltas en
`plan-review-resolutions-2026-10-31.md`), `plan-review-002.md` (segunda; BN-1 y NB-1..NB-6,
en `plan-review-2-resolutions-2026-10-31.md`), `plan-review-003.md` (tercera; BN-2 y
O-9..O-12, en `plan-review-3-resolutions-2026-10-31.md`), `plan-review-004.md` (cuarta,
acotada al delta; BN-3 y O-13/O-14, en `plan-review-4-resolutions-2026-10-31.md`) y
`plan-review-005.md` (quinta, acotada al delta: veredicto **aprobable, sin bloqueantes**),
cuyo cierre es `plan-review-closure-2026-10-31.md`. Las decisiones **D-1..D-6** son del
**discovery** (`discovery-decisions-2026-10-31.md`), no del `plan-review`. También:
`preparation-record.md` (fijación e inspección previa); `test-audit.md`/`post-audit.md`
(selección y auditoría); `challenge-review.md` (informe original) y `challenge-contrast.md`
(§1 auditoría de lecturas, §2 coincidencias, §4.1 la no conformidad); `product-review.md` (F-1
de T6) y `product-review-002.md` (re-verificación sin bloqueantes); `tdd-t3-red.md`,
`tdd-t4-green.md`, `tdd-t7-review-fix.md`; copias durables en `evidence/t5/`, `evidence/t6/`,
`evidence/t7/` y `evidence/closing-suite/`. Commits: `cd2d57b3`, `4c822805`, `7fcca219`,
`d2307c42`, `6596e804`, cierre `a6a2104e`.

**Deuda técnica detectada.**

- **I-15 (nuevo, no conformidad de forma declarada):** el request de T5 no citó los commits de
  fijación que el contrato (§2.3, PC-03) exige. La fijación existe y es comprobable
  (`cd2d57b3` y `4c822805`, ambos antecesores de `d2307c42`), pero la cláusula de forma se
  incumplió; se registra y va al backlog del epic con condición de cierre (un chequeo en
  `prepare` o en el procedimiento de despacho, con test). **No se borra del registro ni se
  presenta como cumplida.**
- **I-14 (heredada, defecto del skill):** el bloque del test-writer le manda leer
  `references/documentary-contracts.md`, que su `read_scope` no admite (`skills/**` es
  `implementation`). Hoy lo cubre el contrato de la feature, que cita y aplica la norma.
- **I-8 (heredada, desviación declarada y decidida):** la lectura de la norma por `bash` en el
  AUDIT de T2, registrada en `audit-reading-deviation-2026-10-31.md`; no afectó la sustancia.
- **P-01 y P-02 siguen abiertos y declarados** (información faltante, condición de cierre,
  responsable y clasificación). No se resuelven aquí; el contrato promete documentarlos.
- **N-2 y N-3** quedan como observaciones opcionales aceptadas como límite, no corregidas, para
  no reabrir un producto ya re-verificado.
- **Intento 1 de la suite interrumpido sin veredicto:** se conserva completo en
  `evidence/closing-suite/attempt-1-interrupted/`; no es fallo de la suite ni evidencia de nada.
- **`deferred-hardening` de la spec §7 — seis ítems conservados y transcriptos en `closure.md`
  §4 bis, ninguno aplaza una promesa comprometida:** parser documental universal / formatos
  binarios / corpus de clientes (el piloto usa Markdown sintético); detección semántica
  automática (no sustituye el contraste independiente); generalización estadística o
  comparación de modelos (una muestra sembrada no la acredita); sandbox, vigilancia de accesos
  o prueba de ausencia de escrituras (no son capacidades del mecanismo); reparar I-8–I-13 o
  actualizar la instalación global (requieren sus contratos y autorizaciones); rendimiento,
  cobertura exhaustiva y combinatoria sin consecuencia contractual. **Ninguna exclusión permite
  omitir los tres hallazgos, la revisión del producto ni la aceptación** (spec §7). `closure.md`
  §4 registra además las desviaciones y deudas (I-15, la lectura por `bash` de I-8, el intento 1
  interrumpido, N-2/N-3 y I-14) con su destino.
- **Límites que no se convierten en garantías (PC-15):** la detección es sobre un **desafío
  declarado y sembrado**, no a ciegas; no se acreditan detección infalible, conducta general de
  modelos, errores espontáneos del productor ni fidelidad de un documento de cliente; la
  independencia es **contractual y de alcance**, no aislamiento técnico; el implementer no leyó
  el verificador pero vio nombres de casos, mensajes y valores de aserción al ejecutarlo —
  `pytest` no es un sandbox y no se promete aislamiento; la suite usó `--all` y 5 casos quedaron
  omitidos por variables de entorno ausentes, declarados en el `attempt.json`.
- **Deriva de la instalación global:** los agentes instalados no llevan la obligación documental
  mientras no se publique; publicar es decisión del dueño y este cierre no lo hizo.

**Next feature in queue.** La descomposición del `epic-010-documentary-specialization` queda
completa (010-000, 010-004, 010-001, 010-002 y 010-003 cerradas individualmente), así que **no
hay unidad siguiente en el plan**: lo que falta es la **integración de las cinco features y el
cierre del epic** según `docs/epics/epic-010-documentary-specialization/plan.md`, con sus
criterios de aceptación todavía sin marcar. El epic 010 **no** cierra con esta feature. Sigue en
la cola del epic: I-6, R-A, I-8, I-9, I-10, I-11, I-12, I-13, I-14, I-15 y la publicación
(orden del dueño). Mientras no se publique, todo despacho real sigue necesitando la toolchain del
repositorio (I-9).

## 2026-10-31 — Feature: 010-002-documentary-role-integration (epic 010, orden 3 del plan)

**Cierre técnico declarado y aceptación funcional registrada por mandato; NO aprobado
directamente por el dueño y NO publicado.** `closure.md` declara el cierre con su
medición de suite completa, y `owner-acceptance-2026-10-31.md` registra la aceptación
funcional del entregable y la aprobación de este Memory Bank, ambas ejercidas por el
orquestador bajo el mandato HITL del 2026-10-30 (§1 y §3) que cubre los gates del
epic-010. Contrato: `docs/specs/010-002-documentary-role-integration/spec.md`, pin
`0d630c49…81abc` (v4); plan v4 `3ead624c…1190`. Este cierre no publica, no hace push y
no actualiza la instalación global. La aprobación es recuperable en el estado del
proyecto; el encabezado de `spec.md` conserva la leyenda de borrador (N2 del dictamen
de T8, no bloqueante).

**Qué se cerró.** Un encargo cuyo producto es un documento —relevamiento, mapa de
proceso, historia de usuario— ya tiene **procedimiento operativo** sin inventar
mecanismo: se expresa con los campos que el encargo ya lleva (`objective` y promesas,
`expected_output`, `inputs`/`read_scope`, `write_scope`, `invariants` y alcances,
`evidence_required` con límites y pendientes). **No se creó** agente, rol, etapa,
subfase, campo del estado ni selector documental, y `stack` conserva su significado de
dominio. El procedimiento vive en `skills/cdad-cycle/references/handoff-prompts.md`
(`## Documentary engagement — operating procedure`: siete declaraciones, pasos de
preparación y de re-entry, parada ante superposición con insumos protegidos) y **remite**
a la casa normativa de `010-001` sin reproducirla.

Se incorporó la **aplicabilidad Odoo por rol y por producto o diff real**. Dentro de un
módulo, el trabajo de addon es `models/`, `views/`, `controllers/`, `wizards/`,
`security/`, `data/`, `static/src/`, `__manifest__.py` y el código o recurso funcional
equivalente (imports, hooks, archivos Python de ejecución, informes, `wizard/`,
`report/`); la documentación del módulo —`readme/`, `static/description/`, `README.rst`,
`doc/`— es **producto documental** salvo que el contrato la declare parte del entregable
funcional. La base de decisión es por rol: el architect se ata al producto propuesto en
el contrato y sus alcances (nunca a su propio `write_scope`, que está vacío); el
test-writer, al producto y las promesas que verifica (nunca al hecho de escribir tests);
el implementer, al producto aprobado y su `write_scope`; el reviewer y el orquestador, al
contrato **y al diff real**, que prevalece sobre la etiqueta. Esta frontera delimita
obligaciones y **no** cambia la clasificación de rutas de la política, los permisos ni los
alcances admitidos. Un verificador documental **no** es un test de addon: no exige
`TransactionCase` ni `@tagged`, corre por el runner declarado del proyecto y, si ese
runner no lo cubre, el encargo **declara el límite de evidencia** sin emitir comandos
crudos ni ampliar permisos.

Se cerró la **coherencia del destinatario** en dos niveles con momentos distintos.
Contraste **estático** agente↔rol, en la validación compartida (`validate-request`,
`render`, `validate-packet`, `receive`, `prepare` y reemplazo): `cdad-<role>` exacto o
prefijo completo `cdad-<role>-` con sufijo no vacío; un agente de otro rol no valida ni
produce render válido, y el diagnóstico nombra rol, agente recibido y familia esperada
declarando que el stack no se evalúa. Contraste **contextual** rol/stack/agente, solo en
dos límites: publicación de un request nuevo —ordinaria o por `prepare --replace-packet`—
y registro de un intento nuevo de despacho con `agent` declarado. `--replace-packet`
**rederiva** el agente del rol y del stack vigente y deja de copiar el del predecesor:
un predecesor histórico sin agente produce un sucesor con agente derivado y un cambio de
`stack` produce un sucesor acorde al dominio vigente, sin reescribir bytes históricos.
La regla de presencia quedó explícita: `execution_context` exige `agent`. La distinción
temporal protege la continuidad sin abrir reutilización: recepción de un paquete ya
despachado, repetición idempotente de un registro idéntico y finalización válida del
write-ahead **no** se reevalúan contra el stack vigente; un intento nuevo con agente
declarado sí. Un histórico admitido sin contexto ni agente puede registrar un intento
nuevo sin contraste contextual del destinatario y **sin** derivar ni sustituir agente en
silencio. En la vía nativa la comprobación de publicación es **deber procedimental** del
orquestador; la guarda mecánica pertenece solo al adaptador externo. El esquema publicado
del request (`agent` y `execution_context`, `additionalProperties: false`,
`dependentRequired`) **describe forma** y no sustituye al validador contextual.

**Decisiones relevantes.**

- **Especialización documental por contrato, con los seis roles y los campos
  existentes.** Motivo: el transporte actual expresa producto, fuentes, producto
  editable, verificadores protegidos, evidencia y límites sin multiplicar resolución,
  clasificación y distribución. Trade-off aceptado: la obligación vive en superficies
  compartidas —fuentes de rol, cinco bloques estáticos de `packets/roles/`, referencias
  de despacho, cinco skills Odoo con su inventario de referencias y los 22 agentes
  derivados— y ninguna sustituye a otra; el generador **no** compone la tabla §2 de
  `SKILL.md`, que se corrige a mano.
- **La frontera de addon es una delimitación de obligaciones, no un permiso.** Su casa
  única es `skills/odoo-expert/SKILL.md` (`## Addon work vs. module documentation`) y los
  demás consumidores la citan; el architect conserva conocimiento funcional, criterio de
  configuración primero y `VERIFY`, y solo se le exigen inventario core/OCA y entorno de
  pruebas cuando propone **modificar** un addon. Trade-off declarado: la palabra clave no
  acredita la legitimidad de una exclusión; quien decide es el contrato o el diff, y un
  addon oculto bajo etiqueta documental se informa y **bloquea** su aceptación como
  documental puro, sin permiso retroactivo.
- **Dos niveles de coherencia en lugar de un contraste único.** Se descartó validar solo
  al despachar —dejaría renderizar agentes de otro rol— y se descartó comparar el stack
  vigente en toda lectura —invalidaría continuidad histórica legítima—. Trade-off
  aceptado: un cambio de `stack` puede bloquear un intento nuevo del paquete anterior sin
  invalidar por ese motivo su recepción, su repetición idéntica ni la finalización de su
  write-ahead; el reemplazo legítimo publica un sucesor rederivado. Consecuencia
  registrada: **N7**, un paquete `prepared` sin otra obsolescencia queda sin salida
  directa tras cambiar el stack; se acepta **fail-closed** con tres salidas legítimas
  (restituir el `stack`, producir la obsolescencia legítima o retirar con `withdraw`).
- **Garantía por construcción en las dos vías públicas de publicación.** La preparación
  ordinaria y el reemplazo publican el agente derivado; la verificación observa el valor
  publicado. No se atribuye a `prepare` una rama de rechazo de agente inyectado que su
  interfaz pública no permite alcanzar.
- **El esquema declara los campos admitidos y su dependencia estructural**, preservando
  la admisión histórica sin ambos campos y la exclusión de `agent` del render entre
  requests válidos. Trade-off: no se promete paridad total JSON Schema↔CLI contextual
  —el esquema carece de archivos, estado y autoridad— y esa paridad queda en
  `deferred-hardening`.
- **Un verificador documental se ejecuta por el runner declarado del proyecto.** Precisión
  incorporada al cerrar B2 (P-5, no presente en la spec original, declarada como tal en la
  re-revisión): evita que la prohibición de comandos crudos del test-writer obligue a
  fabricar un test de addon para un verificador documental, y prohibe que la salida sea
  ampliar permisos.

**Evidencia.** Cuatro pasadas de `plan-review` (v1 con dos bloqueantes —aplicabilidad
Odoo fuera de los roles sin escritura de producto, y promesa contradictoria de
selección—, v2 sin bloqueantes con N1–N4, v3 con un bloqueante nuevo —el reemplazo copiaba
el agente—, v4 sin bloqueantes y recomendación de aprobación). AUDIT aprobado con
resolución de alcance. RED/GREEN por tarea: T4 con `13 passed` en los grupos
`TestEngagement`, `TestOdooApplicability`, `TestDispatchDoctrine` y `TestDistribution`, sin
tocar tests; T6 con la derivación canónica única, los dos contrastes y la regla de
presencia en `cdad_packet.py` y las dos propiedades del esquema. Review de T8 con **tres
bloqueantes**: **B1** —los adaptadores nativos prometían un rechazo mecánico inexistente—,
**B2** —los deltas Odoo de reviewer, implementer y test-writer conservaban la batería de
addon incondicional— y **B3** —el registro de I-10 omitía que el registro del despacho
corrió durante la restitución—. Los tres se cerraron **con los controles escritos antes de
la corrección** (`735d977c`: 13 archivos, +106/−30) y `review-002.md` los declara
**B1–B3 cerrados, sin bloqueantes nuevos**, con ocho mediciones propias (58 passed,
`make agents` ×2 con hash idéntico, `diff -rq` sin diferencias, `git diff … -- tests`
vacío, `validate-state` VALID).

Suite de cierre en **dos intentos, ambos conservados**: el intento 1 (`35b81093`) dio
**rc=1 — `4 failed, 1914 passed, 5 skipped`** en 1:06:07 con `canary_delta_lines: 18`, y
encontró **cuatro regresiones estructurales** que el resto de la verificación no había
ejecutado, todas introducidas por esta unidad en superficies compartidas: `005-006` PD-10
(la fila que invoca el CLI instalado quedó en la 473, fuera de la ventana `(444, 464)`,
por +9 líneas netas en `SKILL.md` §3.1), dos controles de `006-002` PD-2(b) (la
asociación `subagent_type` ↔ mapeo quedó partida por un salto de línea) y `F007` del
validador consolidado (el rewrap eliminó «resolve the stack»). Se corrigieron en
`cc6dad54` (5 archivos, +29/−42) **sin editar ningún test**. El intento 2 (`d37227ea`,
`--evidence-root .cdad/evidence/010-002-closure-2`) dio **rc=0**, **1923 nodeids**,
`1918 passed, 0 failed, 0 errors, 5 skipped` en 1:10:04, `dirty 1` y
**`canary_delta_lines: 0`**; los 5 skips son los condicionados por entorno ya declarados
en el cierre de `010-001`. Verificación de la unidad: módulo `29 passed`, propiedades
`7 passed` (semilla `20261031`), generador + `010-001` + techo estático `23 passed`,
aceptación hermética `pd8b` `1 passed`; `make agents` ×2 con hash idéntico
(`7f9c2d65…`), 22 agentes, ninguno editado a mano. Fuentes:
`docs/specs/010-002-documentary-role-integration/{spec.md, plan.md, closure.md,
closure-suite-attempt-001.md, owner-acceptance-2026-10-31.md, owner-approval-2026-10-31.md,
review.md, review-002.md, review-fix.md, review-fix-002.md, test-audit.md,
tdd-t4-green.md, tdd-t6-green.md, tdd-t7-properties.md,
deviation-green-accreditation-2026-10-31.md}`.

**Deuda técnica detectada.**

- **`deferred-hardening` de la spec §9 (seis ítems, ninguno aplaza una promesa
  comprometida):** validación semántica automática universal (la estructura no demuestra
  fidelidad; sigue la revisión independiente); paridad total JSON Schema↔CLI contextual
  (el esquema carece de archivos, estado y autoridad); sesiones vivas en ambos runtimes o
  en una instancia Odoo (se acreditó integración distribuible y fixtures aislados);
  sellado criptográfico histórico de `agent` o snapshot nuevo de `stack` (requeriría otro
  contrato y transporte); guarda mecánica nueva para variantes ausentes en la vía nativa
  (se comprometió doctrina procedimental); cobertura exhaustiva, rendimiento y
  combinatoria sin consecuencia contractual. Registros de disposición en `closure.md` §8.
- **I-10 (nuevo, defecto del mecanismo): la identidad del paquete no está pineada a sus
  fuentes de instrucción.** `render_packet` lee `packets/{common,roles/<rol>,
  substages/<rol>-<subfase>}.md` del árbol vivo en cada corrida, así que un encargo
  autorizado a escribir `skills` invalida su propio paquete en cuanto el trabajo aterriza.
  El GREEN de T4 modificó `packets/roles/implementer.md` y `record-dispatch` y `receive`
  dejaron de reconocer un paquete **no alterado**. Se acreditó con el árbol restituido a
  los bytes que la cabecera declara (`d93b44e4…`, recuperables de `0d935bc8`),
  restaurándolo de inmediato y sin tocar `PACKET.md` ni `REQUEST.json`; los sellos
  (dispatch `09:45:32.48`, `received_at` `09:45:47.98`, receipt `09:45:48.006`, bloque de
  rol `09:45:48.129`, entrega `09:45:58`) son consistentes con esa secuencia, que corre en
  un solo script con `trap` y por eso no deja huella propia. **Es una excepción a una
  guarda fail-closed, no práctica reutilizable:** una recurrencia exige corregir I-10 o una
  decisión del dueño. Documentado en `deviation-green-accreditation-2026-10-31.md` y
  verificado por la re-revisión; en el backlog con dos correcciones posibles (verificar
  los `sha256` declarados y fallar «instruction source drifted», o comparar contra un
  render pineado al conjunto declarado).
- **I-11 e I-12 (nuevos, oráculos heredados de otras unidades):** `005-006` PD-10 ubica los
  puntos de cableado del CLI por rango de líneas de `SKILL.md` —la fila estaba en el
  último renglón de la ventana—; `006-002` PD-2(b) exige dos conceptos en la misma línea y
  a ≤80 caracteres. Ambos fallan con un rewrap legítimo aunque la promesa esté intacta.
  Condición de cierre registrada: localizar por contenido y comparar por bloque
  normalizado, en unidades propias sobre esos contratos.
- **El canario no distingue la suite de otro gestor de agentes.** La deriva de 18 líneas del
  intento 1 era el servidor de OpenChamber reescribiendo el agente instalado
  `cdad-implementer.md` de su propia instalación (journal `13:42:29/36`), no una escritura
  de la suite. El intento 2, en una ventana sin esa escritura, dio `0`. El canario mide el
  entorno; el límite queda declarado.
- **Deriva de la instalación global, declarada y no oculta:** los 22 agentes derivados **no
  alcanzan la instalación global** mientras no se publique. Hasta entonces la obligación
  llega por el paquete y por la toolchain del repositorio, no por el agente instalado.
  Publicar es decisión del dueño; esta unidad no publica ni hace push.
- **Heredados sin cambios:** **I-8** (el test-writer no puede leer sus propios
  `instruction_sources`: `skills` es `implementation_root` y el guard deniega; se repitió en
  T7, que leyó su doctrina por bash y lo declaró) e **I-9** (dos copias del skill componen
  paquetes distintos, con el CLI instalado declarando hashes viejos). **N1/N2/O4** de
  `010-001` siguen diferidos al piloto; **O2/O4** de esta unidad (condición «addon code» más
  estrecha que la frontera amplia de `odoo-expert`, y método de comprobación de publicación
  del agente sin fijar) quedan como nits diferidos, sin habilitar ninguna rebaja. También
  queda **O1** de la re-revisión: `docs/epics/epic-010-documentary-specialization/execution.md`
  sigue describiendo la acreditación como una comparación y conviene alinearlo.
- **Límites que no se convierten en garantías:** un verde estructural —incluidos los 36
  tests de la unidad— **no** acredita fidelidad semántica de un documento real ni conducta
  efectiva de modelos; los contrastes son mecánicos en el CLI y en el adaptador externo y
  solo procedimentales en la vía nativa; el esquema describe forma; la aceptación funcional
  es de la autoridad que aprueba, aquí ejercida por mandato.
- **Lección de proceso:** **los oráculos existían; lo que falló fue ejecutarlos.** Una
  unidad que edita `SKILL.md` o los adaptadores debe incluir en su verificación los
  oráculos de esas superficies (`005-006` PD-10, `006-002` PD-2b, `F007` del validador
  consolidado), no solo los de su propio contrato. La suite de cierre fue el único control
  que los miró.

**Next feature in queue.** `010-003-documentary-pilot` (epic 010, orden 4;
`depends_on: 010-001 y 010-002`, ambas cumplidas): es donde se acredita lo que esta unidad
**no** acredita —fidelidad semántica de un entregable real, detección de defectos
estructurales y semánticos con evidencia independiente, y conducta efectiva de modelos— y
donde pueden absorberse N1/N2/O4 de `010-001` y O2/O4 de esta unidad. El piloto **no**
cierra la épica por sí solo, y publicar la instalación sigue sin ser requisito de arranque
pero tampoco está hecho: mientras no se publique, todo despacho real sigue necesitando la
toolchain del repositorio (I-9) y los agentes instalados no llevan la obligación.

## 2026-10-31 — Feature: 010-001-documentary-contracts (epic 010, orden 2 del plan)

**Cierre técnico declarado y aceptación funcional registrada por mandato; NO aprobado
directamente por el dueño y NO publicado.** `closure.md` declara el cierre con su
evidencia de suite completa, y `owner-acceptance-2026-10-31.md` registra la aceptación
funcional del entregable y la aprobación de este Memory Bank, ambas ejercidas por el
orquestador bajo el mandato HITL del 2026-10-30 (§1 y §3) que cubre los gates del
epic-010. Contrato: `docs/specs/010-001-documentary-contracts/spec.md`, pin
`9bf17a39…c94da`, aprobado el 2026-10-31 por el mismo mandato; plan v4
`cb3c25a8…0265`. Este cierre no publica, no hace push y no actualiza la instalación
global.

**Qué se cerró.** Un encargo cuyo producto es un documento —relevamiento, proceso,
historia de usuario— dejó de depender de criterios inventados por encargo. Existe una
**casa normativa única** en `skills/cdad-cycle/references/documentary-contracts.md`
(188 líneas, ocho secciones) que fija: las cuatro categorías obligatorias como
criterio y no como formato (evidencia, propuesta, contradicción, pendiente, con sus
distinciones); el localizador mínimo por tipo de fuente y el tratamiento de fuentes
inaccesibles, mutables o insuficientes; la clasificación de pendientes bloqueantes y
no bloqueantes con sus datos mínimos y la prohibición de rebaja unilateral; las cuatro
declaraciones de todo encargo documental (fuentes autorizadas, producto editable por
rutas, verificadores e insumos de aceptación protegidos, evidencia esperada y límites
de verificación); la regla **«quien produce no modifica su oráculo»**; las fronteras
documentales de los seis roles; y los **dos registros** del cierre, con el límite
escrito de que la presencia de secciones, etiquetas, archivos o referencias
resolubles **no demuestra fidelidad, suficiencia ni verdad semántica**.

Las obligaciones viajan por **puntero breve, no por copia**: las seis fuentes de rol
(`sources/roles/{architect,implementer,test-writer,reviewer,scribe,orchestrator}.md`),
los cinco bloques estáticos de `skills/cdad-cycle/packets/roles/` y los 22 agentes
derivados de ambos runtimes (11 × 2, variantes Odoo incluidas) declaran su obligación
en sus propias palabras y nombran la referencia. La alineación del contrato del
implementer se completó también en las tres superficies instalables que la tabla de
roles publica (`SKILL.md` §2, `handoff-prompts.md`, `sub-agent-strategies.md`).

**Decisiones relevantes.**

- **Una referencia dentro de `cdad-cycle`, no un skill ni un agente nuevo.** El ciclo
  ya distribuye referencias y ya obliga por puntero, así que la norma entra por la
  infraestructura existente. Motivo: no agregar roles, etapas, mecanismos de aprobación
  ni permisos por defecto (PC-16). Trade-off aceptado: la obligación depende de **dos
  superficies distintas** —fuentes de rol y bloques estáticos— más la regeneración de
  agentes; ninguna de las dos es sustituible por la otra, y el generador no compone la
  tabla §2 de `SKILL.md`, que hubo que corregir a mano.
- **Categorías como criterio, no como formato.** Imponer cuatro secciones o una tabla
  universal habría fabricado instancias ficticias; se exige distinción verificable con
  encabezados, etiquetas, columnas o formulación inequívoca, y el encargo puede fijar
  una forma más específica cuando forma parte de su promesa observable. Trade-off
  declarado: la comprobación automática de etiquetas **no** demuestra que la
  clasificación sea correcta.
- **Localizador mínimo por tipo de fuente, sin campos nuevos en el esquema.** Cada
  respaldo permite recuperar la fuente examinada y el fragmento usado (ruta + líneas o
  sección + revisión o snapshot; identificador del mensaje o minuta + contexto;
  URL + ubicación + captura recuperable y fecha). Motivo: reproducibilidad práctica sin
  inventar una protección por hash por insumo. Trade-off: una URL viva con su fecha,
  sin el contenido examinado, **no** se acredita como respaldo.
- **Pendientes clasificados por su efecto sobre el contrato, no por su visibilidad.**
  Un pendiente bloquea cuando impide verificar una postcondición o un criterio de
  aceptación; **también** cuando su impacto sobre una obligación aún se desconoce («no
  conocer el efecto no es evidencia de que ninguna obligación se toque»). Una
  contradicción solo permanece si la promesa es documentar posiciones divergentes, y
  debe resolverse si lo prometido es una definición operativa que depende de ella.
  Trade-off: se acepta que un entregable pueda quedar honestamente bloqueado en vez de
  cerrarse por reclasificación.
- **Frontera producto autorizado / fuentes / verificadores.** Compartir la
  clasificación `docs` no convierte un archivo en producto editable: fuentes, contrato
  de aceptación, verificadores y plantillas usadas como oráculo quedan fuera del GREEN,
  y una superposición o una ambigüedad sobre qué papel juega un archivo detiene esa
  parte. La regla «quien produce no modifica su oráculo» gobierna igual código y
  documento. Trade-off: un cambio legítimo del oráculo vuelve al rol competente y, si
  altera el contrato, a aprobación; no se resuelve desde GREEN.
- **Dos registros que nunca se sustituyen.** Control automático/estructural (qué se
  ejecutó, resultado, alcance, límites) y revisión semántica independiente (qué
  afirmaciones y fuentes se examinaron, hallazgos, abstenciones). Un recibo de
  transporte o la aceptación estructural de un paquete no acreditan revisión semántica;
  una obligación textual o un paquete no son un sandbox.
- **El implementer admite producto documental expresamente encargado sin ampliar
  defaults.** Redacción final: «implementation product (code, or a documentary
  deliverable the engagement expressly commissions)», conservando la prohibición
  literal sobre tests y sin tocar la fila del refactorer.

**Evidencia.** Gates registrados: spec y plan (`5b488a5e…`, con tres pasadas de
`plan-review`), AUDIT (`593f34ea…`, `test-audit.md` y `audit-approval-2026-10-31.md`),
RED (`tdd-red-t2`: 11 tests, **64 fallos por aserción, 0 errores**), GREEN T3
(`3344526e`: referencia + seis fuentes; grupos A–C verdes, D rojo por diseño), GREEN T4
(`2a918b72`: cinco bloques + 22 agentes regenerados por `make agents`, 27 archivos),
review (`bb7d63bb…`) y review-fix (`71c2a7e2`: cuatro archivos bajo `skills/`). Review
independiente con **dos bloqueantes**: **B1** —la norma omitía dos reglas de
clasificación de D3, y el verde de los 11 tests no lo detectaba porque comprobaba
conceptos, no cobertura semántica— y **B2** —el contrato del implementer quedaba
dividido entre `SKILL.md` §2 / `handoff-prompts.md` / `sub-agent-strategies.md` y las
fuentes de rol con sus agentes—. `review-002.md` declara **B1 y B2 cerrados**, O2 y O3
incorporadas y **sin bloqueantes nuevos**; quedan los nits N1 y N2. Distribución:
`make staging` dos veces con bytes idénticos (`9f556681…`, 23 archivos), instalación
aislada con `cmp` sobre la referencia y bytes de los 22 agentes, techo estático
**3709 / 12000** sin elevar. Gate de cierre (quien cierra corre la suite, un solo
intento completado): `scripts/cdad-suite.py close --all`, **1887 nodeids** sobre el
commit `6c5b5a8c`, **rc=0**, `1882 passed, 5 skipped in 4527.94s`, `dirty 1`,
`canary_delta_lines=0`; los 5 skips son integraciones preexistentes condicionadas por
variables de entorno, ajenas a la unidad y ninguna es un pase. Tests del feature:
`tests/test_010_001_documentary_contracts.py`, **11 tests** en cuatro clases
(`TestPromiseA`…`TestPromiseD`); medido por el scribe al redactar este borrador:
`Ran 11 tests in 10.409s — OK`, y techo `3709/12000`. Después de la medición, `HEAD`
es `a3d11cf5`, cuyo único cambio es `backlog.md` del epic (+3 líneas), sin archivo de
producto, test ni instalador. Fuentes: `docs/specs/010-001-documentary-contracts/`
`{spec.md, plan.md, closure.md, owner-acceptance-2026-10-31.md, review.md,
review-002.md, tdd-t3-green.md, tdd-t4-green.md, tdd-t5-review-fix.md}`.

**Deuda técnica detectada.**

- **`deferred-hardening` de la spec §7 (cinco ítems, ninguno aplaza una promesa
  comprometida):** parser/linter general para cualquier formato documental (no hay
  promesa de interpretación automática universal); detección automática de verdad o
  contradicciones semánticas (no es acreditable por presencia estructural ni puntajes);
  protección mecánica adicional por insumo (requiere diseño de esquema no autorizado;
  la separación contractual sí queda comprometida); formatos binarios y captura genérica
  de fuentes externas (el alcance inicial es Markdown pequeño e insumos autorizados);
  cobertura exhaustiva, rendimiento y combinatoria sin consecuencia contractual. Los
  registros de disposición están en `closure.md` §6.
- **N1** —«only» en la regla de contradicción (`documentary-contracts.md:81`): es más
  estricto que D3 y nunca habilita una rebaja; diferido al piloto. **N2** —«Expected
  output: implementation code» (`handoff-prompts.md:377`): descripción de salida, no
  permiso; la línea de permiso (L372) es la que gobierna. **O4** —solapamiento de
  6-gramas entre fuentes de rol y referencia: la medida contractual de PC-13 pasa y su
  origen es la tabla de PC-08. Los tres quedaron registrados en
  `docs/epics/epic-010-documentary-specialization/backlog.md`.
- **Deriva de la instalación global (F011), declarada y no oculta:** `install.sh
  --check` rc=1 con **52 archivos** en deriva (10 por cada uno de los tres árboles de
  `skills/cdad-cycle` + 11 por cada uno de los dos árboles de agentes) y `make validate`
  rc=2 con F011 como único FAIL. Es deriva de **publicación**, no una regresión: la
  instalación aislada verificó los bytes correctos. Mientras no se publique, los roles
  reciben la obligación documental **por el paquete** y no por el agente instalado.
  Publicar es decisión del dueño.
- **I-9 (defecto de la toolchain, origen de una desviación):** dos copias del skill
  componen paquetes distintos —`prepare` arma los bloques desde la raíz del CLI que lo
  ejecuta—, de modo que un paquete compuesto por el CLI instalado declara hashes viejos;
  el reviewer lo rechazó con `validate-packet` rc=2 (fail-closed correcto, 1 despacho
  consumido sin producto). Mientras tanto, el orquestador usa el CLI del proyecto.
- **I-8 (heredado, sigue abierto):** el test-writer tiene denegada la lectura de
  `skills/**`, que incluye la doctrina de subfase que su paquete declara como fuente de
  instrucción; el AUDIT y el RED la leyeron con `cat` y lo declararon. Corregir permisos
  de agentes generados exige su propio contrato.
- **Desviaciones de proceso registradas:** aprobación aplicada antes del último
  `record` de `plan-review-003` (bytes restituidos, digests `9bf17a39…`/`cb3c25a8…`
  recuperados exactos; orden correcto: registrar la entrega antes de mutar el contrato);
  checkpoint entre `begin` y `record` en el tercer `plan-review` (re-despacho bajo
  `begin` nuevo, attempt 12); `write_scope` mecánico más ancho que el diff en T3 (la
  política de rutas solo admite rutas exactas declaradas); volcado de fuentes en
  mensajes de fallo del RED (oráculo sin cambio de concepto, `assertIn`→`assertTrue` en
  mensajes); H-0 del AUDIT descartada con evidencia (comparaba dos archivos distintos);
  estado heredado de `010-004`/`009-002` limpiado al abrir la unidad; diversidad de
  modelos con reviewer distinto del implementer, y test-writer e implementer
  compartiendo el modelo configurado por el runtime en sesiones separadas.
- **Límites que no se convierten en garantías:** un verde estructural —incluido el de
  los 11 tests— no acredita fidelidad semántica (B1 lo demostró: la regla faltaba y el
  verde seguía); todos los recibos de la unidad quedaron `semantic_status: pending`
  (ningún recibo aprobó un gate); la aceptación funcional es del usuario/dueño que
  aprueba, ejercida aquí por mandato; la fidelidad de un documento real corresponde al
  piloto `010-003`. Al redactarse este borrador, `closure.md` y
  `owner-acceptance-2026-10-31.md` estaban **sin commitear**; su materialización es del
  orquestador.

**Next feature in queue.** `010-002-documentary-role-integration` (epic 010, orden 3
del plan; `depends_on: 010-001`, ya cumplida por esta unidad): el orquestador debe poder
encargar trabajo documental al rol correspondiente por el flujo canónico, sin perder su
dominio ni ampliar permisos. Después, `010-003-documentary-pilot` (orden 4), que es
donde se acredita la detección de defectos semánticos en un entregable real y donde
pueden absorberse N1/N2/O4. Publicar la instalación **no** es requisito de arranque,
pero mientras no se publique todo despacho real sigue necesitando la toolchain del repo
(I-9) y los agentes instalados no llevan la obligación.

## 2026-10-31 — Feature: 010-004-packet-dispatch-ergonomics (epic 010, unidad 2/5)

**Cierre técnico declarado; NO aprobado.** `closure.md` declara el cierre de la
unidad con su evidencia de suite completa; la aprobación del cierre y del Memory
Bank es del dueño y publicar es una decisión separada. Contrato:
`docs/specs/010-004-packet-dispatch-ergonomics/spec.md`, pin
`fc6b2ccc…5d64`, aprobado por <owner> el 2026-10-30.

**Qué se cerró.** El encargo dejó de depender de retranscribir su cuerpo y el rol
dejó de inferir su contexto de ejecución: `render --route C` emite solo una
identificación (declaración + bloque JSON de 8 campos) que no reproduce
instrucciones, objetivo, entradas, scopes ni cuerpo, y exige request publicado,
contexto v2 canónico y `PACKET.md` completo verificado antes de emitir; toda
preparación nueva usa v2 y declara el localizador
`.cdad/executions/<execution_id>/execution.json` en request y cabecera; la vía
implícita v1 sin policy quedó cerrada. El intake de rol ahora declara que el
cierre JSON no termina el paquete, que la comparación va del marcador al final, y
rechaza la mezcla A+C. Doce postcondiciones (PC-01..PC-12), cuatro promesas de
problema y la de distribución.

**Decisiones relevantes.**

- **C emitida por el renderer común, no un conector nuevo.** Reutiliza la ruta C
  existente y evita inventar capacidades del runtime; se acepta explícitamente que
  C evita retranscribir pero **no prueba recepción** (spec §2.1, §4.7).
- **C es v2-only y ligada al request publicado.** El contexto v1 recibe diagnóstico
  explícito; una copia byte-idéntica fuera de `.cdad/packets/<packet_id>/` no puede
  emitir identificación. Trade-off: se conserva la diferencia de preámbulo entre
  `validate-packet` (archivo completo, sin prefacio) y las otras dos superficies, en
  vez de unificar comparadores (§4.4).
- **Localizador restringido y compartido, no rutas arbitrarias.** El campo es
  opcional en el esquema (admite histórico) pero obligatorio en toda publicación
  nueva; la matriz de §4.1 rige igual para `render`, `validate-request` y
  `validate-packet`, con rechazo del histórico sin argumento explícito y sin
  fallback por identidad. Trade-off: desde otro directorio hay que declarar la raíz
  y pasar argumentos válidos allí; una raíz explícita no reinterpreta los argumentos.
- **Laguna v1 activo no terminal: diagnóstico y escalación al dueño.** No hay ruta
  CLI terminal existente (incluido `prepared`); se declara la laguna en vez de
  prometer un procedimiento o inventar migración/withdraw v1 (§4.1, §4.5, PC-07b,
  N-2).
- **Precedencia de diagnósticos de configuración** (decisión del dueño,
  `decision-diagnostic-precedence.md`): cuando coexisten policy/autoridad/aprobación
  inválida y contexto v1, se emite primero la causa accionable de configuración; el
  rechazo por contexto v1 se conserva íntegro (rc≠0, sin efectos, sin conversión).
  No crea jerarquía general ni reabre la spec; N-4/N-5/N-6 siguen postergados.

**Evidencia.** Review independiente inicial: 4 bloqueantes (B1 intake A+C/v2, B2
paquete v1 activo con "complete or fail", B3 PC-10/11 sin procedimiento, B4 sin test
del localizador del sucesor), 3 requeridos no bloqueantes (R1/R2/R3) y 4 opcionales;
reverificación T6 (attempt 34) los declara **B1–B4 CERRADOS**, sin bloqueantes
nuevos; R-A y R-B resueltos en `review-fix-rar-b.md` (attempt 35, commits
`28991b4a` —comentario de `prepare()`, 8 líneas— y `6869301f` —una línea en
`project-start.md`—). Tests del feature: 7 archivos, **22 tests**; focales
**30 passed in 43.62s** (selección de 6 archivos + `test_cdad_generate.py`; excluye
a propósito `t5_properties`, 2 tests verdes en su propio gate). Gate de cierre
(quien cierra corre la suite, un solo intento completado): `--all` 1876 nodeids,
commit `daace667`, **rc=0**, `1871 passed, 5 skipped in 3668.03s`, `dirty 1`,
`canary_delta_lines=0`; los 5 skips son integraciones preexistentes por variables
de entorno, ninguna cubre una PC de esta unidad. Un intento previo quedó
interrumpido por el límite de tiempo de la herramienta (63 % de la selección, sin
`rc`): no se usa como medición de aceptación. Todo recibo de la unidad quedó
`semantic_status: pending`: recibir no aprobó ningún gate. Fuentes:
`docs/specs/010-004-packet-dispatch-ergonomics/{closure.md,review.md,review-verification.md,review-fix-rar-b.md}`.

**Deuda técnica detectada.**

- **D-1 / publicación (R1):** «La unidad queda cerrada en el repositorio, NO vigente
  en la instalación». La copia instalada conserva el comportamiento anterior y
  rechaza estos paquetes por esquema cerrado; hashes medidos tras el fix R-A: repo
  `d62278a1…` vs. instalación `171fcd14…` en `~/.config/opencode`, `~/.agents` y
  `~/.claude`. Publicar es decisión del dueño; ninguna afirmación de vigencia en el
  CLI instalado puede sostener un cierre o un despacho. **Resuelta el 2026-10-31:** publicada con
  aprobación del dueño; `--check` rc=0 y `cdad_packet.py` sha256 `d62278a1…` idéntico en el repo y en
  los tres árboles instalados (`closure.md` §10).
- **R-A endurecimiento diferido:** `--replace-packet` y `--resume-packet` no pasan
  por `_reject_active_v1_packet`; con un paquete v1 activo rechazan con el
  diagnóstico de contexto inexistente en vez de nombrar el bloqueo y escalar. Es
  seguro (rc=2, sin efectos) pero no accionable; requiere unidad propia con su test
  (backlog de la épica).
- **I-8:** el test-writer no puede leer sus propios `instruction_sources` (`skills`
  es `implementation_root` y el `read_scope` del rol no lo incluye); el rol se
  detiene y reporta —correcto— pero la instrucción sigue inaccesible. Fuera de
  alcance; tres salidas registradas, sin unidad asignada.
- **R2 (clase I-6 abierta):** la fila 3 de la matriz no distingue un request
  histórico de uno nuevo sin localizador; un paquete nuevo publicado por la copia
  instalada pasa con `--execution-context` y C puede emitir identificación con
  `execution_context` aunque el request no lo declare. El caso quedó corregido;
  cerrar la clase exige un gate del orquestador con su propio contrato.
- **`deferred-hardening` de la spec §10 (ocho ítems, ninguno aplaza una promesa
  comprometida):** exportación independiente del mensaje recibido por cada runtime
  (capacidad pendiente de verificar); conexión mecánica renderer→herramienta nativa
  (requiere superficie demostrada); atomicidad entre validación y
  lectura/transmisión posterior (ventana conservada); unificación del tratamiento de
  preámbulos (diferencia de §4.4 conservada a propósito); endurecimiento exhaustivo
  de diagnósticos ajenos al cambio; nuevas restricciones generales sobre enlaces
  internos o rutas explícitas históricas (controles existentes conservados);
  interoperabilidad entre versiones instaladas distintas (PC-12 compromete el
  consumidor actualizado aislado, no un protocolo de negociación); rendimiento y
  variantes equivalentes adicionales (sin promesa ni necesidad evidenciada).
- **Límites declarados que no se convierten en garantías:** R3 — las guardas
  documentales comprueban tokens estables y su supervivencia en los derivados, no
  acreditan obediencia de un modelo (la mutación por inversión semántica de B1 siguió
  en verde); **F011 medido y no oculto** — `make validate` sigue en 182 PASS / 1 FAIL
  (`rc=2`), FAIL único en F011, drift preexistente y ambiental: la condición de
  cierre es «declarado», no PASS; **fidelidad del recibo del attempt 32** — el recibo
  (`5c5293e8…`, 2.811 B) acredita la entrega y la identidad del intento, **no el
  informe íntegro**, restituido aparte en `review-fix-t6-report.md` con procedencia
  declarada.
- **Desviaciones de proceso registradas (no ocultas):** el AUDIT submidió el universo
  de fixtures (2 expectativas nombradas vs. 105 archivos y 64 fallos en 15 archivos,
  `fixture-impact-inventory.md` §0); un encargo del POST-AUDIT correctivo acotó los
  cambios a una sola celda y dejó tres oráculos residuales (defecto del orquestador
  que redactó el encargo, corregido en `scope-correction-residual-oracles.md`); dos
  `record` sin sesión acreditada, sin inventar datos de procedencia.
- **Archivo no rastreado ajeno:** `docs/specs/010-000-continuity-relative-root/discovery.md`
  sigue `untracked`; es preexistente y ajeno a esta unidad, no se borró ni se movió.

**Next feature in queue.** `010-001-documentary-contracts` (epic 010, orden 2;
`depends_on: 010-004`, ya satisfecha por esta unidad). Al cerrarse el Memory Bank y
aprobarse el cierre, `010-004` pasa a `done` y `010-001` queda desbloqueada: su
Discovery debe abrirse desde el estado coherente de la épica. Publicar la
instalación **no** es requisito de arranque, pero mientras no se publique, todo
despacho real sigue necesitando la toolchain del repo (R1).

## 2026-10-29 — Feature: 010-000-continuity-relative-root (epic 010)

**Cierre local aprobado por <owner>:** «cierra 000 y continúa con los siguientes».
Con `.`, con una raíz relativa o por symlink al mismo proyecto, la continuidad y
los paquetes rechazaban trabajo válido: el candidato resuelto se comparaba con
la raíz sin resolver. La corrección canonicaliza la raíz en los bordes; conserva
referencias, cuerpo durable, digests e identidad relativos (PC-04). Producto:
`3842e18`; tests corregidos: `6e71e78`. No se adopta un ADR nuevo.

**Decisiones.** D1: canonicalizar la raíz en los bordes, no sólo el argumento del
CLI; conservar las entradas programáticas. D2: mantener containment y separar
su deuda; `update.references` conserva el control léxico (PC-07). D3: validar el
consumidor instalado aislado sin modificar la instalación global.

**Evidencia.** Review independiente sin bloqueantes (6 opcionales, 2
abstenciones). Suite completa **por composición, no una corrida única verde**:
la original conserva rc=1 (8 failed, 1624 passed, 5 skipped, 217 errors); sus
225 casos se recuperaron en 23 lotes rc=0 sobre fuente equivalente, sin cambiar
producto ni tests: **1849 passed / 5 skipped**. Staging, instalación aislada,
`--check` (393 grupos) y `make validate`: rc=0. A3 aislado usa el patrón público;
sanitización privada sobre el checkout real: 68 PASS / 0 FAIL. El drift de la
instalación global sigue visible, sin reparación. Fuentes:
`docs/specs/010-000-continuity-relative-root/{closure-evidence,full-suite-recovery,isolated-validation,review}.md`.

**Deuda conservada.** Los cinco `deferred-hardening`: containment resuelto de
`update.references`, TOCTOU de symlinks/concurrencia, fallos de disco, nuevas
plataformas/rendimiento/fuzzing y refactor general de consumidores de rutas.
Los seis opcionales del review se difieren conforme al cierre aprobado: O1
verify-begin relativo; O2 checkpoint API con symlink; O3 bytes del cuerpo con
symlink; O4 test_D siempre aislado y scripts comparados por bytes; O5 ValueError
de helpers privados; O6 lista preexistente de ADR Proposed desactualizada.
Las sondas no convierten deuda en garantías. Se conservan la desviación 17/18,
el reviewer23 invalidado y la extracción de interfaz detenida por cuota.

**Límite del scribe25.** El original acredita cmp de render vs PACKET.md, pero
sólo cotejo por campos del prompt recibido; no se atribuye igualdad por bytes
de esa entrega (I-4). Su diff-stat fue incorrecto y no se incorpora como hecho.
El resultado original queda preservado, sin corregirlo.

**Siguiente:** `010-004-packet-dispatch-ergonomics`, antes de 010-001, 010-002 y
010-003, desde `observations-packet-dispatch.md`. Sin instalación global. El
pedido posterior «y push a 000» autoriza publicación sólo tras comprobar el
historial saliente; no autoriza publicar trabajo ajeno acumulado.

---

## 2026-10-29 — Cierre de epic-009-installer-updates (2/2)

Overlay del instalador (009-001) y emisión V2 estática/derivada (009-002) cerrados. Gate final sobre `1772563`: **1844 passed / 5 skipped / 0 failed**, limpio y atribuible; runtime OpenCode 2.2.0 y upgrade conservando modelos verificados en arena. `make validate` 68/68 y `--check` PASS (414 grupos). Detalle y deuda: `docs/epics/epic-009-installer-updates/closure.md`. Sin push ni instalación del HOME real para 009-002. Siguiente trabajo solicitado: documentación pública y planificación de ejecución eficiente, sin mezclarlo con este fix.

---

## 2026-10-28 — 009-002: el generador emite frontmatter V2 de OpenCode

**009-002 cerrada.** Gate GREEN sobre `1772563`: **1844 passed, 5 skipped, 0 failed**, árbol limpio, atribuible, canario 0. `scripts/cdad-generate.py::oc_frontmatter` emite la forma V2 (`permissions:` lista de `{action, resource, effect}`) y el instalador despliega el staging sin transformar bytes. La política no cambió: mismas reglas, globs, efectos y orden (PC-2); sólo el reviewer lleva `request.body.temperature: 0.1` (PC-3). El orquestador conserva `mode: all`; Claude Code no cambia (PC-5). Los agentes derivados también emiten V2 y retiran la palanca antigua `write`.

**Evidencia.** Review final sin bloqueantes tras anclar las mutaciones PD-10 a V2 (B1/B1-r). En arena externa: OpenCode 2.2.0 real resuelve `model` y variante en los 11; el upgrade desde V1 conserva el `model:` del usuario; `make validate` 68/68 y `./install.sh --check` rc 0 (414 grupos). Rango `ba8d19b`..`a4fe558`.

**Deuda.** O1: inventario histórico incompleto (008_002–008_005, 009_001); se registran el helper nuevo y las tres pruebas 009_002 con sus consumidores. O3: un derivado desde fuente V1 conserva `temperature`/`edit` hasta reinstalar. Las variantes separadas quedan fuera del overlay de 009-001. No se generaliza la premisa inicial de que todo V1 ignora modelos: el reviewer observó un V1 de proyecto que sí lo resolvía.

**Cierre:** `docs/specs/009-002-opencode-v2-frontmatter/closure.md`. La primera corrida completa falló por dos oráculos V1 restantes; se corrigieron con controles negativos y revisión independiente antes del verde. Sin ADR: sólo cambió la representación. Publicación e instalación del HOME real pendientes de instrucción del dueño; documentación y eficiencia se planifican después de esta entrega.

---

## 2026-10-28 — 009-001: el instalador deja de costarle los modelos al usuario

**Cerrada `009-001-installer-agent-overlay`** (epic-009-installer-updates, épica light de una feature). Un
`model:` en el frontmatter del agente instalado dejaba el archivo en conflicto —no owned, sin actualizaciones,
`--check` rojo— y el remedio operativo borraba el modelo. Ahora el overlay se reconoce, se reinserta sobre el
staging nuevo y el agente sigue owned; la procedencia decide sólo cuando la base no es el staging actual.
Gate: `1839 passed, 5 skipped`, superficie 397 nodeids, `dirty 0`, canario 0, commit `4a5735d`.

**Decisión de diseño.** Una sola definición (`scripts/agent-overlay.py`, `USER_OWNED_KEYS` como **dato**)
consumida por install, `--check`, la ruta legacy y el validador; gramática estrecha del frontmatter y
fail-closed ante ambigüedad. INV-3 intacta: ningún texto instalable fija un modelo.

**Lo que el review atrapó.** El primer GREEN tenía 7 tests verdes y 3 defectos reales (F1: cambiar de modelo
congelaba el agente; F2: el validador duplicaba la lista de claves; F3: el veredicto de `--check` nombraba la
ruta de staging). Los 5 tests que faltaban se escribieron antes del fix y fallaron por `AssertionError`.

**Límites.** Gramática estrecha (sin YAML general); no valida modelos; personalizaciones fuera de las claves
siguen siendo conflicto D4; CRLF y prune de obsoletos con overlay no evaluados. **Deuda nueva:** el selector
de superficie ignora `documentation_files` (README) — bloqueó el primer gate.

---

## 2026-10-28 — Cierre del epic: epic-008-suite-coherence (6/6)

**Epic cerrado el 2026-10-28 con 6/6 features en `done`**, cada una con su `closure.md`
(`docs/epics/epic-008-suite-coherence/closure.md`). Atacó lo que el epic 007 dejó abierto: la suite crecía
por historia y no por capacidad, parte dependía de HOME/XDG compartidos, tres decisiones de ciclo de vida
estaban duplicadas y el paquete de rol era una exigencia del método sin mecanismo que la hiciera cumplir.
**No agregó capacidad al producto: ordenó lo existente hasta que la suite volvió a ser un gate y el ciclo
dejó de admitir trabajo sin contrato.**

**Criterios.** Features cerradas: **6/6** (el plan decía 5; 008-006 se agregó por decisión del dueño).
**Suite estable: cumplido con alcance declarado** — tres corridas consecutivas del gate real sobre
`443a43d`, árbol limpio: **1827 passed, 5 skipped**, `verdict green`, `attributable true`, canario 0,
`loadavg` 5.26–6.43 (`.cdad/local/008-005/epic-runs/`); la secuencia no ejerce el paso de superficie
(cambio sólo-documentación) y la clase «esperó por encima de la cota» perdió su test (F1). **Suite
coherente: cumplido en coherencia y trazabilidad, con la reducción sustituida** — el piloto midió **+3.317
bytes / +81 LF** y se publica tal como salió porque **AJ6** reemplazó «test por cobertura» por «test por
contrato». **Un solo decisor: cumplido con deudas declaradas** (`SUSP-IDENTITY` condicionada, `SUSP-GUARD`
parcial, `SUSP-LOCK`/`SUSP-APPROVAL` no cierran). **Paquete obligatorio: cumplido** (admite, no
intercepta). **Test por contrato: cumplido** (acredita marcadores, no integridad semántica). **CI verde:
cumplido a nivel mecanismo, activación pendiente del dueño.** **Sin mecanismos duplicados nuevos:
cumplido**, con dos excepciones declaradas.

**Decisiones del epic.** (1) El verde exige atribución: commit, árbol limpio, un intento `finished`,
resumen verificado y rc 0; sin eso, salida distinta de cero nombrando la causa (008-005). (2) La admisión
vive en cada frontera invocable, no en el orquestador (008-004). (3) La identidad de la encomienda la da el
marcador canónico —una vez, en cualquier posición— y el preámbulo es transparente y no autoriza (008-004).
(4) La coherencia se mide en trazabilidad, no en bytes (008-002 + AJ6). (5) Una pérdida declarada vale más
que una guarda que no discrimina (008-005, F1). (6) Una casa y sus copias: fuente única, regeneración y
verificador que falla cerrado (008-004/008-006).

**Deuda que se lleva.** F1 —la clase «acotada por encima de la cota» no es observable— (008-005);
`SUSP-LOCK`/`SUSP-APPROVAL` abiertas y `SUSP-GUARD` parcial (008-003); `HOME-LEAK-DERIVED-AGENTS`, 6 líneas
de delta en el HOME real (008-006); CI no activado y `make validate` fuera del gate (008-005); y el
`deferred-hardening` de 002/003/004/005/006 con su motivo. **F011 dejó de bloquear**: era el drift de los
agentes instalados y pasa **68/68** tras el deploy del 2026-10-28.

**Incidentes declarados.** El preámbulo del runtime rompió el intake de «primera línea» hasta 008-004; tres
transcripciones manuales erróneas de paquetes (regla: despachar los bytes del archivo); contratos enmendados
después del `begin` que hicieron negar el `record` (regla: registrar antes de enmendar); y un split-brain de
continuidad por dos `begin` del mismo intento, reparado a mano con respaldo.

**Próximo paso: ninguno del plan.** Lo que sigue es decisión del dueño: (i) la enmienda de política que
activa CI en el push, (ii) la prioridad de la deuda, (iii) la publicación, que sigue reservada. **El cierre
no implica publicar.**

---

## 2026-10-28 — Feature: 008-004-role-packet-enforcement (epic 008)

**Cerrada el 2026-10-28**; cuarta de las seis unidades de `epic-008-suite-coherence`. Una encomienda CDAD
**no se admite ni se acredita sin un paquete verificado**, y el preámbulo que el runtime antepone a todo
prompt de subagente deja de romper el intake. El hueco era concreto: una encomienda podía despacharse por la
vía nativa —o por una CLI invocada directamente— y acreditarse después sin que nadie hubiera comparado el
`PACKET.md` publicado con el render canónico de su request.

**Contrato y evidencia:** `docs/specs/008-004-role-packet-enforcement/` — `spec.md` (8 PCs con D1/D2/D3),
`closure.md`, `discovery.md` y cuatro rondas de review (`review.md`, `review-round2.md`, `review-round3.md`,
`review-round4.md`).

**Qué cambia en el uso real.**
- **Las fronteras invocables admiten antes de producir efectos.** `begin`, `prepare --record-dispatch`,
  `cdad_dispatch dispatch` y `record`, y `cdad_delegate` validan el request publicado y comparan el
  `PACKET.md` completo contra su render antes de publicar continuidad, observar el modelo, preparar staging,
  transmitir bytes o cambiar estado. Cada CLI verifica **su propia** precondición: el preflight del
  orquestador es obligatorio pero no suficiente.
- **El intake deja de depender de la primera línea.** El marcador se identifica **exactamente una vez en
  cualquier posición**; el preámbulo es **transparente y no autorizante**; la **ruta A** compara los bytes
  recibidos desde el marcador hasta el final contra el render **completo** —objetivo, instrucciones, contrato,
  entradas, scopes, invariantes y evidencia—, sin normalizar; la **ruta C** admite la ausencia del cuerpo
  inline sólo con un único bloque de identificación cuyos metadatos coincidan con el paquete validado, y su
  lectura mínima de control-plane **no amplía el scope de producto**. Cero marcadores = consulta legacy sin
  acreditación CDAD; más de uno, bloque sin cierre o identidad discordante = **rechazo, nunca fallback
  silencioso**.
- **`begin` rechaza la referencia que el propio paquete va a editar (PC-06).** Una referencia `contract`
  cubierta por el `write_scope` se rechaza antes de persistir, diagnosticando referencia y selector, con
  `_scope_contains`; `living` explícita conserva su semántica y no hay reclasificación automática.

**Evidencia.** `tests/test_008_004_packet_enforcement.py`: **25 casos** que **discriminan contra el código
previo**. Trazabilidad: `4e991c8` (discovery), `f10aeaa` (RED: 11 rojos + 6 guardas), `126d68b` (GREEN),
`41b90d6` (3 bloqueantes de admisión), `a2dec5b` (pruebas durables), `0760d54` (PC-08), `f7f3510` y `d7cbb1f`
(comparación íntegra de A y rechazos separados por ruta) y `a89cfb5` (review final). 664 regresiones focales
verdes; `003-004` y `003-007` intactos.

**Gate — no se declara verde.** Tres corridas del mismo mecanismo de cierre, con el host cargado por agentes
ajenos a la sesión (`loadavg` 5.4–6.9 sobre 8 CPU): A sobre `126d68b` + pruebas durables (pre-PC-08) **1808
passed, 5 skipped, rc 0** (51:02); B y C sobre `d7cbb1f` **1805 y 1804 passed con 3 y 4 fallos**, rc 1
(1:02:59 y 1:43:09). Los siete fallos son **cotas de reloj de pared** (`assertLess(elapsed, …)`, 2,5–5 s, con
excesos de 0,05 a 4,2 s) más un fallo de fixture de la misma familia que el propio test ordena reportar sin
debilitar la aserción; las clases afectadas pasan en aislamiento (3/3 dos veces con load 6.5–6.6) y en un
worktree del commit previo, y la duración pasó de 51 min a 1:43 **sin cambio de código**. **Consecuencia
declarada:** el gate no queda verde por un defecto **preexistente** de estabilidad de la suite, no por el
producto de la unidad; queda como deuda **BLOCKING** del criterio «Suite estable» del epic y **primer
requisito de 008-005**. No se promedia ni se reintenta hasta el verde: la única corrida verde (A) es anterior a
PC-08, así que **el commit final no tuvo corrida verde**.

**Distribución instalada (PC-08).** `./install.sh --check` estaba en FAIL por drift (copia instalada en
`b4fd046`); los 16 conflictos eran los agentes propios instalados con bytes previos, respaldados en
`.cdad/local/deploy-backup-20261028/` y reinstalados. Verificado: **11 agentes por runtime** con el intake
corregido (`at any position` en las 22 copias registradas), **sin `model:`**, `install.sh --check` **PASS
(414 grupos)** y `make validate` **68/68** (el F011 histórico era el drift de los instalados).

**Decisiones relevantes.**
1. **Tolerar el preámbulo en lugar de exigirle al runtime que lo suprima (D1/D2).** A como ruta principal, C
   como respaldo explícito y B fuera de alcance. La identidad la da el **marcador canónico**, no las palabras
   del objetivo ni el nombre del rol. Trade-off: sólo el preámbulo se tolera; un agente que ignore sus
   instrucciones sigue pudiendo trabajar sin paquete — la garantía es de **admisión**, no de intercepción.
2. **Un solo criterio de integridad: el render canónico comparado por bytes.** Se reutilizan
   `validate_request`/`render_packet`; no se agrega un protocolo de hashes ni se acepta validar sólo el
   encabezado (la review reprodujo que un encabezado válido con objetivo alterado pasaba el intake textual).
   Trade-off: validar el archivo en disco **no acredita** los bytes que recibió una sesión nativa.
3. **Cada frontera invocable verifica su precondición.** La review reprodujo que `cdad_delegate` lanzaba un
   worker con el paquete alterado tras un `begin` válido, porque la comprobación vivía sólo en `dispatch`.
   Trade-off: doble comprobación en el camino normal, preferida a un borde sin cubrir.
4. **Rechazo temprano de la referencia que se autoinvalida (D3/PC-06).** Esa referencia produce P1 en el
   `record` por diseño; el `begin` la rechaza antes de persistir en vez de fabricar un registro condenado.
   Trade-off: gobierna `begin` nuevos; no invalida registros durables ni adelanta el rechazo al replay.
5. **Una casa y sus copias, no parches por incidente.** Se corrige `sources/roles/architect.md` (intake-core)
   y se regeneran las **20 copias**; el deploy re-sincroniza 11 agentes por runtime. Trade-off: la regla vive
   en 21 textos y hay que verificar que ninguno conserve la primera línea como condición necesaria.

**Límites declarados.** La garantía es de **admisión en las fronteras administradas y en el intake del rol**.
No es un sandbox: no intercepta herramientas nativas ni impide que un agente ignore sus instrucciones.
Validar el paquete en disco **no** acredita por sí solo los bytes recibidos por una sesión nativa, y la ruta C
quedó acreditada por lectura y por el verificador, **no por una ejecución nativa real**. Sin cambios de
harness, sin registros ni recibos nuevos y sin código de salida nuevo.

**`deferred-hardening`.** Fuzzing del parser, combinatoria exhaustiva de transportes, matriz de versiones de
runtime e interceptación nativa: no bloqueantes, y ninguno permite diferir un PC comprometido.

**Deuda técnica detectada.**
1. **Cotas de reloj de pared en la suite (BLOCKING para el epic, primer requisito de 008-005):** siete fallos
   de gate así, verdes en aislamiento. Un runner cargado no puede producir rojos falsos.
2. **`008-002`: `pytest_summary.skips[].reason` vacío** en `attempt.json` aunque el motivo está en
   `stdout.log` → 008-005.
3. **Transcripción manual de paquetes:** el digest detectó **dos** transcripciones erróneas del orquestador.
   Regla operativa: despachar los bytes del archivo, nunca re-tipearlos.
4. **Memory Bank atrasado:** `008-003` y `008-006` cerraron sin entrada; este cierre las recupera como
   backfill en `progress.md` y documenta `008-004` aquí.
5. **Heredadas:** `SUSP-LOCK` y `SUSP-APPROVAL` abiertas (alcance declarado por 008-003),
   `HOME-LEAK-DERIVED-AGENTS` (008-006).

**Siguiente: `008-005-ci-gate`** (`queued`, la sexta y última). Arranca con una exigencia no negociable: el
gate de CI **no puede** producir falsos rojos por cotas de reloj bajo carga, y arrastra el `skips[].reason`
vacío de 008-002. El epic **no se cierra por suma de features**: «Suite estable» sigue **no cumplido**.

---

## 2026-10-27 — Feature: 008-002-suite-by-capability (epic 008)

**Cerrada el 2026-10-27**; segunda de las seis unidades de `epic-008-suite-coherence`. La suite deja de
estar organizada por la historia que la creó: pasa a tener **selector canónico por capacidad y contrato**,
**inventario versionado** y **mapa acreditado obligación→test del piloto**, y el cierre de una unidad deja de
resolverse con un script local. No se buscó adelgazar la suite: se buscó que **pueda reorganizarse sin que el
gate deje de verla** y que **deje evidencia que no se pueda pisar**.

**Contrato y evidencia:** `docs/specs/008-002-suite-by-capability/` — `spec.md` (PC-1..PC-8 + AJ1–AJ7),
`closure.md`, `review-final.md`, `plan.md`, inventario, mapa y controles.

**Qué se entregó.** `scripts/cdad-suite.py` (~930 líneas) con `validate`, `list`, `run`, `surface`,
`measure` y `close`, alrededor del pytest existente. `validate` contrasta integridad estructural contra la
colección real y contra la **baseline registrada** (`measurement-before.json`), no contra `HEAD`. `surface`
compara contra `<ref>` incluyendo cambios no indexados, resuelve tests trasladados con el mapa **de la base**
(`--no-renames`) y helpers por ruta y por stem; nunca devuelve selección vacía como éxito. Inventario de 210
módulos; mapa de 29 obligaciones del piloto; controles de variante C0–C3 **ejecutables**. La consolidación
del piloto extrajo tres duplicaciones de forma y fusionó R2 en PD-6 **sin retirar aserciones**.

**El mecanismo de cierre.** `close` es el único camino del closer: intento exclusivo por invocación
(`os.mkdir` sin reintento, colisión = rc 2), `attempt.json` en `running` **antes** de pytest y `finished` con
`rc`, una interrupción deja `running` y nunca es éxito, resumen de pytest **verificable** o marcado
`verified: false`, salidas del hijo y canario con alcance declarado.

**Gate.** `close --all` sobre `adc4240` → **1774 passed, 5 skipped, 0 failed, rc 0**, canario **0**, 52:02.
Los 5 skips son los opt-in reales de siempre, con su motivo en el log: ninguno sustituye un verde.

**Review.** Ronda T3 (3 bloqueantes + 1 de integración) y ronda final (**2 bloqueantes + 1 MINOR**). Los dos
bloqueantes se reprodujeron, no se leyeron: con `PYTEST_ADDOPTS='-qq'` el resumen declaraba **cero aprobados
con `rc=0`**, y una colisión de nombre de intento **no fallaba** como exige AJ7. Cerrados en `56ae3f9`; el
MINOR (línea «sin este test, el usuario…») en `adc4240`.

**Directiva AJ6 (provisional).** `owner-rule-tests-contract.md`: un test por **promesa observable**, no por
cobertura; variantes internas equivalentes son un test; lo diferible va a `deferred-hardening`; el reviewer
no bloquea sin consecuencia de usuario; el implementer queda fuera de la regla. Efecto aquí: PC-4 pierde el
objetivo de bytes y PC-5 deja de pedir «7 variantes». Se formaliza en las fuentes en **008-006**.

**Límites.** El inventario clasifica con `confidence` y alcance de módulo en los mixtos; el mapa cubre el
piloto, no la suite entera; `measure` es instrumento, no contrato; `surface` no está neutralizado frente a
`PYTEST_ADDOPTS` (falla ruidoso); el canario cubre las rutas de 008-001, no el árbol del repo.

**Deuda.** (1) Transporte de paquetes roto (el runtime antepone una línea; los roles rechazan el paquete):
dos subfases cerradas **sin paquete**, declaradas → **008-004**. (2) `deferred-hardening` de la spec.
(3) Dos hallazgos del scribe, no bloqueantes: **`suite-report.md` ausente** pese a §4 y **`skips[].reason`
vacío** en `attempt.json` aunque el motivo está en `stdout.log` → **008-005**. (4) Heredadas: `SUSP-*`,
DT-8/F011, DT-9, `scope_validation: unknown`, sin CI.

**Qué está activo ahora.** **Epic 008, 2/6.** `008-003-lifecycle-decision-model` con **discovery hecho**: no
hay tres implementaciones equivalentes; divergen las **decisiones** (identidad, propietario, autoridad, dos
dominios de idempotencia, tabla `termination/delivery` en `cdad_dispatch`/`cdad_delegate`). Recomendación:
núcleo de decisiones puras que **retire** las ramas migradas; `SUSP-IDENTITY` y `SUSP-GUARD` (parcial)
pueden cerrar, `SUSP-LOCK` y `SUSP-APPROVAL` **no**.

---

## 2026-10-27 — Feature: 008-001-home-xdg-isolation (epic 008)

**Cerrada el 2026-10-27**; primera de las cinco unidades de `epic-008-suite-coherence`
(plan aprobado por el dueño el 2026-10-26). La dependencia de la suite respecto de la configuración
personal del operador deja de ser una hipótesis con exposición verificada: **cada test corre con HOME,
XDG y temporales propios**, sus subprocess los heredan, y el producto **resuelve el origen de agentes
con el HOME vigente** en vez del capturado al importar.

**Contrato:** `docs/specs/008-001-home-xdg-isolation/spec.md` — PC-1..PC-6 con los ajustes AJ1–AJ3,
más **PC-7** (AJ4) y **PC-8** (AJ5), agregadas el 2026-10-27 a partir del gate. Resultado, cambios,
evidencia, límites y deuda en `docs/specs/008-001-home-xdg-isolation/closure.md`.

**Qué cambia en el uso real.**
- **Aislamiento por test, no por familia.** Fixture autouse de alcance function compartida por toda la
  suite: raíz temporal exclusiva, nueve variables gestionadas (`HOME`, los cinco `XDG_*`, `TMPDIR`,
  `TMP`, `TEMP`), neutralización de los tres overrides heredados de AJ2, siembra de agentes canónicos y
  restauración de entorno y `tempfile.tempdir` —también cuando el test falla—. Un fixture de sesión
  aísla además `setUpClass` y los fixtures de módulo, y fija el `basetemp` de pytest (vía de escape que
  la review encontró: código de clase corría antes del aislamiento).
- **El producto resuelve el origen de agentes en el momento de uso.** `cdad_packet.py` deja de
  capturar `Path.home()` al importar; la precedencia **override → activación → HOME** queda intacta. Sin
  este cambio la fixture no alcanzaba: la captura ocurría en import, antes de cualquier test.
- **La cota de despacho tiene dueño, y es el adaptador.** El gate expuso dos fallos **del producto**, no
  de la suite, que sólo se veían cuando la suite se volvió ejecutable en condiciones reales:
  (i) `cdad_delegate.py` esperaba al adaptador el mismo `timeout_seconds` que el adaptador administra y,
  bajo carga, lo mataba justo antes de que emitiera su sobre → el usuario recibía un `timeout` genérico
  con `session: null`, exactamente lo que PD-11/PD-8 prohíben; ahora espera `cota + margen`
  (`ADAPTER_WAIT_GRACE_SECONDS = 5.0`) y el diagnóstico nombra el límite efectivo.
  (ii) `cdad_delegate_opencode.py` calculaba la espera como `cota − preflight_consumido`: si el preflight
  consumía la cota, despachaba con `0.0 s` y devolvía un timeout falso aunque el cliente respondiera;
  ahora el deadline de preparación es **agregado** (no se renueva por operación), reserva presupuesto
  positivo para el cliente y la observación durable, el mínimo útil de espera es proporcional
  (`max(0.1, 0.2·budget)`) y **no se lanza el cliente** si la preparación agota el presupuesto —el
  diagnóstico nombra el agotamiento preparatorio, sin fabricar sesión ni recibo.
- **Cachés de corrida fuera del temporal del test.** `tests/product_staging.py` y los módulos adaptados
  dejan de escribir cachés en el `TMPDIR` por test.

**Evidencia.** RED del aislamiento `6a116bf` (6 casos por contrato); GREEN/infra `5016b73`, `63ffef7`,
`82250ee`, `c32c22a`, `02d3f9e`, `9a7d268`; PC-7 `81e0903` (RED) → `c2004eb` (GREEN); PC-8 `49ce9ad`
(RED) → `e9e27df` → `45d5d99` (mínimo proporcional) → `a519037` (oráculos estrictos y corte en `service`),
más `23aa06f` y `e588b17` (cotas instrumentales y oráculo de `run` en 006-001/006-003). **19 casos
nuevos** (8 aislamiento + 3 PC-7 + 6 PC-8 + 2 oráculo de `run`). La corrida completa anterior al gate
(`attempt-full-1.log`, 19 fallos) sirvió de línea base: los fallos eran el HOME del operador sin agentes
canónicos, corregido en `02d3f9e`.

**Gate PC-6 — tres corridas completas consecutivas sobre `944b2ef`, árbol limpio (`dirty=0`).**
Mismos commit, orden, selección y aserciones en las tres; comando registrado en cada log
(`python3 -m pytest -q -p no:cacheprovider -rs tests`).

| Run | Resultado | Canario (`delta`) | Log |
|---|---|---|---|
| 1 | **1741 passed, 5 skipped**, rc=0, 45:19 | 0 | `.cdad/local/008-001/run-1.log` |
| 2 | **1741 passed, 5 skipped**, rc=0, 46:09 | 0 | `run-2.log` |
| 3 | **1741 passed, 5 skipped**, rc=0, 57:15 | 0 | `run-3.log` |

Los 5 skips conservan su motivo en el log (`-rs`): dos de `test_005_002_t4_acceptance.py`, uno de
`test_005_009_t4_acceptance.py`, uno de `test_005_010_t4_integration.py` (PD-8) y uno de
`test_006_001_t3_integration.py` (PD-6-b) — aceptaciones/integraciones **reales** que exigen variables y
credenciales del operador, opt-in por diseño. Ningún skip sustituye un verde.

**Decisiones relevantes.**
1. **Regla por test, no por procedencia histórica.** Fixture autouse transversal en lugar de parches por
   familia: la regla se aplica a cualquier test nuevo sin que nadie tenga que acordarse. Trade-off
   asumido: la fixture **no cubre código ejecutado durante colección**, así que las capturas de import
   se corrigen en el producto (resolución lazy) y no con recargas de módulos — el límite se declara en
   vez de ocultarse.
2. **Corregir en el producto, no en los tests.** La captura de `Path.home()` al importar es un defecto
   del producto; parchear constantes desde tests habría dejado el defecto vivo en producción. Trade-off:
   una unidad que se presentaba como infraestructura de tests toca **tres archivos de producto**, y se
   acepta ese costo para que el aislamiento sea real y no un mock.
3. **Overrides locales preservados (AJ1).** El aislamiento por defecto no impide ejercer fallbacks: un
   test puede quitar o vaciar una variable gestionada, siempre con recursos sintéticos propios y sin
   cambiar la precedencia del producto; las variantes se acreditan por **bytes de configuración
   diferenciada** en cada nivel, no por la existencia de una función nueva.
4. **Canario por entorno y escrituras observadas, no por promesa de lectura.** PC-4 compara inventario y
   `mtime_ns` del HOME real antes y después, y prueba su sensibilidad con un control negativo en un HOME
   externo sintético. Trade-off declarado: **no observa lecturas** ni escrituras transitorias revertidas
   entre snapshots.
5. **La cota es del adaptador (PC-7/PC-8).** Wrapper y preflight pasan a ser **redes de seguridad con
   margen declarado**, y sin presupuesto útil no se despacha. Trade-off: el wrapper deja de cortar
   rápido—bajo un host muy cargado el fallo tarda hasta `cota + 5 s` en aparecer— a cambio de no perder
   la sesión ni el sobre que el adaptador sí produce.
6. **Tres corridas como excepción autorizada** del objetivo específico frente a la regla común de una
   corrida, autorizada explícitamente en el paquete del closer (spec §2, decisión 5).

**Límites declarados.** El aislamiento por entorno **no es una sandbox**: rutas absolutas y entornos
explícitos pueden escapar. El canario del gate cubre las rutas nombradas y las entradas de primer nivel
del HOME, no todo el HOME, y excluye lo que el propio orquestador escribe en vivo (alcance y exclusiones
declarados en `gate.sh`). Tres corridas verdes son evidencia **acotada** de estabilidad, no prueba de
ausencia universal de flakiness. PC-7 y PC-8 corrigen los bordes de cota **demostrados**; no prometen que
todo host cargado responda dentro de cualquier cota.

**Deuda técnica detectada.**
1. **Techo de «no esperar de más» (para 008-002):** con el fixture compartido en 5 s, las aserciones que
   distinguen «hecho conocido» de «esperó la cota» toleran hasta 5 s. Conviene un techo propio de 2 s.
2. **`DESPACHO-SIN-PAQUETE` (media, para 008-004):** en esta unidad sólo discovery y draft de architect
   se despacharon con paquete; las subfases de test-writer, implementer y reviewer se despacharon sin él.
   Es la deuda que el plan del epic ya asignaba a 008-004; **no se repara acá** y se declara.
3. **El gate de evidencia debe preservar intentos:** `gate.sh` escribe nombres fijos (`run-N.log`), así
   que los logs de los intentos fallidos fueron sobrescritos por el reinicio. Se conservan sus causas
   (spec AJ4/AJ5 y los commits de corrección), no sus archivos. Defecto de la herramienta, no del
   producto.
4. **`make validate` F011:** **preexistente**, no relacionado con esta unidad; no se declara hallazgo
   nuevo ni se arregla acá.
5. Heredadas sin cambios: `SUSP-GUARD`/`SUSP-LOCK`/`SUSP-APPROVAL`/`SUSP-IDENTITY`, DT-8/F011, DT-9,
   `scope_validation: unknown`, W-U6-*, ausencia de CI.

**Despliegue.** Los tres archivos de producto (`cdad_packet.py`, `cdad_delegate.py`,
`cdad_delegate_opencode.py`) están en la copia instalada **en `b4fd046`**, con respaldo previo y
verificación de que los agentes de rol conservan su `model:`; comprobado además que los tres scripts
instalados son byte-idénticos a esa revisión (`sha256`). Sin despliegue pendiente.

**Qué está activo ahora.** **Epic 008 en curso, 1/5.** Siguiente feature: **008-002-suite-by-capability**
— auditoría de la suite por capacidad/contrato, con inventario mantener/fusionar/eliminar y cobertura por
postcondición medida; depende de 008-001 (`docs/epics/epic-008-suite-coherence/plan.md`). **Insumos con
los que arranca:** corridas completas confiables (gate de 008-001: 1741 passed, 5 skipped, rc=0 ×3 sobre
`944b2ef`, canario 0), el mapeo PC→test que cada `closure.md` conserva (el plan prohíbe perder cobertura
por postcondición acreditada) y el gate por superficie (`.cdad/local/surface-gate.sh`, declarado como gate
compartido del epic). **Lo que 008-001 deja y 008-002 debe consumir:** el techo de 2 s del punto 1, la
preservación de intentos del gate (punto 3) y el hecho de que F011 es preexistente y ajeno (punto 4).
**Fuera de 008-002:** el decisor unificado de identidad y transiciones es **008-003**; exigir paquete en
cada subfase de rol es **008-004**; el gate de CI es **008-005**.

---

## 2026-10-26 — Cierre del epic: epic-007-reliable-cycle-operation (8/8)

**Epic cerrado el 2026-10-26 con 8/8 unidades en `done`**, cada una con su `closure.md`
(`docs/epics/epic-007-reliable-cycle-operation/closure.md`). Atacó el problema que dejó el epic
anterior: **la operación serial del ciclo dependía de diagnóstico externo, de prosa y de reconstrucción
manual del estado**. El resultado es que el recorrido ordinario —entrar desde reposo, despachar,
registrar, recibir y dejar continuidad vigente— se sostiene con verbos del producto, y los bordes que
antes se resolvían a mano (intento abandonado, paquete que no se despachará, unidad que hay que
pausar, recibo cuyo cuerpo prescribía volver a despachar) tienen acto propio.

**Qué se entrega** (una línea por unidad, la evidencia vive en cada `closure.md`): entrada que nombra
situación, siguiente operación con su script y aprobación verificable (007-001); disposición de un
intento abandonado y sucesor trazable sin reconstrucción manual (007-002); continuidad exigida en los
bordes —`begin`/`verify-begin` antes del despacho, `checkpoint-receipt` después de la recepción— con
reparación explícita de historia legada por `reanchor` (007-003); `delivery` (`none | staged |
received`) con tabla cerrada, donde ni `rc` ni `termination` acreditan entrega (007-004); recepción
**real** entre proyectos con la versión adoptada (007-005); retiro con motivo de un paquete `prepared`
nunca despachado y republicación de derivados sin `prepare` (007-006); suspender y reanudar una unidad
en borde seguro sin perder identidad ni repetir efectos (007-007); y la acción del cierre de recibo,
que deja de prescribir re-despachar (007-008).

**Criterios del epic — cumplidos y no observados.**
- **Features cerradas individualmente: cumplido**, 8/8 con cierre y evidencia.
- **Recorrido feliz desde reposo: observado, con alcance declarado.** Lo aporta 007-008: `status` en
  `next-unit`/`at-rest` → `open-unit` → `prepare` → `begin` (seq 1) → `verify-begin` → despacho →
  `record` verificado → `receive` → `checkpoint-receipt`, con segunda vuelta hasta cabeza **seq 4**.
  **Alcance:** el recorrido observado es el de **entrada y despacho packetizado de discovery y spec**;
  los despachos de **RED, GREEN y review** se hicieron con el subagente nativo **sin paquete**, de modo
  que esas subfases no tienen registro de continuidad. Es una **desviación de método declarada**, no
  del producto, y el criterio no se presenta como recorrido sin desvíos.
- **Recorrido de fallo: NO observado como uso real.** El mecanismo y el contrato existen y están
  verificados en entorno controlado (007-002 disposición/`reconcile`; 007-003 y 007-004 continuidad y
  `delivery`), pero **no ocurrió naturalmente en un consumidor** durante el epic. Se declara así; no se
  convierte en verde.
- **Señales: cumplido por contrato y ejercido.** 007-004 define la tabla y los productores; 007-005
  consumió `staged` por su valor y rechazó un transporte por identidad sin acreditarlo. **Límite:** no
  hay inventario completo de consumidores documentados.
- **Precondición de la recepción: cumplido.** Versión `538ec57` desplegada con autorización del dueño,
  respaldo previo y `COHERENT` en el consumidor.
- **Recepción real: cumplido con desviación aceptada.** 007-005: dos transportes; el primero rechazado
  por identidad, sin registro ni efectos. Declarado, aceptado y revocable por el dueño.
- **Sin mecanismos duplicados: cumplido.** No hay intentos, disposición, recibo ni almacén nuevos; el
  manifiesto de evidencia de 007-005 es evidencia, no mecanismo.

**Gate de cierre: la suite NO se declara verde.** Corrida de cierre: **1721 passed, 5 skipped, 1
failed**; el fallo (`test_006_001_t2_wait_recovery.py::TestPd7…`) **pasa aislado** y es la
contaminación entre tests ya declarada (`SUITE-CONTAMINATION`), no una regresión de las unidades. Se
registra como límite del cierre, no como verde.

**Retrospectiva.**
- **Funcionó:** el **gate por superficie** —descubrió 29 tests de continuidad que los gates focales
  ocultaban, incluida una regresión real—; las **rondas de review adversarial**, que cerraron escapes
  reales en 007-004 y 007-006 antes del cierre; la **recepción real** como unidad de evidencia, que
  aportó el defecto que 007-008 vino a cerrar; y la **suspensión**, que permitió cambiar de unidad sin
  excepciones de arranque.
- **No funcionó / a corregir:** la **suite crece por historia y no por capacidad** (≈134k líneas de
  tests contra ≈21k de producto) con contaminación por HOME/XDG no aislados; los **despachos de rol
  sin paquete renderizado** en varios casos, con lo que su continuidad no quedó registrada; y una
  postcondición (**PC-03 de 007-005**) se escribió **sin ser observable**, obligando a una sustitución
  contractual en lugar de a un cumplimiento.

**Deuda que pasa al epic siguiente** (borrador E1, todavía **sin id ni plan aprobado**; no se nombra
como «epic 008» porque aún no existe como tal):
1. **`SUITE-CONTAMINATION` (media):** auditoría de la suite por capacidad, aislamiento de HOME/XDG por
   test y decisión sobre las ≈134k líneas de tests heredadas. Es la deuda que más veces reapareció en
   el epic y la que impide declarar una suite verde.
2. **Despachos sin paquete (media):** la práctica de este epic **no debe repetirse**; el ciclo debe
   **exigir paquete para cada subfase de rol**. Hoy **no lo verifica**: es una exigencia del método,
   sin mecanismo, y por eso no se registra como ADR (ver abajo).
3. **`SUSP-GUARD`, `SUSP-LOCK`, `SUSP-APPROVAL`, `SUSP-IDENTITY`:** límites declarados de la
   suspensión (el más relevante, `SUSP-LOCK`: los escritores de continuidad no comparten el lock del
   proyecto, así que la publicación transaccional no cubre la cabeza).
4. **Heredadas:** DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, ausencia de CI.
5. **Pendiente del dueño, fuera del epic:** publicación/push (reservada) y la decisión de arranque del
   epic siguiente.

**Observación para el orquestador (verificada, no corregida por el scribe).** El estado ya está en
reposo (`active_epic: null`, `epic_stage: idle`, `active_feature: null`), pero `hitl_delegation`
**sigue con `status: "active"` y `epic_id: "epic-007-reliable-cycle-operation"`**, cuando su propio
campo `expires` dice «al cerrar, cancelar o revocar el epic». Corresponde archivarla en
`delegation_history` y dejar `hitl_delegation` en `null` —coherente con lo hecho al cerrar epic-005—;
el scribe no lo ejecuta porque es escritura de estado.

**El cierre NO implica publicar.** La publicación sigue reservada al dueño; no se hizo push como parte
del cierre.

---

## 2026-10-26 — Feature: 007-008-receipt-next-action (epic 007)

**Cerrada el 2026-10-26** tras **review de 2 rondas** (ronda 1 **sin bloqueantes** con 2 mejoras
opcionales; ronda 2 con ambas **cerradas** y sin hallazgos pendientes). Octava y última unidad del
plan de `epic-007`: el **cierre de recibo deja de heredar la acción previa al despacho**. El único
cambio de producto es el valor de `next_action` en el productor común del cierre: lo que antes se
copiaba del cuerpo anterior («despachar el mismo paquete») pasa a ser la acción canónica

> `recibo recibido mecánicamente; no repetir despacho/recepción; revisar el resultado sin presumir aprobación`

**Contrato:** `docs/specs/007-008-receipt-next-action/spec.md` (PC-01..PC-06 + AJ1–AJ4). Discovery
en `discovery.md`; resultado y límites en `closure.md`.

**Qué se cambia y qué no.** Se sustituye **sólo** el `next_action` al construir un cierre **nuevo**.
Se conservan `goal`, `authority`, decisiones previas (más exactamente una `RECEIPT_DECISION`, ahora
contractual por AJ4), `uncertainties`, `references`, `budget`, `changes`, `evidence`,
`receipt_checkpoint` y `prev`, con sus reglas de construcción intactas. No cambia la identidad
(ejecución/paquete/intento; ruta normalizada/digest), ni el reconocimiento del replay —que sigue
precediendo a la construcción—, ni `semantic_status`, ni la forma de `status`, ni aparecen campos,
almacenes, estados, migraciones o aprobaciones implícitas.

**Evidencia.** RED `fbadfdc` (17 casos; **15 en rojo** por la acción heredada, y los dos restantes
protegen la **no migración** de historia y la acción de contextos **no recibidos**). GREEN `af03944`:
**+3/−1** sobre `_closing_body` en `cdad_continuity.py`, sin tocar consumidores ni historia; **115
casos focales verdes** (007-008 + 007-003/004/007). Oráculos endurecidos después del GREEN: `45e1749`
(snapshots de recibo y de partes, `no_op` e identidad del replay) y `20a1762` (PC-02 compara la
**decisión mecánica completa** de AJ4, declarada de forma independiente en el test, no importada del
productor). `458138d` registra AJ4 en la spec y en el estado. **Desplegado `20a1762`** en HOME con
respaldo previo.

**Suite completa: 1721 passed, 5 skipped, 1 failed.** El fallo es
`test_006_001_t2_wait_recovery.py::TestPd7…`, que **pasa aislado** (`1 passed`): es la contaminación
entre tests ya declarada (`SUITE-CONTAMINATION`), no una regresión de esta unidad. **La suite no se
declara verde** y no se presenta como gate cumplido.

**Decisiones relevantes.**
1. **Resolver en el productor común, no en cada consumidor.** El hecho que invalida la acción previa
   —el recibo existe y valida— es el mismo en las tres entradas (recepción ordinaria, recibo externo,
   recuperación), y `_closing_body` ya era el productor compartido. Trade-off asumido: `resume`
   proyecta **literalmente** la cabeza, así que el arreglo **no** corrige la proyección de cierres ya
   escritos; se prefirió un punto único de verdad antes que tres parches de lectura.
2. **Texto canónico frente a `null`.** `null` elimina la orden obsoleta pero pierde orientación, y la
   suspensión/reanudación transforma una acción ausente en una instrucción genérica: se elige texto
   explícito. Trade-off: el literal pasa a ser **contrato**; cambiarlo será otra unidad.
3. **Compatibilidad histórica deliberada.** Ningún cuerpo se migra ni se recalcula: un cierre antiguo
   **sigue mostrando** la acción obsoleta, con sus bytes y digests intactos. Trade-off aceptado: el
   defecto persiste en la historia a cambio de no reescribirla.

**Deuda técnica detectada.**
1. **`SUITE-CONTAMINATION` (media, abierta):** reaparece en la corrida de cierre (un test, aislado
   verde). Cierra este epic y pasa al siguiente junto con la auditoría por capacidad y el aislamiento
   de HOME/XDG.
2. **El literal canónico es contrato:** cualquier cambio de redacción exige unidad y aprobación
   propias; no es texto editable.
3. **Cierres históricos con acción obsoleta:** límite declarado, no defecto; quien lea el cuerpo de un
   cierre viejo puede seguir encontrando la orden de re-despacho.
4. **Los cierres de 007-008 se corrieron con declaración de desviación:** RED, GREEN y las dos rondas
   de review se despacharon con el **subagente nativo, sin paquete renderizado**
   (`prepare`/`begin`/`record`/`receive`), así que **no hay registro de continuidad de esas
   subfases**; su evidencia son los commits y los tests. No afecta al producto y se declara.
5. Heredadas sin cambios: `SUSP-GUARD`/`SUSP-LOCK`/`SUSP-APPROVAL`/`SUSP-IDENTITY`, DT-8/F011, DT-9,
   `scope_validation: unknown`, W-U6-*, ausencia de CI.

**Recorrido feliz desde reposo — la evidencia que el epic necesitaba.** La unidad se abrió con el
ciclo **en reposo**: `status` = `next-unit`/`at-rest` → `open-unit`; `prepare` (architect/discovery) →
`begin` (seq 1) → `verify-begin` → despacho → `record` verificado (`parent`/`moment`; `project` no
evaluable por ser ancestro) → `receive` con recibo válido → `checkpoint-receipt`; segunda vuelta
(architect/draft) hasta cabeza **seq 4** con el cierre enlazado al recibo. Es **entrada desde reposo +
despacho packetizado**; no cubre un recorrido de fallo y no se presenta como tal.

**Siguiente en cola: ninguna unidad.** El **epic 007 cierra 8/8** (ver la entry de cierre arriba).

---

## 2026-10-26 — Feature: 007-005-serial-reception (epic 007)

**Cerrada el 2026-10-26** tras review de **4 rondas → APTO** (sesiones `<session>`,
`<session>`, `<session>`, `<session>`):
ronda 1 **NO APTO**, ronda 2 **NO APTO**, ronda 3 **1 bloqueante**, ronda 4 **APTO**. Séptima y última
unidad del plan de `epic-007`: **recepción serial real** — la primera vez que un paquete de CDAD
atraviesa **entre proyectos** el recorrido completo con la versión adoptada `538ec57`. La unidad **no
añade comportamiento al producto**: su resultado es **evidencia** (manifiesto verificable + declaración
explícita de límites y de lo no observado).
**Contrato:** `docs/specs/007-005-serial-reception/spec.md` (PC-01..PC-08 + AJ1–AJ4), aprobada el
2026-10-26 bajo HITL delegada; **PC-03 enmendada** por `amendment-pc03.md` (ver abajo).
**Evidencia:** `docs/specs/007-005-serial-reception/evidence/manifest.json` — **31 entradas**, rutas
parametrizadas por alias, digest por entrada, cobertura por PC y límite por entrada; verificación
privada en el consumidor: **31/31 entradas, 8/8 postcondiciones, 7 documentos escaneados sin
filtraciones, PASS**. **Suite completa (gate de cierre): 1705 passed, 5 skipped, 0 failed.**

**Qué se observó (tramo real, consumidor inactivo).**
- **Entrada:** `status` = `continuity-reconcile`/`execution-active`, autoridad `active`, versión
  `COHERENT` (proyecto, agentes, CLI y Claude Code en `538ec57`).
- **Paquete:** `prepare --role architect --substage draft`, scope de escritura vacío; contrato por
  fallback al plan del epic (diagnóstico registrado).
- **Antes del transporte:** `begin` con **N=1** (seq 16) declarando lo ya resuelto por el antecedente
  (digest) y la pregunta diferencial restante; `verify-begin` válido para ese paquete y ese N.
- **Despacho:** sesión raíz **en el consumidor**; `record` verificó `parent`, `moment` y `project`;
  `delivery=staged`. `model_reported` observado del almacén y `model_configured` nulo con procedencia
  explícita (**CDAD no elige modelo**).
- **Recepción y cierre:** `receive --continuity-attempt 1` → recibo **VALID** con
  `semantic_status=pending`; `checkpoint-receipt` **seq 17** enlazado por `prev` al seq 16 con el
  digest del recibo; transición de entrega registrada; `status` final `execution-active → resume`;
  `reconcile` clasifica **`received`** y **`repeat_effect=false`**.
- **Los cuatro PC de producto que 007-004 dejó como contrato** quedan ejercidos en uso real: `delivery`
  consumido por su valor (`staged` → `receive`), recibo validado contra los bytes del informe, cierre de
  continuidad enlazado, y ninguna lectura de `rc` como acreditación de entrega.

**Enmienda PC-03: sustitución contractual retrospectiva autorizada.** PC-03 exigía `verify-begin`
«inmediatamente antes del único despacho». En un despacho entre proyectos la verificación y el
transporte ocurren en **sesiones distintas**, y los registros del producto **no capturan el intervalo
de reloj**: el requisito, tal como estaba escrito, **no era observable**. La enmienda lo sustituye por
una condición de **identidad y adyacencia lógica** — (1) `verify-begin` devuelve `seq` y
`body_sha256` del `begin`; (2) el cierre tiene `prev.seq`/`prev.checkpoint_sha256` de ese mismo cuerpo;
(3) no hay checkpoint intermedio — acreditada con la cadena **seq 16 → seq 17**
(`body_sha256 dedb50df…`). Se registra como **sustitución**, no como cumplimiento: conserva identidad y
adyacencia, **elimina la garantía temporal**, y **el requisito original de inmediatez no se cumple y se
declara no observado**. No se repitió el recorrido para fabricar la captura.

**Decisión relevante — la desviación de presupuesto, declarada y aceptada.** El tramo se despachó **dos
veces**: (a) la primera sesión hija se creó desde la **raíz del repositorio CDAD**; `record` rechazó la
identidad (`termination=blocked`, `delivery=none`, `delivery_ref=null`, `session=null`) y **no registró
el intento**; (b) la segunda, con raíz en el consumidor, produjo `staged` y la recepción válida. **No
hubo duplicación de efectos** (el primer intento no escribió estado, paquetes ni continuidad, y ambas
sesiones eran read-only), pero **sí dos ejecuciones del mismo encargo**. La autoridad delegada aceptó la
desviación (`deviation-2026-10-26.md`) con condiciones: **sólo la recepción aceptada acredita entrega**,
el informe del intento rechazado **no se usa como evidencia**, el rechazo se declara **fallo observado**
y el tramo **no se presenta como ejecución feliz sin fallos**. El rechazo es el comportamiento
contratado — la identidad nativa exige sesión raíz en el proyecto autorizado —, no un defecto. La
aceptación es revocable por el dueño; si se revoca, la feature no puede cerrarse con este expediente.
Trade-off asumido: se conserva el registro honesto de dos ejecuciones antes que re-ejecutar hasta
obtener un tramo «limpio».

**Deuda técnica detectada.**
1. **`REC-NEXT-ACTION-STALE` (nueva, observada):** el **cuerpo** del checkpoint de recepción conserva el
   `next_action` previo («despachar el mismo paquete») aunque ya referencia el recibo. La vista compacta
   (`resume`) y `reconcile` protegen contra repetir el efecto, pero **un lector del cuerpo puede
   re-despachar**. Se registra para decisión y alcance propios; **no se repara en esta unidad**.
2. `SUITE-CONTAMINATION` y `SUSP-*` siguen abiertas; no afectan este tramo.
3. **Límites declarados del expediente:** fallos de runtime, timeout, cuota, reparación y retiro **no
   observados** en el tramo; el informe entregado responde a la pregunta diferencial pero **no está
   aprobado** (`semantic_status=pending`) — recibir no aprueba; las **identidades de sesión** y la
   **resolución alias→ruta** quedan privadas del consumidor; `reconcile` declara «historia anterior
   conservada, no demostrable» — el encadenamiento acredita **el borde observado**, no toda la historia
   previa.
4. El **envoltorio privado** (`deleg.sh`) se retiró del recorrido de aceptación: prepara y lanza, pero
   **no integra** `begin`, `verify-begin` ni el consumo de `delivery`, y no acredita recepción. Queda
   como lanzador parcial, no como indicador de éxito.

**Siguiente en cola: no hay feature pendiente — el epic.** `epic-007` queda **7/7 features cerradas y
el epic ABIERTO**: sus criterios no se dan por cumplidos con la suma de unidades. Falta (i) la **suite
completa** y el gate de cierre que declara el orquestador; (ii) el **recorrido feliz desde reposo**
— esta unidad **no lo acredita**: la entrada observada fue una **ejecución activa**, no un reposo, y la
desviación de dos transportes impide presentarla como recorrido sin fallos; (iii) el **recorrido de
fallo** como **uso real** (007-002/007-004 aportan el mecanismo y el contrato, no la observación); (iv)
la **reparación natural, el retiro y la suspensión** en un tramo real. La **recepción real** del epic
—el criterio que esta unidad vino a cerrar— **sí queda aportada, con la desviación aceptada y con el
alcance declarado en `closure.md` §«Criterio del epic»**.

---

## 2026-10-26 — Feature: 007-004-termination-not-success (epic 007)

**Cerrada el 2026-10-26** tras review de **3 rondas → 0 bloqueantes** (sesión
`<session>`, reviewer `openai/gpt-6.1-sol`): ronda 1 **NO APTO con 3 bloqueantes
+ 1 menor**, ronda 2 **1 bloqueante** (el mismo B3, cerrado a medias) y ronda 3 **APTO** con ese
bloqueante cerrado. Cuarta unidad del plan de `epic-007`: **terminar no es tener éxito** — el sobre de
delegación declara explícitamente **qué entrega existe** (`delivery: none | staged | received`), y ni
`rc` ni `termination` acreditan recepción, cierre de continuidad ni aprobación. Es además la
**primera aplicación real de 007-007**: la unidad se **suspendió** (`2026-10-26T02:18`) para trabajar
007-006 y se **reanudó explícitamente** (`2026-10-26T13:16`, `resume-unit`), conservando identidad,
binding y digests, sin re-despachar ni repetir recepción; el tramo final del RED y del review-fix
(`cdf66b3`, `7694be7`) se completó después de la reanudación, con entrega y gate registrados a las
13:26.
**Contrato:** `docs/specs/007-004-termination-not-success/spec.md` (PC-01..PC-18, INV-1..INV-11),
aprobada el 2026-10-24 bajo HITL delegada tras plan-review APTO CON AJUSTES.
**Evidencia:** `tests/test_007_004_termination_not_success.py` — **18 funciones, una por PC**,
parametrizadas (581 líneas). Reviewer: ronda 1 **50 passed** focal (+ **17 passed** de regresión
006-005 U1b), ronda 2 **83 passed** (focal + U1b) y ronda 3 **6 passed** (sólo PC-05). **La suite
completa se estaba ejecutando al escribir esta entry: el resultado y el gate de cierre los declara el
orquestador** — el reviewer se abstuvo expresamente de certificarla en las tres rondas.

**Qué cambió en el uso real.**
- **`delivery` en el sobre** (`attempt, session, termination, delivery, delivery_ref, diagnosis`),
  vocabulario cerrado: `none` (no acredita entrega consumible; `delivery_ref` nulo y **no prueba
  ausencia** de cambios ni de efectos durables), `staged` (referencia al descriptor existente de
  partes preparadas, pendiente de recepción), `received` (referencia al recibo durable existente,
  **pendiente de validación** por el consumidor). `delivery_ref` sigue siendo **una sola** referencia:
  no se agrega un segundo campo, ni un recibo, ni un registro, ni un almacén.
- **Tabla exhaustiva de combinaciones.** Válidas: `completed+staged` (ruta nativa `record`),
  `completed+received` (llegada externa), y `blocked` / `transport-error` / `timeout` / `cancelled` /
  `unknown` **+ `none` + `null`**. Todo lo demás es inválido, en particular: `completed+none`;
  terminación no completada con `staged` o `received`; `none` con referencia no nula; `staged`/
  `received` sin referencia, vacía o de tipo incorrecto; vocabulario desconocido; descriptor
  presentado como recibo (o al revés) al validar el artefacto; y **una combinación estructuralmente
  válida pero incompatible con la ruta**.
- **Productores.** `record` con payload válido → `completed+staged` (descriptor); `record` con
  intento registrado y sin payload → `unknown+none`; `record` con correlación contradictoria →
  `blocked+none` sin registrar el intento ni preparar entrega; el adaptador OpenCode concluido con
  recibo → `completed+received`, y **`completed` sin ruta de recibo falla cerrado como
  `transport-error`** en lugar de emitir `completed+none`; `cdad_delegate.py` **retransmite** los seis
  campos (sin registrar, sin recibir, sin preparar otra entrega) y sus fallos propios son
  `timeout+none` / `transport-error+none`; `dispatch` retransmite el sobre externo validado.
- **La ruta externa no acepta `staged`.** `completed+staged` es válido para `record` nativo, pero en
  la llegada externa el módulo del runtime es dueño de la recepción: se rechaza como respuesta de
  protocolo (`transport-error+none+null`), sin staging ni recepción.
- **Rechazo de contradicciones (§4.4), fail-closed y sin efectos de aceptación**: no se retransmite,
  no se corrige en silencio hacia un éxito, no se registra ni materializa, se diagnostica con
  `transport-error+none+null` y **se conservan las identidades utilizables** del sobre original. La
  contradicción **no se repara borrando la referencia**.
- **Compatibilidad histórica acotada.** La **ausencia** de `delivery` es la única condición que la
  activa (un campo presente con `null`, valor desconocido o tipo incorrecto **no** es un histórico
  válido). El consumidor usa el **contexto conocido** de la operación, nunca el nombre del archivo:
  en la llegada externa, `completed` es recepción sólo si la referencia **ES** el recibo durable de
  *este* encargo y el verificador canónico del productor lo acepta. No se prueban rutas alternativas
  hasta encontrar una que permita avanzar.
- **Consumo con dueños únicos.** `references/cli-delegation.md` es dueño de la forma, vocabularios,
  tabla, histórico y significado de `rc`; `references/re-entry.md` es dueño del **procedimiento de
  consumo** por ruta (`none` → no avanzar; `staged` → `receive` existente y después validar el
  recibo; `received` → sólo validar, sin otra recepción ni vuelta a staging), con las obligaciones de
  continuidad de 007-003 antes de efectos posteriores y el **gate decidido por separado**.
  `sources/roles/orchestrator.md` y los dos adaptadores **remiten** y no copian la tabla; la ruta
  **FINAL TEXT sin sobre** conserva su camino propio.
- **`rc` intacto:** `0` cuando la interfaz produce un sobre (aunque comunique bloqueo, timeout o
  rechazo de protocolo), errores previos sin sobre con su `rc` no cero, y el `rc` interno del
  adaptador no sustituye un sobre válido. Sin `--strict-exit`.
- **Orientación y continuidad sin redefinirse**: forma y vocabulario de `situation`/`next.operation`
  (007-001) y el cierre de continuidad con N explícito y recuperación por
  `validate-receipt --close-continuity --continuity-attempt N` (007-003) quedan iguales; el sobre no
  introduce una situación de éxito ni una transición automática.

**Decisiones relevantes.** (1) **Distinción general de entrega en vez de parchear `blocked`**: la
ambigüedad entre resultado preparado y recibo durable es la misma enfermedad, y tratarla una sola vez
en el sobre evita dos reglas que se contradicen; el precio es un campo nuevo en todas las rutas.
(2) **Conservar `rc`** frente a migrarlo: preserva el contrato publicado y evita una migración shell,
a costa de que la protección dependa de **validar el sobre y seguir la ruta correcta**, nunca de leer
`rc` como éxito funcional. (3) **Ninguna autoridad persistente nueva**: `delivery` describe el
artefacto existente, no lo valida ni lo reemplaza (consecuencia directa de ADR-014). (4) **Una
definición por responsabilidad**: esquema en delegación, consumo en reentrada, y fuentes/adaptadores
por referencia — el menor O1 de la ronda 1 era exactamente la duplicación de acciones en la fuente del
orquestador, y se retiró regenerando ambos derivados. (5) **La normalización histórica valida y
vincula** en lugar de contentarse con «archivo observable» (corrección de B1): el localizador y el
verificador son **del productor** — `cdad_result.durable_receipt_path`
(`<root>/.cdad/runtime/results/<execution>/<packet>/receipt.json`) y `cdad_result.validate_receipt`,
importados (ADR-036), no una ruta compuesta por el consumidor ni una heurística de sufijo; el
trade-off es que el consumidor depende de la regla del productor en vez de tener la suya.
(6) **Rechazar la contradicción en vez de normalizarla** (corrección de B2): una terminación no
completada con referencia se diagnostica, exista o no el artefacto, porque borrar la referencia
convertía un fallo de protocolo en una no-entrega válida.

**Trazabilidad.** RED `1eedb3e` (red-001, declarado incompleto), `62770d6` (red-002), `9190b94` y
`e7a4336` (red-003: PC-03 por directorio hermano, PC-11 histórico externo exacto y oráculos
endurecidos de PC-09/13/17/18 con regresión diferencial de orientación); GREEN `8a151a7`; conjunto
cerrado de claves de la interfaz `930d1ba` (la comparación por igualdad de conjuntos **no** se
debilitó); huecos de tests de la review ronda 1 `6c5e0da`; fix B1/B2/O1 `2118794`; fixtures de
adaptador que ahora emiten `delivery` `cdf66b3`; PC-05 con terminación exacta `7694be7`. Producto: 9
archivos, **+457/−54** —`cdad_delegate.py`, `cdad_delegate_opencode.py`, `cdad_dispatch.py`,
`cdad_result.py`, `cli-delegation.md`, `re-entry.md`, `sources/roles/orchestrator.md` y los dos
adaptadores de `sources/agents/adapters/`— más los dos orquestadores regenerados (+36/−10 cada uno);
tests: `test_007_004_termination_not_success.py` (581 líneas), `test_005_009_t1_interface.py`
(+2/−1) y el fixture de `test_007_003_continuity_at_edges.py` que ahora emite `delivery`. Contexto del
camino: el primer RED quedó bloqueado por la génesis legado de la continuidad (`verify-begin`,
resuelto con la enmienda §2.3.1 de 007-003 y `docs/decisions/reanchor-exec-007-004-termination-not-success-001.md`),
una cuota semanal agotada dejó sin test-writer al despacho, y la unidad se suspendió para trabajar
007-006.

**Deuda técnica detectada.**
- **Límite declarado de la barrera de validación:** la retransmisión **explícita** `completed+received`
  **no revalida** el recibo — `cdad_delegate.py` conserva el sobre tal cual y la validación pertenece
  al consumidor (§6.2: `validate-receipt` antes de continuar). Sólo la **normalización histórica**
  valida y vincula. El trade-off es deliberado (el relay no registra ni recibe otra vez), pero
  significa que la primera barrera ante un adaptador que declare `received` con una referencia
  inválida es el consumidor, no la llegada.
- **Efectos inciertos honestos:** `delivery=none` no prueba ausencia de cambios ni de efectos durables;
  el `transport-error` que clasifica una respuesta de protocolo no utilizable **no prueba ausencia de
  efectos** del intento original (se reconcilian por las rutas existentes).
- **Sin runtime externo real ni despliegue en HOME** (la versión adoptada registra `6b3da4e`): la
  adopción del envoltorio privado `.cdad/local/deleg.sh` y de los consumidores externos es
  verificación de **007-005**, no de esta feature; ninguna capacidad nueva existe aún en la copia
  instalada.
- **Regresiones agrupadas no certificadas** (abstención de la ronda 1): las corridas de 007-001/003/007
  agotaron los límites de 120 y 300 s sin resumen final, así que **no se declaran verdes**; la
  inspección del diff no halló cambios en sus algoritmos. Es deuda de **consolidación de la suite**
  (ver abajo).
- **`SUITE-CONTAMINATION` (media, heredada) sigue abierta:** tests que pasan aislados y fallan en
  corridas grandes por HOME/XDG no aislados (`test_005_009_t2_opencode_adapter*`,
  `test_006_001_t1b_service_mode*`) — la corrida de cierre de esta feature es justamente el escenario
  que la expone, así que un fallo aislado en la suite completa no debe leerse como regresión de
  007-004 sin aislamiento previo.
- **Estado del proyecto a revisar en el cierre:** `review_status` del state sigue siendo el **heredado
  de 005-014** (la suspensión lo conservó y las tres rondas de esta feature no lo reescribieron) y
  `current_stage` dice `discovery`; ninguna de las dos cosas refleja el trabajo real. Lo declaro como
  observación verificable, no como defecto: la decisión y la eventual corrección son del orquestador.
- **Heredadas sin cambios:** `SUSP-GUARD`, **`SUSP-LOCK`** (los escritores de continuidad no comparten
  el lock del proyecto), `SUSP-APPROVAL`, `SUSP-IDENTITY`, DT-8/F011, DT-9, `scope_validation: unknown`,
  W-U6-*, ausencia de CI.

**Próxima feature en cola.** `007-005-serial-reception` (`queued`; requiere **versión adoptada**): es
la que puede ejercer la recepción real y la revisión del envoltorio local, es decir lo que esta
feature **no** declara demostrado. Antes o en paralelo, el **despliegue** (orden del dueño): sin él,
ni `delivery` (007-004) ni `withdraw`/`republish-agents` (007-006) existen en la copia instalada.
Transversal y ya visible en las tres rondas: la **consolidación de la suite** (contaminación entre
tests por HOME/XDG, corridas agrupadas que agotan límites sin resumen final). El epic queda **6/7**.

---

## 2026-10-26 — Feature: 007-006-withdraw-and-republish (epic 007)

**Cerrada el 2026-10-26** tras review de **2 rondas → APTO** (sesión
`<session>`; la ronda 1 fue NO APTO con 3 bloqueantes, los tres cerrados en la
ronda 2). Sexta unidad del plan de `epic-007`: dos bloqueos independientes dejan de resolverse por
rodeo — un paquete `prepared` que nunca se va a despachar **se retira explícitamente con motivo**, y
los agentes derivados del proyecto **se republican sin fabricar un paquete**. **Contrato:**
`docs/specs/007-006-withdraw-and-republish/spec.md` (PC-01..PC-13, consolidadas en 8 por AJ3,
I1..I7) con los ajustes AJ1–AJ4 y las tres **notas registradas en la implementación** (que registran
lo que el GREEN precisó y no amplían el alcance aprobado).
**Evidencia:** `tests/test_007_006_withdraw_and_republish.py` — 15 funciones parametrizadas → **61
casos** en la corrida del reviewer (ronda 2; 56 en la ronda 1), regresión revisada **31 passed**
(`checkpoint_vs_begin` + `writeahead` + `suspend_resume_units`) y `validate-state` **VALID**. **La
suite completa se estaba ejecutando al escribir esta entry: el resultado y el gate de cierre los
declara el orquestador** — el reviewer se abstuvo expresamente de certificarla.

**Qué cambió en el uso real.**
- **`register-transition --transition withdraw --packet P --note "motivo"`** (`cdad_packet.py`):
  retira el paquete **activo `prepared`** cuya ausencia de despacho y efectos es verificable. Exige
  identidad coherente entre estado, request publicado y ejecución, y motivo no vacío; etiqueta
  canónica `stage: "packet-withdrawal"` y `resolution: "withdrawn"` **implícita** (no se pide
  `--resolution`). El estado terminal **reutiliza `failed`**: la distinción semántica vive en la
  entrada (`transition: "withdraw"`, `resolution: "withdrawn"`), nunca en un estado nuevo y nunca
  como fallo de ejecución (I1). Sólo cambian `active_packet.status`, la entrada de `stage_history` y
  `last_updated`; `REQUEST.json`, `PACKET.md`, el contexto y el resto de los archivos quedan byte a
  byte (I2) y el siguiente `prepare` queda libre sin reemplazo.
- **Rechazo de todo efecto positivo o inconcluso**, nombrando fuente y causa: despacho registrado,
  registro ilegible o de identidad no establecible, cualquier archivo de resultado (aunque no haya
  recibo válido), materialización (aunque el registro sea ilegible), disposición o selección de
  disposición no verificable, paquete distinto/no activo/no `prepared`, continuidad no verificable,
  motivo vacío. **Inconcluso nunca se lee como ausente** (I3): se consume el criterio conservador del
  reanclaje (`cdad_continuity._require_reanchor_effect_free`) en lugar de un detector propio, y un
  registro de despacho cuyo `packet_id` no tiene request publicado es **INCONCLUSA** en el ámbito
  examinado. El diagnóstico nombra **el efecto más avanzado** (materialización por delante de recibo o
  archivo de resultado).
- **Ningún flag ajeno se ignora** (PC-07): los 21 campos de las otras clases (aprobación, recibo,
  artefactos, resultado, avance operacional, cierre, supersesión) producen rechazo sin cambios, antes
  del lock y de toda escritura.
- **Idempotencia por motivo** (I4): la repetición idéntica es éxito **sin escrituras** ni entrada
  nueva; un motivo **distinto** para un retiro ya registrado es **conflicto (rc 1)**, no otra decisión.
- **Continuidad del retiro (AJ2).** Si existe cabeza vigente del mismo paquete, se anexa **un**
  `record: "checkpoint"` enlazado por `prev` que conserva objetivo, decisiones, incertidumbres,
  referencias, `changes` y **`evidence` con su clasificación y sus antecedentes**, y sólo agrega la
  decisión de retiro (que cita la clave de transición y el motivo) y un `next_action` «no despachar;
  preparar un nuevo encargo». **No se crea `begin`, recibo ni `receipt_checkpoint`**: no hubo
  entrega. Una cabeza de **otro** paquete se conserva byte a byte; sin cabeza no se fabrica cadena;
  una cabeza ilegible, íntegramente no demostrable o en split-brain **bloquea** el retiro en lugar de
  presumirla ajena.
- **`republish-agents --project-root ROOT`** (`cdad_packet.py`): republica los agentes derivados del
  proyecto y su manifiesto desde la instalación resuelta, **reutilizando** `_build_derived_payloads`
  y sus garantías (permisos, temporales aceptados, procedencia, manifiesto, detección de modificación
  local y retiro de los nombres administrados que la fuente dejó de publicar). **No prepara paquete
  ni fabrica uno auxiliar**; admite un paquete activo `prepared`, `dispatched` o terminal y **no
  opera sobre él**: estado de ciclo, paquetes, política y continuidad quedan idénticos (I5). Bytes ya
  coincidentes ⇒ éxito sin reescritura de destinos. Sin fuentes instaladas, o sin contexto v2 y
  política aceptada verificables ⇒ **rechazo explícito**, sin contexto creado ni política aceptada por
  efecto lateral. Conserva **literalmente** el `model:` instalado, incluida su ausencia (I6): CDAD no
  elige modelo.
- **Resolución del DRIFT de `project`.** Sin cambiar la forma de `compact-view-v1`, el bloque de
  versión sigue nombrando la pata que diverge y, **sólo** cuando la única divergente es `project`,
  ofrece `republish-agents --project-root ROOT` ejecutado con el script instalado. Otras patas no
  reciben promesa alguna. Se conserva `packet-prepared → validate-packet` **incluso con `begin`
  vigente y DRIFT** (estar preparado no demuestra intención de retirar) y, tras un retiro, el paquete
  terminal no se selecciona como pendiente ni se propone para despacho: con ejecución activa y sin
  otros pendientes corresponde `execution-active → resume`.
- **Guarda por unidad suspendida (AJ1).** `withdraw` y `republish-agents` aplican la guarda de
  007-007 antes del replay idempotente, y la resuelven **por la unidad propietaria del paquete
  citado** —vía `suspended_units[].unit_state.active_packet` o el `feature_id` del `REQUEST.json`
  publicado—, no por la unidad activa: el paquete de una suspendida se rechaza con **rc 1** y
  diagnóstico que nombra paquete y unidad, mientras una unidad activa distinta **no** queda bloqueada
  para operar sobre lo propio (el comportamiento de la ronda 1 devolvía rc 2 y perdía la
  clasificación). `suspended_units` se conserva íntegro, `open-unit` y la selección explícita no
  cambian y la reanudación de una suspendida no se ofrece desde estos verbos.
- **Publicación transaccional.** El retiro publica **en una sola transacción** el cuerpo del
  checkpoint, su cabeza y el estado: `cdad_continuity.plan_write` **calcula y no publica**, y el
  llamador publica el plan junto con sus propios artefactos; el rollback restaura los destinos ya
  reemplazados y retira sólo lo que la operación creó, sin tocar entradas ajenas, con recuperación de
  transacción interrumpida. `republish-agents` rechaza destinos que no pueden ser archivo regular
  **antes** de escribir un temporal y, si falla un reemplazo posterior, restaura los ya hechos: ni un
  rechazo ni un error dejan un conjunto parcial de derivados.

**Decisiones relevantes.** (1) **Reutilizar el terminal `failed`** en lugar de introducir un estado
nuevo: el vocabulario de estados de paquete no crece y la semántica queda auditable en la entrada; el
trade-off declarado es que un lector que mire sólo `active_packet.status` no distingue retiro de
fallo —la distinción se exige leerla de la transición—. (2) **Retiro y disposición no se fusionan**:
la disposición resuelve un despacho que no volverá; el retiro declara que el encargo **nunca llegó** a
despacharse, y por eso se rechaza ante cualquier efecto y no se amplía el vocabulario de
`disposition`. (3) **Republicación desacoplada del ciclo de paquetes**: resolver el DRIFT no debe
costar un encargo nuevo ni tocar el estado; el precio es que el verbo exige fuentes instaladas y una
política aceptada verificables, y por eso no promete reparar las otras patas de versión. (4) **Seam
transaccional en el producto de continuidad**: el checkpoint de acompañamiento se **planifica**, no se
publica por su cuenta — es la corrección estructural del bloqueante de la ronda 1, no un parche local
del retiro. (5) **Extensión por referencia**: 007-001 (orientación) y 007-002 (borde de efectos del
despacho) se extienden **por referencia a este documento**; sus bytes aprobados y sus pins de
`specification` quedan intactos (`73f26ad`).
**Trazabilidad.** RED `25227ec`; GREEN `5fc685f`; fixture de materialización `79c1cd1`; contrato
cerrado de 007-002 sin tocar `73f26ad`; re-aprobación del gate con las notas de implementación
`1dc6f3a`; casos de la review ronda 2 (transaccionales y guarda por unidad) `dd095bc`; fix de
publicación transaccional y guarda por unidad `17b11d5`; contrato y gate de la fixture AJ1 `679305d`.
Producto (rango `25227ec..HEAD`): **7 archivos, +822/−73** —`cdad_packet.py`, `cdad_continuity.py`,
las cuatro references (`project-execution.md` §10 nuevo, `continuity.md`, `orientation.md`,
`re-entry.md`) y `sources/roles/orchestrator.md` (wiring de recuperación por referencia)— más los dos
orquestadores regenerados con `make agents`; tests: 1 archivo nuevo, +1777.

**Deuda técnica detectada.**
- **Cobertura de PC-13 declarada inexacta por el reviewer (ronda 2):** los casos nuevos bloquean la
  **preparación** de temporales y comprueban ausencia de cambios, pero **no demuestran el rollback
  posterior al primer reemplazo**; el comentario del test que afirma un fallo «después de publicar el
  checkpoint» es inexacto. El rollback sobrevenido durante los reemplazos está **revisado por
  inspección, no certificado empíricamente** (abstención expresa del reviewer).
- **Suite completa y regresión proporcional: no certificadas por el reviewer**; el gate de cierre es
  del orquestador (y es la condición de esta entry).
- **Caso 105 no resuelto como «caso real»** (AJ4): la evidencia integrada es la fixture de identidad
  genérica con las dos rutas —`prepared + begin + DRIFT → republish` y `→ withdraw`— y su composición
  en ambos órdenes; el proyecto externo **no se inspeccionó** y no se declara resuelto.
- **Sin desplegar en HOME** (la versión adoptada registra `6b3da4e`): **ninguna de las dos
  capacidades existe en la copia instalada**, así que un DRIFT real de `project` no se repara aún con
  el CLI instalado. El despliegue es lo que habilita el uso real y cierra además la excepción de
  arranque heredada.
- **Heredadas sin cambios:** `SUSP-GUARD`, **`SUSP-LOCK`** (los escritores de continuidad no comparten
  el lock del proyecto: la transacción de 007-006 cubre el estado y lo que el propio verbo publica, no
  un escritor concurrente de continuidad), `SUSP-APPROVAL`, `SUSP-IDENTITY`,
  **`SUITE-CONTAMINATION`**, DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, ausencia de CI.

**Próxima feature en cola.** `007-004-termination-not-success` — **hoy suspendida** (abierta en
`discovery`, con entregas RED y `review_status` heredado de 005-014, discrepancias que la suspensión
**conserva**, no repara): se reanuda **explícitamente** por el ciclo (`resume-unit --feature`) y
recién entonces su paquete preparado queda gobernable. Ojo con el orden real de las salidas: mientras
la unidad siga suspendida, el retiro de su paquete es un estado protegido (AJ1, rc 1) — la guarda
impide el atajo, y la salida es reanudar y después decidir con los verbos existentes (retirar si el
encargo no se despachará, o disponer si se despachó). Después `007-005-serial-reception` (`queued`,
requiere versión adoptada) y, transversal, el **despliegue**. Orden acordado: 007-007 → 007-006 →
007-004 → 007-005. El epic queda **5/7**.

---

## 2026-10-25 — Feature: 007-007-suspend-resume-units (epic 007)

**Cerrada el 2026-10-25** tras review de **4 rondas → APTO CON AJUSTES** (sesión
`<session>`). Séptima unidad del plan de `epic-007` (alta aprobada por el
dueño el 2026-10-25): una unidad se interrumpe en un **borde seguro**, se trabaja otra y la primera
se **reanuda explícitamente**, sin perder estado, identidad ni trazabilidad y sin repetir efectos.
**Contrato:** `docs/specs/007-007-suspend-resume-units/spec.md` (PC-01..PC-17, consolidadas en 10
postcondiciones normativas por A5; INV-1..INV-8) con los ajustes A1–A5 del orquestador.
**Evidencia:** `tests/test_007_007_suspend_resume_units.py` (16 casos, parametrizados), suite
completa **1582 passed / 38 failed — todos del RED de 007-004** (esperados), gate por superficie
**947 passed**. **Excepción de arranque acotada** (handoff 2026-10-25): los despachos de la feature
fueron por subagente nativo, sin `begin`/`record` ni recibo; sustituye el recibo la spec aprobada
más los commits.

**Qué cambió en el uso real.**
- **`suspend-unit --feature ID --reason TEXT` y `resume-unit --feature ID`** (`cdad_packet.py`), con
  `--feature` obligatorio en ambos: no hay selección por directorio reciente, orden de suspensión ni
  única candidata (I8). Códigos: `0` éxito, `2` rechazo de entrada, coherencia, vigencia, seguridad o
  lock ocupado, con diagnóstico que nombra unidad, fuente del bloqueo y acción necesaria.
- **`suspended_units`**: campo aditivo del estado (ausente = `{}`; presente mal formado =
  incoherencia) que conserva por id el `unit_state`, `resume_checks`, motivo y fecha. Se agrega a
  `assets/state-template.json` y la entrada del epic pasa a `status: "suspended"`.
- **Borde seguro.** Sin paquete seleccionado no hay trabajo irresuelto; `prepared` exige ausencia
  verificable de despacho, resultados, materializaciones y disposiciones incompatibles; `dispatched`
  se rechaza (primero recibir o disponer por las rutas existentes); el terminal exige resolución
  demostrable por recibo/disposición; señales ilegibles, discordantes o inconclusas se rechazan. No
  alcanza con leer `active_packet.status`: el examen cubre los intentos pendientes de la ejecución.
  **RED es borde válido** si su entrega está recibida y no hay despacho pendiente.
- **Reanudación conservadora.** Se construye una vista candidata con `unit_state` restaurado, **sin
  publicarla**, y se verifica identidad y binding contra el contexto existente, epic y autoridad
  vigentes, política y versión, integridad de referencias y digests de `resume_checks`, validación y
  aprobación del paquete conservado (contrato pineado) y la cadena de continuidad. Una referencia
  ausente o alterada bloquea sin efectos; el verbo **no aprueba sustituciones** ni tiene opción de
  omisión.
- **Continuidad.** Con cabeza existente se anexan `checkpoint` enlazados por `prev` (decisión con
  motivo y `next_action` «no despachar; reanudar explícitamente ID» al suspender; decisión de
  reanudación y la siguiente acción previa al suspender al reanudar), conservando identidad,
  autoridad, paquete, intento y antecedentes. **No se crea `begin`, recibo, `receipt_checkpoint` ni
  una ejecución nueva**; sin cabeza no se fabrica cadena.
- **Ningún consumidor permite avanzar una suspendida (A2, I7).** `prepare`, `register-transition`
  (todas las transiciones), `cdad_dispatch.py dispatch`/`record`, `cdad_continuity.py`
  `begin`/`checkpoint`/`checkpoint-receipt`/`reanchor` y `cdad_result.py receive` (incluidos replay
  durable y `--late`, comprobado **antes** del retorno temprano) resuelven la unidad desde su propia
  identidad y rechazan. Las lecturas (`status`, `verify-begin`, `reconcile`, `resume`, `validate-*`)
  siguen permitidas y no habilitan avance; `receive` deja leer y validar recibos ya existentes.
- **Orientación (A4).** `compact-view-v1` suma `suspended_units` (orden determinista por
  `feature_id`, `[]` si no hay) y, sin unidad activa con suspendidas coherentes,
  `situation: "units-suspended"` con `next.operation.verb: "select-unit"` —**instrucción de
  selección, no verbo nuevo de CLI**— y `next.alternatives` (`resume-unit` con `--feature`
  obligatorio; `open-unit` sólo si hay unidades elegibles). No elige ni abre por su cuenta.
- **Publicación transaccional.** Estado, historial y avance de cabeza se publican bajo el lock del
  proyecto con rollback ante fallo y recuperación de transacción interrumpida; la repetición de
  `suspend-unit` sobre lo ya suspendido (o de `resume-unit` sobre lo ya activo) devuelve `2` sin
  escrituras ni checkpoints extra. `open-unit` admite reposo con suspendidas, conserva el registro y
  abre sólo una `queued` elegible, sin ignorar dependencias incompletas.

**Decisiones relevantes.** (1) **Registro por id, no pila**: se conserva el binding activo y se
agrega `suspended_units`; es el incremento serial, no un mapa de ejecuciones concurrentes —
paralelismo (B3/B4) queda para el epic siguiente. (2) **Estado de unidad separado del estado del
proyecto**: se preservan valor *y* presencia/ausencia de `active_feature`, `current_stage`,
`tdd_substage`, `postconditions_status`, `audit_status`, `review_status`, `active_packet` y
`execution` (inventario normativo único, sin listas divergentes por operación); no se archivan ni
restauran `stage_history`, `epic_history`, `epic_features`, autoridad, política, aprobador, versión
ni metadatos. (3) **Continuidad enlazada, no regenerada.** (4) **Suspensión no es retiro**: un
`prepared` sigue preparado; no se usa `withdraw`, no se marca éxito ni se cierra (I2). (5)
**Verificación conservadora**: reanudar no vuelve vigente evidencia que cambió ni reinterpreta otro
contrato como aprobado. Trade-off asumido: la restauración exige que el contrato vivo esté
reconciliado antes de reanudar (un impacto de planificación no invalida retrospectivamente el
contrato recibido, pero bloquea hasta la decisión existente).

**Trazabilidad.** RED `04e002b`; fixtures y compatibilidad de status `34fc6a1`, `0fc5602`,
`86a91c6`, `1f1f1ea`; GREEN `d785058`; endurecimiento de bordes `91729ed` → `9145fe5`; pins antes de
suspender `c4fa1b6` → `51212a6`; aperturas vacías y estado gestionado `084cb64` → `276f14b`;
continuidad sin estado gestionado `d3b253a`; INV-4a en la fuente del orquestador `e877751` (más los
agentes regenerados). Producto: **13 archivos, +634/−11**; tests: 2 archivos, +546/−7 (incluye la
compatibilidad de `test_007_001`).

**Deuda técnica detectada.**
- La clasificación **gestionado/standalone** de la continuidad se elude retirando además el registro
  canónico: **no es frontera de seguridad** y no habilita despacho (decisión MVP declarada).
- Los escritores de continuidad **no comparten el lock del proyecto**: la publicación transaccional
  de `suspend-unit`/`resume-unit` no cubre la cabeza de continuidad. Preexistente.
- **No se re-verifica la aprobación** ante borrado manual del historial.
- La **identidad la suministra el llamador** (B1 de la ronda 1): puede apuntar a otra unidad y eludir
  la guarda si además se manipulan los insumos.
- **Contaminación entre tests en corridas grandes** (`test_005_009_t2_opencode_adapter*`,
  `test_006_001_t1b_service_mode*`): pasan en aislamiento y fallan con vecinos; es integridad de la
  suite (HOME/XDG no aislados), no regresión de producto.
- Heredadas sin cambios: DT-8/F011, DT-9, `scope_validation: unknown`, W-U6-*, ausencia de CI.
- **Sin desplegar en HOME** (la versión adoptada registra `6b3da4e`): el despliegue cierra la
  excepción de arranque y habilita el uso real.

**Próxima feature en cola.** `007-006-withdraw-and-republish` (`depends_on: [007-007]`): retirar un
paquete `prepared` nunca despachado con motivo y republicar agentes derivados sin `prepare`. Orden
acordado: 007-007 → **007-006** → 007-004 → 007-005 (esta última requiere versión adoptada). Primera
operación tras el despliegue autorizado: **suspender realmente 007-004** (abierta en `discovery` con
entregas RED y `review_status` heredado de 005-014 — discrepancias que la suspensión **conserva**, no
repara) y abrir 007-006 por el ciclo. El epic queda **4/7**.

---

## 2026-10-24 — Feature: 007-003-continuity-at-edges (epic 007)

**Cerrada el 2026-10-24** tras review APTO (`a51e9b8`). Tercera unidad de `epic-007`: la continuidad
deja de depender de prosa y se exige en los **bordes ejecutables**. **Contrato:** `spec.md`
(PC-01..PC-06, INV-1..INV-10). **Review:** NO APTO (3 BLOCKING por CLI) → 1 subsistente → **APTO**.
Evidencia: `tests/test_007_003_continuity_at_edges.py` (10 casos) + suite completa **1537 passed**.

- **`verify-begin`** (read-only): antes de transportar se exige cabeza `record="begin"` con
  `execution_id`/`packet_id`/`attempt` coincidentes y encadenamiento **demostrable** hasta el génesis.
  Un `begin` histórico, un checkpoint posterior o un ancestro legado sin `prev` ya no habilitan transporte.
- **`checkpoint-receipt`**: cierre común e idempotente de recepción para las tres entradas de reentrada,
  con unicidad por `(execution_id, packet_id, attempt)` y contenido `(ruta normalizada, sha256)`.
  Cerrar no recibe, materializa ni aprueba.
- **`prev` aditivo en el cuerpo**: la pertenencia a la cadena ya no reside sólo en la cabeza reemplazable;
  entra en el digest físico y se retira sólo en la comparación de repetición; legados legibles.
- **`changes`/`evidence`** con `vigente|invalidada`, motivo y antecedente; invalidar no se rehabilita por
  igualdad de bytes, cambio de hash ni reanclaje, y un antecedente sobre historia no demostrable se rechaza.

**Alcance del flag.** `--continuity-attempt` es obligatorio **sólo con continuidad** y ahí falla cerrado;
sin continuidad el despacho procede y declara `provenance.continuity: "absent"`. Hacerlo universal rompía
~200 pruebas de andamiaje. No se infiere del `attempt-id` textual.

**Trazabilidad.** `5708c69`, `d531839`, `a36e73e`, `9209d15`, `533b804`, `acd51e8`, `25fb0c2`, `a51e9b8`.

**Deuda.** La herramienta nativa sigue siendo invocable fuera del wiring: garantía procedimental, no
sandbox. La aplicabilidad de la evidencia la declara el escritor. Persisten DT-9 (flake de esperas),
DT-8/F011, `scope_validation: unknown`, W-U6-*. **Epic abierto: 3/5.** Siguiente: `007-004-termination-not-success`.

## 2026-10-24 — Feature: 007-002-dispatch-recovery (epic 007)

**Cerrada el 2026-10-24** tras review APTO. Segunda unidad de `epic-007-reliable-cycle-operation`:
hace que una decisión ya registrada sea **consumible** en vez de un callejón sin salida.
**Contrato:** `docs/specs/007-002-dispatch-recovery/spec.md` (PC-1..PC-16, INV-1..INV-8).
**Review:** `review-001` **NO APTO** (2 BLOCKING reproducidos) → re-review **APTO**. Evidencia focal:
`tests/test_007_002_dispatch_recovery.py` (18 casos) + regresión **105 passed**.

**Qué cambió en el uso real.**
- **`reconcile` reconoce `disposed`**: un despacho sin recibo resuelto por una disposición canónica
  deja de informarse `dispatched-unknown`. Se agrega **siempre** `signals.disposition` —`null` o
  `{resolution, replaced_by, record:{path, index, transition_key}}`, con `record.index` 0-based
  (ADR-035)— y se conserva el envelope, `reconcile-v1`, `rc=0`, `repeat_effect=false`, `escalate=false`.
- **La precedencia no se invierte**: autoridad expirada, recibo ilegible, recibo legible y
  materialización siguen dominando; las señales comprobadas viajan igual. Una disposición **sin
  evidencia de despacho** produce `unknown`, no `disposed`.
- **`prepare --replace-packet` acepta un `failed` dispuesto** y lo reemplaza **sin exigir deriva**,
  conservando el encargo, los pisos de rol y `plan_task`/`current_decisions`, publicando
  `.superseded.json` y dejando el predecesor byte a byte idéntico. El `failed` aislado se rechaza sin
  publicar. `replaced_by` declarado se respeta en sus tres casos (existente coherente, incoherente,
  inexistente), sin prometer una corrección que el productor no permite.

**Verificador canónico único (ADR-036).** La identidad la produce `cdad_packet`; `cdad_continuity`
**importa** ese verificador y la selección la ejerce una sola función. Exige la **estructura completa**
del payload con vocabularios cerrados y artefactos canónicos: un subconjunto con hash recalculado no es
la decisión. Devuelve causas, no excepciones.

**Correcciones que exigió la review.** B-1: el lector admitía payloads que el productor no puede emitir
(`exemption={}`, `current_stage` fuera de vocabulario, digests no SHA-256) y con hash recalculado llegó a
publicar un sucesor. B-2: un estado con codificación ilegible (`b"\xff"`) abortaba `reconcile` con
traceback porque `read_text` sólo capturaba `OSError`; ahora es fuente ilegible y el envelope se conserva
con `unknown` y causa.

**Trazabilidad.** RED `30d7419`, GREEN `9db0d28`, fixtures `21f14f7`, RED de corrección `e21f248`,
GREEN `33dca6c`. Producto: 2 archivos, +516/−7; tests: 1 archivo nuevo, 18 casos.

**Desvío de proceso declarado.** El paquete de GREEN **no llegó a prepararse**; el trabajo se registró por
sus commits, sin paquete ni recibo del implementer, y la feature no ejerció la cadena de recepción.

**Límite declarado.** Corregir una disposición conservando `resolution` y `replaced_by` idénticos es
imposible con el productor vigente (la identidad no incluye `supersedes` ⇒ no-op); la vía practicable es
cambiar la resolución con `--supersedes`. Forzar lo otro exige cambiar el escritor: queda como deuda.

**Deuda.** Corrección «en el mismo sentido»; diagnósticos sin formato estable; sin autenticación del autor;
historial sin payload no recuperable ni migrado; **sin desplegar en HOME**; heredadas (DT-8/F011,
`scope_validation: unknown`, DT-9, W-U6-*). **El epic sigue abierto: 2/5.** Siguiente:
`007-003-continuity-at-edges`.

## 2026-10-23 — Feature: 007-001-unambiguous-entry (epic 007)

**Cerrada el 2026-10-23** (ciclo técnico completo; la suite completa la corre quien cierra). Primera
unidad de `epic-007-reliable-cycle-operation` y la que define la **interfaz que consumen 002–004**.
**Contrato:** `docs/specs/007-001-unambiguous-entry/spec.md` sha256 `55f9723f…` (PC-01..PC-14,
INV-1..INV-8, §2.1–§2.4, §6), aprobado bajo la **HITL delegada del dueño** del epic-007.
**Review:** `review-001` NO APTO (3 BLOCKING reproducidos por CLI) → `review-002` NO APTO (residual
`null`) → `review-003` **APTO** sin hallazgos. Evidencia focal: **202 passed** (feature + regresión
005-003/005-011/005-012/005-013); `tests/test_007_001_unambiguous_entry.py` nuevo, 49 casos.

**Qué cambió en el uso real.** `cdad_packet.py status` dejó de ser prosa a interpretar y pasa a
nombrar, todo **aditivo** (`entry`, `next.route`, `next.source`, `authority.approval` conservan
nombre, valor y significado; PC-11 lo verifica en dos grupos):
- **`situation`**: seis valores con precedencia (`diagnosis`, `packet-dispatched`, `packet-prepared`,
  `pending-work-unresolved`, `execution-active`, `at-rest`); estado ilegible ⇒ `diagnosis` y `at-rest`
  exige estado legible.
- **`next.operation`**: `{verb, script, procedure, source}`, el **primer paso** (no una macro), con
  rutas relativas al skill instalado; `diagnose` es indicación al operador, no subcomando.
- **`authority.approval_reference`**: `{role, object, status, record, contract, reason}` con
  clasificación por **tablas ordenadas** (C1–C3 / D1 / S1–S6 / A1–A4, un resultado por fixture) y seis
  estados (`vigente`, `ausente`, `sustituida`, `contrato cambiado`, `no requerida`, `desconocida`).
  Es diagnóstico, no gate: no cambia `entry`, no registra transiciones, no altera el rc.
- **`unknowns`** conserva diagnóstico previo (contenido y orden) y sólo **extiende** causas (§2.4).
- **Mapa verbo→script con dueño único** en `references/orientation.md`, citado por
  `sources/roles/orchestrator.md` y los agentes generados; distingue `prepare --record-dispatch` del
  verbo `record` de transporte.
- Sigue **read-only** (PC-12) y **acotada** a 16.384 B (PC-13).

**Qué cierra.** AC-7.2 (no había gate vigente localizable), AC-7.5 (`entry` compartida) y AC-7.7
(verbos sin mapa) del epic-006. No cierra AC-7.1/.3/.4/.6/.8 ni la recepción: son 007-002..005.

**Decisiones.** Localizador **`record.index`** 0-based con historial determinado por `object`
(ADR-035) en lugar de JSON Pointer, que emitía el token `stage_history` y contradecía PD-1; el índice
cumple la verificabilidad sin enmendar tests aprobados. Bindings mínimos de pertenencia (ocho
controles) sin convertir la vista en gate. Confinamiento de la ruta resuelta del request antes de leer
(un symlink que escapaba producía `packet-prepared`/`vigente`). Clave ausente / `[]` / `null` /
ilegible se distinguen: sólo los dos primeros son `ausente`.

**Deuda que deja.** `reason` y causas de `unknowns` sin redacción estable (no parseables); `status`
es observación de archivos, no transacción atómica; el índice no nombra el historial; los bordes
`pending-work-unresolved`/`execution-active` quedan hasta 002–004; suite completa no consta
ejecutada; la **copia instalada en HOME no tiene la feature** (`grep -c approval_reference` → 0) y el
despliegue es reservado al dueño. Se mantiene la deuda heredada del epic (brecha 7, `W-U6-*`, flakes,
F011). **Siguiente:** `007-002-dispatch-recovery`.

## 2026-10-22 — Epic: epic-006-opencode-concurrency cerrado (AC-7 pendiente del owner)

Las seis features están cerradas (006-001..006-006) y la integración entre features está hecha con el producto desplegado (`adb7c31`, sin push): un único encargo de revisión de un borrador (006-006) que lleva una decisión vigente (006-004) y se despacha por el adaptador instalado en modo server (006-001/003/005). Detalle en `docs/epics/epic-006-opencode-concurrency/integration.md` y `closure.md`. **AC-7** (reanudar una unidad del otro proyecto activo con la versión desplegada) queda pendiente del owner. La deuda que se lleva está en el `closure.md` del epic.

## 2026-10-22 — Feature: 006-004-active-decisions-table (epic 006)

**Cerrada el 2026-10-22 (ciclo técnico completo; la suite de cierre la corre quien cierra, política
declarada en el paquete).**
Sexta y última unidad de `epic-006-opencode-concurrency`: **la tabla de decisiones vigentes del
proyecto** y, con ella, **la distribución de la decisión que gobierna el trabajo siguiente**. La
feature encadena dos cosas: (a) **la decisión que el dueño aprueba viaja en el encargo** del rol al
que gobierna, y (b) **el principio de general antes que específico** (enmienda 005 del plan del epic)
encuentra su casa canónica y llega al architect y al reviewer **por el mismo mecanismo de las filas**.
**Contrato:** `spec.md` sha256 `ee88d426…` (PD-1..PD-13, INV-1..INV-16, DEC-1..DEC-16, L-1..L-7,
D-1..D-6) + `plan.md`, aprobados el 2026-10-20 por el orquestador bajo la **HITL delegada del epic**
(el owner la mantuvo ese día), tras `plan-review-001..004` (B-1..B-4 cerrados). **El epic NO se
cierra** con la feature: el cierre del epic es un acto aparte.

**Problema medido (no presupuestado).** El proyecto tenía **33 ADR** y **ningún índice de
decisiones**: `grep -rn "Decisiones vigentes\|Current decisions" skills/ sources/ agents/ tests/
install.sh` → **0**. La sección es **nueva**, no una reorganización. Y el paquete de un rol **no
podía** llevar las filas por alcance: el alcance de lectura por defecto del test-writer es `contract`
+ `tests` ⇒ `docs/systemPatterns.md` quedaba fuera ⇒ las filas tienen que **viajar en el paquete**,
no en un archivo que el rol debe abrir. El estado de un ADR **no es derivable** (cuatro vocabularios
y tres formatos de estado, reemplazos parciales) ⇒ la columna de estado **la declara quien mantiene
la tabla**, no se re-deriva.

**Qué cambió en el uso real.**
- **Una decisión vigente puede viajar en el encargo.** Campo **opcional** `current_decisions` del
  request, declarado con `prepare --current-decision <JSON>` (**repetible**: cada valor es una fila
  JSON, y las filas quedan en el **orden declarado**). Sin el campo, el paquete es **byte-idéntico**
  al vigente **dentro de una misma revisión** (INV-2): la aditividad es intra-revisión y así se
  declara.
- **La forma de la fila la valida el producto; el contenido, el proyecto.** Conjunto **cerrado** de
  seis claves (`file`, `state`, `summary`, `roles`, `reference` y `superseded_by` **condicional**:
  exigido si `obsoleto`, prohibido si `vigente`): `file` debe **existir en el proyecto**; `state` ∈
  {`vigente`, `obsoleto`}; `summary` de **una línea**; `roles` no vacío dentro del vocabulario
  cerrado (los cinco roles delegados **más `orchestrator`**). El CLI **no** parsea el documento del
  proyecto: acoplar el producto a un formato de un markdown ataría el byte del paquete al estado de
  la tabla.
- **La fila debe nombrar al rol del paquete** (fail-closed, nombrando la fila y el rol): una fila
  que no concierne al rol **no viaja**, ni siquiera por descuido. Y **una fila `obsoleto` no es
  admisible en un paquete**: la decisión reemplazada **conserva su sitio en la tabla** (la historia
  importa) y **no se distribuye** — la distinción es del producto, no de la disciplina.
- **Tope de 32 filas por paquete, fail-closed.** 33 filas se rechazan nombrando el número declarado
  y el tope, **sin publicar nada**. El 32 es un **número declarado**, no un tope atado al inventario
  (que no sería un tope) ni derivado de él en ningún momento.
- **Sección `## Current decisions` sólo con filas.** Se emite entre `## Contract` y el bloque de
  plan-task, una entrada por fila, con sus cinco campos. Sin filas (o con la lista vacía) **no hay
  diferencia de bytes**; un rol sin filas aplicables recibe un paquete byte-idéntico al de hoy. El
  **test-writer no gana acceso a `docs/`**: las decisiones le llegan **dentro** del paquete, no por
  el alcance.
- **La tabla del proyecto es el índice, y su dueño es el orquestador.** «Decisiones vigentes» es el
  **primer H2** de `docs/systemPatterns.md` (en la plantilla del Memory Bank: `## Current
  decisions`), una fila por decisión. El **upkeep** —agregar la fila al aprobarse un ADR y marcar la
  anterior `obsoleto` **conservándola** con su reemplazo— vive en `references/stage-5-merge.md`
  §5.4 y **no agrega casillas al exit gate de stage 5**. El **reviewer** la revisa con dos
  comprobaciones (**alineación** con `docs/adr/` y **respeto** de las decisiones vigentes de su rol),
  cuyo procedimiento está en su dueño canónico `references/stage-4-review.md`; una fila desalineada
  es un **hallazgo** con `file:line`, veredicto y condición de cierre, **no** una puerta.
- **El principio de general antes que específico tiene una casa y dos obligaciones.** El texto
  normativo **y su límite** viven en **un único archivo** del skill instalable
  (`skills/cdad-cycle/references/design-principles.md`); el **architect** debe considerar las
  alternativas generales y específicas y explicar el criterio elegido; el **reviewer** debe evaluar
  consecuencias reales —duplicación que puede divergir, complejidad innecesaria, pérdida de
  capacidades y acoplamiento— con el límite explícito de que **la falta de una abstracción no es,
  por sí sola, un defecto**. El deber de cada rol es **duty**, no una copia: viaja **completo** por
  la fuente del rol y por el bloque estático del paquete (en la ruta de paquete el rol **no** carga
  el skill) y **nadie re-enuncia** el texto del principio.
- **El CAS se hace contra el digest base, y reconciliar es re-despachar.** Ante conflicto
  («current digest does not match expected_previous_sha256 (CAS): refusing to overwrite») la salida
  es **re-despachar al rol con un paquete nuevo sobre la base nueva**: **no** se fusiona a mano ni
  se **actualiza el digest esperado** para forzar el paso (eso borraría el cambio del otro escritor).
  El orquestador, que mantiene la tabla, escribe sus propias filas **directamente en `docs/`** con
  su commit y no comparte base con el scribe. La regla es **general** (afecta a toda
  materialización con CAS) y vive en el protocolo de materialización, no en el caso de la tabla.
- **El validador permanente lleva invariantes duraderas, no fotografías.** El bloque de
  `tests/validate-consistency.sh` comprueba **propiedades de coherencia** (cada fila apunta a un
  archivo que existe bajo `docs/adr/`; toda fila `obsoleto` nombra un reemplazo que existe; todo
  `roles` está en el vocabulario cerrado; ninguna fila re-enuncia el texto del principio; la nota
  declara que el estado lo declara quien mantiene la tabla) y **no nombra ningún ADR** ni fija
  ningún conteo ⇒ **aprobar un ADR nuevo o reemplazar cualquiera de ellos —ADR-034 incluida— no
  obliga a tocar los tests**. El inventario sembrado (26 filas, 8 `Proposed` excluidos) es
  **evidencia puntual** de la siembra, no una aserción permanente.
- **La plantilla nace sin decisiones.** La sección de la plantilla tiene encabezado y separador y
  **cero filas de datos**; la forma de la fila se explica **en prosa**, fuera de la tabla (una
  línea que empieza por `|` la leería el comprobador como una decisión). Un proyecto **sin**
  `docs/adr/` **no queda bloqueado**: `prepare` da rc=0 y sin sección, y el render con la lista
  vacía es byte-idéntico.

**Producto (U1 → U2 → U3 → U4 → U5 → U7 → U6 + el arreglo B-1).** Rango `86cb942..a815f9b`:
**67 commits, 65 archivos, +14801/−13**; de ellos **21 archivos de producto, +435/−4**
(`cdad_packet.py`, `design-principles.md` **nuevo**, las tres referencias de procedimiento, la
plantilla del Memory Bank, el esquema del request, los dos bloques estáticos, las dos fuentes de
rol y los **8 agentes regenerados** por el generador) y `tests/` suma **7 archivos nuevos,
+5301/−0**. Orden real: **U1** (la fila declarada, su forma y el tope) → **U2** (la sección aditiva
del render) → **U3** (el principio: una casa y las dos obligaciones) → **U4** (la tabla y su upkeep:
sólo plantilla y procedimiento) → **U5** (la siembra de este repo, materializada por el
orquestador con la aprobación del ADR-034 registrada) → **U7** (la verificación duradera de la
siembra) → **U6** (recorrido real) → **B-1** (la plantilla nace sin decisiones). Último commit de
producto: `fc1179b`.

**Aceptación real (U6, PD-12) — proyecto descartable, sin despliegue a HOME.** **E1..E7 y V-5
cumplen**: la fila llega al rol nombrado y una fila ajena se rechaza nombrando el rol; la fila
reemplazada queda `obsoleto` en la tabla y fuera del paquete; sin filas aplicables el render es
byte-idéntico (mismo digest a los dos lados); una fila que apunta a un ADR inexistente se rechaza y
el reviewer la reporta como **hallazgo**; un proyecto sin `docs/adr/` funciona sin cambios; el
principio está en el árbol instalable y lo nombran los dos roles; y la **cadena del CAS** corre
completa (base D0 → propuesta → D1 con la fila del orquestador → materialización **rechazada** por
conflicto → **re-despacho** con paquete nuevo sobre D1 → materialización correcta → documento final
que **conserva la fila del orquestador** y trae los cambios del rol, con los bytes aplicados
identificados). **V-5**: un paquete publicado antes de un cambio de las fuentes de instrucción **no
es recibible después** («packet differs from its canonical rendering»); la salida es terminarlo bajo
la revisión con la que se publicó o preparar uno nuevo bajo la vigente.

**Review (etapa 4) — 2 bloqueantes / 3 opcionales / 1 abstención.** **B-1** (la plantilla nacía
declarando una decisión ficticia en proyectos sin ADR): cerrado con **RED/GREEN** (`4d71ccc` →
`fc1179b`) — la plantilla copiada literalmente a un proyecto sin ADR ahora pasa el comprobador
permanente. **B-2** (el GREEN de U7 escribió fuera del alcance autorizado: `docs/**` no estaba en
su paquete y el recibo declaraba `scope_validation: unknown`): resuelto por el **orquestador**, que
auditó el diff (**una sola línea**: las barras crudas de una celda partían la fila en columnas
espurias) y **adoptó la corrección bajo su propia autoridad** (el upkeep de la tabla es suyo,
ADR-003), **sin reescribir historia ni cambiar el oráculo**.

**Gates y despliegue.** `make validate`: **Assert PASS: 182 / Assert FAIL: 1**, y el único FAIL es
**F011** —deriva entre el árbol instalado y el repo, clase **DT-8**, preexistente y ya declarada.
**La suite de cierre no se ejecutó**: la corre **una vez quien cierra** (política declarada en el
paquete). **NO hay despliegue en HOME**: el recorrido se hizo sin tocar la instalación, **por orden
del owner** (hay una **sesión activa en OpenCode** que no se debe tocar) ⇒ el redespliegue queda
pendiente de esa orden, y la copia instalada **no** contiene la feature.

**Decisiones relevantes.**
- **DEC-1** — un **campo opcional del request** más una **sección aditiva del render**; el CLI
  **no** lee la tabla del proyecto (acoplaría el producto a un formato de documento) y el
  contenido no viaja como texto libre (no sería verificable).
- **DEC-2** — la fila tiene una **forma cerrada de seis claves** con `superseded_by` condicional: la
  **misma** forma sirve al documento y al request ⇒ el orquestador construye el request desde la
  tabla sin traducción.
- **DEC-3** — el estado de la fila es `vigente` | `obsoleto`, y **sólo lo vigente viaja**; el
  binario del plan se respeta y se hace verificable.
- **DEC-5** — el vocabulario de consumidores incluye `orchestrator` (gobierna el ciclo aunque no sea
  un rol despachado por paquete; una fila que lo nombra sólo no viaja).
- **DEC-6** — el tope es **32**, fail-closed y con salida; un tope atado al inventario no sería un
  tope y uno por bytes no sería determinista.
- **DEC-7** — el `reference` **no lo verifica el CLI** (puede apuntar al árbol instalado, que el CLI
  no resuelve) ⇒ esa comprobación es del reviewer; el `file` sí se comprueba.
- **DEC-9 / DEC-10** — el principio vive en una **referencia nueva** del skill, no en `SKILL.md`
  (una regla de diseño para dos roles no puede cargar a todos) ni en la referencia del reviewer
  (mezclar dos dueños crea dos fuentes); el deber del reviewer vive en su referencia canónica.
- **DEC-11** — la tabla se mantiene en el **evento «ADR aprobado»**, no en el cierre de cada
  feature: atarla al cierre la deja envejecer sin evento que la mueva. El **exit gate de stage 5 no
  cambia**.
- **DEC-13** — el **CAS contra el digest base** y la reconciliación por **re-despacho**; nunca
  fusionar a mano ni subir el digest esperado. Es **general antes que específica**: vive en el
  protocolo general de materialización, no como parche de esta tabla.
- **DEC-15 / DEC-16** — el validador permanente lleva **invariantes duraderas** y **ninguna
  excepción por identidad**: el inventario y la ficha de una decisión concreta son **evidencia
  puntual**, no un oráculo.

**Deuda detectada (abierta).**
- **O-1** (review): la pertenencia a `docs/adr/` se comprueba **sólo por prefijo** ⇒ una ruta con
  `..` que apunta a un archivo existente en `docs/` pasa el comprobador. No afecta las filas
  sembradas ni el CLI (que resuelve rutas); queda como deuda del comprobador. *Cierre*: comprobar
  contención sobre la ruta resuelta, con su negativo.
- **O-2** (review): el **ADR-034 conserva marcas contradictorias de borrador** (encabezado
  `Accepted` y a la vez «aprobación pendiente» y `Status: Proposed`). La aprobación separada sí
  está registrada ⇒ no falta aprobación, sobran marcas residuales. *Cierre*: limpiarlas y
  describir el borrador como fase histórica.
- **O-3** (review): falta el **bloque U3** que el plan pedía en `tests/validate-consistency.sh` (los
  tests Python sí comprueban fuente única, obligaciones y límite) ⇒ discrepancia de superficie de
  validación. *Cierre*: incorporar la comprobación equivalente o registrar una enmienda que adopte
  el oráculo Python.
- **W-U6-1** — **fidelidad del rol**: en las dos propuestas del recorrido el scribe cambió líneas
  **fuera de lo encargado** (negrita, una palabra, un espacio final) ⇒ el CAS protege la
  concurrencia, **no** la fidelidad. La salida existente es la **revisión del diff del Memory Bank
  antes de aprobarlo**.
- **W-U6-2** (**a verificar**) — el adaptador **volvió a despachar un paquete que ya tenía entrega
  completa y recibo durable** (el script del recorrido re-despachó el paquete viejo porque `prepare`
  había fallado, dos veces; dos sesiones huérfanas, de sólo lectura). **Causa no investigada** ⇒ se
  registra como deuda. *Cierre*: reproducción descartable con argumentos, estado previo, recibo y
  registro del nuevo despacho, sin tocar las sesiones activas.
- **W-U6-3** — **ergonomía del CAS hacia el Memory Bank**: el adaptador entrega **una sola parte
  `role-report`**, cuya raíz permitida es la carpeta de la spec ⇒ materializar hacia el Memory Bank
  exige que el orquestador reciba la misma entrega con un descriptor propio de clase ya existente
  en la política cerrada. Las clases existen; lo que falta es que el adaptador las declare.
- **`scope_validation: unknown`** (deuda heredada de 006-005, ya declarada): ningún productor de
  `observed_changes` ⇒ el recibo sale siempre en `unknown` y el control mecánico «el rol con
  escritura no salió de su alcance» **nunca corre**; quedan el mapa de permisos del agente y la
  revisión del diff. El caso de B-2 es **una instancia más** de esta deuda.
- **Deuda declarada por la spec**: **L-1** compatibilidad entre revisiones (un paquete publicado
  antes de un cambio de las fuentes de instrucción no es recibible después; el renderer no se
  corrige) · **L-3** la **completitud** de la tabla no está garantizada mecánicamente (el producto
  garantiza la forma, no que toda fila vigente fuera declarada) · **L-4** la verificación del
  `reference` es del reviewer · **L-5** el exit gate de stage 5 no menciona la tabla ⇒ el kind
  `scribe-systemPatterns` queda como capacidad latente · **L-6** el esquema del request ya no
  describe el request vigente (brecha de `agent`, no corregida aquí) · **L-7** el producto **no
  verifica la base** del CAS: la disciplina es del procedimiento.
- **Pendientes de cierre**: **suite completa** (la corre quien cierra) y **redespliegue en HOME**
  (orden del owner). Heredadas y sin cambio: **DT-8** (F011 por deriva de la copia instalada) y el
  **flake conocido del margen de la espera bajo carga** (clase DT-9).

**Estado del epic y siguiente trabajo en cola.** `epic-006-opencode-concurrency` queda con **6/6
features cerradas** (006-001, 006-002, 006-003, 006-004, 006-005, 006-006) ⇒ **no queda ninguna
feature en cola** en el epic. El siguiente trabajo **no es una feature**: es el **cierre del epic**
(acto de nivel epic, con su propia evidencia) y, antes, los **dos pendientes de cierre** de esta
feature: la **suite completa** y el **redespliegue en HOME**, que espera la orden del owner.

## 2026-10-20 — Feature: 006-006-spec-plan-review (epic 006)

**Cerrada el 2026-10-20 (ciclo técnico completo; el gate de suite completa lo corre quien cierra, política
declarada en el paquete).**
Quinta unidad de `epic-006-opencode-concurrency`: la **revisión independiente de un borrador de especificación
antes del RED**, como capacidad de primera clase del recorrido y no como rodeo. **Contrato:** `spec.md` sha256
`4d029a11…` (PD-1..PD-16, INV-1..INV-13, D-1..D-15, V-1..V-8) + `plan.md` sha256 `1abe9e7b…`, aprobados el
2026-10-20 por el orquestador bajo la **HITL delegada del epic** (el owner la mantuvo ese día), tras
`plan-review-001..004` (B-1..B-4 cerrados) y con la **errata B-5** aceptada en la aprobación. **El epic NO se
cierra.**

**Problema medido (no presupuestado).** En **otro proyecto activo** no se pudo pedir la review de un borrador de
spec: el reviewer rechazó dos paquetes con razón — el contrato por defecto del reviewer es la spec **aprobada**,
el plan de la épica no es admisible para el reviewer, y `draft-plan` **exige `plan-tasks`**. El hallazgo central
del discovery: el CLI **no exige tareas, exige la forma** («el objeto está modelado como un plan»). Medido:
`{"tasks": []}` pasa las tres validaciones ⇒ la puerta no exige tareas, exige la *forma de plan*. Tres rechazos
mecánicos y correctos, no un error de uso. La capacidad ya existía (`plan-review` + `draft-plan`) pero **no
estaba en el recorrido principal** (0 ocurrencias en `agents/`, `sources/` y `SKILL.md`; el gate 2→3 y el exit
gate de la etapa 2 no la nombraban) y **sólo admitía planes**.

**Qué cambió en el uso real.**
- **El reviewer revisa un borrador de spec sin plan, de spec+plan o de otra feature**, con la forma **declarada**
  en el encargo: `prepare --object-kind {spec,plan}`, más `--spec-path` y `--spec-version` cuando la revisión
  cubre los dos documentos. La forma **nunca se infiere** (ni por el contenido, ni por la ruta, ni por el nombre
  del kind) y **por omisión es `plan`**, con lo que el comportamiento vigente no cambia: olvidar la bandera
  produce el rechazo de siempre, nunca una aceptación silenciosa. Una spec se revisa **sin tareas artificiales**
  (no se inyecta un bloque `plan-tasks` en la spec); los checks del plan se aplican **sólo** al documento cuya
  forma es `plan`.
- **El dictamen nombra el objeto y su digest y se materializa en la carpeta de la feature activa.** Con un
  borrador de **otra** feature, el paquete deja visible que la feature activa es una y el objeto es de otra; el
  dictamen aterriza **sólo** en `docs/specs/<feature activa>/plan-review.md` (la tabla de destinos no se amplía) y
  nombra el objeto y su digest. La **identidad doble** es por digest: con spec+plan, el plan es el principal y
  la spec el acompañante, con **ambos** digests calculados de los bytes; una corrección en cualquiera de los dos
  invalida la cobertura de la revisión anterior (re-review **focal**, no ronda nueva).
- **Nada aprueba.** El dictamen no lleva marca de aprobación, el recibo queda `pending`, la autorización de
  materialización exige `approval_effect: false`, el estado no registra aprobación y el test-writer sigue
  bloqueado sin el pin de la aprobación de la spec. La revisión del **resultado** (etapa 4) no se toca.
- **La exención entra en la identidad sólo si se declara.** El owner puede eximir la revisión; la exención es
  explícita y viaja **en la misma entrada de `stage_history` que la aprobación** (clase `gate`, con
  `--exempted-by`, `--exemption-reason`, `--requested-by`, `--delegated`). Sus cuatro campos entran en el
  payload de identidad **sólo en las invocaciones que los declaran**, como **un** bloque `exemption` condicional:
  sin exención declarada, el payload y la `transition_key` son **byte-idénticos** a los del producto vigente ⇒
  **las identidades históricas se conservan** y **no hay enmienda** de 005-012 PD-11, 005-014 PD-23 ni
  006-005 PD-19(b) (sus oráculos siguen verdes sin cambio de oráculo). Repetir la misma orden es **no-op**;
  **volver a un valor anterior** (A→B→A) **no** puede perderse en silencio: la invocación que colisiona con una
  entrada histórica que **no** es la vigente se **rechaza explícitamente** (nombra la clave que colisiona, la de
  la vigente y las dos salidas), nunca un no-op que deje la anterior vigente.
- **Gate 2→3 supervisado, con `plan-review.md`.** El gate 2→3 y el exit gate de la etapa 2suman un criterio: el
  artefacto `docs/specs/<feature>/plan-review.md` existe y cada bloqueante está resuelto o descartado con razón
  escrita. **Ninguna de esas superficies es un bloqueo del CLI**: medido, con aprobación vigente y **sin**
  dictamen, `prepare` de un rol de construcción **se acepta** (rc=0) — el gate es **supervisado**; y **sin**
  aprobación, el mismo `prepare` **se rechaza** con `approval pending`. La re-entry del dictamen y la política
  de compatibilidad quedan declaradas en `re-entry.md`.
- **Política de compatibilidad entre revisiones.** Los digests de las fuentes de instrucción **son parte de la
  identidad del paquete** y la recepción re-renderiza y compara ⇒ un paquete publicado antes de un cambio de esas
  fuentes **no es recibible después** (rechazo ruidoso y recuperable: «packet differs from its canonical
  rendering»). La **salida** está declarada donde el orquestador consulta: **terminarlo bajo la revisión con la
  que se publicó, o preparar uno nuevo bajo la vigente**. El CLI **no** distingue la causa ni ofrece la salida:
  es **declaración de procedimiento**, no un cambio del renderer.
- **Reemplazo de un paquete de borrador preparado (W-1, corregido).** Antes, un paquete `plan-review`
  **preparado y nunca despachado** no se podía reemplazar (`prepare` rechazaba por paquete activo `prepared`;
  `disposition` sólo admite paquetes despachados; `--replace-packet` validaba contra el contrato aprobado y
  rechazaba el `draft-plan`): tras corregir el borrador, el usuario quedaba **sin salida** para la re-review.
  Ahora `prepare --replace-packet` **reemplaza un paquete de borrador preparado**, conserva la **forma**
  (`kind`, `path`, `plan_version`, `object_kind`, `spec_path`/`spec_version`) y **recalcula sólo los digests**
  desde los bytes actuales; la ruta del contrato aprobado queda **byte a byte idéntica** a la de antes.

**Producto (U1, U5, U2, U3, U4 + el arreglo W-1).** Rango `7f39e24..HEAD`: **59 commits, 46 archivos, +11745/−61**;
de ellos **14 archivos de producto, +499/−53** (`cdad_packet.py` +410/−… , `SKILL.md`, los tres references de
procedimiento, el substage y la regla de rol, la fuente del rol y los seis agentes regenerados) y `tests/` suma
**6 archivos nuevos, +5030/−0**. **Último commit de producto: `de629b8`** (W-1). Orden real:
**U1** (el objeto declarado en el contrato) → **U5** (la exención registrada e identificada) → **U2** (la fuente
canónica de «qué se revisa») → **U3** (el recorrido principal, el gate 2→3 y la política de compatibilidad) →
**U4** (el rol y los agentes generados) → **U6** (recorrido de aceptación) → **W-1** (arreglo del recorrido).

**Aceptación real (U6, proyecto descartable; nunca HOME, nunca el proyecto activo).** Los siete escenarios
**cumplen**: **E1** spec sin plan (rc=0, paquete con `form: spec` y purpose «draft spec for review», recibo
`pending`, dictamen materializado con sha idéntico al del part, digest nombrado) · **E2** spec+plan (los checks
del plan aplican al plan; los dos digests fijados coinciden con `sha256sum`; el dictamen nombra los dos) · **E3**
borrador de otra feature (rc=0, `feature_id` ≠ carpeta del `contract.path`, un target en la carpeta del objeto ⇒
rc=2 «outside the allowed root…», el dictamen nombra el objeto y su digest) · **E4** re-review por digest (digest
fijado ≠ `sha256sum` tras la edición ⇒ la revisión anterior no cubre los bytes nuevos; con bytes sin cambiar
coincide) — **con el hallazgo W-1 y su corrección** · **E5** el dictamen no aprueba (sin `approved_by` en el
estado, recibo `pending`, `prepare --role test-writer` con el borrador ⇒ rc=2 «draft-plan contract is
reviewer-only», `approval_effect: false`) · **E6** coherente que no alcanza la intención (juicio semántico: el
dictamen declara «BLOCKING · Bucket: h…» y propone un remedio estructural) · **E7** compatibilidad entre revisiones
(el caso de dos fases: publicación con las fuentes de entonces, recepción con la copia ya cambiada ⇒
`termination: blocked` con el diagnóstico de la diferencia con el render canónico; la salida declarada en
`re-entry.md` **no** la ejecuta el producto). El recorrido de **dos revisiones** y el **A→B→A** de U5 se
ejecutaron con el CLI real en proyectos sintéticos dentro del focal (5 casos de recorrido verdes; el focal
completo, 14 passed).

**Review (etapa 4) — apta para cierre, 0 bloqueantes / 2 opcionales.** El reviewer (familia distinta a la del
implementer) verificó los hashes del contrato, la política y las tres fuentes; reprodujo los focales (**72
passed**) y las regresiones declaradas (**62 passed**); no encontró bloqueantes observables. **O-1** (automatizar
la selección de vigencia exigida por la errata B-5) ⇒ **deuda**. **O-2** (actualizar la evidencia de aceptación
tras W-1) ⇒ **aplicado** en la misma ronda (la fila E4 y el estado de W-1 quedaron actualizados). El reviewer
**no** certificó `make validate` (los informes registran **168 PASS / 1 FAIL**, atribuido a F011 ambiental) y **no**
ejecutó la suite completa (corresponde a quien cierra).

**Gates.** `make validate` en el GREEN de cierre: **168 PASS / 1 FAIL = F011** (deriva ambiental de la copia
instalada, clase **DT-8** preexistente). **Suite de cierre: 1404 passed, 5 skipped**, corrida por quien cierra.

**Desplegado.** El owner autorizó el despliegue en HOME de esta feature el 2026-10-20 («cuando necesites hacer
despliegue hazlo») y existe el script de despliegue de la feature (`.cdad/local/deploy-006-006-u4.sh`:
respaldo previo, `make staging`, `install.sh --force`, `install.sh --check`). La evidencia de U6 declara que el
producto probado fue **la copia de HOME desplegada desde HEAD `a276531`** (U1–U5 incluidas). Al cierre se **redesplegó en `86cb942`** (código `de629b8`, con W-1; respaldo en `archive/`), y W-1 se verificó con el CLI desplegado (`u6-acceptance.md`, sección «W-1 tras el despliegue del cierre»).

**Decisiones relevantes.** **D-1** la forma la **declara el encargo** (`contract.object_kind`), nunca el objeto:
se rechazaron la inferencia por el contenido, por la ruta y el bloque `plan-tasks` vacío dentro de la spec (que
deja el `purpose` mintiendo y conserva el modelo mental que el rodeo repite). **D-2** por omisión la forma es
`plan` ⇒ los 11 archivos de test que comparten el fixture de borrador **no se tocan** y el oráculo vigente de la
puerta `plan-tasks` se conserva sin cambio. **D-3** la identidad doble viaja como **dos documentos fijados por
digest**, no como una cadena de versiones (el digest es lo comparable con `sha256sum`). **D-4** los checks del
plan se aplican **al documento cuya forma es `plan`**, sin excepciones ni listas de excepciones. **D-5** la
revisión es **siempre obligatoria**, con profundidad proporcional; **no hay exención por defecto**. **D-6** la
exención se registra **en la entrada que abre el gate** (se rechazaron la entrada libre, la clase de transición
nueva, el texto en la `note` y el `approved_by`). **D-8** el dictamen de un borrador de otra feature **vive en la
carpeta de la feature activa** y nombra el objeto; ampliar la tabla cerrada de destinos quedó fuera de alcance.
**D-9** «el dictamen nombra el digest» es **obligación de procedimiento**, no un enforcement nuevo en
`materialize` (el CAS protege el destino, no el objeto; atar texto libre a un digest haría frágil la recepción).
**D-10** el gate 2→3 es **supervisado**: un bloqueo duro en el CLI estaba excluido. **D-11** se conservan los
nombres (`draft-plan`, `plan-review`, `plan_version`, `plan-tasks`), con la **deuda de nombre declarada** (cambiar
el enum cerrado de kinds, los enums de schema, la plantilla y los oráculos de 004-003 es un trabajo acotado pero
de coordinación). **D-12** la compatibilidad se **acota a una revisión del producto** y su consecuencia **se
declara, no se corrige** (mismo precedente que 005-003 T6/F3: consequence inherente al contrato de paquete,
ruidosa y recuperable). **D-13/D-14** la exención entra en la identidad **sólo cuando se declara** (forma
condicional): es el precio de conservar las identidades ya registradas, y por eso **no hay enmienda** de ninguna
garantía anterior. **D-15** la colisión con una entrada histórica que **no** es la vigente **se rechaza**: escribir
una segunda entrada con esa clave la dejaría inerte para la vigencia y la búsqueda por clave seguiría resolviendo
a la vieja ⇒ la pérdida en silencio, otra vez. **Trade-offs declarados:** el gate 2→3 puede saltarse (el CLI no
verifica el dictamen; la mitigación es la disciplina del gate, no el enforcement); la exención es un **acto de
autoridad registrado, no una firma**; la retirada de la exención **no tiene fórmula de identidad propia** y se
registra con un **valor distinguible**; el payload de identidad **deja de ser uniforme** (la regla vigente «toda
clave presente; un insumo ausente vale `null`»).

**Deuda detectada (abierta).**
- **O-1 (review, opcional)** — **automatizar la selección de vigencia** exigida por la errata B-5: los tests
  comprueban que `prepare` acepta el contrato, pero eso **no demuestra** que el selector devuelva **sólo B** y
  después **sólo C**, excluyendo las entradas sustituidas (comparten pin). El reviewer lo verificó **por
  separado** con las transiciones reales (`selected_only_B=True excludes_A=True`; `withdrawal_rc=0
  selected_only_C=True excludes_A_and_B=True`) ⇒ **no se observó defecto de vigencia; falta conservar esa
  comprobación como regresión automática**. Remedio: añadir las aserciones del selector al recorrido, manteniendo
  `prepare` como comprobación adicional de habilitación.
- **W-2 (observación)** — el adaptador termina con **rc=0** aunque el resultado sea `termination: blocked` (E7);
  el diagnóstico va en la salida JSON. Observación, **no se cambia**.
- **Pendientes de cierre de esta feature** — **suite completa** (la corre quien cierra) y **redespliegue del fix
  W-1** (no registrado en el repo; la fila E4 apunta a un «despliegue del cierre» cuya sección no existe).
- **Deuda declarada por la spec (§10)**: **deuda de nombre** (`draft-plan`/`plan-review`/`plan_version`/
  `plan-tasks` siguen diciendo «plan» aunque el objeto sea una spec) · **deuda de la puerta `plan-tasks`** (el
  nombre del token) · **ADR-013 O-C** (el `contract.path` de un borrador puede ser cualquier ruta del proyecto;
  fuera de alcance) · **deuda de la ambientación** (el dictamen de otra feature no puede vivir en su carpeta) ·
  **deuda de la exención en el CLI** (el nombre del owner viaja como texto declarado, no como identidad
  criptográfica) · **deuda de la compatibilidad entre revisiones** (declarada, no defecto) · **deuda de la
  identidad de la retirada** (se registra con un valor distinguible). **La frontera de 005-014 E-4 no se amplía**:
  sigue REFERIDA a las entradas sin `transition_key_payload`.
- **Heredada de 006-005, sin cambios**: **U6-2** (ningún productor de `observed_changes` ⇒ `scope_validation`
  queda `unknown`) · **O-2** (coordinador fuera de la raíz ⇒ copia global de los agentes) · **D-U65-4** (sin
  write-ahead nativo) · **D-U65-5** (recuperar del store la salida del huérfano como entrega tardía) · **O-2 y O-3
  de las reviews de 006-005** · el **límite de transporte del paquete nativo** (la cabecera JSON de `PACKET.md`
  supera 2000 caracteres y la herramienta de lectura del runtime la trunca) · **DT-8** (F011 por deriva de la
  copia instalada) y el **flake conocido del margen de la espera bajo carga** (clase DT-9).

**Lecciones de proceso.**
(1) **Una puerta puede exigir la forma y no el contenido**: el CLI no exigía tareas, exigía el token `plan-tasks`
— y el rodeo del consumidor nacía de modelar el objeto como un plan, no de una regla unreasonable. (2) **Un no-op
que responde antes de examinar el estado pierde cambios en silencio**: la rama de no-op decidía por la clave y
respondía **antes** de mirar `--supersedes` y la aprobación vigente, de modo que el recorrido A→B→A devolvía
éxito **dejando vigente la aprobación anterior**; la corrección **califica** la rama (replay histórico ≠ intento
de sustituir la vigente) en vez de eliminarla. (3) **Una identidad uniforme no es gratis**: cuatro claves `null`
cambian la clave **también** de las invocaciones sin exención y de las demás clases ⇒ la forma **condicional**
(una clave, sólo cuando se declara) es el precio de conservar las identidades ya registradas. (4) **Un oráculo
puede ser cierto y el consumidor no poder distinguirlo**: `prepare` recibe el contrato, **no la clave de la
aprobación** (A y B comparten contrato y pin), así que la vigencia se comprueba con el **selector real**, no con
`prepare` — de ahí la errata B-5.

**Estado del epic.** `epic-006-opencode-concurrency` sigue **abierto** (`features-loop`): **006-001, 006-002,
006-003, 006-005 y 006-006 `done`, 5/6**. Queda **006-004-active-decisions-table** (enmienda 003, que también
vehiculiza el principio de general antes que específico, enmienda 005 ⇒ **ADR-034**), en el **orden que fijó el
owner** (**006-005 → 006-006 → 006-004**). **Siguiente:** `006-004-active-decisions-table`.

---

## 2026-10-20 — Feature: 006-005-native-path-parity (epic 006)

**Cerrada el 2026-10-20 (ciclo técnico completo; el gate de suite completa lo corre quien cierra, PD-21).**
Cuarta unidad de `epic-006-opencode-concurrency`: la **paridad del camino nativo**. El orquestador deja de
reconstruir el protocolo a mano: hay **una entrada operativa** (`cdad_dispatch.py`) con **dos vías** (externa y
nativa), **un solo registro de intento por despacho**, **el kind de la parte entregada derivado del rol y la
subfase** (en las dos vías), **el temporal del test-writer escribible de verdad** y **camino mecánico a `failed`**.
**Contrato:** `spec.md` sha256 `3a824be3…` (PD-1..PD-26, INV-1..INV-16, D-1..D-17) + `plan.md` sha256
`21d6954e…`, aprobados el 2026-10-18 bajo la **HITL delegada del epic** (PD-19, runtime explícito, modelo y
credencial fuera de `runtimes.json`: decisiones del owner). **El epic NO se cierra.**

**Problema medido (seis brechas, contadas una a una).** La delegación nativa ejecutaba el encargo pero **no
trasladaba la preparación** que el adaptador externo sí hace: nadie registraba el intento (sin eso `receive`
rechaza), ningún encargo concedía un temporal que el test-writer pudiera **escribir**, y un intento que no
volvía **no tenía camino mecánico a `failed`** (la disposición lo dejaba en `pass`). A eso se sumaban, ya medidas
en uso real, la **entrada del orquestador sin configuración declarada** (con un exec-config local y un rodeo de
entorno) y el **agente por stack** que nunca se resolvía. Sexta brecha: el **orquestador que reconstruyó el
protocolo a mano**. **Todos los deliveries del reviewer de esta feature llegaron copiados a mano** porque el
kind fijo (`role-report`) no lo admitía: el rodeo ya medido, escalado a defecto real.

**Producto (U1a–U5, U7 + ocho amendments de la aceptación + dos rondas de review-fix).** Rango `43986e2..HEAD`:
**194 commits, 122 archivos, +30663/−654**; de ellos **24 archivos de producto, +2769/−435** y `tests/` suma
**32 archivos, +16451/−209**. **Último commit de producto: `88491b2`.**

- **U1a** — `skills/cdad-cycle/scripts/cdad_dispatch.py` (**nuevo**, 1216 líneas): la capa de configuración;
  `--runtime` **obligatorio en todos los verbos** (la entrada no resuelve runtime de ningún documento), la
  sección por runtime en `runtimes.json` (**fuente única**), el **barrido de `--exec-config` por token exacto,
  previo al parseo del verbo** (error de uso con la correspondencia clave por clave) y el **paso acotado de
  migración** (`migrate`, escribe la sección **sólo si no existe**; `--dry-run` no escribe); plantilla de
  `runtimes.json` en `install.sh` (**sólo si no existe**, fuera del manifiesto). RED `5dbc854` → GREEN `4052939`.
- **U1b** — la entrada única con los cuatro verbos (`dispatch` por defecto, `record`, `capabilities`, `migrate`);
  `record` = **cuerpo único** de observación + registro + escenificación; la **interfaz común deja de registrar**
  y **relaya** el `attempt` del módulo (un registro por despacho). RED `27b85a4` → GREEN `3af53f1` (con dos
  testfix declarados: `8bbbdd4`, `b28be34`).
- **U1c** — el **agente viaja en el paquete**: `prepare` resuelve rol+`stack` y escribe `agent` en
  `REQUEST.json`; el conjunto cerrado del request lo admite como propiedad opcional; **el render no cambia**
  (`PACKET.md` byte-idéntico). RED `eab7e2f` → GREEN `e958a0c` (testfix `12e710a`).
- **U2** — el módulo de runtime: **credencial inyectada** en el entorno del cliente (sólo `mode: server`, nunca en
  `argv`/logs/registro), **agente del paquete**, **kind derivado de rol+subfase** (deja de ser la constante
  fija), `--capabilities` y `--observe` (una lectura `mode=ro`, acotada, sin polling), **correlación por la
  evidencia de su vía** y **fallo cerrado** ante un módulo sin la superficie nueva. RED `9a260c4` → GREEN `eb677a9`.
- **U3** — el temporal: clase `temporary` validada contra la política, `git check-ignore` en `prepare` y
  **permiso de edición del agente derivado** para las raíces declaradas, emitido **antes** de las barreras
  (con las dos colisiones probadas: ruta privada y directorio de derivados). RED `0b38f07` → GREEN `a7f1bea`.
- **U5** — **camino mecánico a `failed`**: la disposición con las condiciones aprobadas por el owner, idempotente,
  con `validate-state` VALID y el siguiente `prepare` desbloqueado. RED `43ee3a0` → GREEN `0a260ab`.
- **U7** — la **fila del scribe** de la tabla cerrada admite `role-report`: el informe del rol se materializa
  **dentro de `docs/specs/<feature>/`** y el **Memory Bank queda fuera de su alcance** (se rechaza nombrando la
  raíz permitida). RED `ba95af5` → GREEN `a2139c5`.
- **U4** — el **mandato con una sola entrada**: intake por el `entry`/`next` que el CLI ya calcula, secciones
  `delegation`, **borde de adopción** de la migración y referencia de re-entry por estado de llegada; agentes
  regenerados con `make agents` (nunca a mano). RED `3d23ad6` → GREEN `014bf2d` (testfix de oráculos `b76aa5d`).

**Aceptación real (U6, PD-22) — proyecto descartable, layout anidado, coordinador fuera de la raíz.** Los cinco
escenarios y la sonda **cumplen**: **E5** (migrar + `capabilities`; repetir la migración da rc≠0 sin pisar) ·
**E3** (externa con **sólo paquete y `--runtime`**: un registro I8 —el del módulo— con `model_reported` del
store, parte con kind derivado, `materialize` rc=0 con bytes idénticos; el informe del scribe como `role-report`
dentro de la carpeta de la spec y **rechazado** hacia el Memory Bank) · **E2** (el auxiliar **escrito con la
herramienta del rol** en las dos vías tras U6-7: la externa deniega `docs/` y escribe el temporal y `tests/`; la
nativa, desde la raíz, escribe el auxiliar y su test, el test pasa y el commit toca sólo `tests/`) · **E1**
(nativa verificada por (parent, moment) desde la carpeta contenedora y por (parent, moment, project) desde la
raíz; el registro es el del hijo real) · **E4** (intento que no vuelve) · **V-11** (`stack: odoo` de punta a
punta: `REQUEST.json.agent` = `cdad-test-writer-odoo`, `session_v2.agent` igual, un registro final, entrega
recibida). **`scope_validation` queda `unknown` en las dos vías** (U6-2, deuda): el recibo no puede probar la
escritura porque lo ignorado no aparece en el manifiesto.

**Enmiendas del recorrido (U6-1..U6-8), cada una con su RED/GREEN.** **U6-1**: `capabilities` no pasaba la
sección al módulo ⇒ el paso «migrar → verificar» no verificaba nada (`ed64092`→`caaab97`). **U6-3**: la llave
proyecto rechazaba al coordinador iniciado en la carpeta contenedora ⇒ pasa a **tres valores** (dentro ⇒ coincide;
**ancestro ⇒ no evaluable**; ajeno ⇒ contradicción) (`f6054ce`→`e7c39a5`). **U6-4**: el momento nunca era
evaluable contra el store real y la selección del hijo era arbitraria ⇒ unidades y **candidatos** explícitos
(`8fe0d8c`→`b06bd2f`). **U6-5 (decisión con dos reviews)**: el registro externo se escribía **al terminar** ⇒
una muerte del coordinador dejaba un callejón sin salida (`reconcile` decía que repetir era seguro y la
disposición se negaba) ⇒ **registro write-ahead** (`a0d96b5`+testfix `569682d`→`471db74`). **U6-6**:
`model_reported` con forma distinta entre vías ⇒ **paridad** (`12c29a7`→`ef88817`). **U6-7**: los agentes
generados llevaban la palanca `write: ask`, que la versión instalada **sí evalúa** ⇒ la externa escribía fuera
de alcance y la nativa no interactiva rechazaba todo ⇒ **palanca retirada del generador** (`8506674`→
`028cd79`); **U6-7b** además, los derivados **no heredan** la palanca de una copia instalada vieja
(`14c2b3c`+testfix `e58c0a8`→`58af287`). **U6-8**: el control comparaba la versión **escrita en la config**
contra el servidor ⇒ **versión por observación** (`c6e61aa`→`cca7e5d`).

**Review (etapa 4) — 3 bloqueantes / 2 opcionales**, y dos rondas de review-fix con sus re-reviews. **B-1**: los
allows de implementación **reabrían tests convencionales** dentro de esas raíces ⇒ **gana la barrera del rol**
(`3ca6597`, con la enmienda A-1 declarada en dos tests de la familia 004-002/005-008). **B-2**: `--session`
evitaba la normalización del momento y convertía contradicciones observables en `unknown` ⇒ **frontera común de
normalización** (momento y modelo). **B-3**: las instrucciones pedían un FINAL TEXT que la entrada no devuelve ⇒
**la externa consume el recibo de `delivery_ref`; la nativa escenifica con `record` y luego `receive`**. **Re-review**:
B-1 cerrado, B-2 cerrado **con un bloqueante nuevo (B-4)**: se había eliminado una llave no declarada y se acreditaba
identidad donde el contrato exige `unknown` ⇒ la llave expuesta sin declaración vuelve a ser `unknown`
(`88491b2`). **Re-review focal 2**: **sin bloqueantes nuevos; B-3 y B-4 cerrados**; único opcional (O-3, el focal
externo compara longitud y no identidad de bytes) queda como nit. Dictamen: *apta para cierre respecto de esa
re-review focal; quedan los gates propios del cierre*.

**Gates.** `make validate` en el GREEN de cierre: **168 PASS / 1 FAIL = F011** (deriva ambiental de la copia
instalada, clase **DT-8** preexistente; los validadores del repo pasan 168/169). **Suite completa: no ejecutada**
—PD-21: la corre **una vez quien cierra**. Es el gate que falta para el cierre formal.

**Despliegue.** Por orden del owner se desplegó en el entorno de instalación el fix **U6-7 + U6-7b + U6-8**
(`b69bbac`, Verify PASS, scripts instalados iguales al repo; los agentes instalados ya no llevan la clave
`write`). **Los review-fix (B-1..B-4) son posteriores a ese despliegue** ⇒ la copia instalada **no** los contiene:
el **redespliegue** queda pendiente y es operación de entorno, que **espera orden del owner**. Los derivados de
cada proyecto se rehacen desde la copia instalada en su próximo `prepare`.

**Decisiones relevantes.**
**D-1** una sola entrada con dos vías y **regla de transporte declarada**: mismo runtime que el orquestador ⇒
herramienta nativa + `record`; otro ⇒ despacho externo. **D-2** la integración se **extiende** al módulo por
destino que ya existe (no hay un módulo nuevo por runtime). **D-3** la correlación la produce **cada transporte**:
la externa por el **id de sesión que el módulo elige** (sin padre comparable, sin igualdad `directory == raíz`);
la nativa por **padre + agente + momento + proyecto por pertenencia**, con **umbral de discriminación** (la
acreditación positiva exige **al menos una llave discriminante**: padre, momento o proyecto; «agente» sólo no
acredita, porque dos despachos nativos concurrentes del mismo rol lo comparten) y **tres resultados con
consecuencia propia**: *verificada*, *no verificable* (`unknown`; entrega sólo con la garantía menor PD-6) y
*verificada e incorrecta* (**rechazo** que nombra la llave; nunca `unknown`, nunca entrega aceptada). **D-4** el
`kind` de la parte lo fijan rol y subfase en las dos vías (y la fila del scribe admite `role-report` con el
Memory Bank fuera de alcance). **D-5** el temporal es una clase de scope **escribible**, y su legitimidad se
prueba con una **escritura real** con la herramienta del rol, no con `scope_validation`. **D-6** la clave del
`agent` se completa en `REQUEST.json` y **no** entra al render. **D-7** el write-ahead: **provisional antes de
lanzar el cliente**, fail-closed, y **completado una sola vez** en toda terminación. **D-8** las versiones se
comparan **por observación** (cliente contra servidor), nunca contra un número escrito en la config;
`binary_version` queda **informativo** y `migrate` deja de escribirlo. **D-9** el runtime es **explícito** en
cada despacho. **D-10** el modelo y la credencial **no viven** en `runtimes.json` (el modelo en
`delegation.json`, la credencial donde ADR-033 punto 6 la puso). **D-11** el `--exec-config` retirado se
rechaza por **token exacto, antes del parseo del verbo**, en todos los verbos.

**Deuda detectada (abierta).**
- **U6-2** (preexistente, transversal): **ningún productor de `observed_changes`** ⇒ el recibo sale siempre con
  `scope_validation: unknown` y el control mecánico «el rol con escritura no salió de su alcance» **nunca corre**;
  quedan los mapas de permiso del agente y la revisión del diff.
- **O-2**: con el coordinador **fuera de la raíz**, el runtime aplica la **copia global** de los agentes, cuyos
  mapas son relativos a otra carpeta ⇒ el camino nativo no puede escribir. **Límite declarado**, con su
  disparador (la vía nativa recomendada inicia el coordinador en la raíz; la escritura temporal queda cubierta
  por la vía externa, que fija `PWD` a la raíz). No invalida U3.
- **D-U65-4**: **sin write-ahead nativo** (por construcción: la sesión la crea la herramienta del runtime); la
  salida es **procedimental** (el siguiente coordinador ejecuta `record` con `--parent`/`--since`).
- **D-U65-5**: recuperar del store la salida del huérfano (que llegó a commitear) como **entrega tardía**.
- **O-2 de la review** (deuda aceptada): la derivación del `kind` tiene **dos implementaciones** (núcleo y
  módulo) y el módulo conserva un *fallback* del scribe ya innecesario.
- **O-3 de la re-review focal 2** (nit): el focal externo compara longitud, no identidad de bytes.
- **Transporte del paquete en la vía nativa**: la línea JSON de cabecera de `PACKET.md` mide **más de 2000
  caracteres** (2378 en el recorrido) y la herramienta de lectura del runtime **la trunca**; un orquestador que
  copie el paquete leyéndolo puede no lograr bytes idénticos. La ruta documentada (`cdad_packet.py render` con su
  stdout pasado sin cambios) despacha bien. Queda como observación para la guía del orquestador nativo.
- **Pendientes de cierre:** **suite completa** (PD-21, la corre quien cierra) y **redespliegue** de los
  review-fix (orden del owner). Heredadas y sin cambio: **DT-8** (F011 por deriva de la copia instalada) y el
  **flake conocido del margen de la espera bajo carga** (clase DT-9), reproducido verde en aislamiento.

**Lecciones de proceso.**
(1) **Una sonda que registra sólo nombres inventa las unidades**: V-7 registró nombres de columna y no tipos, los
fixtures supusieron segundos `REAL` y el momento **nunca fue evaluable contra el store real** — la degradación
salió con las mismas palabras que otro caso. Una sonda de store registra **tipo y unidad**.
(2) **La clasificación no es autorización**: un `allow` de raíces de implementación reabre tests convencionales
dentro de ellas (B-1); la **barrera del rol prevalece** sobre la clasificación de la política.
(3) **Un registro que sólo existe al final deja un callejón sin salida**: la vía externa lo escribía al
terminar, y una muerte del coordinador producía un paquete que parecía no haber sido despachado — con
`reconcile` autorizando repetir. El **write-ahead** con **compleción única** cierra el hueco sin abrir un
segundo escritor.
(4) **Las instrucciones son parte del contrato**: el texto generado pedía un FINAL TEXT que la entrada no
devuelve (B-3); el procedimiento referenciado tenía que distinguir **por estado de llegada** (texto pendiente /
descriptor ya escenificado / recibo ya durable) y **ambos caminos comprobarse** de punta a punta.
(5) **«El mismo escenario en las dos vías» no puede ser el mismo paquete**: el recibo durable admite **una sola
finalización por (ejecución, paquete)**; el recorrido se hace sobre **dos paquetes de la misma ejecución**.
(6) **Una credencial no viaja por `argv` ni por el entorno del orquestador**: la resuelve y la inyecta el módulo
en el entorno del proceso cliente; el rodeo de entorno que hacía el despachador deja de ser necesario.

**Estado del epic.** `epic-006-opencode-concurrency` sigue **abierto** (`features-loop`): **006-001, 006-002,
006-003 y 006-005 `done`, 4/6**. Quedan **006-006-spec-plan-review** (revisión independiente de spec y plan
antes del RED, enmienda 006) y **006-004-active-decisions-table** (enmienda 003, que también vehiculiza el
principio de general antes que específico, enmienda 005 ⇒ **ADR-034**), en el **orden que fijó el owner**:
**006-005 → 006-006 → 006-004**. **Siguiente:** `006-006-spec-plan-review`.

---

## 2026-10-18 — Feature: 006-003-installer-single-profile-delegation-config (epic 006)

**Cerrada el 2026-10-18 (ciclo técnico completo).** Tercera unidad de `epic-006-opencode-concurrency`. El instalador
y el generador quedan **sin perfiles y sin mapa de modelos**; la delegación externa toma el modelo de un **único
archivo de configuración**; el instalador **retira sus propios obsoletos**; y la credencial del servidor se carga
de un archivo con permisos verificados. **Contrato:** `spec.md` sha256 `c25ebf0e…` (PD-1..PD-8, INV-1..INV-7,
D1..D8; **§8 A-1..A-4** del orquestador y **§9 A-5** del dueño) y `plan.md` con **A-6**; aprobados el **2026-10-18**
por el orquestador Claude bajo la **HITL delegada del epic** (A-5 lo aprobó **<owner>**). **El epic NO se cierra.**

**Problema medido (no presupuestado).** Dos hechos: (i) el despliegue de 006-002 dejó en HOME las dos referencias
retiradas como `pending_removal` — el instalador **no borra** lo que dejó de desplegar y un orquestador puede seguir
leyéndolas (`docs/epics/epic-006-opencode-concurrency/execution.md` §«Despliegue y push tras 006-002»); (ii) el
principio del dueño (`plan.md` §9): **los modelos los fija la configuración, nunca el orquestador ni los scripts**.
Con eso, el mapa de perfiles de `scripts/cdad-models.sh` y la línea `model:` de los agentes dejan de tener sentido.

**Producto (U1 → U8 + dos rondas de review-fix).** Rango `2b43516..HEAD` (HEAD = `2798a9a`): **111 archivos,
+12653/−1771**, de los cuales **41 son producto, +1163/−860** — `install.sh` es el grueso, `scripts/cdad-models.sh`
**retirado** (−177), `scripts/cdad-generate.py`, `scripts/validate-subagents.sh`, `Makefile`, `sources/agents/adapters/*`,
`sources/roles/*`, `skills/cdad-cycle/SKILL.md`, `references/cli-delegation.md`, `scripts/cdad_delegate.py`,
`scripts/cdad_delegate_opencode.py`, `assets/opencode-exec-config.example.json` y los agentes regenerados;
`tests/` suma **37 archivos, +7338/−900**. **Último commit de producto: `738a380`** (todo lo posterior es docs/estado).

- **U1** — generador sin `--profile` ni mapa: `cdad-models.sh` retirado, `Makefile` sin `PROFILE`, manifiesto de
  staging sin la clave `profile`, `^model:` a **0** en los 21 agentes. RED `d5b2ae0` → GREEN `afcd14f`; **testfix**
  `bb674b4` (`P1.reviewer` de `validate-odoo-specialization.sh` pasa de exigir `model:` distinto a exigir su
  ausencia, declarado).
- **U2** — instalador sin perfiles: `--economical|--optimus|--premium` **rechazados** con diagnóstico que nombra
  la config de delegación; `--basic` y `CDAD_MODEL_PROFILE` **aceptados, deprecados y sin efecto** (A-1: nada
  silencioso, INV-7). RED `f2c3540` → GREEN `44f1561`.
- **U3** — textos instalables sin perfiles ni modelos concretos: §2 de `SKILL.md`, sección `delegation` de los
  adaptadores, agentes regenerados; oráculo de PD-7a vacío. RED `54c6ac6` → GREEN `2b1b597`.
- **U4** — `delegation.json` **versión 1** (por destino y rol) como **única fuente** del modelo de la delegación
  externa; la clave `model` de la exec-config se **ignora con un aviso de una línea** que nombra la ruta y cómo
  migrar; rol sin entrada → sin `--model` y `model_configured: null`; el instalador crea `delegation.json` +
  `opencode-server.env.example` (sin valor) y **no los registra como suyos** (A-3). RED `5b91387` → GREEN `df90b41`.
- **U5/U5'** — ver **A-5** abajo.
- **U6** — credencial del servidor: variables de entorno primero y si no el archivo (`credential_env_file` o el
  default); permisos sobre el **fd abierto** (`os.fstat`, acepta 600/400, rechaza bits 077); `401/403` con
  diagnóstico autosuficiente (variables, ruta resuelta, procedencia) y **nunca el valor**. RED `e2eba98` → GREEN `797b935`.
- **U7** — el instalador **retira sus obsoletos propios**: intacto por sha256 → retirado del disco **y** del
  manifiesto; modificado → preservado + CONFLICT + **sigue registrado**; no registrado → nunca se lee; `--dry-run`
  lista sin borrar; el python del manifiesto recibe `INSTALL_ROOT`. RED `3a04ad1`; **GREEN detenido** (`ef78451`,
  sin commit, árbol devuelto) porque **review-5 B3** fijaba lo contrario; **A-6** reformula B3 y deriva la cuenta
  del `Verify` del staging; **testfix** `12a859b` → GREEN `516149b`.
- **U8** — aceptación end-to-end en **raíz redirigida** (HOME falso, XDG propio): install → `--check` PASS →
  `make validate` sobre la instalación de aceptación → despacho `mode: server` con la config del instalador →
  reinstalación que retira el obsoleto; **HOME byte a byte intacto** (INV-6). Test `1bc7645` (797 líneas) + T4 de
  005-010 reformulada por D3/U4.

**A-5 (decisión del dueño, en mitad de camino): se retira la verificación de familia.** Mientras corría el GREEN de
U5, <owner> retiró el requisito: para la delegación **externa** el modelo se configura en `delegation.json`; para la
**interna**, en la config de cada agente según lo que el runtime permita; y **no** se exige al orquestador despachar
controlando familia ni modelo. Se retiran PD-4a..e, D4, §2.4, el script `cdad_model_family.py` (**no se construyó**) y
**INV-5 se reemplaza**; se conservan la observación I8 (`model_configured`/`model_reported`, que solo registra) y los
demás invariantes anti-sesgo (el test-writer no ve implementación, el implementer no edita tests, el reviewer es
read-only y de sesión separada). El GREEN `-005` quedó **abandonado sin cambios** y U5' lo reemplazó: RED `0629ae0`
(+ **testfix** `113c777`, un **falso positivo** del oráculo: «failure family» de `stage-4-review.md` no es requisito
de despacho) → GREEN `0230156`.

**Review (etapa 4, reviewer en sesión independiente) — 0 bloqueantes / 7 opcionales / 3 abstenciones**,
sobre `2b43516..401d951`. **Disposición:** una ronda de review-fix para los opcionales que contradicen la letra de la
spec o confunden el diagnóstico (**O-1** credencial de entorno vacía tratada como presente, **O-2** el lector de
`delegation.json` y de la credencial debía resolver la **misma base** que el instalador, **O-4** el 401 imprimía
«credential file None», **O-5** un registro con sha vacío no debía retirarse). **O-3** (precedencia de
`XDG_CONFIG_HOME` del host frente a la raíz redirigida) y **O-6** (XDG relativo) pasan a **deuda**; **O-7** se cierra
con la suite. RED `c57fc79` —que **declaró que O-5 no era reproducible** en vez de inventar una postcondición
sustituta— → GREEN `ef8d2f8`.

**Re-review focal 1 — 1 BLOQUEANTE.** **B-1: la afirmación del RED sobre O-5 era falsa.** El reviewer sondeó
black-box y mostró que un registro con sha `""` **sí se retira** en dos representaciones alcanzables: el TSV del
manifiesto leído con `IFS=$'\t' read` de bash **colapsa columnas vacías**, así que con sha y source vacíos el
registro da `removable`; con source presente la columna colapsada se rellena con el source y el registro queda
**permutado** («registered hand-edit»). El remedio fue **estructural**: veredicto `unverifiable` (sha vacío o `null`
**nunca** `removable`) y los registros del manifiesto viajan **NUL-framed** con `read -r -d ''`; los streams que
quedan en TSV los parsea **Python** (`split("\t", 2)`), que preserva campos vacíos. **OPT-1** (la rama de entorno del
401 ya no nombraba ninguna ruta candidata) se corrigió en la misma ronda. RED `26667b5` → GREEN `738a380`; la
afirmación de `rf-red.md` §4 quedó **refutada por escrito** con la disposición.

**Re-review focal 2 — 0 bloqueantes / 1 opcional / 3 abstenciones.** B-1 cerrado **5/5** puntos de su condición
(remedio estructural verificado por lectura + test + sonda propia: `--dry-run` con registro degenerado **no borra
nada**); OPT-1 cerrado. **OPT-2** (el comentario de symlinks de `install.sh` declara un veredicto que el orden real
del código —más conservador— ya no entrega con digest vacío) pasa a **deuda**: no cambia comportamiento, no pierde
datos y solo se alcanza con un manifiesto editado a mano.

**Suite de cierre (una vez, por quien cierra).** `pytest tests/` sobre `8638d06` → **1177 passed, 5 skipped,
0 failed** (**PD-8c cumplida**); la falla ambiental de la corrida previa (carrera de fixtures del adaptador bajo la
carga de la suite) **no se reprodujo**. `make validate` en este checkout: **168 PASS / 1 FAIL = F011**, la deriva de
la instalación de HOME (**DT-8**, preexistente); **redirigido a la instalación de aceptación de U8 → 169 PASS / 0 FAIL**.

**Decisiones relevantes.** **D-1** el instalador y el generador **no tienen perfiles**; `--basic`/`CDAD_MODEL_PROFILE`
sobreviven un ciclo como **alias deprecado sin efecto** (≥6 recetas de test los usan) y los flags de perfil se
**rechazan** nombrando el lugar donde ahora se elige el modelo. **D-3 (dueño)** `delegation.json` es la **única**
fuente del modelo externo, **sin fallback silencioso**, con aviso de deprecación para la clave heredada;
**trade-off declarado:** una exec-config existente cambia de modelo efectivo (pasa al default del destino) y el
registro lo declara. **D-5** la credencial se verifica sobre el **fd abierto** (patrón TOCTOU ya existente) y el
diagnóstico nombra variables/ruta/procedencia **nunca el valor**. **D-6 (dueño)** el retiro de obsoletos es **unidad
propia**, reutiliza la regla owned+sha256 de `--uninstall` (**una sola función compartida, sin duplicar**) y **no toca
lo no registrado**; **A-3** deja `delegation.json` y el `.example` **fuera del manifiesto** (son datos del usuario:
ni `--uninstall` ni el prune los borran nunca). **D-7** los tests acoplados se **reformulan declarando el reemplazo**
(A-1 del plan), nunca se borran en silencio. **A-5 (dueño)** quita la verificación de familia; **A-6 (orquestador,
HITL)** resuelve el choque B3↔PD-6a de forma **general** —no acota el retiro a «lo que no sea agente»— y hace que la
cuenta del `Verify` **salga del staging** por runtime, conservando su poder de detectar una instalación incompleta.

**Deuda detectada (abierta, con condición de cierre).** **O-3** — con raíz redirigida y `XDG_CONFIG_HOME` definida en
el host, los dos archivos de config se crean en el XDG real: **INV-6 al pie de la letra se rompe** en esa
configuración (la implementación sigue PD-2c fielmente y los tests evitan el caso redirigiendo XDG). **Decisión del
dueño** (que PD-2c gane por diseño, o que se ignore XDG con aviso cuando hay raíz redirigida) + test que la fije.
**O-6** — un `XDG_CONFIG_HOME` **relativo** (inválido por la spec XDG) resuelve rutas relativas al cwd de cada
proceso; validar absolutidad con diagnóstico (patrón ya usado para `CDAD_INSTALL_ROOT`). **OPT-2** — comentario de
symlinks de `install.sh` contra el orden real del código. **DT-8** — `__pycache__` en el staging (causa única del
F011): sigue **fuera de alcance** y el retiro de PD-6 **no promete** árbol «limpio». **Desconocidos conservados:**
si el runtime honra `agent.<name>.model` sobre el frontmatter de un agente custom (no verificable desde el repo;
CDAD no depende de ello) y la relación exacta de la contraseña con el runtime del dueño (afirmada por el plan, no
verificable en el repo). Y **evidencia para 006-005**: abandonar un paquete despachado **no lo libera** —
`disposition --resolution abandoned` registra la decisión pero el paquete queda `dispatched`; `prepare` rechaza todo
paquete nuevo, `--replace-packet` solo acepta lo nunca despachado y `reconcile` es de solo lectura: **ningún comando
lleva un paquete despachado a `failed`** (se cambió un campo a mano, con la disposición como autoridad, y
`validate-state` dio VALID).

**Lecciones de proceso (las cuatro medidas).** (1) **Un oráculo aprobado antes puede contradecir una decisión nueva y
el discovery no listarlo**: review-5 **B3** fijaba lo contrario de PD-6a y `discovery.md` §1.6/R1 solo había declarado
acoplado a **B4**; el implementer **se detuvo** en vez de acotar la regla a lo que dejara el test verde —lo que
habría sido gaming—. (2) **Un RED puede dar por cumplido un hallazgo con sondas incompletas**: el RED de O-5 reportó
«ya se cumple» con siete variantes y la re-review lo **refutó black-box** en dos representaciones alcanzables; la
lección operativa es que **un registro estructurado no se lee con `read` de bash cuando puede haber campos vacíos**.
(3) **Abandonar no libera**: el vocabulario cerrado de la disposición es `abandoned|superseded` y la enmienda 004 ya
le encargó a 006-005 el «intento interrumpido sin entrega» con camino mecánico. (4) **La carrera conocida de los
fixtures del adaptador bajo la carga de la suite volvió a aparecer** (una instancia de la clase DT-9: cota de 2 s;
el caso pasa en aislamiento): no es regresión de esta feature y hay que seguir teniéndola en cuenta.

**Estado del epic.** `epic-006-opencode-concurrency` sigue **abierto** (`features-loop`): **006-001, 006-002 y 006-003
`done`, 3/6**, y **en cola** —cada una con su enmienda al plan aprobada por el dueño— **006-005-native-path-parity**
(paridad del recorrido nativo: núcleo común, registro mecánico del intento, capacidades del encargo; enmienda 004) y
**006-004-active-decisions-table** (la sección «Decisiones vigentes», enmienda 003, que además vehiculiza el
principio de general antes que específico, enmienda 005). Y **006-006-spec-plan-review** (revisión independiente de spec y plan antes de RED, enmienda 006, aprobada por el dueño el 2026-10-18), ordenada **después** de 006-004; la spec y el plan de 006-005 los revisa el reviewer con el procedimiento actual. **El epic NO se cierra.** **Redespliegue en HOME ordenado por el dueño el 2026-10-18** (antes: `e4d17e3`, 006-002 con perfil `basic`); receta — `make staging && bash install.sh --force &&
bash install.sh --check` (el flag de perfil ya no hace falta; se acepta con aviso de deprecación); se esperan el
CONFLICT preservado del reviewer del dueño y DT-8. **ADR:** borrador **ADR-033** (reemplaza ADR-007 y la parte de
perfiles de ADR-008), **aprobado por el dueño**; numeración ajustada en `plan.md` §12: el ADR del principio de general antes que
específico pasa de `ADR-033` a **`ADR-034`**. **Siguiente:**
`006-005-native-path-parity`.

## 2026-10-18 — Feature: 006-002-delegation-by-layer (epic 006)

**Cerrada el 2026-10-18 (ciclo técnico completo).** Segunda unidad de `epic-006-opencode-concurrency`.
Corrige la **regla** que llevó al orquestador de un consumidor real a delegar **por el adaptador CLI
dentro de su propio runtime** —1.145 turnos, 6 compactaciones y ninguna sesión hija; todos sus
despachos por el adaptador con `--destination opencode`
(`docs/epics/epic-006-opencode-concurrency/execution.md` §«Hallazgo: por qué el orquestador del
consumidor despacha por bash»)—. El texto instalable tenía el **mismo mecanismo de runtime en cinco
lugares a la vez** mientras los agentes generados llevaban una regla neutral
(`docs/specs/006-002-delegation-by-layer/spec.md` §1). **Contrato:** `spec.md` (PD-1..PD-11,
INV-1..INV-8, D-1..D-7) y `plan.md` (con **A-1/A-2**), aprobados el **2026-10-17** por el orquestador
Claude bajo la **HITL delegada del epic**; **dos enmiendas del dueño** sobre `/tmp` (001 y 002)
agregadas al `spec.md`. **El epic NO se cierra:** quedan **006-003** y **006-004**.

**Principio de capas (del dueño, `plan.md` §8).** **skills** = la metodología, general y única;
**agentes** = el comportamiento por runtime; **scripts** = independientes del runtime y dependientes
del SO; **adaptadores** = sólo para orquestar agentes de **otro** runtime o de un runtime **sin**
delegación propia; en cualquier otro caso se delega con el mecanismo nativo. Y el principio de
`plan.md` §9: **los modelos los fija la configuración, nunca el orquestador ni los scripts**.

**Producto (U1 → U2 → U3 → U4 → U5 → U6, más dos arreglos).** Rango completo de la feature
`git diff f1292fb..HEAD` = **54 archivos, +6794/−328** (**72 commits**, 20 de ellos de producto/tests,
todos bajo `skills/`, `sources/`, `scripts/`, `agents/`, `tests/`, `docs/`). Producto: **16 archivos,
+255/−435** (la merma neta es el retiro de las dos referencias instalables).
- **U1** — sección `<!-- cdad-section:delegation -->` en `sources/agents/adapters/{opencode,claude-code}.md`
  (bloque único; `REQUIRED_ADAPTER_SECTIONS` suma `"delegation"` en `scripts/cdad-generate.py`), y el
  generador la compone en el orquestador y **elimina el bloque hardcodeado** del orden; los agentes se
  regeneran (`agents/cdad-orchestrator.md`, `agents/claude-code/cdad-orchestrator.md`). RED `a2db8f8`
  (**9 failed / 1 passed**, todos por aserción) → GREEN `51ab88d`.
- **U2** — §4 neutral y skill sin herramientas de runtime. RED `4e17dcc` → GREEN `8cf2d75`.
- **U3** — retiro de las dos referencias por runtime del árbol instalable y `cli-delegation.md` como
  **sólo contrato del adaptador**. RED `2665d55` → GREEN `5ad04e2`.
- **U4** — `SKILL.md` §2 sin modelos; **F001 reformulado, no borrado**. RED `3c828ad` → GREEN `8c05755`.
- **U5** — equivalencia de transporte en `references/re-entry.md` + enlaces. RED `1125c53` → GREEN `8d4b302`.
- **U6** — las cuatro reglas de contexto del orquestador (`sources/roles/orchestrator.md`; el 4º
  condicionado a las enmiendas). RED `edc58ae` → GREEN `900fa58` (focal 7; 337 passed / 2 skipped en
  los tests que leen orquestadores).
- **Arreglo de regresiones de U1** (`7d13a6d`, detectadas por módulos ajenos a la ficha): **A2** — toda
  invocación del CLI en la sección lleva la ruta derivada `<skill-dir>`; **P1** — el recibo **deja de
  restatar** los pasos y apunta al cableado del orquestador y a «Orchestrator materialization
  protocol» (así el párrafo compuesto vuelve a converger con la fuente). 80 passed + 191 passed / 2 skipped.
- **Testfix de U3** (`20bb835`, sólo `tests/`): el selector de evidencia devolvía **416** documentos de
  `docs/**`; ahora selecciona por **autodeclaración** → **2** copias preservadas. Las aserciones **no**
  cambiaron.
- **Enmiendas del dueño sobre `/tmp`.** **001** (`b9d9455` → `4c068ea`, relativizar la regla 4) quedó
  **reemplazada** por la **002** (`300a05c` → `a3b54e6`): el límite de `/tmp` era **de su servidor**, no
  de la metodología; la regla 4 queda como **rutas estables del workspace** (`.cdad/inbox` para el
  recibo) y **ningún texto instalable nombra `/tmp`** — ni para prohibirlo ni para admitirlo.

**Aceptación real U8 — despacho nativo medido (PD-4).** Worktree descartable con `.cdad` copiado; los
agentes de `make staging PROFILE=basic` puestos en **`.opencode/agents/` del proyecto** y la skill del
repo en `.opencode/skills/`; **HOME no se tocó**. Encargo de **una línea** («despachar el reviewer de
este paquete»). **Evidencia (session_v2 en sólo lectura):** sesión padre `succeeded`; **una** sesión
hija `cdad-reviewer` (familia **glm**) `succeeded`, **despachada por `task`**; **56 comandos bash,
ninguno** invoca el adaptador ni un `run` del CLI; el texto final se escenificó **tal cual** en
`.cdad/inbox` y `receive` cerró con recibo **`pending`**. El paquete pasó al repo principal
**byte-idéntico**, despacho registrado como intento `at-006-002-u8-001` y recibo emitido con los
mismos bytes (`execution.md` §«006-002 U8»). Es **evidencia de comportamiento, no prueba**.

**Lo medido y lo aprendido de U8 (tres observaciones, ninguna investigada a fondo).**
1. **Los agentes que `prepare` publica en `.opencode/agents/` del proyecto salen de la versión
   instalada en HOME, no del repo** (coincide con lo que declara
   `docs/runtime-adopted-version.md` §«Agentes de proyecto»). Para la corrida hubo que poner ahí los
   de `make staging PROFILE=basic`; OpenCode **prefiere los de proyecto sobre los globales del mismo
   nombre** (verificado con `opencode debug agents`). Consecuencia práctica: la aceptación del texto
   nuevo **no** se puede hacer contra HOME sin desplegar.
2. **Un `opencode.json` de proyecto con `agent.<name>.model` dejó la lista de agentes vacía**
   (observación registrada, **no investigada**). El modelo del reviewer se configuró entonces en el
   **frontmatter de su agente** en ese proyecto, que es lo que el registro del intento declara como
   `model_configured`.
3. **El orquestador de la corrida leyó código fuente del CLI** (`sed`/`grep` sobre los scripts) para
   resolver el uso de `begin` y del descriptor — **contra el espíritu de la regla 1** (orientarse con
   la vista compacta, sin volcados) — y **tomó las notas de orquestación de `execution.md` como
   mandato**, razonando que el epic prescribía la herramienta nativa de Claude Code. Las dos van a la
   review como **uso real**: una regla escrita **no** es una regla obedecida (es exactamente el límite
   honesto que declara PD-6), y **las notas dirigidas al orquestador del epic no son instrucciones
   para el orquestador de una corrida**.

**Review formal (etapa 4) — 1 bloqueante / 4 opcionales / 4 abstenciones** (`review.md`; diff
`f1292fb..8c4ead5`, 49 archivos +6130/−327; reviewer de familia **glm**, distinta a la del implementer,
familia **deepseek**). **B-1 (BLOQUEANTE):** `sub-agent-strategies.md:51` nombraba **alias de modelo de
runtime y el nombre del gateway de despliegue** en texto instalable — viola PD-1/INV-2 y **escapa al
oráculo declarado** (alias sin dígito y gateway fuera de `PROVIDER_RE`; el reviewer lo probó
mecánicamente). El árbol **se contradecía con su propia frase nueva** de §2. Opcionales a deuda:
**O-1** el título «Delegation (adapter)» se lee como si el adaptador fuera el sujeto; **O-2** sobrevive
en el cuerpo compuesto una línea del canal muerto del CLI; **O-3** la cita entre `orchestrator.md` y
`orientation.md` §1 quedó **invertida** respecto de lo declarado en el plan (un dueño por regla, sin
duplicación: PD-6 cumplido); **O-4** ruido cross-runtime/deployment en el cuerpo compartido de «Bash
policy».

**Review-fix y re-review (sólo B-1)** — RED `5c85d68` (**1 failed / 12 passed**; el oráculo
extendido, autocontrolado con 3 guards) → GREEN `a25fc20` (**1 archivo, 1 línea**;
`grep -RniE 'haiku|sonnet|opus|fable|<gateway>' skills/` → **0**). `rereview.md`: **B-1 CERRADO**
(reproducido mecánicamente contra el árbol viejo: **5 ofensores** en esa línea; U2/U4 intactos 13
passed; focal 006-002 **41 passed**), **0 bloqueantes**, **NF-1** nuevo (el token del gateway en el
oráculo es **de instancia, no de clase** → deuda de generalización, no defecto del cierre) y juicio
separado sobre `sub-agent-strategies.md:49-50` (frontmatter de permisos y hooks del otro runtime:
**enforcement**, no despacho ni modelo → deuda de capas, no bloqueo).

**Suite de cierre (una vez, por quien cierra).** `1119 passed, 5 skipped` (2026-10-18), **sin fallas**.
`make validate`: **161 PASS / 1 FAIL = F011** (`validate-subagents.sh`), **drift de la instalación de
HOME, preexistente y declarado (DT-8)**, reproducido por el reviewer. `make staging PROFILE=basic &&
make agents` **determinista** (segundo `make agents` → `git diff` vacío; `diff -r` staging↔`agents/` = 0)
y con **0 ocurrencias del prefijo de gateway** en los orquestadores bajo `basic`. **Frontera PD-8
limpia:** sin `install.sh`, sin `scripts/cdad-models.sh`, sin el adaptador `cdad_delegate*.py`, sin
`ADR-007*`, sin el handoff/config del consumidor.

**Decisiones relevantes.** **D-1** cada regla de delegación por runtime vive en **su agente
orquestador**, generado desde una sección nueva del **adaptador fuente**; la alternativa «referencia
por runtime dentro de la skill» se **descartó con evidencia** (`install.sh` copia el **mismo** árbol de
skill a las tres bases). **D-2** §4 conserva los siete puntos **sin nombrar runtime ni herramienta**.
**D-3** declaración en tres partes: (1) por perfil — con un perfil que **no** fija modelos la familia
distinta **no** está garantizada, y el orquestador **ni elige ni inventa** modelo (pasa uno **sólo** si
viene de la configuración del entorno); (2) registro
`runtime`/`model_configured`/`model_reported`/`session` con `null`/`unknown` lo no observado, y el gate
de review **declara** «invariante no garantizado» en vez de omitirlo; (3) salida legítima = handoff a
chat nuevo donde **el usuario** elige. El **script** de comparación de familias es **006-003**, no
esta feature. **D-4** equivalencia de transporte en `re-entry.md`, enlazada desde §4 y desde cada
sección `delegation`. **D-5** las 4 reglas de contexto en la fuente del orquestador, con
`orientation.md` §1 como dueño de «vista primero». **D-6** la columna de familias y el párrafo de
perfiles salen de `SKILL.md` §2; **F001 reformulado**; `install.sh`, `scripts/cdad-models.sh` y
**ADR-007 no se tocan** (son de 006-003). **D-7** el consumidor queda **fuera de alcance**: su handoff
**todavía prescribe el adaptador** y lo actualiza **su dueño**.

**Deuda detectada (abierta, con condición).** **O-1..O-4** de la review (título de la sección; línea
del canal muerto del CLI en el cuerpo compuesto; dirección de la cita con `orientation.md` §1; ruido
cross-runtime en el cuerpo compartido de «Bash policy»). **NF-1**: el oráculo del gateway es **de
instancia** (fija el literal) — migrarlo a una lista configurada o documentar la frontera.
**`sub-agent-strategies.md:49-50`**: sintaxis de frontmatter de permisos y hooks del otro runtime en la
skill — aceptable como referencia por el criterio vigente, pero **idealmente va a la capa agente**.
**Despacho erróneo detenido** (2026-10-17): al despachar un RED, `prepare` falló y el helper local
lanzó igual el paquete anterior; el orquestador lo detuvo a los 5 s **sin cambios en el árbol ni
commits**, y queda **un registro de despacho sin recibo** (intento `at-006-002-u6b-red-001`); el helper
`prep-dispatch.sh` **aborta si `prepare` falla**. **DT-8** (`__pycache__` en el staging del instalador;
es también la causa única del `install.sh --check` FAIL). Y **el consumidor todavía prescribe el
adaptador en su handoff** (fuera de alcance, D-7; lo actualiza su dueño).

**Lecciones de proceso.** (1) **El oráculo declarado puede tener un agujero y la review lo encontró**:
B-1 vivía en la superficie que U2 **ya había declarado** cubierta, y sólo salió al probar el oráculo
contra la clase (alias + gateway), no contra el caso. (2) **Test y texto no comparten commit**: por eso
A-1 **disolvió U7** — cada unidad reformula en su RED las aserciones acopladas de su superficie y su
GREEN mueve el texto sin tocar `tests/`. (3) **Una regla escrita no es una regla obedecida**: la
corrida real **midió** el despacho nativo (56 comandos, 0 adaptador) y a la vez mostró al orquestador
**leyendo el código del CLI** y tomando **notas de orquestación como mandato**. (4) **`prepare`
publica agentes de HOME, no del repo**: para aceptar texto nuevo hay que **desplegar** o aislar a mano.

**Estado del epic.** `epic-006-opencode-concurrency` sigue **abierto** (`features-loop`): **006-001 y
006-002 `done`** (**2/4**), y **en cola** —cada una con su enmienda al plan aprobada por el dueño el
2026-10-17— **006-003-installer-single-profile-delegation-config** (instalador **siempre `basic`**, sin
mapa de modelos —**reemplaza ADR-007**—, plantilla de config de delegación y credencial del servidor, y
el invariante del reviewer de otra familia como **verificación de configuración**) y
**006-004-active-decisions-table** (la sección «Decisiones vigentes» del Memory Bank). **El epic NO se
cierra.** **Redespliegue en HOME pendiente de la orden del dueño:** lo instalado es `6978709` (006-001 completo, redesplegado el 2026-10-17) y **no** incluye 006-002; receta
`make staging PROFILE=basic && bash install.sh --force --basic && bash install.sh --check`.
**Siguiente:** `006-003-installer-single-profile-delegation-config`.

---

## 2026-10-17 — Feature: 006-001-opencode-concurrency-reliability (epic 006)

**Cerrada el 2026-10-17 (ciclo técnico completo).** Primera unidad de `epic-006-opencode-concurrency`, nacida
de un problema **medido**, no presupuestado: **dos despachos reales del implementer terminaron `failed` por
contención en la base de sesiones compartida** (`LockTimeoutError` / `database is locked`, ≈89 s y ≈487 s, el
segundo con fallo al persistir un evento del LLM) (`docs/epics/epic-006-opencode-concurrency/plan.md` §2).
Cierra la **fila 1** del plan del epic (`:22`): **selección de ejecución explícita y verificable** —`server`,
`service` y `standalone`—, **procedencia por intento**, **espera proporcional** y **recuperación que conserva
la correlación**. Contrato **spec v2** (PD-1..PD-14, sha256 `dac418b9…`) y **plan v2** (sha256 `2726744…`),
**aprobados juntos el 2026-10-16** por el orquestador Claude bajo la **HITL delegada del epic**
(`docs/epics/epic-006-opencode-concurrency/execution.md`). **PD-6 queda en BLOQUEO declarado** y **AC-7
pendiente del dueño**; **el epic NO se cierra**. Decisión propuesta para registro en **ADR-031** (borrador del
cierre).

**Enmienda 001 — modo `service` (aprobada por el dueño el 2026-10-16).** Cambio de alcance
(`execution.md` §«Cambio de alcance aprobado por el dueño — 2026-10-16»): el **servicio de fondo** es dueño
del store, así que CDAD gana un modo `service` **configurado** que pasa a ser el camino normal —
`opencode service status` se comprueba antes de despachar y **CDAD nunca gestiona el servicio** (no lo
arranca, no lo reinicia, no lo detiene, no lo configura). La enmienda **reescribe INV-2** («nunca el modo por
defecto» → «nunca arrancar ni gestionar el servicio»), suma **INV-10** (con el servicio vivo ningún camino
abre un `standalone` ni re-despacha solo) y agrega **PD-13/PD-14**, conservando PD-1..PD-12 con un diff
conceptual por PD (§14) y sumando la unidad **T1b**. El orquestador **ratificó D-11 (A)** —un lector que
proyecta **solo** la clave `version` del registro del servicio, **sin red, sin contraseña y sin URL**, que
falla cerrado— y **confirmó D-9** (con `mode` sin declarar rige la **compatibilidad v1**).

**Producto (T1 → T1b → T2 → T3 → review-fix).** Adaptador
`skills/cdad-cycle/scripts/cdad_delegate_opencode.py` (**+1333/−124**; 2138 líneas finales), referencia
`skills/cdad-cycle/references/cli-delegation.md` (+170/−19) y
`skills/cdad-cycle/assets/opencode-exec-config.example.json` (**nuevo**). El rango completo de la feature
(`git diff f537aa5..HEAD -- skills/ tests/`) son **11 archivos, +7563/−153**.

- **T1 — selección de modo, preflight del servidor, procedencia y secretos.** RED `91f7e98` (**14 failed /
  4 passed**, 18 tests; los 4 verdes **declarados**, no ocultos) → GREEN `4bc8934` + `a96c2d8` (**focal 18
  passed**; regresiones 36 passed). Únicos oráculos ajustados, autorizados por el plan §3: el de modo servidor
  de `test_005_010_t2_load_mode_invocation.py` (fixture `/api/info` en loopback con la versión del fake) y el
  `--version` del fake compartido de `test_005_009_t2_opencode_adapter.py`.
- **T1b — modo servicio.** RED `7ccedb4` (**16 failed / 0 passed**, todas por aserción de contrato, cero
  import/syntax/fixture) → GREEN `b949849` (**focal 16 passed**; regresiones 54 passed). `service status` se
  invoca **exactamente una vez** y es la **única** invocación de `service`; interpretación cerrada: URL
  `http(s)` con host y sin userinfo → **corre**; literal `stopped` → **no corre**; cualquier otra respuesta →
  **`blocked`**, **nunca** standalone.
- **T2 — espera, clasificación, correlación, terminación ordenada e intento previo.** RED `8447443` (**8
  failed / 4 passed**, las 8 por aserción) → GREEN `ddba831` (**focal 12 passed**; tres corridas combinadas de
  regresiones **93 passed / 1 skipped**). El RED **no cambió** con la enmienda. *(Incidente de tramo: el
  intento 1 del GREEN se cortó a los 90 min sin commit; el reconcile no encontró efectos.)*
- **T3 — concurrencia con fixture, referencia y config de ejemplo.** RED `5e5828a` (el focal **ya pasaba** por
  el GREEN previo de T1/T1b/T2: el oráculo se probó **por mutación** del fake propio —correlación rota →
  `'unknown' != 'completed'`— y se revirtió) → GREEN `d0a7963` (**focal 2 passed**; regresiones 53 passed /
  1 skipped; `make validate` **155 PASS / 1 FAIL**, el **F011 preexistente** de drift contra las copias
  instaladas). El adaptador **no necesitó cambios**: T3 entrega la referencia y el asset.
- **Review-fix (B1, B2, B3, O1).** RED `17a7ca1` (**2 failed / 2 passed**; B1 y B2 rojos por aserción, B3
  declarado como **cobertura**, no como falso verde) → GREEN `161c9ff` (**+79/−14** en los dos archivos de
  producto, `tests/` intacto; focal 4 passed; consolidado 81 passed / 1 skipped). **B1** acota el piso del
  cliente (`CLIENT_MIN_BUDGET_SHARE` con `COMPLETION_MARGIN_SECONDS = 0.8`) para que
  `E + cota_cliente + gracia + margen ≤ cota de la interfaz` valga **siempre**: el piso solo puede gastar el
  *slack* de la reserva y **PD-11 manda** (con la gracia de los defaults el tope da 0 extra; declarado).
  **B2** vuelve **innegociable** el intento previo: un store **existente** cuyo estado no se puede afirmar
  (ocupado/ilegible) → `blocked` **antes** de cualquier invocación, con la **nuance declarada** de que un store
  **inexistente** es un hecho determinante distinto y **no** bloquea (§2.7). **O1** saca `logs_dir` del asset
  (PD-12 literal).

**Review formal (etapa 4) — 3 bloqueantes / 5 opcionales / 3 abstenciones** (`review.md`; reviewer en OpenCode
de familia **glm**, **distinta** a la del implementer, familia **deepseek**). Los tres bloqueantes se
**aceptaron** y abrieron el review-fix: **B1** (banda de cota media: con el piso del cliente **sin tope** y un
preflight lento, el adaptador podía responder **después** de la cota de la interfaz —envelope
`did not answer within` y `session: null`, perdiendo además la correlación de PD-8—), **B2** (el chequeo del
intento previo **fallaba abierto** con el store ocupado o ilegible: podía despachar un **segundo worker vivo
del mismo paquete**, exactamente el doble-escritor que INV-10 prohíbe) y **B3** (sin focal de la cláusula de la
enmienda «fila no idle en modo **servicio** → `timeout`», ni del preflight de servicio acotado por el
presupuesto restante). Opcionales: **O1** entró en el GREEN; **O2** se corrigió (la etiqueta duplicada del flake
es **DT-9**, no DT-7); **O3** (anonimización: nombre de modelo/proveedor en la **spec aprobada** y nombre del
**otro proyecto activo** en la evidencia del epic), **O4** (celda indefinida de la matriz §2.2: `mode` sin
declarar + `server` presente pero **inválida**, que el código resuelve fail-closed **sin base textual**) y
**O5** (legibilidad: `delegate()` de ~450 líneas, docstring ambiguo de la terminación del grupo propio, fixtures
importados entre focales) **van a deuda**.

**Re-review (sólo bloqueantes) — 5 de 5 cerrados, 0 bloqueantes, 1 opcional nuevo, 4 abstenciones**
(`rereview.md`): **B1, B2, B3a, B3b y O1 cerrados**, con la mecánica verificada en el código por el reviewer
(el guard de B2 queda **después** del bloqueo por fila no-idle y **antes** de cualquier preflight; la rama de
B3a pincha `_settle_decides` —un refactor a `== "server"` la dejaría en rojo—; el clamped
`min(configured, remaining)` existe también para el preflight de servicio). **Opcional nuevo (O5-RF):** el
focal de B3b **no discrimina** el tope *por presupuesto restante* del preflight de servicio frente al valor
**configurado** (espejo del focal de servidor aceptado) → **a deuda**.

**Suite de cierre (una vez, por quien cierra).** `python3 -m pytest tests -q -p no:cacheprovider` →
**1 failed / 1079 passed / 5 skipped** (22:52). La falla es
`test_b3a_service_mode_row_not_idle_times_out_at_cota_ignoring_settle` con la **carga de la suite**; aislado
**5 de 5 verdes** a ≈2,08 s contra la cota de 2 s del fixture ⇒ **instancia de DT-9** (margen de los fixtures
de 2 s bajo carga), con la nota de que ese caso tiene **poco margen** y la próxima feature que toque el
adaptador lo tiene que tener en cuenta. Corrida anterior sobre `c9adace`: **1074 passed / 2 failed / 5
skipped**, ambos fallos **ambientales** (uno por DT-9; el otro porque exigía un staging con el perfil por
defecto y el orquestador lo había regenerado con `basic` para desplegar). El **commit de la corrida de cierre
no queda citado** en la evidencia del epic; el **último commit de producto es `161c9ff`** y todo lo posterior
es **sólo docs** (verificado: `git log 161c9ff..HEAD -- skills/ tests/` **sin salida**). `make validate`
**no** se re-corrió después del review-fix (último resultado: 155 PASS / 1 FAIL F011 preexistente, en el GREEN
de T3) ⇒ queda como **no verificado post-fix**.

**Recorridos reales (PD-6) — 2 de 3 piernas no se pueden cerrar.** Contra el **servicio vivo** (2.0.22) y con
el cliente 2.0.27, el despacho real terminó **`blocked` en 1,3 s** por el **gate de versión de D-11**, **sin
fallback** y **sin consumir tokens**: buena evidencia del invariante funcionando en la topología real (INV-10)
y, a la vez, prueba de que esa pierna **no se completa** así. Después el dueño **detuvo el servicio**, y los
recorridos con el servicio detenido dieron exactamente lo declarado: `mode: service` con `require: false` →
**`completed` en 33,9 s** con **fallback declarado** `service` → `standalone` (fila durable con
`agent cdad-test-writer`, `idle_outcome succeeded`, `version 2.0.27`, un solo servidor privado durante el
despacho), y `require: true` → **`blocked` en 1,1 s**, sin despacho. **La concurrencia real en `mode: server`
contra el servidor único del otro proyecto activo sigue pendiente de una credencial que el orquestador no
tiene** (sin contraseña el servidor responde 401) ⇒ **PD-6 = BLOQUEO declarado**. El único `completed` real
fue en **modo efectivo standalone** y **no** prueba la topología con servicio.

**Despliegue en HOME (2026-10-17, orden del dueño).** Se instaló con **perfil `basic`**. El primer intento usó
el **staging por defecto** —error del orquestador: `--basic` de `install.sh` solo deja la marca y no cambia el
staging— y se rehízo; **receta declarada:** `make staging PROFILE=basic && bash install.sh --force --basic &&
bash install.sh --check`. `install.sh --check` **PASS** (391 grupos) y **ningún agente instalado declara
`model:`**. `install.sh` termina **rc=1 por dos razones ajenas a la feature**: un **CONFLICT preservado** en
`~/.config/opencode/agents/cdad-reviewer.md` (contenido del dueño editado el 2026-10-15; el instalador **no**
lo sobrescribe, que es lo correcto) y el **bytecode `__pycache__`** que el staging copiaba del árbol de la
skill. **El despliegue es anterior al review-fix** (`git log b6c2193..HEAD -- skills/ tests/` = `17a7ca1`,
`161c9ff`) ⇒ **lo instalado no incluye B1/B2** y el **redespliegue queda pendiente de la orden del dueño**.
Rollback: restaurar el respaldo previo o reinstalar desde `29a4805`. **Observación declarada:**
`docs/runtime-adopted-version.md` **sigue declarando `29a4805`** (no se actualizó en esta feature): lo que
prueba el despliegue es la evidencia del epic, no ese registro.

**Decisiones relevantes.** **D-9** `mode` sin declarar **conserva la compatibilidad v1**: un cambio de
topología hacia un servidor **compartido** es decisión del consumidor y debe ser explícita; **costo
declarado:** las configs que hoy omiten `server`/`mode` siguen abriendo un servidor privado por despacho hasta
que declaren `mode: "service"` (**acción de la recepción, AC-7**). **D-10** el fallback `service` →
`standalone` es **declarado y contable** (`fallback=service-unavailable` en la procedencia) y existe **solo**
si `service status` informa `stopped`; la variante estricta es `service.require: true` → `blocked`. **D-11 (A)**
la versión del servicio se observa proyectando **una sola clave** del registro: sin red, sin contraseña, sin
URL y **fallando cerrado**; **trade-off declarado:** CDAD abre un archivo que **también contiene la
contraseña** (mitigado por la proyección; **DT-6**: ruta y esquema **no** son contrato público). **D-13** la
**ventana de carrera** (el servicio se cae entre la comprobación y el despacho y el cliente lo arranca) **no
tiene forma soportada de impedirse** en el runtime (no hay flag, variable de entorno ni setting que lo
controle): se declara **riesgo residual**, con la mitigación de comprobar lo más tarde posible. **Procedencia
sin tocar el esquema I8:** modos, causa del fallback y modo de despacho van como pares `clave=valor` **al
final** del texto libre de `provenance.runtime`, así el fallback es **auditable por intento** sin romper el
parseo existente. **La contención NO se elimina:** la feature **no** promete eliminar el bloqueo del store
compartido (siguen N≥3 escritores de larga vida y un `busy_timeout` fijo en el runtime); un único éxito real es
**observación**, no prueba.

**Deuda detectada (abierta, con condición de cierre).** **PD-6 (BLOQUEO declarado):** concurrencia real en
`mode: server` contra el servidor único ⇒ requiere **credencial del dueño**; y un servicio en la versión del
cliente ⇒ **decisión del dueño**. **AC-7 (pendiente del dueño):** recepción real sobre una unidad del
consumidor, **declarar `mode: "service"` en sus configs** y observar la convivencia; un éxito **no** prueba la
eliminación de la contención. **DT-8** `__pycache__` en el staging del instalador (bytecode marcado
*pending-removal*; excluirlo del staging). **DT-9** cotas de **2 s** de los fixtures: margen insuficiente bajo
carga del host; el caso de B3a tiene **poco margen** y hay que tenerlo en cuenta al tocar el adaptador.
**DT-6** (registro del servicio como hecho observado, no contrato), **DT-7** (el fallback como camino
habitual: se vigila con el contador de la procedencia) y **DT-3** (el intento previo solo ve los registros del
mismo paquete en el ledger) quedan abiertos en la spec §8, junto con DT-1/DT-2/DT-4/DT-5. **Deuda del CLI
detectada dos veces en esta feature:** `receive` **finaliza el recibo con un `kind` que la tabla cerrada de
tipos de artefacto rechaza** (`skills/cdad-cycle/assets/artifact-policy.json`, la que aplica `materialize`);
como el recibo es **inmutable**, el orquestador copió los bytes recibidos a `review.md` (sha `6f7cd682…`,
idéntico al recibo) y a `rereview.md` — debería validar el tipo contra la tabla **antes** de finalizar. Y **no
hay vía CLI para *fallar* un paquete despachado**: el vocabulario cerrado de la disposición es
`abandoned|superseded`, así que los **dos intentos** del GREEN que murieron por la **caída del proveedor**
(`chain exhausted`, sin efectos, reconcile limpio) no tuvieron marcador propio y el reintento fue el **intento
3 del mismo paquete**. Opcionales de la review a deuda: **O3** (anonimización), **O4** (celda indefinida de
§2.2) y **O5** (legibilidad de `delegate()`, docstring y aislamiento de fixtures), más el **opcional nuevo de
la re-review (O5-RF)**.

**Lecciones de proceso.** (1) **La review adversarial encontró lo que el GREEN no:** B2 era un
**fail-open** en el corazón de la invariante central (la recuperación podía reconstruir el problema) y B1 una
**banda aritmética** que ningún focal tocaba; ambos se cerraron con **RED primero** y la re-review verificó la
mecánica **en el código**, no en el informe del implementer. (2) **Declarar en vez de fabricar un rojo:** el RED
de T3 declaró que su focal **ya pasaba** y probó la sensibilidad del oráculo **por mutación**; el review-fix
declaró B3 como **cobertura**. (3) **El despliegue puede quedar por detrás de la corrección:** lo instalado es
anterior al review-fix; la receta `make staging PROFILE=basic` (y no `--basic` sin staging) queda como la forma
correcta de desplegar.

**Estado del epic.** `epic-006-opencode-concurrency` sigue **abierto** (`features-loop`): **006-001 `done`** y
tres features **en cola**, cada una con su enmienda al plan aprobada por el dueño el **2026-10-17**:
**006-002-delegation-by-layer** (la delegación por capas —`skills` metodología, `agentes` comportamiento por
runtime, `scripts` dependientes del SO—, con el principio de que **los modelos los fija la configuración y
nunca el orquestador ni los scripts**), **006-003-installer-single-profile-delegation-config** (instalador
**siempre `basic`**, sin mapa de modelos —reemplaza **ADR-007**—, más la config de delegación y la invariante
del reviewer de otra familia como **verificación de configuración**) y **006-004-active-decisions-table** (la
sección «Decisiones vigentes» del Memory Bank, que el orquestador mantiene y el reviewer revisa). **El epic NO
se cierra.** **Siguiente:** `006-002-delegation-by-layer`, que se abre al cerrar 006-001; y el **redespliegue
post-fix** de 006-001 en HOME, pendiente de la orden del dueño.

---

## 2026-10-14 — Cierre del epic: epic-005-real-operation

**Epic cerrado el 2026-10-14** con **14/14 unidades en `done`**, cada una con su cierre y su evidencia
(`docs/epics/epic-005-real-operation/closure.md` §Features entregadas). Atacó un problema medido, no
presupuesto: poner en uso real la versión instalada, hacer que un proyecto arranque con una instrucción
breve, medir el contexto por rol y recortar la orientación del orquestador **con datos medidos**
(`plan.md` §Resultado buscado). La **HITL delegada al orquestador OpenCode** (`execution.md` §Mandato y
aprobación) **vence al cerrar el epic y no se hereda** (`execution.md`:14-15).

**Versión de referencia.** Producto del repo al cierre: **`d3b9ccd`** (rama `codex/epic-005-real-operation`).
Instalación de HOME: **`29a4805`** (`install.sh --check` PASS, desplegada por el dueño el 2026-10-14).
`git diff --name-only 29a4805..d3b9ccd` = **solo** `docs/epics/epic-005-real-operation/execution.md` →
**cero diferencias de producto**. Último commit que toca producto: **`a4028af`** (005-014 T1 GREEN),
precedido por **`6fd515d`** (005-012, commit final revisado). La instalación nueva **está disponible pero
el servidor de OpenCode no se reinició**; los derivados de este repo todavía declaran la versión anterior
y el `status` lo da como **DRIFT en la pierna del proyecto** (`docs/runtime-adopted-version.md` §Versión
vigente; `execution.md` §Pendientes para el cierre).

**El cierre NO implica publicar.** El saneamiento de contenido está hecho (`a367b8c`, `29a4805`) y la
decisión del dueño es publicar con **historial nuevo**; el historial privado se conserva para la
trazabilidad de la evidencia (`execution.md`:74-79). A3 queda solo con falsos positivos del patrón local
no acotado, y **lo acota el dueño**.

**Criterios del epic** (`plan.md` §Criterios de aceptación del epic): 1 ✅ · 2 ✅ en la parte
verificable, con límites declarados (RD-a; D6 de 005-002; MIX-V6V7 de 003-007) · 3 ✅ como las secciones
citadas (005-003 §9 «antes»; 005-007 §7 y 005-011 AC-6/AC-7 «después»), **sin documento consolidado
aparte** · 4 ✅ (suite de cierre corrida por el orquestador en un worktree fijado al commit de cierre) ·
5 **❌ no ejecutado** (aceptación conjunta del consumidor, depende del dueño del consumidor).

**Estado:** las 14 unidades en `done` y **ninguna en cola**; el proyecto queda **en reposo**. Detalle,
deuda priorizada y prioridades de la planificación siguiente: `docs/epics/epic-005-real-operation/closure.md`.

**Reconciliación de notas vencidas (breve, sin reescribir la historia).** Las entradas de 005-003,
005-006, 005-007, 005-012 y 005-013 declaran bloqueos del tipo «requiere desplegar la versión nueva»: el
**despliegue ocurrió el 2026-10-14** (`29a4805`, `install.sh --check` PASS), así que esa condición dejó de
ser el bloqueo. Las corridas de aceptación que dependían de él (005-003 A1/A2/A6 y la observación de
A8/A9; 005-007 D-1; la R2 real de 005-006) **no se repitieron en este cierre** y siguen pendientes del
dueño: se registran aquí como pendientes, **no** como verdes. Lo único corrido con la instalación nueva
está en `execution.md` §Pendientes para el cierre (repetir el cierre de 005-014 sobre este repo: no-op,
rc=0, state intacto). La **observación de redacción de PD-1** (contradicción PD-1 vs PD-2/INV-5, anotada
en el cierre de 005-007 «para el cierre del epic») **no** se incorporó al cierre del epic: sigue como
deuda de redacción, sin unidad.

## 2026-10-14 — Feature: 005-014-closure-replay (epic 005)

**Cerrada el 2026-10-14 (ciclo técnico completo).** Decimocuarta unidad de epic-005 y **unidad correctiva
pequeña** pedida por el dueño sobre un defecto del **uso previsto de 005-012**. Cierra la **fila 14** del plan
del epic (`docs/epics/epic-005-real-operation/plan.md:47`; alta de la fila el 2026-10-14, `:144-157`):
**repetir un cierre ya aplicado no falla ni sugiere abrir la unidad**. Dependencia declarada
`005-012-transition-registration`, verificada `done`. Decisión propuesta para registro en **ADR-030** (borrador
del cierre).

**El defecto medido.** Con la feature cerrada, el efecto de `closure` deja `active_feature: null`
(`skills/cdad-cycle/scripts/cdad_packet.py:5460-5462`) y el **guard de feature nula** (`:5062-5065`, mensaje
que sugiere `open the unit first (open-unit)`) corre **antes** de la búsqueda idempotente por `transition_key`
(PD-11, `:5310-5324`): un orquestador interrumpido justo después del cierre no podía reanudar con la misma
orden y recibía un error que sugería abrir la unidad. La vía análoga ya declarada —`late-delivery` resuelve la
feature por `--feature` cuando no hay activa (`:5061`)— fija la forma del arreglo. El discovery lo confirmó con
el mapeo de superficie, el orden de chequeos por clase y los límites (`discovery.md`, 17729 B, sha256
`7eb84a26…`); el **gate 1→2** se validó con verificación propia de las cinco afirmaciones portantes (orden
guard/no-op; `args.feature` leído una sola vez; `CLOSED_FEATURE_STATUSES` `:114` usado en `:5142`/`:5161` y
nunca en `closure`; identidad con `execution_id` `:4721`; acotamiento a `closure`).

**Apertura.** `open-unit` sobre el reposo legítimo posterior al cierre de 005-012 (única unidad en cola del
plan); el despacho del architect reusó la ejecución que creó `open-unit` (sin `--new-execution`), con
`validate-state`/`validate-request`/`validate-packet` rc=0 y checkpoint de continuidad previo.

**Contrato y enmienda 001.** Spec **corta y sin plan aparte** (forma liviana decidida por el dueño). v1
aprobada por el orquestador OpenCode bajo la HITL delegada del epic-005 (`spec.md`, 20517 B, sha256
`655a85bc…`). **Enmienda 001 (v2, 31159 B, sha256 `5c23caa2…`)**, materializada por CAS sobre la v1 y
**re-aprobada** (el pin v1 dejó de nombrar los bytes actuales; sin `--supersedes`, por el predicado que fijó
B3 de 005-012). **Motivo:** el **RED de T1 expuso una contradicción interna del v1** en el escenario central
del dueño —PD-22 resolvía la feature de `closure` sin la ejecución ligada, así que la orden repetida
**verbatim** no resolvía ninguna feature y el no-op de PD-23 era **inalcanzable**. La enmienda toca **tres
puntos**: PD-22 con **tres fuentes** de resolución (`--feature` → `active_feature` →
`state.execution.feature_id`), **PD-27 nueva** (sin feature activa la operación **nunca aplica** un cierre) y
PD-24 comparando contra la feature **resuelta**; agrega E-6. El resto se conserva en sustancia (PD-23/PD-25/
PD-26, INV-10..INV-13, AC-1..AC-4, E-1..E-5, anonimización).

**Producto (T1: RED → GREEN; T2: gate de aceptación).**

- **RED — focal `tests/test_005_014_closure_replay.py` (nuevo, +446, 0 borrados; ningún test existente
  tocado).** Commit `8a969d3`; `4 failed in 4.08s`, **4 rojos por aserción** (0 por import/colección):
  PD-23/PD-25/PD-22 mueren en el guard de feature nula (el mensaje que sugiere `open-unit`, el defecto medido)
  y PD-24 cierra la feature **equivocada** con rc=0 (`--feature` ignorado en silencio). No-regresión declarada
  y verificada: los focales de 005-012 que tocan la operación, **47 passed**. El test-writer **declaró** en su
  informe la señal de contrato (los casos PD-23/PD-25 repiten la orden **sin** `--feature` como los escribía la
  v1, mientras PD-22 exige nombrar la feature) en vez de ocultarla.
- **GREEN — `cdad_packet.py` (+134/−13; cinco hunks: `_resolve_closure_feature`, `_transition_noop_message` y
  la rama `closure`).** Commit `a4028af`; **focal 4 passed** (4.30 s), **los cuatro módulos de 005-012 47
  passed** (79.19 s), `git diff a4028af~1..a4028af -- tests/` **vacío**, `validate-state` rc=0. La identidad
  (PD-10), el efecto del cierre (PD-9) y el camino de la primera aplicación (PD-26) quedan intactos.
- **T2 — aceptación con el CLI real sobre proyecto descartable** (`acceptance.md`; arnés fuera de git
  `.cdad/local/005-014-replay-acceptance.py`; crudo `.cdad/local/runs/005-014-acceptance.json`; HOME del
  subproceso en tempdir vacío; nunca este repo ni HOME). Ciclo representativo registrado **sólo con la
  operación** (`open-unit` → `gate specification` → `prepare`/`record-dispatch`/`receive` → `closure`), sin
  edición manual del state. **AC-1/AC-3:** la «interrupción» (repetir la **misma** orden) → **rc=0**, no-op
  que lo dice y **nombra** la entrada, state **byte a byte igual**, **1** entrada de cierre, `validate-state`
  rc=0 (`VALID: idle`). **AC-2:** repetición con otro payload (otro `--stage`) → **rc=2**, marcador
  `state incoherent`, **nombra** la feature y su estado `done`, **sin** `open-unit`, state byte a byte igual,
  sin re-cierre.

**Review formal (etapa 4) — 0 bloqueantes / 4 opcionales / 3 abstenciones** (`review.md`, sha256 `f61c2900…`;
reviewer `mofgw/glm-5.3-flash`, **familia distinta** a la del implementer `mofgw/deepseek-v4.1-flash`; diff
`a4028af~1..a4028af` de un archivo, `tests/` vacío, sha del contrato recalculado = pin del paquete). El
reviewer reprodujo por su cuenta el focal (4), los cuatro módulos PD-26 (47) y el arnés de aceptación
(AC-1..AC-3), cubrió PD-22..PD-27 e INV-10..INV-13 con procedencia `archivo:línea` y corrió **cinco sondas
adversariales propias** (rama «ninguna de las tres» de PD-22; replay sin `--closure-path`; `--feature ''`;
documento de cierre borrado; `--artifact` inexistente), todas **fail-closed** con el state idéntico. **Los 4
opcionales son Nit/FYI sin impacto material y van a deuda por el criterio vigente 2026-10-12:** O-1 (la rama
cerrada no exige `--closure-path`: la omisión cae en PD-25/PD-27(c) en vez del mensaje de PD-9; ambos rc=2
fail-closed), O-2 (`--feature ''` se trata como ausente, consistente con la convención preexistente), O-3 (el
límite declarado de PD-23 se extiende a los `--artifact` citados) y O-4 (el mensaje de PD-25 no nombra el paso
`receive --late`). **Abstenciones (3):** la suite completa (reservada a quien cierra), INV-7 a nivel de árbol
completo y la estabilidad del digest del documento de cierre bajo edición posterior (afirmada por lectura del
código, no sondeada).

**Suite de cierre (una vez, por quien cierra)** — `closure-suite.md`: worktree aparte en `--detach` sobre
**`2de9747`** (incluye el código de T1 y toda la documentación de la unidad), armado con `make staging` en el
perfil por defecto. `python3 -m pytest tests -q -p no:cacheprovider` → **1028 passed / 4 skipped, sin fallos**
(19 min 42 s; incluye los 4 focales nuevos). `make validate` → **155 PASS / 1 FAIL**, el fallo **F011**
(`scripts/validate-subagents.sh`, drift de copia instalada) **preexistente y declarado** (D-6 de 005-011), el
mismo resultado que la suite de cierre de 005-012. El código de producto del worktree es byte a byte el de
`a4028af`.

**Decisiones relevantes.** **D-1** el arreglo se **acota a `closure`**: las demás clases no comparten el mismo
arreglo (su replay legítimo ocurre con la feature **abierta**, donde el no-op ya opera) y `late-delivery` es el
modelo ya declarado; **trade-off declarado:** el `--feature` silenciosamente ignorado en `gate` (E-1) y el
replay tras un **cambio** de feature activa (E-2) van a deuda priorizada. **D-2** la feature de `closure` se
resuelve por **tres fuentes en orden** y la tercera —la ligada por la **ejecución activa**, que el cierre no
limpia— es lo que hace reanudable la orden verbatim; **razón:** es **un único valor** ligado por la ejecución
(el mismo que el CLI ya resuelve sin flag), no una búsqueda en la historia. **D-3** **techo de PD-27:** sin
feature activa la operación **nunca aplica** un cierre (sólo reconoce el ya registrado o rechaza cerrado), que
es lo que impide que la enmienda ensanche el comportamiento. **D-4** en la rama de feature cerrada la
**identidad decide antes que el mundo** (PD-23: resolución del documento de cierre y búsqueda de identidad
**antes** de PD-8(a)/(b), del requisito de `--closure-path` y de la autoridad); **consecuencia declarada:** un
replay legítimo es no-op **aunque el mundo haya cambiado** después del cierre, con el **límite** de que la
identidad lleva el digest resuelto (PD-20) y el documento citado debe seguir existiendo. **D-5** el rechazo
**no inventa marcador**: reusa `state incoherent`, ya declarado por PD-12(i) de 005-012, y **no** abre una vía
de re-cierre.

**Deuda detectada (abierta, con condición de cierre; la unidad no tiene `debt.md` propio — la deuda declarada
vive en la spec §6 y en la review).** **E-1** (`gate` ignora `--feature`: desvío silencioso, la entrada queda
huérfana) y **E-2** (replay tras un cambio de feature activa: la identidad incluye `execution_id` y `open-unit`
acuña una ejecución nueva ⇒ otra clave ⇒ no hay no-op) **priorizadas**; **E-3** (el chequeo feature↔ejecución
de `validate-state` no se replica), **E-4** (una entrada `closure` con la fórmula anterior de la clave no se
reconoce como no-op y, con la feature cerrada, PD-25 la rechaza; no se migra el state), **E-5**
(`_packet_has_receipt` directorio vs `_durable_receipt` archivo, anotada por el discovery §3.6) y **E-6** (la
rama «ninguna de las tres» de PD-22 **no** tiene caso propio en el focal: fallback defensivo declarado; la
review comprobó que **funciona**, lo que no la convierte en cubierta). Review: **O-1..O-4** (Nit/FYI, sin
impacto material bajo el criterio 2026-10-12). **Despliegue pendiente (del dueño):** el comportamiento nuevo
**no existe en la versión instalada**; el despliegue lleva juntas 005-013, 005-012 y esta corrección.

**Lecciones de proceso.** (1) **El RED puede refutar el contrato:** el v1 aprobado era **internamente
contradictorio** en el escenario central del dueño y lo expuso el focal escrito por un test-writer aislado; la
**enmienda precedió al GREEN** (enmienda aprobada → RED → GREEN), conservando el orden de roles y el
anti-sesgo. (2) **Declarar la señal de contrato es parte del rol:** el test-writer **nombró** la contradicción
que encontró en vez de forzar la implementación a satisfacer un contrato contradictorio. (3) **Una unidad
correctiva chica no baja las garantías:** 4 focales + 47 de regresión + aceptación con el CLI real + suite de
cierre, sin plan aparte; la review reprodujo todo y agregó cinco sondas propias. (4) **La unidad se cierra con
la operación que ella misma corrige:** el cierre se registra con `register-transition --transition closure` (la
misma orden que la fila promete reanudable) y la repetición idéntica es el no-op medido en AC-1/AC-3
(evidencia de cierre: `docs/specs/005-014-closure-replay/closure.md`).

**Estado del epic.** `epic-005-real-operation` sigue en **`features-loop`**: **14/14** unidades cerradas (las
filas 1..14). **005-014 queda `done`** y **no queda ninguna unidad en cola**. El epic **NO se cierra** en este
tramo: quedan el **gate de saneamiento antes de publicar** (rutas personales absolutas e ids crudos en
archivos versionados; `execution.md:65-73`) —lo hace el **dueño** en un worktree aparte— y el **despliegue**,
que **decide el dueño**. El proyecto queda **en reposo**.

## 2026-10-14 — Feature: 005-012-transition-registration (epic 005)

**Cerrada el 2026-10-14 (ciclo técnico completo).** Decimotercera y **última** feature de epic-005 (tras 005-001, 005-005, 005-006, 005-008, 005-009, 005-010, 005-002, 005-003, 005-007, 005-004, 005-011 y 005-013). Cierra la **fila 12** del plan del epic (`docs/epics/epic-005-real-operation/plan.md:45`): **una operación del CLI que registra la decisión explícita del orquestador sobre una transición** —recepción de una entrega, aprobación de un gate, avance de etapa, cierre de feature y, por B1, **disposición de un despacho sin recibo**—, **comprueba sus requisitos mecánicos** y **la aplica sin edición manual del state**, con las tres propiedades de la fila: (a) exige la **evidencia referenciada** y que el gate lo apruebe la **autoridad vigente**; (b) **recibir nunca aprueba**; (c) repetirla **no duplica efectos**; (d) **automatiza la contabilidad y conserva el juicio**. Decisión propuesta para registro en **ADR-029** (borrador del cierre).

**Contrato y plan.** `spec.md` sha256 `9e34750f…` (draft-004) y `plan.md` sha256 `9abfb894…`, aprobados **juntos, en una sola acción**, por el **orquestador OpenCode** el **2026-10-14** bajo la **HITL delegada del epic-005**, con **dos enmiendas del contrato** en el tramo: (1) por **B2** (PD-10: la **identidad** de la transición incluye los **insumos con efecto** y su payload canónico se escribe en la entrada como `transition_key_payload`) y (2) por **B3** (PD-14/D-8: la **vigencia** de una aprobación la decide **el pin que nombra los bytes actuales**, el mismo criterio que el cierre ya usaba en PD-8(b)). Cada aprobación **sustituye** la anterior —draft-001 `89ba8ea1…`, draft-002 `6504e655…`, draft-003 `56d0be4b…`—, todas **inoperantes por el pin** además de sustituidas; el architect entregó DRAFT y **no aprobó su propia propuesta** (anti-sesgo, ADR-003/ADR-011). **Producto y contratos nombrados:** `transition-registration-v1`, `stage-gate-registration-v1`, `approval-vigency-v1`, `closure-required-check-v1`, `late-delivery-v1`, `open-context-guard-v1`, `registration-docs-v1`, `acceptance-report-v1`.

**Producto (T1..T7 con RED→GREEN por ficha, T8 = gate; el reparto es el del plan §4).**

- **T1 — superficie `register-transition` + escritor único + digests derivados + identidad + forma mínima (`delivery`, `advance`).** `skills/cdad-cycle/scripts/cdad_packet.py` (+312): el subcomando nuevo entra en `build_parser`/`main`, escribe por el **lock y la publicación atómica existentes** (`_ProjectLock`, `_publish_owned_atomically`/`_publish_generation`, `_serialize_document`), estrena el marcador **`evidence missing`**, resuelve los **digests derivados** (si se omiten, el CLI los calcula de los bytes actuales, los escribe y los imprime; si se afirman, los verifica y una diferencia falla cerrado) y calcula la clave de identidad con su payload. **Gate:** RED 15/15 por **aserción** (0 por import/sintaxis) `878091b` → GREEN **15 verdes** `401f966`, con regresiones declaradas **56 verdes** y `git diff -- tests/` **vacío**.
- **T2 — `gate`: pin verificado contra los bytes + autoridad en tres casos (PD-5/PD-6).** `cdad_packet.py` (+152/−4): `approved_by` no vacío; pin de contrato y de plan **derivado** o verificado; autoridad con delegación vigente (revocada o vencida **falla cerrado**), **sin** delegación (se registra el aprobador declarado y la salida lo declara: el dueño **no** se bloquea) y sin epic. *(RED 14/14 por aserción `112ce91` → GREEN **14 verdes** `21bada6`; regresiones 33.)*
- **T5 — vigencia estructural de la aprobación (`supersedes` + lector aditivo), PD-14/PD-15.** `cdad_packet.py` (+62/−2): una sola aprobación vigente por `(feature, contract_path)`, marca **estructural** en la entrada nueva, lector aditivo que la ignora, y la exigencia de `--supersedes` sólo cuando **compite** una entrada **vigente**. *(RED 5/5 por aserción `9669c0a` → GREEN **5 verdes** `c164b30`; regresiones 42; `validate-state` rc=0 sobre el state real, aditividad.)*
- **T3 — `closure` (comprobación ANTES de aplicar) + `disposition` (la salida del despacho sin recibo, B1).** `cdad_packet.py` (+269/−2): el cierre comprueba **entregas requeridas** (todo paquete despachado de la ejecución activa con recibo durable **o** disposición registrada) y la **aprobación vigente** pinneada **antes de cualquier escritura**, falla cerrado **nombrando** lo que falta con su marcador (`evidence missing` / `approval pending`) y **ofrece las dos salidas legítimas** (recibir, o **disponer**); `--transition disposition --packet <id> --resolution <abandoned|superseded>` registra **sólo** una traza estructural (`resolution`, `replaced_by`, `approval_effect: false`, sin `approved_by`, **sin** fabricar un `completed`), con la feature **abierta**. **Incidente del tramo:** el GREEN **se detuvo y bloqueó** con **7/8** focales (el octavo exigía un documento de cierre que su fixture nunca escribía: defecto **del fixture**, no del producto), **sin editar tests ni fabricar digests** —la conducta que el contrato manda—; la ronda de corrección del test (`016405f`, +14 líneas de **precondición**, 0 aserciones tocadas) cerró el focal **8/8** y el gate se aprobó **después** de la entrega (separación entrega/gate ejercida de verdad, PD-4). *(RED 8/8 por aserción `99b65e6`; GREEN `0057a50`; gate `2920b3e`; regresiones 20.)*
- **T4 — entrega tardía: `receive --late` + `late-delivery`.** `cdad_result.py` + `cdad_packet.py` (+130/−7): un modo **declarado** de `receive` que **reusa** la máquina de recibos (identidad, partes, digests, esquema del recibo, `semantic_status: "pending"` siempre) e **invierte sólo la precondición de vigencia** (la feature destino **está** cerrada), y la clase `late-delivery` que exige el recibo durable y deja **sólo** la traza, sin reabrir la feature ni aprobar nada. *(RED 7/7 por aserción `f8fd4fb` → GREEN **7 verdes** `f5e0fc2`; regresiones 25.)*
- **T6 — `prepare --new-execution` rechaza el contexto abierto y sin uso (PD-16).** `cdad_packet.py` (+72): cierra la deuda que 005-013 dejó a esta unidad (la **ejecución huérfana**): rechaza con `state incoherent` **nombrando** el contexto abierto y cómo seguir, sin acuñar un segundo id; el uso legítimo sin contexto previo sigue funcionando. *(RED 3 casos `4b8bf5c` —el del contrato rojo por aserción con el motivo correcto— → GREEN **3 verdes** `721990f`; regresiones 42.)*
- **T7 — documentación por referencia (PD-19/INV-4), docs-only.** `skills/cdad-cycle/references/re-entry.md` (paso 4 **nombra** la operación, conservando que el recibo liga las partes y **no** aprueba) y `project-execution.md` (**sección nueva** contigua a las operativas §5-§8, con la referencia a la spec, sin re-declarar la regla del pin ni la del escritor único). *(Comprobaciones observables; el sentido del texto lo juzgó la review. `7b10325`.)*

**Review formal (etapa 4) — 2 bloqueantes / 7 opcionales / 3 abstenciones** (`review.md`, diff `74b0f4e..HEAD`: 25 archivos, +7448/−20; reviewer `mofgw/glm-5.3-flash`, **familia distinta** a la del implementer `mofgw/deepseek-v4.1-flash`, sesión independiente y sólo lectura; 52 focales corridos por el reviewer). **Los dos bloqueantes eran escapes del contrato numerado que la ficha no revelaba** y los dos se corrigieron con **RED primero**:

- **B1 — la comprobación de autoridad de PD-6 no se aplicaba a `closure`** (una sola call-site de `_gate_authority`, en la rama `gate`): un cierre bajo delegación **revocada o vencida** prosperaba escribiendo `approved_by` y marcando `done`. **CORREGIDO YA:** RED de 3 casos (`331566c`) → GREEN reusando el diagnóstico existente (`724ca3c`, +28/−13; focal del B1 **11 verdes**, el de T2 sin cambio).
- **B2 — `transition_key` omitía los insumos con efecto**, así que N `delivery` del mismo paquete con la misma etiqueta (el uso natural para registrar las postcondiciones de un GREEN) devolvían rc=0 «no-op» **sin registrar y sin fallar**. **CORREGIDO con enmienda del contrato** (draft-003: PD-10 con el payload canónico y `transition_key_payload`; PD-11 con el no-op **honesto**) y después RED de 5 casos (`f7fcbcc`) → GREEN (`64a32d3`, +91/−16; focal **21 verdes**). **Consecuencia declarada, sin migrar el state: deuda D-12.**
- **B3 — la reaprobación de una enmienda del contrato estaba obligada al registro manual** porque el control de exclusión de PD-14 exigía `--supersedes` ante una entrada `specification` vigente, y `--supersedes` **sólo puede citar entradas con `transition_key`**, mientras que todas las aprobaciones registradas a mano (las de todas las features anteriores y **las tres de ésta**) son **keyless**. Hallazgo del **orquestador** al reaprobar la enmienda de B2 (**medido, no supuesto**: la nota de esa entrada transcribe las **dos** respuestas del CLI), declarado **bloqueante para el uso previsto** por el orquestador Claude. **CORREGIDO con enmienda del contrato** (draft-004: PD-14 pasa a «el pin que **nombra los bytes actuales**», el mismo criterio de PD-8(b); el caso raro de los **mismos** bytes con una entrada vigente **sin clave** va a **deuda D-16**, sin inventar mecanismo) y después RED de 3 casos (`dc13903`) → GREEN (`ffb7abd`, +13/−1; focal de T5 **8 verdes**).
- **Opciónales:** **O1..O4** (texto de AC-4/ficha T3, paréntesis de `--stage`, la «tabla» que no existe, el mecanismo del control de fecha) se corrigieron **en la misma enmienda** del contrato; **O5/O6/O7** van a deuda (**D-13..D-15**). **Abstenciones (3):** la evidencia de T8 (gate del orquestador — **resuelta** corriéndolo), la suite completa (reservada a quien cierra — **resuelta** en el cierre) y la auditoría recibo-por-recibo de las transiciones ya registradas (material del audit del orquestador). El reviewer juzgó **correcta** la divergencia de `gate` frente a `validate-state`/`prepare` ante delegación vencida **por fecha** (PD-6 lo exige; `_validate_v2_vigency` no lee `expires_on`) y verificó que la limitación de `tdd_substage` **no** obliga a editar el state a mano (ningún validador lo lee).

**Aceptación (T8) — APROBADA, y repetida sobre el commit final.** `acceptance.md` (sha256 `da6e3d59…`): **CLI real del repo** como subproceso sobre **proyectos descartables en `<tmp>`** con el `HOME` del subproceso en un tempdir **vacío** (nunca este repo, nunca HOME), fixture sintético y anónimo. **AC-1** (ciclo representativo registrado **sólo** con la operación, en la **forma mínima sin pasar ningún digest**): **8 invocaciones, todas rc=0**, **7 entradas** de la operación (`advance`, `gate` de etapa 2, `delivery` RED, `delivery` GREEN, `delivery` del Memory Bank, `gate` de T4, `closure`), feature `done`/`active_feature: null`/`idle`, con los digests **derivados** por el CLI y **cero** ediciones manuales del state. **AC-2** (entrega tardía sobre feature cerrada): `receive` normal sigue fallando cerrado, `receive --late` rc=0 con recibo durable y `semantic_status: pending`, `late-delivery` rc=0, la feature **no se reabre** y no aprueba nada. **AC-3** (repetición): idéntica → no-op **byte-idéntico** nombrando la entrada; distinta (otro `--current-stage`) → entrada nueva; estructuralmente excluyente → rc=2 `state incoherent` sin efectos. **AC-4** (B1): cierre sin aprobación → `approval pending`; con un despacho **sin recibo** → `evidence missing` **nombrando el paquete**, state intacto, **ofreciendo las dos salidas legítimas y ya no `late-delivery`**; registrada la disposición, el cierre **avanza**. T8 se **repitió sobre `6fd515d`** (después de B3) con los mismos resultados, y ese gate quedó registrado con la operación.

**Suite de cierre (una vez, por quien cierra)** — `closure-suite.md`: worktree fijado a **`6fd515d`** (incluye T1–T7, los review-fix **B1, B2 y B3** y la evidencia de T8). `python3 -m pytest tests -q -p no:cacheprovider` → **1024 passed / 4 skipped, sin fallos** (20 min); `make validate` → **155 PASS / 1 FAIL**, el fallo **F011 preexistente** (D-6 de 005-011). Entre `6fd515d` y este registro sólo cambia documentación de cierre.

**El dato de la unidad (la primera feature que se cierra con la operación que ella misma entrega).** En el `stage_history` de esta feature hay **30 entradas del tramo (2026-10-14)**: **24 registradas con la operación** (20 `delivery` + 4 `gate`) y **6 a mano**, cada una con su motivo declarado en su nota —el **discovery**, las **cuatro aprobaciones `specification`** (registradas por el procedimiento propio del orquestador, **keyless**) y el **RED de T1**—. De las manuales, **dos** son las que el encargo del cierre nombra: el **RED de T1** (la operación **todavía no existía**: la introduce su GREEN) y la **reaprobación de la enmienda B3** (el arreglo **todavía no estaba implementado**, así que la operación habría rechazado esa misma invocación; declarada como **última transición manual por esta causa**). Y hay una tercera que la medición agrega: la **reaprobación de la enmienda B2**, donde **la operación no pudo registrar** la transición —respondió `state incoherent` nombrando `transition_key None` y `--supersedes` con cualquier clave falló `does not name an existing specification approval`—: ése es **el defecto B3 medido, y es lo que B3 corrige**. Dato de frontera de versión declarado por el contrato y sin migración (**D-12**): de las 24 entradas de la operación, **18** llevan la **fórmula anterior** de la clave (sin `transition_key_payload`, 20 `delivery`/`gate` anteriores al GREEN de B2) y **6** el payload canónico nuevo; ninguna queda invalidada y ninguna se reescribe.

**Decisiones relevantes.** **D-1** la superficie es un **subcomando nuevo**, simétrico a `open-unit`, con el **escritor único** existente; `prepare` **conserva su rol** de productor de paquetes y no registra transiciones. **D-2** el alcance cubre **seis clases** (`delivery`, `gate`, `advance`, `closure`, `late-delivery`, `disposition`): es el **límite duro** que hace AC-1 alcanzable (lo único que queda con camino propio es el staging del buzón + `receive` + `materialize`, que no es una edición del state). **D-3** la **frontera del juicio** es explícita: el CLI comprueba estructura, digests, vocabulario, existencia de la autoridad vigente y de las recibos/disposiciones; **no** juzga el significado de un texto, la calidad de una entrega, si un bloqueante es bloqueante, si una deuda se acepta **ni si un despacho debe disponerse**. **D-4** el **cierre comprueba antes de aplicar** (entregas requeridas + aprobación vigente) y **tiene salida** cuando el despacho no vuelve. **D-7/D-10** la **identidad es por contenido**: `transition_key = sha256(payload canónico)` con los insumos con efecto, escrito en la entrada —la repetición idéntica es no-op **independiente de la cabeza**, la distinta es entrada nueva y la estructuralmente excluyente falla cerrado—. **D-8/D-14 (B3)** la **vigencia** es **estructural y única**: el pin que **nombra los bytes actuales** (el mismo criterio del cierre), marcada por el campo `supersedes` en la entrada nueva, nunca por prosa (`PD-15`). **D-13 (B1)** la **disposición** de un despacho sin recibo es una **clase propia** (no una reutilización de `delivery`): registra la **decisión** como dato estructural, **no** aprueba y **no** fabrica un `completed`. **D-14 (P1)** los **digests los deriva el CLI**; afirmarlos es una verificación **opcional** para citar exactamente los bytes revisados. **D-6 (P2)** la autoridad del gate tiene **tres casos** y **no bloquea al dueño** sin delegación. **D-5** la entrega tardía usa el **buzón como entrada** con `receive --late` y marcador propio, sin reabrir ni aprobar.

**Deuda detectada (abierta, con condición de cierre; se consolida en `debt.md` del cierre).**

- **`D-1..D-16` de la spec §7** (la **D-9 quedó RETIRADA**: la anulación de un despacho ya no es deuda, su salida es la disposición). Las nuevas del tramo: **D-12** (las entradas con la fórmula anterior de la clave dejan de reconocerse como no-op candidato; **sin** migrar el state), **D-13/D-14/D-15** (los opcionales **O5**, **O6** y **O7** de la review) y **D-16** (reaprobar los **mismos** bytes desde una aprobación vigente **sin clave** no tiene salida; **no** se le inventa mecanismo). Se citan además **D-1** (veredicto fino de `reconcile` a nivel de ejecución), **D-2** (`review_status` sigue apuntando a 005-013 con `active_feature` 005-012: campo derivado **sin dueño**), **D-3** (tamaño del state), **D-5** (contexto abierto por otra vía), **D-6** (identidad de quien aprueba), **D-8** (staging del buzón y `RESULT.json`, deuda D-10 de 005-004), **D-10** (la vigencia **del state** sigue exigiendo delegación con epic activo) y **D-11** (despachos sin recibo de ejecuciones **cerradas**).
- **Review:** las **3 abstenciones** (la de T8 y la de la suite **quedaron resueltas**; la auditoría recibo-por-recibo de las transiciones registradas queda como material del audit del orquestador) y **O5/O6/O7** → deuda **D-13..D-15**.
- **El commit del heartbeat externo `da3612a`** (`state: sync .cdad-state.json checkpoint (HB 14 Oct)`): escribió el state **fuera del flujo del ciclo** (movió `active_packet` del RED de T1 al GREEN de T1 antes de que el orquestador registrara la transición). El state quedó válido y la transición se registró después; el dato queda como **evidencia de la clase de escritura que esta unidad reemplaza** (un escritor externo con acceso al state, sin transición de la operación). *Cierre:* el `active_packet` pasa a tener un único camino de escritura por transición registrada.
- **Los dos digests escritos mal a mano y corregidos** (declarados por el encargo de cierre como **evidencia de por qué existe esta unidad**): el registro manual obliga a **transcribir digests a mano** y esa transcripción se equivocó y hubo que corregirla; el precio de calcular y copiar digests a mano en una edición del state es exactamente lo que PD-20 (digests **derivados** por el CLI) elimina. Queda como dato declarado del cierre, consolidado en `debt.md`.
- **Despliegue pendiente (del dueño).** La operación **no existe en la versión instalada** (**D-4**, compartida con el despliegue de **005-013**): el próximo despliegue lleva **las dos features juntas**, y hasta entonces el registro de transiciones sigue siendo manual en cualquier proyecto que use el CLI instalado. **Bloqueo declarado con responsable (dueño)**, no verde por proximidad.
- **Pendientes del cierre del epic** (no de esta feature): el **saneamiento antes de publicar** (`execution.md:65-73`) y la decisión del dueño.

**Lecciones de proceso.** (1) **La review ve lo que los focales verdes no ven:** los dos bloqueantes eran **escapes del contrato numerado** que la ficha de la tarea no revelaba (PD-6 no aplicada a `closure`; una identidad que **tragaba** invocaciones distintas como no-op **afirmativo**), y el tercero (**B3**) lo destapó el **uso previsto** —el orquestador al reaprobar—, no un test. (2) **Un bloqueante *del contrato* exige enmendarlo antes del RED/GREEN:** B2 se corrigió en el contrato (draft-003) y **después** en el código; B3 igual (draft-004). Ese patrón —enmienda aprobada, RED, GREEN— mantuvo el orden de roles y el anti-sesgo. (3) **El rol que se detiene cuando debe es evidencia, no un fallo:** el implementer de T3 bloqueó con 7/8 focales y **no editó el test** ni fabricó digests; la corrección fue una ronda del test-writer que tocó **sólo** la precondición del fixture, y el gate se aprobó **después** de la entrega. (4) **Una unidad que reemplaza el trabajo manual puede medirse a sí misma:** el defecto que B3 corrige se midió **con la operación nueva rechazando su propia reaprobación**, y de sus 30 entradas de tramo, 24 ya las registró la operación.

**Estado del epic.** `epic-005-real-operation` sigue en **`features-loop`**: **13/13** unidades cerradas (las filas 1..13, 13 features) — **última unidad**. **005-012 queda `done`** y **no queda ninguna en cola**. El epic **no se cierra** en este tramo: quedan el **gate de saneamiento antes de publicar** (rutas personales absolutas e ids crudos en archivos versionados, `execution.md:65-73`), el **despliegue** de 005-013 y 005-012 (dueño) y la decisión del dueño. El proyecto queda **en reposo**.


## 2026-10-14 — Feature: 005-013-unit-contract (epic 005)

**Cerrada el 2026-10-14 (ciclo técnico completo).** Duodécima feature de epic-005 (tras 005-001, 005-005, 005-006, 005-008, 005-009, 005-010, 005-002, 005-003, 005-007, 005-004 y 005-011). Cierra la **fila 13** del plan del epic (`docs/epics/epic-005-real-operation/plan.md:46`): **el hash identifica el contrato que recibió el agente y deja de bloquear globalmente la planificación del proyecto.** La corrección es **una sola palanca**: el **contrato de una unidad** pasa a ser una **proyección GENERADA del plan** (objetivo, alcance y aceptación de la unidad + las secciones compartidas que le aplican + su aprobación y versión de origen), **publicada una vez** junto al paquete y **pineada por su digest**; el sha del plan queda como **procedencia** (bloque de origen). La unidad se localiza **estructuralmente** (la **única** fila de una tabla del plan que contiene el id de la feature **como token completo**, con el encabezado de esa tabla) y, si no se puede localizar sin ambigüedad (cero o más de una fila), hay **fallback declarado** al contrato vigente (plan completo, `approved-epic-plan`), informado en el diagnóstico (stderr) y en `status` (`mode: "fallback"`). **Las consecuencias dependen del tipo de cambio:** `current` (sin efecto), `impact` (registro durable e idempotente; decide el orquestador) o `impeded` (**sólo** por autorización retirada, rc=2, con la salida existente nombrada). **La recepción y el resume validan contra la proyección registrada** (los bytes que el paquete recibió), **no** contra el plan vivo. Sin documento nuevo y sin segunda copia: las reglas se **referencian** (005-003, 005-005, 005-007, 005-001). Decisión propuesta para registro en **ADR-028** (borrador del cierre).

**Contrato y plan.** `spec.md` sha256 `4369822e…` y `plan.md` sha256 `89d5d8cf…`, aprobados **juntos, en una sola acción**, por el **orquestador OpenCode** el **2026-10-14** bajo la **HITL delegada del epic-005**, tras la corrección del draft pedida por la **review del orquestador Claude** (`review-claude-spec-2026-10-14.md`: B1.1..B1.4, B2 y P1). El architect entregó DRAFT y **no aprobó su propia propuesta** (anti-sesgo); el pin `specification` de los roles de construcción (005-001 I2/PD-18) **no** se tocó (verificado por T3: digests de `spec.md`/`plan.md` idénticos antes y después). **Producto y contratos nombrados:** `unit-projection-v1`, `change-consequence-v1`, `unit-contract-references-v1`, `acceptance-report-v1`.

**Producto (T1, T2, T3, T4; RED/GREEN por ficha; el gate con números).**

- **T1 — proyección de unidad, localizador estructural, fallback y anclas por declaración del producto (PD-1..PD-6).** `skills/cdad-cycle/scripts/cdad_packet.py` (+397/−15) y `skills/cdad-epic/assets/epic-plan-template.md` (+11, la declaración **legible por máquina** de las anclas: historia `["Plan changes", "Cambios al plan"]`, autorización `["Stakeholders", "Autoridad"]`). Publica `.cdad/packets/<packet_id>/UNIT-CONTRACT.md` en la misma generación, con `contract = {kind: approved-unit-contract, path, sha256, commit: null}` y `active_packet.contract_sha256` = ese digest; `validate_request` acepta **exactamente** los dos pares (proyección o fallback). **Gate focal:** RED **14 rojos por aserción + 1 control declarado** (`14 failed, 1 passed`; todas `AssertionError` de contrato, 0 por import/sintaxis; entre ellos `receive` rc=2 «contract sha256 does not match exact content» contra el plan vivo tras agregar la unidad futura); GREEN **15 verdes**; **regresiones declaradas 77 verdes** (+ 82 proporcionales). (`9785423` RED / `021a491` GREEN.)
- **T2 — veredicto de consecuencias (PD-7..PD-11).** `skills/cdad-cycle/scripts/cdad_packet.py` (+430/−20): operación **de lectura** `validate-unit-contract` (regenera la proyección viva, resuelve la **línea base** —el `UNIT-CONTRACT.md` publicado más recientemente de la unidad, empate → id mayor; el `active_packet` cuenta— y clasifica **por parte**, ignorando el origen), journal durable `.cdad/packets/<baseline_packet_id>/.impact.json` **idempotente por par de digests**, `impeded` **sólo** por autorización retirada (`approval pending` / `state incoherent`, con la salida nombrada), y bloque **aditivo y de solo lectura** `unit_contract` en `status`. **Gate focal:** RED **15 rojos** (todos por aserción; el subcomando no existía → `invalid choice`), GREEN **15 verdes**; **regresiones declaradas 59 verdes** (+ focal T1 15 verdes). (`c61db34` RED / `da3ced5` GREEN.)
- **T3 — referencias y fronteras documentales (PD-12/PD-13; docs-only).** `skills/cdad-cycle/references/project-execution.md` (+21): la autoridad del architect **nombra por referencia** (sin copiar el mecanismo) el contrato de unidad, su origen y la salida del impedimento. **Comprobaciones observables:** 0 bloques `plan-tasks` a mano en el plan del epic, 0 listas de títulos por proyecto (la declaración vive **una sola vez**, en el activo del producto), digests de `spec.md`/`plan.md` sin cambios. **Regresiones declaradas 21 verdes** (+ 29 proporcionales). (`b3cb88c`.)
- **T4 — gate de aceptación (AC-1..AC-10).** Prueba decisiva con el **CLI real del repo** como subproceso sobre **proyectos descartables en `<tmp>`** (HOME del subproceso en un tempdir vacío; **nunca** este repo, **nunca** HOME), en las **tres formas de plan** de B1.4: **(i)** la de este epic; **(ii)** una generada desde la **plantilla del producto**; **(iii)** un **fixture sintético y anónimo** con la celda de la unidad como **enlace** y sin historia ni autoridad. **En las tres, sin fallback:** AC-1/AC-3 (publicación y pin: `sha256(archivo) == contract.sha256 == active_packet.contract_sha256`; la parte `unit` verbatim) **4/4**; AC-2 (fallback declarado cuando el plan no tiene fila de la unidad: rc=0, `kind=approved-epic-plan`, sin `UNIT-CONTRACT.md`, motivo en el diagnóstico, `mode: fallback` en `status`); AC-4 (tramo 1: despacho real → agregar una unidad futura independiente → `receive` **rc=0** con `packet_validation`/`identity_validation` `passed`, `semantic_status: pending`, veredicto **`current`**); AC-5 (tramo 2: editar el alcance de la unidad → **`impact`** con journal `changed_parts = ["unit"]` y los dos digests, sin bloquear la recepción); AC-6 (editar la sección de autorización → **`impact`, nunca `impeded`**; autorización retirada → **rc=2 `impeded`** con `approval pending` y la salida nombrada; registrarla → `prepare` rc=0 y la proyección nueva como línea base); AC-7 (dos `status` dejan el proyecto **byte a byte idéntico** y sin journal; dos `unit-contract` con el mismo par dejan el journal **byte a byte idéntico**); AC-8 (origen 5/5 en las tres formas). **AC-10 declarado para el cierre.** (`7ab16ba`.)

**Review formal (etapa 4) — 1 bloqueante / 5 opcionales / 1 abstención** (`review.md`, diff `7b0be10..HEAD` hasta el registro de T3: 11 commits, 11 archivos, +3232/−20; reviewer de **familia distinta** a la del implementer, sesión independiente y solo lectura; el informe del rol trae **segmentos corruptos por el modelo** que no cambian la sustancia —el veredicto y su evidencia son legibles y están resumidos en el addendum del orquestador). **Disposición:**

- **B1 (bloqueante, `Bucket: h`) — CORREGIDO YA.** `prepare` con `--out-dir` custom podía **reescribir** el `UNIT-CONTRACT.md` de un paquete ya publicado en el directorio por defecto (el `packet_id` se acuña contra el `out_dir` custom mientras la proyección se publica en la ruta canónica, con `os.replace` ciego), rompiendo el pin del paquete viejo (INV-3/PD-4) y dejándolo irrecebible. **Medido por el reviewer:** el `sha256` de la proyección del paquete viejo pasó de `2237d30d…` a `cec98be9…` y su `contract.sha256` durable dejó de coincidir. **Review-fix:** RED con **3 casos nuevos** (colisión → falla cerrada nombrando el paquete en conflicto y bytes del paquete viejo **byte-idénticos**; el paquete viejo sigue recebible; control sin colisión publica creando el padre canónico), GREEN con el **focal T1 en 18 verdes** (15 originales + 3 nuevos) y **regresiones 77 verdes**, `tests/` intactos. (`4bf688c` RED / `f41025f` GREEN.)
- **O1 (nit) — CORREGIDO como errata declarada.** El informe de T1 GREEN afirmaba «con un `--out-dir` custom la publicación no procede»: es **falso** (procede a la ruta por defecto y pisando). El texto original se conserva como registro de la entrega y la **fe de errata** del orquestador es la declaración vigente.
- **O2..O5 — A DEUDA** (ver «Deuda detectada»).
- **Abstención (1) — RESUELTA corriendo T4.** El reviewer se abstuvo sobre AC-9/T4 (la ficha estaba abierta y no estaba en el diff; correcto: se corre después de la review). T4 se corrió después (`acceptance.md`).
- El reviewer adjudicó los **dos FAIL** que informó el implementer de T2 (`scripts/validate-subagents.sh` por drift de los agentes instalados en `<home>` y `tests/validate-odoo-specialization.sh` A3 por patrones sensibles pre-existentes) como **preexistentes/ambientales y ajenos al diff**; en el worktree de cierre con staging **no aparecen**.

**Suite de cierre (una vez, por quien cierra)** — `closure-suite.md`: worktree fijado a **`7ab16ba`** (incluye T1–T3, el review-fix de B1 y la evidencia de T4), armado con `make staging` en el perfil por defecto. `python3 -m pytest tests -q -p no:cacheprovider` → **960 passed / 4 skipped, sin fallos** (18 min); `make validate` → **155 PASS / 1 FAIL**, el fallo **F011 preexistente** (D-6 de 005-011). Al cierre de 005-011 eran 927; la diferencia (33) coincide con los focales nuevos de la unidad (18 de T1 + 15 de T2). El código no cambió entre `7ab16ba` y este registro (solo documentación de cierre).

**Decisiones relevantes.** **D-1** el contrato de la unidad es una **proyección generada**, publicada **una vez** junto al paquete y **pineada por digest**; **no** se re-genera en cada validación (evita el hazard de byte-identidad verificado en el discovery §3). **D-2** kind nuevo `approved-unit-contract`; `approved-epic-plan` se conserva (es el contrato del fallback). **D-3** consecuencia por **identidad y clase de parte** (`unit` | `shared`), **nunca por prosa**: el CLI **no** juzga el sentido de un texto (INV-8); la clase `authority` **desaparece** y lo único que produce `impeded` es **retirar la autorización**. **D-4** recepción y resume contra la **proyección registrada**, sin tocar el esquema del recibo ni ampliar autoridad (recibir **no** aprueba). **D-5** el origen registra unidad, plan, sha del plan al generar, `approved_by` y `policy_sha256`; **no** hay re-aprobación por unidad si la proyección no cambió. **D-6** fuente única: se referencia, no se copia; sin documento nuevo ni bloque `plan-tasks` a mano. **D-7** selección **estructural**, sobre-inclusiva (todas las `##` menos historia, con las líneas de la tabla localizada removidas) y **con fallback**; la sobre-inclusión es conservadora y declarada. **D-8** superficie del veredicto: `validate-unit-contract` (lectura) + bloque **aditivo** `unit_contract` de `status` que **informa y no escribe**. **D-9** fallback declarado (no falla cerrado). **D-10** anclas por **declaración del producto**, no por listas por proyecto. **D-11** línea base = la proyección del último paquete de la unidad; salida del `impeded` con mecanismos existentes (registrar la aprobación `epic-plan`). **D-12** journal de impacto **idempotente**; lo escribe **sólo** `validate-unit-contract`. **D-13** el aviso del fallback va a **stderr** (stdout de `prepare` sigue siendo el `PACKET.md` byte a byte).

**Deuda detectada (abierta, con condición de cierre).**

- **O2 (nit) — copia inerte de la declaración de anclas.** Cualquier plan completado desde la plantilla lleva una copia **inerte** del comentario `cdad:plan-anchors`; el generador lee la declaración del **activo del producto**, nunca del plan, así que la copia no tiene efecto. **No** es una segunda copia de la regla (la fuente de verdad sigue siendo una: el activo), pero **no está declarado** que los planes nuevos heredan la copia. *Cierre:* una frase en el propio comentario del template («copia inerte; el activo es la autoridad») o un caso PD-3 que lo declare.
- **O3 (opcional, `m`) — lectura del activo INSTALADO.** El generador resuelve la declaración de anclas desde el activo **co-ubicado con el script** (`.resolve().parents[2]`): el CLI del repo lee el activo del repo (que declara las anclas) y el CLI **instalado** lee el activo **instalado**. La review midió que las tres raíces instaladas tienen la plantilla **byte-idéntica a base** y **sin** la declaración (`grep "cdad:plan-anchors"` → **0**): con el CLI instalado el efecto es el **conservador** que PD-3 declara (ninguna ancla ⇒ todas las secciones `shared` ⇒ una edición da `impact`, **nunca** una falsa autorización). El riesgo de drift silencioso requiere un re-despliegue **parcial**. *Cierre opcional post-despliegue:* un `grep` del comentario en el activo de las raíces instaladas, o un `schema_version` dentro de la declaración.
- **O4 (nit) — límite de bytes de la vista.** El bloque `unit_contract` de `status` podría acercar la vista a su límite (`DEFAULT_VIEW_MAX_BYTES`, 16.384 B) si el plan es grande y **todos** los títulos cambian (`changed_parts` arrastra todos). La vista **falla cerrada** ante el límite (INV de 005-003), sin truncamiento adaptativo dentro del bloque. *Cierre:* respetar `--max-bytes` truncando `changed_parts`/`reason` con `+N more`.
- **O5 (nit) — `mtime` como aproximación de la fecha de publicación.** La línea base usa `st_mtime` + desempate por id; el reviewer lo juzgó **equivalente** a lo declarado en PD-7/D-11 (**nominal**).
- **D-1 (spec §8) — oráculos vigilados.** El churn de oráculos se reduce por el fallback: los fixtures de plan de los tests existentes **no declaran tabla de unidades** (verificado) y caen en el fallback conservando su comportamiento. *Condición de cierre:* focales de T1/T2 verdes (cumplido) y las regresiones declaradas corridas (cumplido), sin debilitamiento silencioso de tests congelados; la **lista de vigilancia** está declarada en la spec.
- **D-2 (spec §8) — reconciliación de un paquete `dispatched`.** **Fuera de alcance** (territorio de **005-012**); el veredicto `impact`/`impeded` la **nombra**, no la implementa. La **salida** del `impeded` (registrar la aprobación) **sí** queda dentro de esta feature.
- **D-3 (spec §8) — juicio de «restricción de aplicación inmediata».** El CLI **no** juzga la inmediatez de una restricción (no parsea prosa) ni la clasifica por listas de títulos; la parte de autorización se reconoce por la **declaración del producto** y se etiqueta. Una inmediatez mecánica exigiría una **marca estructural declarada** (no se inventa acá).
- **Acotamiento de la fila 13 (b) — declarado.** La fila 13 pide que «cambiar una restricción de aplicación inmediata» **impida** las acciones afectadas. La implementación lo **acota**: cambiar una restricción da **`impact`** y lo decide el orquestador (el CLI no puede juzgar la inmediatez sin una marca estructural). Lo aceptó la review del orquestador Claude en la segunda vuelta; queda como D-3. Nada se aprueba solo y el orquestador ve el impacto en `status`.
- **Datos para 005-012.** (1) La **ejecución huérfana** `exec-005-013-unit-contract-001`: no está versionada ni referenciada; es un dato de que, tras `open-unit`, `prepare --new-execution` debería **rechazarse** con un diagnóstico, no crear un segundo contexto. (2) Los **registros del state** de este ciclo (discovery y aprobación) se hicieron con **scripts sueltos en un directorio temporal**: el state queda bien y valida, pero el script que lo editó no queda como evidencia — otro caso del **registro manual de transiciones** que resuelve 005-012.
- **Despliegue pendiente (del dueño).** El comportamiento nuevo **no existe en la versión instalada** (el discovery verificó que el CLI del repo era byte-idéntico al instalado en `7212ead`; esa es la **procedencia** citada, **no** la versión bajo prueba). Hasta el despliegue, el generador del CLI instalado lee un activo **sin** la declaración de anclas (O3) y el pin de la unidad no existe en producción. El despliegue es del dueño (reservado).

**Lecciones de proceso.** (1) **El review encuentra lo que los focales verdes no ven:** B1 (la reescritura silenciosa de una proyección publicada por una colisión de `--out-dir`) fue un defecto real que el GREEN declaró **incorrectamente** como «no-op» —la declaración del rol decía «la publicación no procede» y la review la **reprodujo** y la refutó—; el GREEN se corrigió con **escritura create-only** y 3 casos nuevos, sin relajar ningún test. (2) **Una decisión de contrato que el CLI no puede tomar se declara, no se simula:** el veredicto clasifica por identidad y clase de parte; la inmediatez de una restricción queda en la review/orquestador (D-3). (3) **El fallback hace la feature aditiva:** los fixtures de plan existentes no declaran tabla → caen en el fallback y conservan su comportamiento (churn de oráculos casi nulo, verificado).

**Estado del epic.** `epic-005-real-operation` sigue en **`features-loop`**: **12/13** unidades cerradas (las filas 1..13, 12 features). **005-013 queda `done`.** **Restante en cola: `005-012-transition-registration`**, en el orden acordado **005-013 → 005-012**, **sin abrir** (`epic_features` con `005-012` en `queued`, `depends_on: 005-011-common-entry`). El **despliegue** sigue siendo del dueño; quedan como pendientes del cierre del epic el **saneamiento antes de publicar** y la segunda mitad de la propuesta «entrada y transiciones» (la **entrada común** la entregó 005-011; el **registro de transiciones** es 005-012).

## 2026-10-14 — Feature: 005-011-common-entry (epic 005)

**Cerrada el 2026-10-14 (ciclo técnico completo; la aceptación de uso corrió con la versión desplegada por el dueño).** Undécima feature de epic-005 (tras 005-001, 005-005, 005-006, 005-008, 005-009, 005-010, 005-002, 005-003, 005-007 y 005-004). Cierra la **fila 11** del plan del epic (`docs/epics/epic-005-real-operation/plan.md:44`): **una sesión nueva entra al proceso por una ruta breve y COMÚN —la vista `status`— antes de leer el state o explorar**, en los dos runtimes; la vista **nombra la pata que diverge y su resolución verificada**; y con un paquete `prepared` nombra la **acción natural (despacharlo)**. **Sin documento nuevo y sin segunda copia:** la regla se **referencia** a sus dueños (`orientation.md` §1 + `project-start.md` §11). Decisión registrada en **ADR-027**.

**Contrato y plan, con la enmienda 4.** `spec.md` sha256 `a6d05d9d…` y `plan.md`, aprobados por el orquestador OpenCode bajo la **HITL delegada del epic-005**, con la **autorización explícita de los dos oráculos** de PD-3 (spec §12). La revisión del orquestador Claude dejó tres enmiendas y, **tras AC-6**, se agregó la **enmienda 4**: la entrada común abarca también el **prompt del agente orquestador** → tarea **T2b**.

**Producto (T1, T2, T2b, T3; RED/GREEN por tarea).**

- **T1 — raíz relativa consistente en `cdad_packet.py` (PD-2/PD-3).** La resolución de `--project-root` se **unifica** a «resolver contra el cwd y exigir `is_dir()`», como `cdad_result.py`; se **retira** el rechazo especial de `status` y su diagnóstico **C4**, y se corrigen los textos que quedaban falsos (`orientation.md` §3 reescrito como «Project root resolution»; `project-execution.md:49`). **Los dos oráculos declarados** de PD-3 quedan actualizados: el C4 de 005-003 se **reemplaza** por el oráculo del comportamiento nuevo (raíz relativa aceptada → hay proyección) y el fixture de PD-5 cambia **solo** su invocación de fallo, **conservando** el oráculo de captura del `rc`. (RED `00dd36e`, testfix del oráculo `4ea82ea`, GREEN `53413b3`.)
- **T2 — entrada común en las dos `SKILL.md` (PD-1).** El **Step 1** de `cdad-cycle` y de `cdad-epic` consulta **primero** la vista `status`; `state-detection.md` pasa a **ampliación condicional** con gatillo en la tabla de referencias; `orientation.md` queda **indexado** en la tabla de `cdad-cycle` (antes no figuraba); se **conservan** la rama `resume` y la fila `project-start.md`. (GREEN `13c68b9`.)
- **T2b — la misma entrada en el prompt del agente orquestador (enmienda 4).** `sources/roles/orchestrator.md:107-112` gana el bullet **Session entry (every new session)**: la primera acción es cargar la skill `cdad-cycle` y consultar su vista `status`, **por referencia**; el state completo pasa a **ampliación condicional** con motivo registrado; `resume` deja de ser «the first step of every new session» y queda como **paso siguiente, solo con una ejecución activa** (se conserva literal la rama «start from rest»). Derivados regenerados con `make agents` **idempotente** (`agents/cdad-orchestrator.md`, `agents/claude-code/cdad-orchestrator.md`). (GREEN `68044cb`; el puntero al inicio del prompt, `8ec574d`, es **desviación declarada** del orquestador Claude.)
- **T3 — versión y siguiente acción en la vista (PD-4/PD-5).** Ante `DRIFT` la vista emite la **pata que diverge**, **leída** del chequeo (`project`/`agents`/`CLI`/`claude-code`), y afirma la **resolución** (el próximo `prepare` republica los derivados del proyecto) **solo** si la pata es `project`; la **ausencia** (`UNKNOWN`/`NO-PROJECT-AGENTS`) **no** lleva cláusula de resolución y no se confunde con la incoherencia. Con `active_packet.status == "prepared"`, `next.route` nombra la **acción natural (despacharlo)** con `--replace-packet` como **rama condicional**, sin cambiar `entry` ni la ruta de `dispatched`. (RED `1c207d9`, GREEN `860a611`.)

**Review formal (etapa 4) — 0 bloqueantes / 5 opcionales / 2 abstenciones** (`review.md`, con el sha del contrato verificado por el reviewer, de familia distinta a la del implementer). Corridas propias: focales **T1 5/5** y **T3 5/5**, los **dos oráculos de 005-003 21 passed**, guardas de texto de 005-005/005-006/005-009/005-010 **61 passed**; los tres GREEN **sin tocar `tests/`**; **falsificación** del oráculo corregido contra el CLI pre-fix en un worktree propio (falla por el motivo correcto, no por binding ni setup); anonimización verificada con grep. **OP-1** (afirmación vieja remanente en `orientation.md:69`) y **OP-2** (los dos «first» del Step 1 competían y el segundo se auto-describía con la situación de un coordinador nuevo) se **corrigieron antes del despliegue** por el orquestador Claude (`362ce3a`, desviación declarada; guardas de texto **72 passed**). **OP-3..OP-5** quedan como deuda. Abstenciones: **AB-1** (AC-6/AC-7/AC-8 fuera del alcance del paquete) y **AB-2** (la frecuencia real del misreading de OP-2 no es observable con el instrumento disponible).

**Aceptación de uso (T4) — gate APROBADO con AC-6 parcial declarado** (`acceptance.md`; la corrió el orquestador Claude con la HITL delegada, en clones descartables; la huella de la instalación global quedó igual antes y después).

- **AC-7 (Claude Code): CUMPLIDO.** Con la instalación de `7212ead`: `status` es la primera acción después de la skill (llamada 2), el primer `Agent` baja de la **llamada 23 a la 14** y la salida previa de **105 mil a 54 mil caracteres (−49 %)**; duración total 8,7 → 3,0 min. (1.ª corrida, `c2c04b4`: despacho en la 22, 80 mil car., −24 %.)
- **AC-6 (OpenCode): CUMPLIDO EN PARTE, Y SE DECLARA ASÍ.** Con los agentes del proyecto ya republicados en `7212ead`: la skill se carga en la **llamada 1** y `status` llega en la **llamada 3** (antes, llamada 21); el primer despacho baja de la **llamada 71 a la 59 (−17 %)** y el tiempo de 5,8 a 4,7 min (−20 %). **La brecha declarada:** no se cumple el orden estricto «`status` antes del state completo» — el modelo hace `cat` del state en la **llamada 2** (53 mil caracteres) inmediatamente antes. **Su causa:** es una lectura por costumbre del modelo y el costo lo pone el **tamaño del state** (unos 490 KB, en su mayor parte historia); otro ajuste del prompt da cada vez menos retorno (deuda estructural **RD-b**). La salida previa queda en 296 mil caracteres (−3 %).
- **Causa medida de la primera corrida fallida (corregida por T2b).** En OpenCode la **entrada real es el prompt del agente `cdad-orchestrator`, no la skill**: ese prompt decía que `resume` era «the first step of every new session» y no nombraba `status` (hoy corregido); por eso la corrección de T2 no llegó a OpenCode, mientras en Claude Code la skill se carga primero y ahí ya había mejorado. Se declara además la **fricción del medio de despacho** (llamadas 50–77), la misma que RD-9 de 005-004.
- **Límite de la evidencia (declarado).** **Una sola sonda por variante** → las cifras son **indicativas, no estadísticas**, y se comparan **like-for-like** con la línea base de `docs/specs/005-007-progressive-planning/acceptance.md` §7 (**70 llamadas previas / 304.054 caracteres**, despacho en la llamada 71) como **orientación, no umbral**. No se promete ningún ahorro fuera de lo medido.

**Suite de cierre (una vez, por quien cierra)** — `closure-suite.md`: worktree fijado a **`8ec574d`** (incluye T1–T3, la corrección de OP-1/OP-2 y T2b), `python3 -m pytest tests` → **927 passed y 4 skipped, sin fallos** (17 min); `make validate` **155 PASS / 1 FAIL**, el fallo **F011 preexistente** (D-6). La corrida anterior en `d862056` queda **reemplazada** como suite de cierre porque T2b cambió producto.

**Decisiones relevantes.** **D-1** la entrada al proceso es la vista compacta `status`, **en las skills y en el prompt del agente orquestador**, y el state completo es ampliación condicional (causa raíz medida; cubre las dos superficies; el orden estricto no se logra en OpenCode → AC-6 parcial). **D-2** la raíz relativa se unifica en `cdad_packet.py` y el comportamiento C4 de 005-003 queda superseded, con sus **dos oráculos declarados y autorizados** por la fila 11 (uno reemplazado; el otro con el fixture de fallo corregido y su oráculo de captura conservado); la doctrina «cada CLI resuelve su propia raíz» se conserva. **D-3** la vista afirma solo lo verificado: nombra la pata que diverge y su resolución solo si es `project`; la ausencia se distingue de la incoherencia. **D-4** con un paquete `prepared`, la ruta nombra la acción natural (despacharlo) y `--replace-packet` queda como rama condicional, sin cambiar `entry` ni la ruta de `dispatched`. **D-5** fuente única: se referencia, no se copia; sin documento nuevo ni segunda copia.

**Deuda detectada (consolidada en `debt.md`, cada entrada con condición de cierre).** **OP-3** el Step 1 de `cdad-epic` nombra `cdad_packet.py` sin ruta (el reviewer juzgó que **alcanza** por referencia al skill dueño): incluir la invocación o `<skill-dir>` explícitos. **OP-4** cobertura focal parcial de PD-2: `render`, `open-unit`, `validate-metric` y `prepare` no tienen aserción directa con raíz relativa (todos van por la misma rama unificada; riesgo real bajo, no cero): agregar las sondas o declarar por qué el subconjunto basta. **OP-5** fallback no determinista en `_divergent_legs` cuando falta la pata `CLI` (rama hoy inalcanzable): retirarlo o hacerlo determinista. **RD-a — agentes derivados viejos tras un despliegue:** la primera sesión de cada proyecto arranca con el orquestador derivado anterior; el `DRIFT` de la pata `project` lo anuncia, pero **la entrada ya ocurrió** antes del `prepare` que lo resuelve. *Cierre:* que la primera sesión después de un despliegue use el orquestador nuevo (que el despliegue republique los derivados de los proyectos registrados, o que el orquestador no se derive al proyecto). **RD-b — compactación del state:** leerlo completo cuesta 53 mil caracteres por costumbre y el costo lo pone su tamaño (~490 KB, mayormente historia). *Cierre:* que leer el state completo cueste un orden de magnitud menos sin perder la historia (archivada y referenciada); **candidata para el plan**. Se citan además la deuda de la spec §8 (D-1 despliegue —**cumplido** en esta feature—, D-2 hito «primera acción» en el medidor, D-3 adaptador CC) y la **preexistente F011** (D-6), ajena a la feature.

**Lecciones de proceso.** (1) **El texto que manda en un runtime no es siempre el texto común:** corregir las dos `SKILL.md` no llegó a OpenCode porque su entrada real es el prompt del agente derivado; medirlo lo destapó (AC-6 fallido → T2b). (2) **Después de un despliegue, la medición puede estar midiendo el producto viejo:** una corrida de OpenCode no midió T2b porque el agente derivado del proyecto era anterior (RD-a). (3) **Un «first» de más compite con la primera acción prescripta** (OP-2): la prosa vigilada por ventana también es superficie del contrato.

**Estado del epic.** `epic-005-real-operation` sigue en **`features-loop`**: **11/13** unidades cerradas (las filas 1..11). **005-011 queda `done`.** **Siguiente unidad en cola: `005-013-unit-contract`**, en el orden acordado **005-013 → 005-012**, **sin abrir** (`epic_features` con ambas `queued` y `depends_on: 005-011-common-entry`). El **despliegue** sigue siendo del dueño; quedan como pendientes del cierre del epic el **saneamiento antes de publicar** y la segunda mitad de la propuesta «entrada y transiciones»: la **entrada común** ya está entregada por esta feature y el **registro de transiciones** es 005-012.

---

## 2026-10-13 — Feature: 005-004-claude-code-roles (epic 005)

**Cerrada el 2026-10-13 (ciclo técnico completo; el paso b del recorrido queda BLOQUEADO hasta el despliegue del dueño).** Décima feature de epic-005 (tras 005-001, 005-005, 005-006, 005-008, 005-009, 005-010, 005-002, 005-003 y 005-007). Cierra la **fila 10** del plan del epic (`docs/epics/epic-005-real-operation/plan.md:43`): los **roles CDAD quedan activos en Claude Code para este proyecto** por el **mecanismo nativo** —`Agent` con `subagent_type: cdad-<rol>`, subagentes `cdad-*` instalados— y **un ciclo corto real despachado desde una sesión nueva de Claude Code, con la versión instalada al empezar, se recibe por el flujo CDAD** (I8 `runtime: claude-code` → rol nativo → `receive` → `reconcile`). **Sin infraestructura nueva:** se reusan paquete, I8, `receive`, `materialize`, `reconcile` y la vista compacta; el **adaptador Claude Code** (enfoque A), la **activación de proyecto CC**, el **registro automático de transiciones** y la **medición de contexto del lado CC** quedan **fuera** (incremento nombrado y deudas, spec §7/§8). Decisión registrada en **ADR-026**.

**Contrato y plan re-aprobados, con las dos enmiendas del orquestador Claude (2026-10-13).** `spec.md` sha256 `5e11f2ef…` y `plan.md` sha256 `953e4ba5…`; los aprobó el **orquestador OpenCode** bajo la HITL delegada del epic-005. Enmiendas: **(1)** el **alcance del focal de T4** se acota a lo que la cobertura existente no tenía (rol desconocido con fail-open, roles sin hooks y paridad del frontmatter de hooks con `CC_GUARDS`), referenciando lo ya cubierto por `tests/test_004_002_t5_runtime.py` y `tests/test_005_008_t1_nested_tests.py`; **(2)** el **coordinador del recorrido es una sesión nueva de Claude Code** (sin el contexto del orquestador Claude; éste la lanza, mide y revisa) y el gate se parte en **paso a** (versión instalada al empezar, pata CC corrida desde el artefacto del repo en el commit de cierre) y **paso b** (confirmación con el CLI instalado tras el despliegue del dueño, no gate).

**Producto (T1..T4 + focales; diff acotado a 6 archivos, `review.md` V6).**

- **T1 — la herramienta de despacho declarada es la real (`Agent`).** El derivado `agents/claude-code/cdad-orchestrator.md` declaraba `Task`; pasa a declarar `Agent`, declarado **una vez** en el generador (`scripts/cdad-generate.py`, `cc_tools`) y enunciado por el adaptador fuente; `tests/validate-consistency.sh` gana una aserción que falla si algún agente CC declara `Task`. El lado **OpenCode conserva** su nombre. (RED `34703b6` / GREEN `cc6e5a5`.)
- **T2 — el enunciado del instalador se corrige, no el instalador.** Se elimina la afirmación falsa del `strip` (en el adaptador y en el comentario del generador) y se enuncia el mecanismo real: el instalador **despliega los bytes staged sin transformarlos** (`cp -p`; `install.sh:388-396`) y la ausencia de la línea `model:` bajo `basic` la produce el **generador**. Además declara la **procedencia de modelo bajo `basic`** (modelo por llamada en el despacho crítico; exención **explícita** de la invariante reviewer≠implementer, por referencia a ADR-007 y `scripts/validate-subagents.sh`). (RED `0964694` / GREEN `96786de`.)
- **T3 — pata Claude Code aditiva del chequeo de versión.** `skills/cdad-cycle/scripts/cdad-version-check.py` lee el marcador de la raíz de instalación detrás de los agentes CC (registro de activación si existe; si no, el directorio global del runtime), **participa en el veredicto solo cuando una instalación CC es detectable**, nunca cruza una frontera de instalación ni lee el manifiesto de OpenCode, **no altera los cuatro veredictos ni el `rc`** existentes, y una marca faltante es `unknown` **con causa**. `references/project-start.md` §10 lo referencia. **Cierra la deuda D-3 de 005-007** en su parte de comprobación. (RED `4828c0c` / GREEN `b05c5c1`.)
- **T4 — mapa de hooks declarado una vez y decisiones del guard verificables sin sesión viva.** El mapa por rol vive en su dueño (adaptador fuente + `CC_GUARDS` del generador) y el consumidor `claude-code-delegation.md` lo **referencia** (se retiran los globs legacy `src/**`/`lib/**` como mecanismo vigente: el guard v2 clasifica con la política del proyecto, acota `Grep`/`Glob` y **falla cerrado** sin clasificador). El focal **ejecuta** el guard con cargas PreToolUse sintéticas sobre un proyecto fixture: rol desconocido → **fail-open**, roles sin hooks → sin barrera de ruta, y paridad del frontmatter de hooks con `CC_GUARDS`. **Declarado:** verifica las **decisiones del guard**, no que Claude Code honre `exit 2` ni que los hooks del frontmatter se apliquen a subagentes nativos (VERIFY conservados, PD-8). Sin hook `Bash`. (RED `0cdec77` / GREEN `65a0de9`.)

**Recorrido real T5 — paso a APROBADO; paso b BLOQUEADO** (`t5-acceptance.md`). Coordinador: **sesión nueva de Claude Code** con la skill `cdad-cycle` y los agentes `cdad-*` de la instalación global, `--project-root` explícito, HEAD `6afa238`. Once pasos: orientación con la **vista compacta**; veredicto de versión del CLI instalado (`9d89a4b8…`, COHERENT rc 0) y **con la pata CC** desde el artefacto del repo (COHERENT rc 0); registro **I8** con `runtime: claude-code`, `model_configured: sonnet`, `model_reported: null` **con causa** en `provenance`; despacho **nativo** con la herramienta **`Agent`**, `subagent_type: cdad-reviewer`, `model: sonnet`; señal durable del rol en el transcript sidechain (identidad `cdad-reviewer` **sin** fallback a un agente genérico); **recepción** con `receive` (parte `review`, 2223 bytes, sha256 `d5b5f1d0…`, extraída **byte a byte** del transcript) con `identity_validation`/`packet_validation: passed` y **`semantic_status: pending`** (`validate-receipt` → `VALID`); **re-entry** `reconcile` (`received`, `repeat_effect: false`, contrato `unchanged`); **transición del state** por el coordinador (**escritor único**), a mano. **Gate:** el orquestador Claude, con la HITL delegada por el dueño, **aprobó el paso a** y declaró el **paso b BLOQUEADO** hasta el despliegue. El oráculo del paquete **rechazó** el ítem (2) como error de contenido del rol (informó `PD-1..PD-13`; la spec define `PD-1..PD-11`), sin reintento y **sin presentarlo como verde**. **Medición declarada** (conteo propio del orquestador Claude sobre el transcript; no comparable con OpenCode porque no hay adaptador CC del medidor): 47 llamadas, primer `Agent` en la llamada 23, 105 mil caracteres de salida antes del despacho, 8,7 minutos y costo informado por el harness de 3,88 USD.

**Review formal (etapa 4) — 0 bloqueantes / 3 opcionales / 2 abstenciones** (`review.md` §4). Reviewer `glm-5.3-flash` (mofgw), **familia distinta** a la del implementer (`deepseek-v4.1-flash`), sesión independiente y solo lectura; alcance T1..T4 (T5 fuera). Verificaciones propias: focales **29 passed**; validador del repo **154 PASS / 2 FAIL** con los 2 FAIL **preexistentes y delta 0** probados en un árbol pre-feature; los 4 GREEN **sin tocar `tests/`**; focales **no relajados** (un solo commit RED por foco; diff RED→HEAD solo agregados); diff de producto acotado a **6 archivos**; barrido de `strip` sin afirmaciones ligadas al instalador; `make agents` **byte-idéntico** a una regeneración fresca y 0/12 archivos CC con `model:` bajo `basic`; regresiones re-corridas. Los **tres encargos del orquestador** quedaron: adjudicación del mapa de hooks **correcta** (el focal sujeta el drift en ambas direcciones), `git stash` sobre el árbol compartido **opcional de proceso** y observación de la pata CC **opcional de deuda**. Abstenciones: PD-6..PD-11/AC-6..AC-8 (fuera del alcance del paquete) y `exit 2` en modo no interactivo (conservado `unknown`).

**Suite de cierre (una vez, por quien cierra)** — `closure-suite.md`. Worktree fijado a `c8ab21f` con `make staging PROFILE=basic`: **915 passed, 2 failed, 4 skipped** (17 min). **(1)** una **regresión real de T4** (`test_005_009_t3_spawn_reconciliation.py::test_inv8_…[claude-code-delegation]`: el texto reformateado dejó la negación de INV-8 en otra línea y ese oráculo trabaja línea por línea; las regresiones declaradas de T4 no incluían ese módulo), **corregida en `5d6f667`** con un cambio de una línea de documentación, sin tocar el test; **(2)** un **error del lanzador** (staging con `PROFILE=basic` en vez del perfil por defecto), **no del producto**. **Verificación en `5d6f667`**: los 4 focales + los dos módulos → **55 passed**; **`make validate` 155 PASS / 1 FAIL** (F011 preexistente). El resto de la suite por **equivalencia** (`references/re-entry.md`, *Equivalence of a registered run*).

**Decisiones relevantes.** **D-1** el cuerpo es el mecanismo nativo (enfoque B): reusa paquete/I8/`receive`/`materialize`/`reconcile`; el **adaptador CC** queda incremento nombrado con sus deltas a verificar y **fallar cerrado**. **D-2** la herramienta de despacho real es `Agent` (corrección de texto y verificación, no de arquitectura; ADR-008 ya registra Claude Code como segundo runtime). **D-3** se corrige el enunciado del instalador, no el instalador; verificación en **raíz aislada** (`CDAD_INSTALL_ROOT`, nunca HOME). **D-4** la pata CC es **aditiva y declarada**; comparte el marcador de la raíz con las patas de OpenCode (deuda RD-3). **D-5** el mapa de hooks se declara en su dueño y se verifica **ejecutando el guard** sin sesión viva; el dato queda en dos superficies máster **test-cerradas** (deuda RD-1). **D-6** bajo `basic` no hay modelo por rol: se declara por despacho y la exención de la invariante es explícita y visible (nunca presentada como satisfecha). **D-7** el recorrido corre desde un directorio ya confiable con `--project-root`; la confianza de carpeta de este proyecto queda **reservada al dueño**.

**Bloqueo declarado (lo que NO se puede afirmar).** El **paso b de PD-6** requiere el **despliegue del dueño** → **BLOQUEO con responsable (dueño)**, no verde por proximidad. Los **cuatro cruces reservados** quedan declarados **BLOQUEO** y **no ejecutados**: confiar la carpeta de este proyecto, copias viejas/despliegue en HOME, emitir la activación de proyecto para CC, activar versiones en el repo real. **Cuatro desconocidos conservados `unknown` con causa** (PD-8): si Claude Code honra `exit 2` de un hook en modo no interactivo; si los hooks del frontmatter se aplican a los subagentes nativos; qué modelo hereda un subagente sin `model:`; y la medición de contexto por rol del lado CC (no hay adaptador CC del medidor). La **frontera de HOME** se cubrió con tres coberturas declaradas por separado: 107 archivos comparados **idénticos** (digest `9cfa2717…`, excluye `__pycache__`); marcador de versión y manifiesto de propiedad por **mtime anterior** al inicio; y un barrido por mtime que expone, además de dos archivos de sincronización del harness (ajenos a CDAD), un **`.pyc` de `__pycache__`** de la skill instalada (F-4: caché del intérprete, pero **escritura en HOME declarada**). El harness escribe los transcripts bajo `<home>/.claude/projects/` (de ahí sale la evidencia): no son escrituras del coordinador, pero se declaran. La confianza de carpeta está **ausente** antes y después.

**Fricciones declaradas — el recorrido NO es de intervención cero** (`t5-acceptance.md` §5): **F-1** el state de partida tenía un cambio sin commitear que devolvía el paquete del reviewer a `prepared` (el coordinador lo tomó como preparación del lanzador y no lo revirtió); **F-2** buzón, copia byte a byte y descriptor `staged-file` **a mano**; **F-3** la pata CC desde el checkout necesita `--install-root`; **F-4** el `.pyc` en la skill instalada; **F-5** PD-10 nombra `role-report` pero para el reviewer la tabla cerrada admite `review`; **F-6** la transición del state, a mano (no hay CLI que la registre); **F-7** el paquete viaja **tipeado en el prompt de `Agent`** y pierde el salto de línea final.

**Deuda (consolidada en `debt.md`, con condición de cierre).** **RD-1** el mapa de hooks en dos superficies máster (tensión con PD-9, drift test-cerrado; cerrar con enmienda de contrato). **RD-2** `git stash` sobre el árbol compartido dos veces, prohibido por el plan §7, sin efecto material (cerrar exigiendo worktree/nunca-stash; el GREEN de T4 ya usó el patrón correcto). **RD-3** la pata CC comparte el marcador de la raíz y no detecta agentes CC con otra versión dentro de una misma raíz (cerrar con el manifiesto de propiedad o el paso b). **RD-4** la rama del registro de activación de la pata CC no la atrapa ningún focal congelado. **RD-5** el barrido de enunciados de T2 no cubre `scripts/`. **RD-6** el adaptador dice «references this map» cuando la emisión es directa desde `CC_GUARDS`. **Fricciones F-3/F-5/F-7** de T5 y la **deuda de proceso de `closure-suite.md`** (las regresiones de una tarea que edita un reference deben incluir los oráculos de texto que lo cubren; el procedimiento de la suite de cierre debe fijar el perfil de staging). Se citan además la deuda de la spec §8 D-1..D-7 (D-2 → unidad 005-012) y la **preexistente F011** (D-6), con delta 0 probado.

**Lecciones de proceso.** (1) La suite de cierre ve lo que las regresiones declaradas no incluían (la regresión real de T4 la destapó la suite, no las regresiones de T4). (2) El `git stash` sobre el árbol compartido reincidió: es deuda de proceso, no de producto. (3) Cuando el transporte del paquete es el prompt tipeado, su integridad depende del coordinador y la recepción no es de intervención cero (F-7/F-2, deuda D-10 → 005-012).

**Estado del epic.** `epic-005-real-operation` sigue en **`features-loop`**: **10/13** unidades cerradas (las filas 1..10). Restan `005-011-common-entry`, `005-013-unit-contract` y `005-012-transition-registration` (las dos últimas `depends_on: 005-011`), **en cola y sin abrir**. Orden de ejecución acordado: **005-011 → 005-013 → 005-012**. El **despliegue** (paso b, copias/despliegue en HOME, activar versiones en el repo real) sigue siendo del dueño.

---

## 2026-10-13 — Feature: 005-007-progressive-planning (epic 005)

**Cerrada el 2026-10-13 (ciclo técnico completo; la aceptación de uso con la versión desplegada queda en BLOQUEO declarado, del dueño).** Novena feature de epic-005 (tras 005-001, 005-005, 005-006, 005-008, 005-009, 005-010, 005-002 y 005-003). Transforma un objetivo amplio (una fila del plan del epic) en **el próximo trabajo ejecutable con contexto suficiente**, sin inflar el contexto ni fragmentar el avance: **planificación progresiva** con detalle solo de la próxima tanda, **tamaño de unidad por costo total**, **plantillas** que acompañan (spec desde el recorrido de uso; aceptación = comportamiento) y un **vínculo reintentos↔unidad**. Tres deltas del dueño entran como alcance: (1) **abrir la unidad siguiente por el CLI** sin editar el state a mano; (2) **materializar el informe del architect** por el camino legítimo; (3) que el **medidor** reconozca como despacho la interfaz común de delegación.

**Producto (documental + código acotado).**

- **Regla de detalle progresivo** con hogar canónico único `skills/cdad-cycle/references/stage-2-specification.md` (subsección «Progressive detail»): para TODAS las unidades, objetivo y dependencias completos; el detalle (contrato/firmas/pruebas) solo de la tanda próxima; marcador por tarea **`detail`** con conjunto cerrado `"next"` (default) / `"planned"`; una tarea `"planned"` declara `objective`, `depends_on`, `uncertainty`, `owner`, `resolves_when` y **no** declara plan de validación por tarea. El **formato** del campo se declara una sola vez en `planning-contract-draft.md` §4.1 (por referencia); el consumidor `reviewer-plan-review.md` lo consume por referencia. (T1, `7ff19c1`.)
- **Reconciliación del validador** `skills/cdad-cycle/scripts/cdad_packet.py` (`_check_plan_validation_plan`): trata la tarea `"planned"` por sus campos propios y exige el plan de validación solo a `"next"`/sin marcador, sin debilitar el fail-closed ni los checks mecánicos; un `detail` fuera del conjunto cierra. (T2, `09567cd`.)
- **`open-unit`** (subcomando nuevo de `cdad_packet.py`): abre la primera `queued` (o `--feature <ID>`) con escritura atómica y bajo el mismo lock; escribe `active_feature`, `in-progress`+`opened_at` y `current_stage`; reusa `_bootstrap_v2_execution`; la ruta `next-unit` de `status` la nombra; `project-start.md` §6 la documenta por referencia. (T3, `54eeed6`.)
- **Materialización legítima del informe del architect** `skills/cdad-cycle/scripts/cdad_result.py` + `assets/artifact-policy.json`: la tabla cerrada admite el kind `role-report` de la interfaz (y el del informe del architect), conservando la clausura del eje rol y el binding de autorización; el informe de discovery se materializa vía `receive`+`materialize` con sha idéntico y sin `cp`. (T4, `512d913`.)
- **Detección de despacho por el medidor** `skills/cdad-cycle/scripts/cdad_context_meter.py` + `references/context-meter.md`: reconoce como despacho una llamada `shell` que invoca **realmente** `cdad_delegate.py` (misma clase de hecho material que la regla de `resume`), excluye ayuda y meras menciones, y declara el método. (T5, `8ac41d6`.)
- **Plantillas**: `assets/spec-template/spec.md` abre por el recorrido de uso y su aceptación es comportamiento (sin «Line coverage ≥ X%»); `assets/feature-plan-template.md` (nuevo) con ficha + bloque `plan-tasks` como consumidor del formato. (T6, `594da73`.)
- **Tamaño de unidad por costo total** (`stage-2-specification.md`, «Task size»: cuatro condiciones cualitativas, sin números) y **vínculo reintentos↔unidad** (`re-entry.md`, fuente única: un reintento sin información nueva dispara replanteo de la unidad; el número de intentos es señal, no criterio). (T7, `a59101d`.)

**Aceptación y gates (evidencia verificada por el orquestador).**

- **RED→GREEN por unidad** (T1..T7) con commit `test:` y `feat:` por unidad y regresión proporcional; **7 oráculos, 37 passed** al cerrar T7 (re-corrido por el reviewer: 37 passed in 22.11s). (T8, `acceptance.md` §1.)
- **Gate T8** declarado **BLOQUEO PARCIAL**: lo verificable en el repo está verde; la medición con la **versión desplegada** es del dueño (ver Bloqueo).
- **Suite completa** corrida una vez en worktree fijado a `a5cd0c8`: **4 failed, 871 passed, 9 skipped, 6 errors** — **IDÉNTICOS** al commit base `99e2f2e` (familia F011/instalados, preexistentes, no regresiones). `make validate` **141 PASS / 2 FAIL** (F011 preexistente).
- **Review formal (etapa 4):** **2 blocking / 4 optional / 2 abstenciones**, reviewer de familia distinta (`glm-5.3-flash`) a la del implementer (`deepseek-v4.1-flash`); verificó los focales (37 passed) y la igualdad base↔HEAD de los fallos de la suite.
- **Bloqueantes del review-fix:** **B1** (la tarea `planned` sin `depends_on` pasaba el validador) y **B2** (falso negativo del medidor ante invocaciones envueltas por prefijos `time`/`env`/`nohup`/…) **CORREGIDOS YA** (commits `282c70a` y `a86278e`; 24 passed + el oráculo de review-fix 2 passed). Los **4 optional y las 2 abstenciones → a deuda** (`debt.md` D-2..D-8 y las O*).
- **Incidente declarado del RED de review-fix:** el primer despacho (intento 1) no volvió dentro de la cota (1800s) — **sin entrega y sin efectos en el árbol**; se reintentó (test-writer en sesión aislada, commit `2cd13a6`). (Estado: `reviewfix-red-incident`.)
- **Tres defectos de oráculo** detectados por el gate del orquestador (no de la implementación): fixture de T2 que no omitía el campo; helper de T5 que recibía el documento en vez de la sesión; y la bandera `--delegation-dispatch` que el oráculo fija y la spec no nombra literalmente. El implementer **no commiteó un GREEN no validado**; se resolvió con testfix + fix-loop (par RED/GREEN verificado en worktree fijado al HEAD sin la implementación).

**Bloqueo declarado (lo que NO se puede afirmar).** La **medición like-for-like con la versión desplegada en una sesión nueva** (PD-11/AC-7) requiere **desplegar** (acción reservada al dueño) → **BLOQUEO declarado**, no verde por proximidad. En la traza real de esta sesión el medidor reportó `first_dispatch: absent` **con causa**, pero el despacho **existió** (ledger `dispatches/delegate-opencode-2ac2addcb404.json`) envuelto en un prefijo → **falso negativo** (deuda D-2). La confirmación del consumidor (usar la mejora en el arranque de la próxima unidad) también depende del despliegue.

**Deuda declarada (con condición de cierre) — `debt.md` D-1..D-8.** D-1 medición con la versión desplegada (BLOQUEO, del dueño); D-2 detección de despacho con prefijos de envoltura; D-3 el cierre de unidad sigue siendo manual (simetría de `open-unit`); D-4 un draft del architect llega como UNA parte (`role-report`), no como `spec.md`+`plan.md`; D-5 refuerzo por ledger; D-6 formato como asset `plan-tasks.schema.json`; D-7 VERIFY 6/7 heredados; D-8 los tres defectos de oráculo. **Preexistente, no de esta feature:** `make validate` 141/2 (F011) y la suite 871/9/4+6 idéntica al base.

**Contradicción de contrato declarada (anotada para el cierre del epic).** PD-1 («toda tarea declara siempre objective y depends_on») vs PD-2/INV-5 («sin marcador idéntico a hoy»): el review-fix de B1 se acotó al camino `planned` **sin cambiar el contrato aprobado**; queda como observación de redacción de PD-1 para el cierre del epic.

**Commits del ciclo (rango `99e2f2e..92ddd06`).** Etapa 2: `e1b792a` (spec+plan), `9116675` (revisión entre tramos). T1 `16a89ad`/`7ff19c1`; T2 `07abeb2`/`09567cd` (testfix `7d683c9`); T3 `47cd7cc`/`54eeed6`; T4 `852d3be`/`512d913`; T5 `b3044b1`/`8ac41d6` (testfix `c8e766d`); T6 `95516ef`/`594da73`; T7 `4462a9a`/`a59101d`; T8 `c328180`; review `98b3b6a`; review-fix RED `2cd13a6` (incidente `2e3d33e`), GREEN B2 `a86278e`, testfix B1 `e3375e4`, B1 fix `282c70a`, registro `92ddd06`. Contrato: `spec.md` sha256 `54877103…`; `plan.md` `1f636260…`.

**Próxima feature en la cola:** `005-004-claude-code-roles` (epic-005); el epic-005 sigue en `features-loop` (9/10 features cerradas). La **medición desplegada** (D-1) y el **despliegue** siguen siendo del dueño.

## 2026-10-12 — Feature: 005-003-orientation-reduction (epic 005)

**Cerrada el 2026-10-12 (ciclo técnico completo).** Octava feature de epic-005 (tras 005-001,
005-005, 005-006, 005-008, 005-009, 005-010 y 005-002). Entrega **orientación acotada al primer
despacho legítimo**: el orquestador llega a la próxima unidad con **contexto chico** y **sin
reconstruir preventivamente** ni la historia del proyecto ni la implementación del CLI,
conservando autoridad, contratos, evidencia y capacidad de orquestar. La mejora se apoya en
**cuatro piezas generadas por código desde fuentes existentes** (vista compacta; selección
explícita de entrada; interfaz operativa con ejemplos que se ejecutan; disposición de
versión/medidor + resumen del conjunto) **más** dos elementos que la **fila 8 enmendada** del
plan del epic asignó a esta feature (contrato aplicable del encargo; cierre de D11 y R4 dentro de
la feature).

**Estado del gate de aceptación: PARCIAL, con bloqueo declarado.** La parte de unidad está
satisfecha y verificada; la **aceptación de uso real** (A1/A2/A6 y la observación de A8/A9)
**requiere desplegar la versión nueva**, acción reservada al dueño y prohibida en el tramo →
**BLOQUEO declarado** (`acceptance.md` §7), **no** fallo ni éxito. No se simula ni se declara
satisfecha por proximidad.

**Producto (5 archivos nuevos/modificados + 5 de tests).**

- `skills/cdad-cycle/scripts/cdad_packet.py` — subcomando **read-only** `status`
  (`compact-view-v1`): proyección determinista del estado operativo; **no** emite `stage_history`;
  límite normativo **16.384 B con fallo cerrado** (sin proyección parcial); `entry` como mapa
  explícito; diagnóstico de la asimetría de raíz relativa en la salida. (T1, +298/−2; T6, +159.)
- `skills/cdad-cycle/references/orientation.md` — referencia operativa corta (patrón de captura
  del `rc` sin enmascarar; operaciones frecuentes con efectos; cita del asset de ejemplos).
  (T1, nuevo, 79 líneas; T2, +75/−9.)
- `skills/cdad-cycle/assets/orientation-examples.json` — asset canónico de **ejemplos
  ejecutables** (`dispatch-record`, `dispatch-record-invalid`, `continuity-update`, `status-view`).
  (T2, nuevo, 75 líneas.)
- `skills/cdad-cycle/references/project-start.md` — §11: el procedimiento de arranque/reentrada
  **consulta primero la vista `status`** y amplía solo ante necesidad concreta, **por referencia**
  (sin copiar la estructura de los dueños). (T2, +19.)
- `skills/cdad-cycle/scripts/cdad_context_meter.py` — bloque aditivo de **resumen del conjunto**
  (`set-summary-v1`) y regla del documento multiplexado; el registro neutral por sesión queda
  **byte-congelado** sin la bandera. (T3, +227/−2.)
- `skills/cdad-cycle/references/context-meter.md` — regla R4 (total ≤ N × límite por sesión;
  límite normativo **por documento de sesión**) y párrafo «la base real **nunca** se escribe».
  (T3, +44/−2.)
- `skills/cdad-cycle/references/capabilities.md` — inventario de capacidades efectivas
  (observada/documentada/no disponible/desconocida) + fallback portable.
  (T4, nuevo, 114 líneas.)
- T6 además: `assets/packet-request.schema.json` (propiedad opcional declarada),
  `packets/common.md` (declaración única de la política de suite),
  `packets/roles/implementer.md` y `packets/substages/implementer-green.md` (corrección de la
  contradicción) y `scripts/cdad_result.py`.
- Tests: `tests/test_005_003_t1_compact_view.py` (11), `…t2_examples_execute.py` (10),
  `…t3_set_summary.py` (9), `…t4_capabilities_inventory.py` (6), `…t6_packet_contract.py` (7);
  **corrección** de D11-3 en `tests/test_005_002_t4_acceptance.py`.

**Sin cambios:** `install.sh`, `agents/`, `sources/`, `build/` (no tocados; `review.md` §1). No se
creó dashboard, scheduler, fuente de estado nueva ni otro bootstrap (INV-3/INV-7).

**Decisiones relevantes (decisión + contexto + razones + trade-offs):**

- **D-1 — Vista compacta = proyección read-only por código; NO migrar el formato del estado.**
  Contexto: el `stage_history` es **304.075 B = 94,8 %** del estado (**320.880 B**; línea base).
  Razón: el coste lo paga el agente que lee el estado a contexto, no el CLI; una proyección lo
  resuelve sin tocar todos los consumidores (`prepare`, `validate-state`, continuidad) ni mover
  bytes fuera del pin del checkpoint. Trade-off: el historial se consulta **selectivamente** por
  referencia; el estado sigue grande en disco.
- **D-2 — Selección de entrada = mapa explícito, no inferencia por `current_stage` ni por
  «inicializar».** Contexto real: hoy `current_stage=discovery` **y** `active_packet.status=prepared`;
  una inferencia ingenua perdería un paquete preparado. Razón: la selección es el producto central;
  se apoya en campos/directorios existentes, **sin campo nuevo** (INV-2). Trade-off: ver deuda **F2**
  (el calificador «estado distinto de `completed`» **no** es implementable con las fuentes declaradas;
  la implementación eligió la aproximación conservadora y se propone al dueño).
- **D-3 — Ejemplos EJECUTABLES localizados por asset canónico, nunca por prosa de Markdown.**
  Razón: la utilidad no se verifica buscando frases. Trade-off: exige un asset adicional mantenido
  por contrato, y una enmienda de oráculo firmada en T2 (el `UPDATE` de continuidad exige además
  `packet_id`/`attempt` de idempotencia).
- **D-4 — Ausencia ≠ incoherencia en el verdicto de versión; «medidor no instalado» = ausencia.**
  Contexto: el medidor de 005-002 **no** está en ninguna instalación; el CLI del repo da `UNKNOWN`.
  Razón: no convertir una ausencia en un `DRIFT` falso. Trade-off: la coincidencia de archivos **no**
  demuestra lo cargado por una sesión abierta (límite declarado).
- **D-5 — El encargo de tarea trae su contrato aplicable, derivado del bloque canónico del plan.**
  `--plan-task <ID>` aditivo + `plan_task` opcional; `## Task validation plan` con valores **iguales**
  a los del bloque `plan-tasks` (provenance); `## Applicable contract` por referencia; **sin**
  `plan_task` el paquete se emite **byte-idéntico**. Razón: no obligar a releer la spec entera.
  Trade-off: **F3** — cambiar un asset de instrucción invalida los paquetes publicados antes del
  cambio (consecuencia inherente al contrato de paquete, declarable).
- **D-6 — La suite completa se declara una sola vez y la corre quien cierra.** Vive en
  `packets/common.md`; los assets de rol/subetapa **referencian** (no copian); se corrigen los dos
  que afirmaban lo contrario. Trade-off: la frase persiste en `references/` (nota F6).

**Aceptación y gates (evidencia).**

- **RED/GREEN por tarea** (focales del repo): T1 11 failed → **11 passed** (regresión del área 131
  passed); T2 10 failed → **10 passed** (testfix firmado entre medio; regresión 005-006 15 passed);
  T3 5 failed/4 passed → **9 passed**; T4 6 failed → **6 passed**; T6 6 failed (+1 ya satisfecho) →
  **7 passed**. Total focales de la feature: **43 passed** (corrida propia del reviewer).
- **Gate de aceptación (INV-8):** **D11** cerrado en T3 en sus cuatro partes — (1) no-escritura
  sobre **base temporal controlada** (`test_d11_1_*`), (2) **concurrencia** con otro escritor activo
  (`test_d11_2_*`), (3) la aserción de `(tamaño, mtime)` de la base **viva** se retiró
  (`tests/test_005_002_t4_acceptance.py`, commit `8b5673d`), (4) la regla «la base real nunca se
  escribe» está declarada. **R4** cerrado: `context-meter.md` declara los **dos elementos**.
- **Uso real observado (parcial, sin desplegar):** la vista `status` sobre el proyecto real emitió
  **1.679 B** (límite 16.384 B), con exactamente las claves declaradas y **sin** `stage_history`;
  `entry=continuity-reconcile`; `version=UNKNOWN` **con causa** (ausencia); estado intacto.
  Contraste: la lectura del estado completo en S-BOOT-04 fue **215.292 caracteres** → dos órdenes de
  magnitud.
- **Observación del proxy de reorientación de rol (A8, tramo completo, NO garantía):** 12 sesiones
  de rol (6 implementer / 6 test-writer); documento de la corrida 96.552 B. En toda sesión de rol
  `previous_*` y `time_to_first_*` salen `unknown` con causa. **11 de 12** sesiones de rol
  commitearon su producto; la excepción (GREEN de T2, primer intento) **bloqueó legítimamente** por
  un oráculo mutuamente insatisfacible, **paró sin tocar tests ni commitear**, y se resolvió con un
  testfix firmado + re-despacho que commiteó.
- **Review formal (etapa 4):** **0 blocking / 6 optional / 7 abstenciones**, reviewer de **familia
  distinta** a la del implementer. Sondas propias: con estado de **12,1 MB** la proyección es
  **byte-idéntica** (el límite **no crece** con el historial); el borde exacto del límite falla
  cerrado sin proyección parcial; el registro neutral del medidor es **byte-idéntico** sin
  `--set-summary`; el resumen del conjunto deja lo no observado como `unknown`/`null` con causa;
  `--replace-packet` con tarea declarada conserva y **re-resuelve** (sonda, sin oráculo de test).
- **Suite completa:** **NO corrida todavía** — se corre **una sola vez al cierre** (la corre quien
  cierra, en un worktree fijado al commit de cierre). `make validate` no se reporta para esta
  feature.

**Deuda priorizada (disposición real).** De la review formal: **F1** (el plan declaraba un focal
inexistente) → **CORREGIDO** (plan alineado a la spec, con nota de reconciliación; el plan cambió de
sha y el state re-registró su pin). **F4** (identificador crudo de sesión en `acceptance.md`) →
**CORREGIDO** (referencia hasheada). **F2** (la selección no aplica el calificador de «trabajo
pendiente» → `entry` falso en reposo con directorios de paquete históricos) → **A DEUDA + PROPUESTO
al dueño** (dos opciones: reconciliar §2.2 declarando la regla implementada, o abrir una fuente de
estado por paquete). **F3** (cambiar un asset de instrucción invalida paquetes publicados antes del
cambio) → **A DEUDA** con condición de cierre (declarar la consecuencia y el camino legítimo en un
reference). **F4-bis** (la cobertura del oráculo de INV-6 escanea solo `capabilities.md`) → **A
DEUDA**. **F5/F6** (notas FYI: verdicto con el `cdad-version-check.py` hermano del CLI; la frase
«the complete suite is the closure gate» persiste en `references/`) → **A DEUDA** (sin defecto
material). **F7** (`--replace-packet` con `plan_task` sin oráculo de test) → **A DEUDA**.

**Bloqueo declarado (lo que NO se puede afirmar):** A1, A2, A6 y la observación de A9 exigen **una
sesión real nueva con la versión nueva cargada** → **pendiente del despliegue** (reservado al dueño).
Las bandas de A1/A7/A9 y el proxy de A8 son **orientación derivada** de la línea base medida, **no**
medidas y **no** umbrales que acepten o rechacen por sí solos. **No** se afirma «sin aumento» de
lecturas de rol.

**Próxima feature en la cola:** `005-007-progressive-planning` (epic-005), luego `005-004-claude-code-roles`;
el epic-005 sigue en `features-loop` (8/10 features cerradas).

## 2026-10-11 — Feature: 005-002-session-context-meter (epic 005)

**Cerrada el 2026-10-11 (ciclo técnico completo).** Séptima feature de epic-005 (tras 005-001,
005-005, 005-006, 005-008, 005-009 y 005-010). Entrega un **formato de medición neutral respecto
del runtime y opcional para la metodología** —distingue **observado / estimado / desconocido**— y
su **primer adaptador**: un lector de **solo lectura** de las sesiones de OpenCode que informa, por
sesión y por rol, tokens, lecturas, llamadas de herramienta y el momento del primer `resume`. **No
es** un motor de evaluación de sesiones, ni un dashboard, ni un scheduler (INV-8/INV-10). El delta
del dueño (2026-10-11) amplió el resultado con **orientación y resultado**: además del volumen de
tokens, expone dos hitos separados (**primer `resume`** y **primer despacho de rol**), las medidas
de orientación y **tres magnitudes** (contexto cargado por paso / procesamiento acumulado / costo),
vinculadas por un **informe de aplicación** referenciado que **no aprueba** nada.

**Producto (nuevo: 4 archivos + 4 de tests).**

- `skills/cdad-cycle/scripts/cdad_context_meter.py` — adaptador canónico: lector SQLite `?mode=ro`,
  detección de esquema por **columnas/tabla requeridas** (la fuente no tiene `schema_version`),
  **fallo cerrado** con diagnóstico que **nombra el faltante y sin números**, registro neutral por
  stdout, hitos separados, corte con borde fijado, medidas de orientación, tres magnitudes,
  anotación de aplicación referenciada, familias sin doble conteo y privacidad.
- `scripts/cdad_context_meter.py` — **wrapper fino** (`runpy.run_path`), convención del repo.
- `skills/cdad-cycle/assets/context-meter.schema.json` — contrato neutral `context-meter-v1`
  (draft 2020-12): cubos y regla de asignación, claves requeridas y obligatoriedades.
- `skills/cdad-cycle/references/context-meter.md` — procedimiento, semántica de cubos, anotación de
  aplicación, privacidad y **límite normativo de 16384 bytes** por documento de sesión; **no
  enganchado en ningún gate** (medición opcional, PD-13/INV-5).
- `tests/test_005_002_t1_neutral_record.py` … `t4_acceptance.py` — 4 archivos (RED/GREEN por tarea,
  fixtures sintéticos).

**Sin cambios:** los gates, el state, el esquema I8, el CLI de continuidad, el generador,
`install.sh` (el directorio de la skill viaja con `install_skills()`) y `docs/cdad-policy.json`.

**Decisiones relevantes (D1–D12, aprobadas tal como se proponen; decisión + contexto + razones +
trade-offs):**

- **D1 — El registro neutral vive en un schema asset + un reference; no se engancha en gates.** El
  registro es el **contrato**; el adaptador **solo traduce** y es el único que conoce los nombres de
  tablas/columnas del runtime (neutralidad, R6). Razón: la medición es **opcional** (plan fila 7); el
  ciclo sigue aunque el entorno no exponga tokens. Trade-off: el contrato neutral y el adaptador
  evolucionan por separado.
- **D2 — Adaptador canónico `skills/cdad-cycle/scripts/` + wrapper fino `scripts/` (`runpy`).** Razón:
  convención verificada del repo; `install_skills()` despliega el directorio completo sin cambio de
  instalador. Trade-off: dos rutas a mantener coherentes (el wrapper solo resuelve y ejecuta el
  canónico).
- **D3 — Fallo cerrado por columnas/tabla requeridas (no hay marcador de versión).** Contexto: la
  deriva de esquema **ya ocurrió** y un lector que asuma una forma fija se rompe en silencio. Razón:
  el esquema del store **no es contrato público**. Trade-off: se nombra el esquema/columna faltante
  en vez de adaptarse a variantes.
- **D4 — Corte explícito con el borde fijado.** La ventana es el **primer tramo contiguo** cortado en
  la primera brecha > `--idle-threshold` (default `60` min); el «último paso» es el mensaje
  `assistant` que **cierra** el tramo (sin llamada de herramienta propia); las métricas son **por
  tramo, sin promediar**. Razón: la muestra 1 fue continuada (~66,4 h) y la elección del borde
  **cambia el número** (12,55 vs 12,40 min); el borde alternativo se declara **NO usado**.
- **D5 — Detección de hitos.** `resume` = `shell` que invoca el subcomando `resume` del CLI de
  continuidad, **excluyendo** ayuda (`--help`/`-h`); `dispatch` = primer evento de despacho de rol
  observable (herramienta que abre sesión worker, p. ej. `subagent`); ausente → `unknown`, nunca
  inventado. Un despacho **no** prueba utilidad ni resultado aceptado (INV-9).
- **D6 — Tres magnitudes con unidad/procedencia.** Contexto cargado por paso = **proxy declarado**
  (`input + cache.read + cache.write`, marcado `estimated`; **no** la ventana real); procesamiento
  acumulado (suma de pasos, `observed`); costo (`observed` o `unknown`).
- **D7 — Desconocido ≠ cero.** Un valor nulo/ausente/no reportado (p. ej. `cache_write`, que el
  proveedor no reporta) es `unknown` con causa, **nunca** `0` ni «gratuito»; el input reportado **no**
  se equipara con consumo facturado ni con capacidad máxima (extiende `cdad_continuity.py:29-31`).
- **D8 — Informe de aplicación = anotación referenciada.** Forma fijada `{ ref (referencia durable,
  no copia), limit ∈ {accepted, blocked, pending, unknown} desde hechos observables, basis }`; el
  lector **nunca** aprueba; declara sesiones incluidas y relaciones; sin doble conteo
  coordinador+workers; enlaces no verificables `unknown`.
- **D9 — Privacidad.** Omitir/hashear rutas e identificadores; nunca prompts crudos ni salidas de
  herramientas; resolver ids reales en registros locales y **no** copiarlos a contratos publicables
  (sin rutas del host, ruta del store, proveedor, modelo ni identificadores de sesión).
- **D10 — Salida:** `?mode=ro`, acotada por sesión/ventana, **solo stdlib**, JSON único, determinista
  (byte-idéntica); nunca checkpoint-ea el store.
- **D11 — Superficie de invocación mínima.** `--store`/`--session`/`--limit`/`--idle-threshold`/
  `--json`; JSON por stdout; `rc != 0` con diagnóstico por stderr en fallo cerrado; sin store ni
  variable de entorno, el diagnóstico **nombra el insumo faltante**; ninguna ruta hardcodeada.
- **D12 — Claves requeridas del registro neutral** (`milestones`/`measures`/`buckets`) con
  obligatoriedades y **regla de cubos** (una métrica en **exactamente uno** de
  `observed`/`estimated`/`unknown`).

**Aceptación y gates (evidencia verificada por el orquestador).**

- **RED/GREEN por tarea:** T1 RED **7 failed / 0 passed** (todas AssertionError del contrato) → GREEN
  focal **7 passed** + regresiones de los módulos tocados **10 passed**. T2 RED **5 failed / 0
  passed** → GREEN focales T2+T1 **12 passed** (registro validado ad-hoc contra el asset con
  jsonschema, 2 fixtures). T3 RED **5 failed / 2 passed** (los 2 pre-satisfechos por el GREEN de T2,
  declarado por el rol y confirmado por el reviewer) → GREEN tres focales **19 passed**. T4 RED **3
  passed / 2 skipped** (la integración real y S-BOOT-04 omitidas por defecto, con diagnóstico de
  habilitación) → GREEN cuatro focales **22 passed / 2 skipped**.
- **Gate de integración (real, no unitario):** reproducción de las **dos muestras sobre la base real
  en solo lectura** (store + ids por variables de entorno) **1 passed**; **S-BOOT-04** **1 passed**;
  el store queda intacto (aserciones de tamaño/mtime del propio test).
- **Mapeo test↔postcondición:** auditado por una sesión **distinta** de la que escribió los tests
  (el reviewer): sin PD sin test salvo PD-14 (documental, por contrato), sin tests huérfanos, sin
  mocks sobre plumbing ni aserciones sobre nombres internos.
- **Review formal (etapa 4):** **0 blocking · 10 optional · 0 abstenciones**, reviewer de **familia
  distinta** a la del implementer; trajo el diff completo (13 commits, 9 archivos, +5774/−6),
  verificó el pin del contrato y corrió los focales (**22 passed / 2 skipped**). Los 10 hallazgos no
  rompen el camino feliz → `debt.md` con condición de cierre verificable.
- **Suite completa de cierre:** worktree **fijado a `b1a8add`** (último commit que toca producto o
  tests; los posteriores son docs-only) → `make staging` OK (12 + 12 agentes); **787 passed /
  4 skipped, exit 0, 939,85 s**. `make validate`: **142 PASS / 1 FAIL** (F011, drift de las copias
  instaladas en HOME; ver deuda).

**Defecto detectado durante el ciclo (gate de integración).** El gate de integración encontró que los
tests de T2/T4 pineaban `total_output` del tramo en **51.243**, que es el **`max_output`** (lo único
que la spec pinea). El orquestador verificó con sonda propia read-only que el tramo real tiene total
**317.170** y máximo **51.243**; la corrección volvió al test-writer (`49d27ad`) y el fixture pasó a
ser fiel (**100 de 101** llamadas con salida; la #1 vacía es métricamente equivalente). **No se
relajó ningún gate ni se tocó la spec aprobada.** Es la misma lección de 005-010: lo que ningún
fixture ve lo ve la corrida real.

**Incidente de orquestador (transporte).** El descriptor del review se armó con el `artifact_kind`
equivocado (`reviewer-report` en lugar de `review`); `receive` lo aceptó y `materialize` lo rechazó.
Se conservó copia del recibo/bundle inválidos en `.cdad/local/incident-review-kind/`, se re-recibió
el **mismo** texto final del rol (digest verificado **idéntico**) con el kind correcto y se
materializó. **Sin cambio en los bytes del rol.**

**Commits** (rango `7be52d4..HEAD`): T1 RED `dc6b454`, T1 GREEN `eac25ac`; T2 RED `c192c2d`, T2 GREEN
`b153cb3`; T3 RED `9cc1c40`, T3 GREEN `fd58199`; T4 RED `2884f67`; corrección de tests `49d27ad`;
PD-14 en el reference `1dc4e9c`; cierre `c50d8f3`; review `b1a8add` (más los commits de registro del
orquestador). Contrato: `spec.md` sha256 `a70f6d50…`; `plan.md` `d373fc4f…`.

**Deuda detectada (priorizada en `debt.md`).** Los 10 hallazgos OPTIONAL de la review, con condición
de cierre verificable. **D1** (producto, el primero): el `time_relative: 0.0` **fabricado** cuando el
tiempo del hito no es observable (viola el invariante «desconocido ≠ cero» en un caso de borde
válido; cierre: emitir `unknown` con causa + test). Luego D2 (el límite de 16384 bytes no está
**garantizado** por la implementación más allá de las muestras), D3 (`len(input_per_step) == 102`
sobre la base real: oráculo más estricto que el contrato), D4 (el detector de despacho reconoce solo
`subagent`), D5 (`--session` parcialmente casado se mide como subconjunto silencioso), y D6–D10
(proceso/documentación). **Deuda declarada por el contrato:** la sesión de cierre de 005-001 (V6/
PD-14) queda **`unknown` con causa** (ninguna candidata de la ventana cumple el criterio de 13
sesiones hijas; el criterio reproducible queda documentado en el reference); **V3/V11** (ruta exacta
del CLI; campo de ruta de `read` por versión) y **V4** (`resume_attempts`/`time_idle`/`idle_outcome` →
`unknown` con causa) siguen abiertos o declarados. **Sin CI:** el gate es la suite local en el
worktree fijado. **Sin despliegue y sin push:** la activación de la versión en HOME (que resuelve
F011 y habilita el medidor desde la instalación) queda reservada al dueño (el plan del epic la sitúa
entre ciclos).

**Lecciones de proceso.**

1. **El gate de integración ve lo que el fixture no.** El único defecto de producto del ciclo
   (pinneación de `total_output` = `max_output`) lo destapó la corrida sobre la base real; la
   corrección volvió al test-writer sin relajar ningún gate ni tocar la spec.
2. **El `artifact_kind` de un descriptor es parte del contrato de transporte.** `receive` acepta lo
   que `materialize` rechaza: el kind equivocado no pierde bytes (digest idéntico) pero exige
   re-recepción; se conservó la evidencia del incidente en el registro local.
3. **Un rol no cierra su unidad con la suite en segundo plano.** En el GREEN de T2 el implementer
   dejó la suite completa corriendo y terminó su turno; el orquestador mató el proceso huérfano y
   corrió él mismo la suite de cierre en el worktree fijado (patrón ya visto en
   005-006/005-008/005-009/005-010).

**Next feature in queue:** `005-003` (reducción de orientación), que **consume este instrumento** (su
entrada de discovery ya está en el repo; la meta numérica se fija allí con estos datos); luego
`005-007` y `005-004`. El epic-005 sigue en **`features-loop`** (cerradas: 005-001, 005-002,
005-005, 005-006, 005-008, 005-009 y 005-010; restantes: 005-003, 005-007, 005-004). El
**despliegue** de la versión de cierre (que resuelve F011) y la revisión de la **deuda priorizada**
siguen siendo del dueño.

## 2026-10-11 — Feature: 005-010-real-opencode-delegation (epic 005)

**Cerrada el 2026-10-11 (ciclo técnico completo).** Sexta feature de epic-005 y **continuación
correctiva de 005-009**: el adaptador OpenCode de la delegación externa **completa un recorrido
real** en vez de operar solo contra el doble de test. No agrega motor, state ni ledger: reutiliza
la interfaz común, el registro I8, el recibo (`receive`) y la reconciliación, y **no** modifica la
interfaz común (`cdad_delegate.py`), el generador (`cdad-generate.py`) ni la fuente canónica de
agentes (INV-1/INV-2). El cambio vive solo en el adaptador OpenCode, sus tests y dos referencias.

**El defecto que corrige.** Contra el runtime instalado (OpenCode v2.0.26), el adaptador de 005-009
era **inoperable**: (a) bloqueaba todo despacho porque los roles se publican `mode: subagent` y el
adaptador exigía `mode: all`; (b) esperaba una **señal durable que solo escribía el binario falso
del fixture** (un JSON `sessions.json`) y que el runtime real **no produce** —persiste sesiones en
una base SQLite—, y contra esa base lanzaba `UnicodeDecodeError` **no capturado** (ni fallaba
cerrado con diagnóstico); (c) la invocación se acoplaba al servicio de fondo del dueño (sin
`--standalone`), no correlacionaba la sesión (`--session`), no habilitaba permisos no interactivos
(`--auto`) ni registraba el modelo observado.

**Tres hechos verificados del discovery** definen el diseño: la señal durable real es la **base
SQLite** del runtime (`session_v2` + `session_message`), correlacionable sin ambigüedad por
`--session <id>` elegido y legible en **solo lectura**; en la versión instalada
`opencode run --agent <mode:subagent>` **sí** es una entrada no interactiva (la premisa «cuelga»
provenía del binario legacy en PATH); y **stdin** transporta el paquete. La terminación del proceso
y la suficiencia de la entrega siguen siendo hechos distintos: «completado» ≠ «gate aprobado».

**Producto.** `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` **+477/−139**: lector de la
base SQLite del runtime en **solo lectura** (`mode=ro`) + correlación por `--session <id>`;
clasificación por `idle_outcome`; modo de carga por la versión instalada + identidad desde la fila
durable; invocación con `--standalone`/`--server`/`--auto`; `PWD` del destino = raíz del proyecto;
observación I8 con `model_reported`/`session` desde la fila durable. **Referencias:**
`references/cli-delegation.md` (+51/−10, contrato de la señal durable y de servidor/permisos) y
`references/opencode-delegation.md` (+44/−17; sección de modo de carga actualizada y **tabla de
modelos obsoleta** reemplazada por el puntero a la única tabla). **Sin cambios:** la interfaz común,
el generador y `sources/agents/adapters/opencode.md` (`git diff` = 0 bytes). **Tests:** el doble
JSON se **reemplaza** por un **SQLite real chico** con el esquema observado y sus variantes
(`tests/test_005_009_t2_opencode_adapter.py` +800/−212; `test_005_009_t4_acceptance.py` +13/−8);
nuevos `test_005_010_t{1,2,3,4}_*.py` (533/505/361/494) + `test_005_010_reviewfix.py` (576).

**Decisiónes (D1–D10, aprobadas tal como se proponen; decisión + contexto + razones + trade-offs):**

- **D1 — Señal durable = store SQLite del runtime, abierto en solo lectura, correlacionado por
  `--session <id>` elegido.** Contexto: la señal de 005-009 era un JSON que solo producía el
  fixture. Razón: superficie material e inequívoca; el `sessions_db` de la config declara la ruta
  (**configurable, nunca hardcodeada**); campo `store` opcional (por defecto `sqlite`). Trade-off:
  el esquema **no es contrato público** → hay que validarlo por columnas y fallar cerrado.
- **D2 — Fallo cerrado por esquema/contenido.** Store ausente/ilegible/no-SQLite/sin
  tablas-columnas esperadas/JSON que no parsea → `blocked` con diagnóstico accionable, sin entrega
  ni recibo; el `UnicodeDecodeError` deja de ser excepción no capturada. Trade-off: se nombra el
  esquema/columna en vez de intentar adaptarse a variantes.
- **D3 — Modo de carga por la versión instalada; sin fallback.** Deja de exigir `mode: all`; exige
  el derivado `cdad-<rol>` publicado y **verifica la identidad desde la fila durable**
  (`session_v2.agent == "cdad-<rol>"`); sin fila o con otro agente → fallo cerrado. `cdad-generate.py`
  no se toca. Razón: alinea con la versión instalada sin cambiar la generación. Trade-off: la
  garantía pasa a ser material (la fila), no declarativa.
- **D4 — Transporte e invocación realmente soportados.** Paquete **byte-idéntico por stdin**;
  `--standalone` por defecto; `--server <url>` por config como alternativa (nunca a la vez);
  `--auto` configurable (activado por defecto) y **documentado como auto-aprobación de permisos
  no-sandbox**. Razón: evita operar el servicio del dueño y habilita permisos no interactivos.
- **D5 — Clasificación desde `idle_outcome`, no desde el `rc`.** `succeeded→completed` (con texto
  final; si falta, `blocked`), `failed→blocked`, `interrupted→cancelled`, sin idle dentro de la
  espera acotada → `timeout`; `completed` es la **única** terminación que persiste entrega; el
  recibo queda `semantic_status: "pending"` (entrega ≠ gate).
- **D6 — Observación I8 del worker desde la fila durable.** `model_reported`/`session` de
  `session_v2.model`/`.id` con provenance; la interfaz **no** cambia (su `model_reported` sigue
  honestamente `null`).
- **D7 — Doble de test fiel.** SQLite real chico con el esquema observado y variantes
  (`succeeded/failed/interrupted/no-idle/unknown-schema/transport-error`); reemplaza al JSON.
- **D8 — Prueba de integración opcional** contra el binario real: marcada y omitida por defecto,
  habilitada por variable de entorno; **lo aislado es CDAD** (instalación y proyecto), el runtime es
  el real con `--standalone` (nunca el servicio de fondo). **Enmienda al aprobar:** el draft pedía
  credencial aislada, pero la credencial vive en la base del runtime; el dueño confirmó («no es
  necesario ni deseable credencial aislada; yo configuro cada agente y luego entre sí se van
  llamando por CLI»).
- **D9 — Aceptación PD-10 en dos pasos** (a: recorrido real aislado orquestado por Claude;
  b: confirmación corta desde la instalación global tras el despliegue del dueño).
- **D10 — Documentación:** `cli-delegation.md` (señal durable real + servidor/permisos) y
  `opencode-delegation.md` (modo de carga; tabla de modelos → puntero a la única tabla), sin valores
  de este VPS.

**Aceptación y review.** 4 tareas (T1 señal durable/correlación/clasificación/observación;
T2 modo de carga e invocación; T3 referencias; T4 integración opcional). El comportamiento se
verifica sobre artefactos durables (base SQLite, argv del binario falso, registro I8, recibo,
terminación). **Aceptación PD-9(a)/PD-10:** recorrido real **Claude → `cdad_delegate.py` →
OpenCode → `receive` → re-entry** desde una **instalación aislada** de `3c9d3ee` sobre un proyecto
temporal: `termination: completed`, recibo `pending`, `reconcile: received`, re-entry `VALID`
(`evidence/pd10-acceptance.md`), repetido con la versión de cierre `3e556a8`. Suite completa de
cierre: **763 passed / 2 skipped** (worktree fijado a `3e556a8`). **Review formal única**, read-only, con **modelo de familia
distinta** a la del implementer: **1 BLOCKING + 6 OPTIONAL**; verificó por sí misma el contrato
(sha256 = pin), los focales y la regresión de 005-009, y que los tests no se debilitaron.

**Defectos detectados durante el ciclo.**

1. **La señal JSON no existía en el runtime real (defecto que ningún fixture podía ver).** El doble
   de 005-009 escribía `sessions.json`, así que la suite determinista validaba un contrato **contra
   sí mismo**. La corrida real mostró que OpenCode persiste en SQLite: se migró el lector (solo
   lectura) y el doble a un SQLite real chico. (Orquestado por T1; confirmado en T4.)
2. **OpenCode toma el directorio del proyecto de `PWD`, no del cwd del proceso (defecto que ningún
   fixture podía ver).** La primera corrida habilitada de T4 ejecutó el rol en el directorio del
   **coordinador**, no en el proyecto temporal: el adaptador heredaba `PWD` (violaba PD-3 de 005-009).
   Se corrigió fijando `PWD` = raíz del proyecto en la invocación (`3c9d3ee`) con test dedicado
   (`TestPd4PwdProjectDirectory`). El rol real se bloqueó por paquete ajeno y no escribió nada.
3. **(Postura del rol) El implementer cerró un turno esperando la suite sin commitear.** En el
   review-fix (GREEN de R1/R2/R4), el implementer terminó su turno con la suite en segundo plano y
   sin commit; el orquestador **commiteó** (`3e556a8`) tras verificar el gate (41 passed / 1 skipped).

**Commits** (base `06d0e98`): T1 RED `bfaa338`, T1 GREEN `86fedb1`, T1 testfix `ae600eb`;
T2 RED `846f079`, T2 GREEN `e268726`, T2 testfix `e6479b5`; T3 RED `9c467d6`, T3 GREEN `15d9f14`;
T4 RED `8b4b518`; T2b RED `fff8b04`, T2b GREEN `3c9d3ee`; aceptación PD-10(a) `ea4b915`; review
`707456e`; review-fix RED `b783044`, GREEN `3e556a8`; T4 testfix `890ece2`/`bc056d7`; registro de la
integración real `49229be`. Contrato: `spec.md` sha256 `baf195a3…891b`; `plan.md` sha256 `4a0d5b2a…9e72`.

**Reapertura por B1 (2026-10-11).** La verificación posterior de Codex encontró que, si el último
mensaje `assistant` no tenía texto, el adaptador tomaba el de un mensaje anterior y clasificaba
`completed` (contra PD-1/PD-5). Corregida: RED `1b62f5d`, GREEN `7a2ed0a` (solo el último
`assistant`, `LIMIT 1`; resuelve también R5). Suite completa 765 passed / 2 skipped; integración
real 1 passed. **Sin desplegar:** el despliegue espera a que el otro proyecto activo esté en reposo. Detalle en
`closure.md` §6.

**Deuda detectada.**

- **R6–R7 de la review** (optativas, sin efecto en el camino feliz): numeración del docstring
  ambigua entre PD de 005-009 y de 005-010; URI SQLite sin **encoding** del path (`?#` rompería el
  parse; input del dueño, riesgo bajo). R5 (`fetchall`) quedó resuelta con B1 (`7a2ed0a`).
- **Resuelto el 2026-10-11:** el paso b de PD-9/PD-10 (`evidence/pd10-acceptance.md` §7) y la
  aprobación de la versión vigente del plan del epic (`fbb0770b…`, registrada en `epic_history` en
  `0eaf045`). **No volver a registrar esa aprobación.**
- **B1 sin desplegar:** la instalación global (`c9f4810`) conserva B1. Solo afecta al adaptador
  de la delegación externa, así que 005-002 no se ve afectada. El despliegue lo decide el dueño
  cuando el otro proyecto activo esté en reposo.
- **Oráculo de T4 dependiente del modelo:** en 4 corridas reales sobre `7a2ed0a`, 2 veces el modelo
  se negó a repetir el token fijo (lo tomó como inyección); la tubería y la entrega funcionaron.
- **F1 (no atribuible):** los 2 FAIL de `make validate` (F011 drift de HOME y A3) son
  preexistentes; verificado que los archivos que matchean **no** están en el diff (falso positivo
  del patrón de A3 sobre prosa, deuda ya documentada del check). Sin CI.
- **Desvío del discovery (menor):** las sondas con `--standalone` usaron el directorio de datos del
  dueño (la instalación aislada pierde la credencial, que vive en la base) y dejaron sesiones de
  prueba en su base; no se tocó su configuración ni su servidor.

**Lecciones de proceso.**

1. **Un doble que fabrica la señal no verifica el contrato del runtime.** El JSON `sessions.json` de
   005-009 lo escribía solo el binario falso: la suite validaba el contrato **contra sí mismo**. Un
   fixture fiel debe reproducir la superficie **observada**, no una inventada.
2. **Lo que ningún fixture puede ver lo ve la corrida real.** La prueba real (PD-9a + T4 habilitada)
   encontró los dos defectos materiales (señal JSON inexistente; proyecto tomado de `PWD`). La
   aceptación real es un gate **aparte**, no un test determinista.
3. **Un rol no cierra su unidad con el gate en segundo plano.** El implementer del review-fix
   terminó el turno esperando la suite sin commitear (patrón ya visto en 005-006/005-008); el
   orquestador verificó y commiteó. La suite de cierre la corre el orquestador.

**Próxima unidad.** Retomar **005-002-session-context-meter** (pausada, discovery intacto; próxima
subetapa `draft`), luego **005-003**, **005-007** y **005-004**. **Bloqueo previo:** registrar la
aprobación de la versión actual del plan del epic (pin `996dd7e0…` desactualizado frente a
`fbb0770b…`). El **paso b** de PD-10 y el **despliegue** siguen siendo del dueño. El epic-005 sigue
en **`features-loop`** (cerradas: 005-001, 005-005, 005-006, 005-008, 005-009 y 005-010).

## 2026-10-11 — Feature: 005-009-cli-delegation (epic 005)

Cerrada el 2026-10-11. Quinta feature de epic-005 (tras 005-001, 005-005, 005-006 y 005-008).
Un agente autorizado (coordinador) puede **encargar un paquete CDAD ya preparado a una sesión de
rol en OTRO CLI** y recibir su entrega por el flujo CDAD existente, con proyecto, rol,
configuración, entrega y re-entry verificables. La pieza nueva es una **interfaz común de
delegación con un adaptador por destino** (el primero, OpenCode), que **reutiliza** `prepare`, el
registro I8, el ledger, los recibos y la reconciliación y **no crea otro state del ciclo**. Primer
recorrido real: **Claude (coordinador) → OpenCode (worker) → recepción CDAD**. No se construyó
scheduler, ni instalación automática de CLI, ni sandbox; no se implementaron todos los destinos
(INV-9).

**Producto.** Nuevos: `skills/cdad-cycle/scripts/cdad_delegate.py` (+298, la interfaz agnóstica del
destino, que resuelve el adaptador por **convención de módulo**), `cdad_delegate_opencode.py`
(+589, el adaptador OpenCode), `scripts/cdad_delegate.py` (+11, wrapper `runpy`) y
`references/cli-delegation.md` (+142, el contrato de la interfaz). Modificados (reconciliación del
SPAWN GUARD): `SKILL.md` (+7), `sources/roles/orchestrator.md` (+6),
`references/claude-code-delegation.md` (+4) y los dos orquestadores generados (+6 c/u,
regenerados por `make agents`, nunca a mano). **Sin cambios:** `prepare`, el esquema cerrado de I8,
`cdad_result.py`, `cdad_continuity.py`, el clasificador, el guard CC y la publicación atómica.
Tests nuevos: `test_005_009_t{1,2,3,4}_*.py`. Producto+tests: 13 archivos, +3956.

**Decisiones (D1–D10).** D1 interfaz común como CLI nuevo con adaptadores por convención de
módulo —agregar un destino **no** edita la interfaz—; D2 reutilizar `prepare`/I8/ledger/`receive`/
`reconcile` sin otro state; D3 alimentar I8 con el esquema cerrado y registrar
configurado/observado/`unknown`; D4 vocabulario de terminación con **entrega ≠ gate**; D5
verificación del modo de carga con **fail-closed** y sin fallback genérico; D6 espera sobre señal
durable, no sobre el `rc`; D7 configuración portable sin valores del VPS; D8 reconciliación del
SPAWN GUARD; D9 el recorrido real como gate de integración; D10 frontera explícita. El detalle
arquitectónico queda en **ADR-023**; el contrato operativo, en `references/cli-delegation.md`.

**Aceptación y review.** T1 (4 tests ↔ PD-1/PD-2/PD-3/PD-8), T2 (6 ↔ PD-4..PD-7), T3 (21 ↔ PD-9 +
INV-1/INV-4/INV-8), T4 (2 + 1 skip ↔ PD-6/PD-10): comportamiento observable sobre artefactos
durables y consistencia estructural (T3). Focales **33 passed / 1 skipped** (el skip es PD-10,
declarado con mensaje explícito, sin verde fabricado). RED genuino confirmado por worktrees en los
commits de RED. Review formal **única**, read-only, con **modelo de familia distinta** a la del
implementer: **OK, sin bloqueantes**; verificó por sí misma la suite completa **734 passed / 1
skipped**, `make validate` 141/2 con los 2 FAIL de familias **preexistentes** (comprobadas en un
worktree sobre la base), paridad de los **22 agentes generados byte-idéntica** a su regeneración,
estabilidad del focal de T2 en 5 corridas, y tests **no debilitados** entre RED y HEAD.

**Defectos detectados durante el ciclo (el valor estuvo en los tres).**

1. **El adaptador resolvía el árbol de la skill desde el directorio del coordinador**
   (`os.environ["PWD"]`). Detectado por el orquestador al verificar el primer GREEN de T2 (el rol lo
   había reportado como nota, no como bloqueante). Riesgo real: en una delegación real podía
   resolver **otra versión** del producto. Se corrigió en dos pasos: la fixture pasó a stagear el
   **árbol completo** de la skill (causa próxima) y el adaptador ahora resuelve todo **co-ubicado al
   artefacto**, fallando cerrado si el árbol está incompleto (`d413c0c`).
2. **Una aserción del test nuevo era insatisfacible:** el mensaje del `assertIsNone` evaluaba
   `hit.group(0)` dentro de un f-string **antes** de la aserción, así que con el arreglo presente
   reventaba con `AttributeError` y sin él fallaba por `AssertionError`. El implementer **se detuvo
   y lo reportó** en vez de forzar el verde; el test-writer la corrigió con **formateo perezoso**
   sin debilitar la garantía (`8f6b812`).
3. **Carrera de tiempos preexistente** (medida: ~10-11 de 40 invocaciones, también en la base): el
   adaptador agotaba su presupuesto interno y la **interfaz** lo mataba por exceder la cota,
   clasificando `timeout` en vez de `transport-error`. Se corrigió **en el producto** —un fallo de
   transporte observable se clasifica desde el hecho material sin agotar el presupuesto, y el
   adaptador responde siempre dentro de la cota que recibe—, **no** subiendo la cota del fixture
   (`15c8dab`).

**Commits** (base `9f11b4f`): T1 `1d5c946`, T3 `896637b`, T2 `b483c05`, review-fix del test
`6fc958d`/`8f6b812`, review-fix del producto `d413c0c`/`15c8dab`, T4 `29c8480`; tests RED
`6d367e8`/`5fd859d`/`aca65c1`; review `1a111ab` + saneo `6f4d5db`; despliegue `a47ed17`. Contrato:
`spec.md` sha256 `bc8777a2…`.

**Despliegue (por instrucción directa del dueño).** Sucesora que incluye 005-008 y 005-009: commit
`6f4d5db`, perfil `basic`, en las tres bases, con respaldo previo en
`archive/20261011-opencode-agents-pre-005-009`. Verificado: `version.txt` y `source_version` del
manifiesto iguales al commit; 343 archivos propios y **0 conflictos**; 11/11 agentes presentes; los
CLI de delegación y la referencia instalados. El único FAIL de `install.sh --check` es la deuda
conocida de `__pycache__`. La familia **F011** que la review atribuía a este diff **quedó cerrada**
con el despliegue; los derivados del proyecto se republicaron con el primer `prepare` legítimo y
`cdad-version-check.py` da **COHERENT**.

**Deuda.** Cinco opcionales de la review (ponderados por efecto real): cota de espera ausente →
invocación sin cota si falta `wait.timeout_seconds` (contra PD-5; cierre: envelope `blocked`
fail-closed + test negativo); falso positivo del barrido A3 en la prosa del fixture de T1 (familia
preexistente, sin fuga real); presupuesto nulo si la cota ≤ reserva de 1 s; «no polling loop» en la
referencia frente al sondeo acotado a 50 ms; `--packet-id` sin validar en el adaptador (la interfaz
sí valida). `install.sh --check` sigue siendo sensible a los `__pycache__`. La estabilidad medida
del focal de T2 depende de la carga del host. El paquete no inyecta fuentes de dominio por encargo.
Preexistentes ajenos: A3 (F011 cerrada por el despliegue). Sin CI. Del dueño: **VERIFY-3** (entry
soportada contra la versión vigente) y **PD-10** (recorrido real).

**Lecciones de proceso.**

1. **Un defecto reportado como «nota» puede ser material.** El primer GREEN de T2 traía la
   resolución por `PWD` como nota; la verificación del orquestador sobre el reporte del rol es lo
   que lo convirtió en corrección.
2. **Un test insatisfacible se corrige sin debilitar la garantía.** El implementer se detuvo ante
   el f-string que reventaba **antes** de la aserción; el test-writer usó formateo perezoso y la
   garantía quedó intacta.
3. **La flakiness se arregla en el producto, no en el fixture.** La carrera `timeout`/
   `transport-error` era preexistente; se corrigió clasificando desde el hecho material y acotando
   la invocación al presupuesto recibido.
4. **Un paquete sin cota degrada un invariante.** La falta de `wait.timeout_seconds` convierte
   «espera acotada» (PD-5) en espera indefinida; queda como deuda con condición de cierre.
5. **La paridad fuente↔generado se verifica por regeneración, no por inspección de prosa.**

**Próxima unidad.** Retomar **005-002-session-context-meter** (pausada, discovery intacto; próxima
subetapa `draft`), luego **005-003**, **005-007** y **005-004**. El **recorrido real** y la
**aceptación conjunta del consumidor** siguen siendo del dueño. El epic-005 sigue en
**`features-loop`** (cerradas: 005-001, 005-005, 005-006, 005-008 y 005-009).

## 2026-10-10 — Feature: 005-008-project-path-capabilities (epic 005)

Cerrada el 2026-10-10. Cuarta feature de epic-005 (tras 005-001, 005-005 y 005-006). No agrega roles,
sub-modos ni contratos nuevos: **alinea las capacidades mediadas por ruta de los agentes con el
clasificador único** para un proyecto cuya política declara una **raíz de tests anidada dentro de una
raíz de implementación** (primer consumidor real: Perl/Webmin, implementación `webmin-module/module/` y
tests en `webmin-module/module/t/`). Producto: `skills/cdad-cycle/scripts/cdad_packet.py` **+19/−2** (3
hunks: `_validate_policy_document`, `_test_patterns`, `_derived_maps` rama `read`), 3 tests nuevos
(T1/T2/T3) y `review.md`; **sin cambios** en el clasificador, el guard CC, el esquema del manifiesto ni la
publicación atómica. Gate: suite completa **700 passed / 1 failed** (falla **preexistente/ambiental**,
`review5_b4`), focales **16/16** (T1 9, T2 2, T3 5), `make validate` **141 PASS / 2 FAIL F011
preexistentes**. Review formal **única** PASS (0 bloqueantes). HOME intacto (`~/version.txt` = `35062b0`,
anterior al ciclo).

**El defecto (reproducido en el discovery §2).** En `_derived_maps`, la rama `read` del `test-writer`
concatenaba el deny de implementación + los allows de tests co-ubicados + `private`, **sin** el allow del
árbol de tests declarado (`_test_patterns`); el `edit` del mismo rol **sí** lo incluía. Con la política
Perl, el test-writer **podía editar** `t/basic.t`/`t/helper.pl` pero **no leerlos** (el `read` resolvía
deny). Además `_test_patterns` **ignoraba `test_files`**: con un `test_files` bajo implementación, el
clasificador lo daba `tests` (`exact("test_files")`) pero los mapas derivados lo **denegaban** (caso focal
PD-5). La clasificación **ya era correcta** (tests > implementación por precedencia) y el guard de Claude
Code **ya era correcto** (bloquea solo si la clase es `implementation`): el defecto era **exclusivo del
mapa OpenCode**.

**Decisiones (D1–D7, aprobadas tal como se proponen).** D1 extender la fuente única de patrones de tests
para incluir `test_files` (no un helper solo-read): mantiene una sola verdad y la paridad
clasificador/`read`/`edit`. D2 orden del mapa `read`: deny de implementación → allow de tests declarados
(+ co-ubicados) → **`private` al final** (findLast: el allow reabre tests y `private` conserva su
precedencia; el orden es *load-bearing*). D3 sin convenciones globales (`**/t/**`, `**/*.t`): solo
árboles/archivos declarados. D4 los comandos del proyecto viven en su lugar canónico
(Makefile/systemPatterns), **nunca** en `docs/cdad-policy.json`. D5 aceptación por comportamiento
observable sobre los derivados publicados (oráculo findLast único reutilizado por import) **más** el
recorrido del producto instalado; la prosa se verifica por review. D6 T1 es el único cambio de producto;
T2 reusa 005-006 sin duplicar el bootstrap; T3 es la aceptación. D7 frontera explícita: no se implementa
el consumidor ni se crean agentes/sistema de políticas paralelo.

**Cambio de producto (3 hunks).** (D1) `_test_patterns` incluye `path_policy["test_files"]` literales;
(D2) la rama `read` del test-writer inserta el allow de `_test_patterns` después del deny de
implementación y antes de `private`; (PD-10b) `_validate_policy_document` **nombra** el campo extra o
faltante (`unknown field(s): X` / `missing field(s): Y`) conservando el fail-closed y el esquema exacto de
tres campos.

**Aceptación y review.** T1 (9 tests ↔ PD-1..PD-9) y T2 (2 tests ↔ PD-10a/b) por comportamiento
observable sobre los derivados publicados (subprocess `prepare` + oráculo findLast reutilizado por import
+ guard CC forma-real como control; sin nombres de funciones internas ni mocks de plumbing). T3 (5 tests ↔
PD-11 + W-2) construye una **instalación aislada** (`install.sh --basic` con `CDAD_INSTALL_ROOT` en un
tempdir) y ejercita el **CLI instalado**. RED genuino verificado por worktrees en los commits de RED (T1:
3 AssertionError de comportamiento; T2: AssertionError del diagnóstico genérico) y tests **byte-idénticos**
entre RED y HEAD. Review formal única PASS, 0 bloqueantes; opcionales O-1/O-2/O-3 y 4 abstenciones.

**Commits.** T1 RED `17d5f9c`, T1 GREEN `17e6184`, T2 RED `aff3a20`, T2 GREEN `8500bf4`, T3 `54fb376`,
review `7928650`. Contrato: `spec.md` sha256 `849c6201…62`.

**Deuda y hallazgos.** O-1 (dueño): el cierre **no** cierra los VERIFY 1/3/5/6 (layout/política reales
del consumidor, mediación viva, dominio, comandos Perl) — pertenecen al dueño y a la aceptación conjunta
con 005-009. O-2: la superficie de T2 no listaba `_validate_policy_document` (errata en `closure.md`
§4.3, sin cambio de código). O-3: `build/staging` (gitignored) quedó con `profile=basic` y mantiene en
rojo 1 test de instalación, fuera del diff. `install.sh --check` sigue siendo sensible a los `__pycache__`
junto al CLI instalado. El paquete no inyecta fuentes de dominio por encargo (VERIFY 5). Preexistentes
ajenos: F011 (drift de mirrors de HOME) y A3 (patrones sensibles). Sin CI.

**Lecciones de proceso.**

1. **El objetivo de un paquete no es un campo libre frente al shell.** El primer paquete de GREEN de T1
   (`-green-001`) perdió las palabras entre backticks porque el shell las interpretó como sustitución de
   comando al construir el comando; se marcó `failed` **sin despacharse** y se preparó `-green-002`.
   `--replace-packet` **no** corrige el objetivo (conserva el encargo anterior y solo admite
   insumos/alcances/invariantes/entrega/evidencia).
2. **Una suite en background no sobrevive entre turnos.** El primer turno del reviewer devolvió control
   con la suite en background y el proceso murió con la sesión (patrón ya visto en 004-001/004-003/005-006);
   se **reanudó la misma sesión** y entregó el informe en primer plano.
3. **Un RED honesto puede ser un LOCK.** T3 no tiene producto nuevo (el plan lo declara); sus tests pasan
   de inmediato contra el producto instalado. Es un lock del recorrido, con el RED de sus postcondiciones
   registrado en T1. No se fabricó ninguna falla.
4. **El plan puede omitir un archivo que el PD exige.** La superficie de T2 no enumeraba
   `_validate_policy_document`, que PD-10(b) —aprobada en el contrato— exige; el cambio implementa
   exactamente la postcondición aprobada y la suite la verifica (errata declarada).
5. **Un worktree limpio no reproduce el entorno de la suite.** Los tests de instalación dependen del build
   de staging (`build/`, gitignored): sin él dan 4F/6E que **no** son regresiones (los mismos 15 tests
   pasan en el árbol con staging). La corrida de cierre exige preparar el entorno en el worktree.

**Próxima unidad.** `005-009-cli-delegation` (epic-005, orden 5) — interfaz común de delegación externa y
primer recorrido real Claude → OpenCode, con rol, proyecto, entrega y re-entry verificables; **depende de
005-008 para la aceptación conjunta del consumidor** (aporta la R2 pendiente de 005-006 y la de
interoperabilidad). Después: `005-002-session-context-meter` (pausada, discovery intacto), `005-003`,
`005-007` y `005-004`. El epic-005 sigue en **`features-loop`** (cerradas: 005-001, 005-005, 005-006 y
005-008).

## 2026-10-10 — Feature: 005-006-guided-project-start (epic 005)

**Cerrada y desplegada el 2026-10-10 por instrucción del dueño** (ver «Cierre y despliegue»). El ciclo técnico quedó completo y,
tras un review-fix del dueño (tres defectos materiales, §8), la versión se desplegó en HOME. La corrida R2 de sesión nueva en el
proyecto de aceptación queda como verificación del dueño: si fallara, la feature se reabre. Tercera feature de epic-005 (tras 005-001 y
005-005). Cierra la fricción del arranque: **una instrucción breve basta para una primera
delegación útil**. Entrega: un **procedimiento corto de arranque**
(`skills/cdad-cycle/references/project-start.md`, referencia nueva) **y** su **entrada en el
intake** del orquestador (camino *boot-at-rest*), más el cableado con el **CLI instalado**, el
**dueño canónico** del reconocimiento y el **responsable de sincronizar `epic_features`**.
**Sin código de producto nuevo:** el enforcement (`cdad_packet.py`) y `prepare` **no** cambian
(lock de T3). Cinco tareas (T1–T5) + un review-fix (F1). Diff `ce67a6e..HEAD`: 16 archivos,
+3243/−39 (producto: 6 archivos + tests + state + review). Gate: suite completa **680 passed /
0 failed** (12m23s, corrida del reviewer), focales **31**; `make validate` **141 PASS / 2 FAIL
F011 preexistentes** (ajenos al diff). Review formal **única** `approved-with-conditions`
(0 bloqueantes).

**Decisiones relevantes** (D1–D8, aprobadas tal como se proponen; decisión + contexto +
razones + trade-offs):

- **D1 — La salida del hueco es referencia nueva + entrada de intake (ambas).** Contexto: la
  referencia sola no se carga por iniciativa propia (fricción 1) y el intake solo, sin
  procedimiento corto, obliga a deducir el arranque (fricción 6). Razón: cubrir las **dos
  direcciones** del contrato (el arnés da un procedimiento corto; el intake ordena cargarlo).
  Trade-off: dos lugares a mantener coherentes (la referencia es el dueño del paso a paso; el
  intake solo la señala).
- **D2 — `resume` no aplica en reposo (solo en la rama de arranque).** Contexto:
  `SKILL.md:244` y `orchestrator.md:86` prescribían `resume` sin matizar, y sin ejecución
  activa no hay checkpoint (fricción 4). Razón: distinguir «arrancar / iniciar la unidad
  siguiente» de «reanudar una ejecución activa». Trade-off: la **reducción** de lecturas y la
  selección fina del camino de continuación quedan en **005-003** (no se tocan aquí).
- **D3 — El cableado usa el CLI instalado, por la procedencia de 005-005.** Contexto: el
  cableado nombraba rutas relativas al proyecto (`scripts/…`, `skills/cdad-cycle/…`), que no
  existen en un consumidor (fricción 2). Razón: operar con el producto instalado
  (`$CDAD_INSTALL_ROOT/…`), reusando la procedencia ya fijada por 005-005 **sin re-declarar su
  precedencia**. Trade-off: el texto pasa a depender de `$CDAD_INSTALL_ROOT` (variable /
  registro de activación).
- **D4 — Dueño canónico del reconocimiento, por objeto.** Feature/Memory-Bank →
  `cdad-cycle/references/state-detection.md`; etapa de epic → `cdad-epic/references/
  state-detection.md`; la **composición de arranque** → `project-start.md` (que **referencia**
  a ambos, no re-declara). Razón: cerrar el VERIFY 1 sin un merge riesgoso de dos archivos que
  detectan **objetos distintos**. Trade-off: tres punteros a mantener; ningún algoritmo se
  duplica.
- **D5 — El responsable de sincronizar `epic_features` es el coordinador de epic.** Contexto:
  `epic-planning.md:130-143` no asignaba responsable y `prepare` exige la entrada en
  `epic_features` (fricción 5: sin sync el arranque falla cerrado). Razón: asignar el dueño
  único ya implícito; el **escritor único del state sigue siendo el orquestador** (INV-3).
  Trade-off: el ciclo no muta el plan del epic por su cuenta; el arranque **encamina** el
  desfase a `cdad-epic` en vez de parchear el state.
- **D6 — `README.md` gana una sección corta de arranque guiado** que remite a
  `project-start.md` (PD-11), sin reproducir el prompt. Razón: `README.md` es el único
  `documentation_file` de la política. Trade-off: puntero, no duplicación.
- **D7 — La aceptación es comportamiento en R1/R2/R3**, con R2 real (proyecto del dueño) y
  R1/R3 por fixtures deterministas; el criterio es **funcional**, no un tope de lecturas.
  Razón: `findings/session-guided-start-friction-2026-10-10.md:188-192`; la **medición** es de
  005-002 (INV-8). Trade-off: R1/R3 no verifican el bootstrap del Memory Bank por fixture (el
  oráculo de R1 se ancla al fin observable que el producto sí garantiza).
- **D8 — Sin plantilla del prompt largo** (PD-15/INV-6). Razón: límite explícito del plan; la
  solución es un procedimiento operativo corto.

**Aceptación y review:**

- **T5 (comportamiento, caja negra, contra el CLI):** R1 (proyecto nuevo → paquete
  **preparado y despachable**), R3(a) (política ausente → cierre con diagnóstico accionable,
  sin publicar), R3(b) (autoridad sin pin → `rc=2 approval pending`, nombra el registro
  contradicho y cómo seguir) y PD-17 (`resume` sin checkpoint → `rc=0`, proyección vacía
  `no-checkpoint`). **4/4 verdes hoy por diseño** (el producto lo entregaron T1–T4; precedente
  003-002 T4): son **locks de regresión anclados a precondiciones verificadas**, no verdes
  vacíos.
- **R2 (arranque real) NO se simula:** es el **gate de integración** orquestador + dueño (ver
  «Condición de cierre»); cierra o deja abierto el **VERIFY 5** del discovery.
- **Review formal única** (`review.md`): **0 bloqueantes** sobre el diff; verifica por sí
  misma la suite completa **680/0**, `make validate` sin fallos nuevos, `git diff` de
  `scripts/` **vacío** (enforcement intacto), `make agents` sin delta (**byte-parity**),
  plan/execution del epic sin tocar, y los RED reales (25 fallos al revertir el producto).
  **F1** (opcional: `SKILL.md:278` con ruta relativa del CLI sin marcar) **cerrado como
  review-fix** (`19d561e` + tests `934527f`; 1 línea + barrido de los Pasos 5–8 de `SKILL.md`).
  **F2/F3/F5** → deuda. **F4** → condiciones de cierre del dueño.

**Versiones y evidencia:**

- Commits de producto: T1 `421ddf2`, T2 `4d96905` (agentes regenerados), T3 `8dd8c09`,
  T4 `fe8d742`, F1 `19d561e`. De tests: `0c7d951`, `91eaaaf` (enmienda de oráculo),
  `b2740a0`, `485503f`, `3c4b2be`, `2b69074`, `934527f`. Cierres/registros: `60850bf`,
  `b73a182`, `505f7cf`, `5d71f45`, `93104bf`, `43a16e8`, `5527c3e`, `a085a4c`, `e0ca829`,
  `95a9a3b`, `dc6f77f`, `012bedf`.
- Gate de cierre: suite completa **680 passed / 0 failed** (pytest, 12m23s; corrida del
  reviewer) — consistente con lo declarado (676 de T4 + 4 de T5); focales **31**;
  `make validate` **141 PASS / 2 FAIL F011 preexistentes** (drift de la instalación en HOME
  pendiente de activación del dueño; A3 solo donde existe `tests/.sensitive-patterns.local`,
  con **0** archivos del diff). Sin CI (gate local).
- Contrato: `spec.md` sha256 `f6b28af8…` (PD-1..PD-17, INV-1..INV-8); `plan.md` (T1..T5).
  VERIFY 1/2/3/4/6 del discovery §12 **cerrados**; **VERIFY 5 abierto** (activación del
  proyecto de aceptación).
- Evidencia: `spec.md`/`plan.md`, `discovery.md`, `review.md`, tests
  `tests/test_005_006_t{1..5}_*.py`.

**Deuda y hallazgos (no bloquean el cierre):**

- **F2 (opcional):** INV-7/INV-8 sin test dedicado → un diff futuro podría pisar la fila 3 del
  plan del epic o sus criterios de aceptación sin que la suite proteste (misma clase que el
  lock de T3 cerró para `cdad_packet.py`); cierre sugerido: lock estructural de ~10 líneas.
- **F3 (FYI):** desviación de T3 (tocó `project-start.md` además de `epic-planning.md`, efecto
  directo de PD-12(b); autorizada y registrada). Nota de orden: **T1 y T3 corrieron en
  paralelo** tocando `project-start.md` (sin conflicto en esta corrida; recordatorio para el
  planificador — tamaño de unidad / `files` por tarea, **005-007**).
- **F5 (opcional-considerar):** aserciones con **ventanas absolutas** (`test_pd9`, ventana
  230-300) y marcadores laxos (`PD10_INSTALL_MARKERS` incluye «installation» genérico) —
  tolerantes por diseño declarado, sin efecto hoy; revisitar si otra feature desplaza las
  ventanas.
- **Preexistentes, ajenos a la feature:** **F011** (drift de mirrors de HOME) y **A3**
  (patrones sensibles); **sin CI**.
- **Deuda del discovery que NO entra (fuera de alcance, spec §5/§9):** medición de contexto
  (005-002), orientación al retomar y reducción de lecturas (005-003), roles en Claude Code
  (005-004), planificación progresiva (005-007), y CI / ANON-1 / R2-STAGE / POLICY-CLASS
  (deuda de 003-007). Límite declarado: el **doble bootstrap** (Memory Bank vs ejecución v2)
  sigue siendo **dos procedimientos distintos**; el arranque corto los **encadena**, no los
  fusiona.

**Lecciones de proceso:**

1. **El defecto del test se corrige con una enmienda firmada de oráculo, no bajando la
   aserción.** El implementer de T1 alcanzó 14/15 y **se detuvo** ante un rojo insatisfacible:
   `test_pd9` acumulaba `window_hits` como strings pero los recorría como `(lineno, _)`
   (`ValueError`). La enmienda `91eaaaf` (solo tests, 3+/1−) pasó a tuplas, **misma ventana**
   230-300, **ninguna aserción debilitada**; el RED se preservó.
2. **Una regresión en background no sobrevive entre turnos: el rol no puede cerrar su unidad
   con el gate en segundo plano.** En T2 GREEN el implementer **devolvió dos veces sin
   cerrar** (la regresión en background moría con la sesión; la suite llegó a ~76% antes de
   cortarse); se **reanudó en la misma sesión**, commiteó y reportó. La suite completa del
   cierre la corre el orquestador.
3. **El plan puede omitir un archivo que el PD exige (hallazgo de plan de T3).** T3 debía tocar
   también `project-start.md`, que la lista de `Files` de §T3 no enumeraba; el orquestador lo
   autorizó como **consecuencia directa de PD-12(b)** (desvío de alcance nulo: el archivo ya
   estaba en el write scope) y lo registró. Además, **T1 y T3 corrieron en paralelo** sobre
   `project-start.md`.
4. **El esquema cerrado de la observación de despacho cambia entre versiones (v9).** El CLI v9
   (`7f66619`) exige en la observación de despacho **exactamente**
   `runtime/model_configured/model_reported/session/started_at/provenance`; los registros de
   005-005 traían además `execution_id/packet_id/role/substage` — forma que el v9 **rechaza
   fail-closed sin efectos**. `model_reported` queda en `null` (no hubo reporte independiente
   del modelo efectivo). Lección: los esquemas cerrados del CLI son sensibles a la versión; una
   observación no es un campo libre.

**Condición de cierre (dueño, F4):**

La aceptación real **R2** (arranque de un proyecto parcialmente inicializado del dueño hasta
una primera delegación útil) **no** se corrió en el ciclo: el producto **instalado en HOME**
todavía **no** contiene los textos nuevos (la **activación de versiones** es reservada al
dueño). Correr R2 sobre la instalación vigente sería correr con la versión vieja (viola el
criterio 2 del epic: versión estable sin mezclas). Condiciones de cierre: (1) **activación del
dueño** → `bash install.sh --check` rc=0; (2) **R2 real** registrada como evidencia → cierra
**VERIFY 5**; (3) opcionalmente, concentrar **F1** (ya cerrado) en ese mismo viaje de
regeneración. Sin (1)+(2), la feature **no** está cerrada en aceptación.

**Next feature in queue:** `005-002-session-context-meter` (epic-005, queued; 4.º en el plan
por prioridad) — formato de medición neutral del runtime + lector read-only de sesiones de
OpenCode (tokens / lecturas / herramientas y momento del primer `resume`, por sesión y rol).
Depende de la adopción/activación de la versión nueva (decisión del dueño, la misma que
desbloquea la R2 de esta feature). `005-007-progressive-planning` (que **depende de 005-006**)
queda queued, con la nota de F3 (tamaño de unidad / `files` por tarea) como insumo.

## 2026-10-09 — Feature: 005-005-adoption-coherence (epic 005)

Cerrada el 2026-10-09. Segunda feature de epic-005: **continuación correctiva de
005-001**. No agrega roles, sub-modos ni contratos nuevos: cierra tres
incoherencias que quedaron abiertas al cerrar 005-001 y deja verificable la
procedencia de la instalación con la que corre el ciclo. Cuatro tareas (T1–T4;
T4 = test de integración de cierre). Gate de cierre: suite completa **649 passed
/ 0 fallos** (pytest), focales y regresiones OK, `make validate` con los **2 FAIL
F011 preexistentes** (R6). Review formal **única** `changes-approved`, sin
bloqueantes, con 5 observaciones opcionales. Diff `f148304..HEAD` (vida completa
de la feature): 31 archivos, +3904/−107.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **El reemplazo valida el encargo resultante completo (T1; PD-1..PD-7; D1/D2;
  INV-4).** Contexto: `--replace-packet` validaba **sólo** los campos presentes en
  el set `corrected` (`_validate_corrections`, gates por campo): un `input`
  **conservado** que apuntaba a un archivo inexistente pasaba sin diagnóstico, y
  un alcance conservado fuera de política fallaba con el mensaje genérico de
  `validate_request` (que no nombra campo ni opción). Razón: el dominio de
  validación del reemplazo es el **encargo resultante** (conservado + corregido),
  no sólo lo corregido; se quitó el set `corrected` y `_validate_corrections`
  valida **todo** `inputs`/`read_scope`/`write_scope`, reusando los textos
  campo/motivo/opción. Trade-off: la exigencia de existencia de `inputs` es propia
  del sub-modo de reemplazo (debe dejar un encargo válido) — **el camino normal de
  `prepare` no cambia** (PD-5/INV-4, con test focal: un input declarado
  inexistente sigue `rc=0`); una lista `inputs` vacía (`--input -`) sigue válida
  (PD-6).
- **Una sola política de evidencia, con dueño canónico y consumidores que remiten
  sin copiar (T2; PD-8..PD-10; D3; INV-6).** Contexto: convivían afirmaciones
  contradictorias sobre la frecuencia de la suite completa (`stage-3-tdd.md:153`
  «once per GREEN» y `re-entry.md:149-150` **vs.** `stage-3-tdd.md:31` y el gate
  del epic), y los paquetes canónicos decían «the required full regression suite»
  (término indefinido). Razón: `stage-3-tdd.md` gana la sección **«Test evidence
  policy»** como dueño único (regresión proporcional al cambio; suite completa
  **al cierre** de la feature o antes si se toca instalador/staging/renderer;
  **reutilización** de evidencia equivalente, cuyo dueño sigue siendo
  `re-entry.md` §«Equivalence of a registered run»; **la metodología define la
  evidencia y el proyecto declara los comandos**; una condición local se registra
  y **no** se vuelve requisito); los 13 consumidores (paquetes de
  GREEN/refactor/review-fix, `roles/implementer.md`, `SKILL.md`, referencias)
  **referencian** la sección y no copian su texto. Trade-off: los comandos focales
  y de suite pasan a ser declaración del proyecto (Makefile/systemPatterns); el
  barrido debe mantenerse (sin afirmaciones de frecuencia por GREEN).
- **La procedencia de la instalación se declara y no cambia en silencio (T3a;
  PD-12..PD-15; D4/D5; INV-7).** Contexto: `prepare` resolvía el origen de los
  agentes de proyecto de OpenCode desde `CDAD_OPENCODE_AGENTS_DIR` o, sin ella,
  desde la instalación global de HOME (`_derived_source_dir`); **no** consultaba
  el registro de activación, y una contradicción de versiones (variable vs
  registro vs global; caso real MIX-V6V7) re-derivaba los 11 agentes de **otra
  versión** sin avisar. Razón: el orden es **variable > registro de activación
  (`.cdad/activation.json`) > global**; cuando el origen resuelto difiere del
  registro o del `source_dir` del manifiesto anterior, `prepare` emite un
  diagnóstico por **stderr** que **nombra `.cdad/activation.json` y las versiones
  en juego**; el manifiesto publicado `.opencode/agents/.cdad-derived.json` declara
  `source_dir` y `source_version`. Trade-off: el registro pasa a ser la fuente por
  defecto cuando existe (este repo **no** tiene activación: el manifiesto apunta a
  HOME); `opencode reload` sobre un servidor ya iniciado queda **NO verificado**
  (PD-15: se documenta el hecho del dueño y la comprobación aislada de que un
  agente de proyecto sombrea al global en proceso nuevo; **no** se afirma el
  `reload`).
- **El instalador declara su versión en la raíz (T4; PD-14; D5).** Contexto: el
  T4 RED destapó que una instalación aislada **no** declaraba qué versión cargó
  (el manifiesto sólo llevaba `source_dir` + hashes). Razón: `install.sh` resuelve
  `installation_version` (commit del checkout, o sha256 del manifest de staging en
  copias portables) y escribe **`version.txt`** en la raíz instalada +
  `source_version` en el manifiesto de propiedad; el renderer lee ese marcador para
  publicar `source_version`. Trade-off: la instalación **v8 vigente** (anterior al
  marcador) sigue con `source_version: null` — su despliegue es tarea del dueño
  (O5); la versión nueva del repo sí lo declara (verificado in situ por T4).
- **La enmienda de PD-17 de 005-001 es documental y fechada (T2; PD-11; R1).**
  Contexto: PD-17 literal describía un recorrido (editar el plan del epic y
  reemplazar el paquete del architect) distinto del realmente ejecutado. Razón: se
  enmienda con fecha (2026-10-09) para que su letra coincida con el recorrido (el
  paquete del architect se **recibe y completa** antes de preparar al test-writer;
  el reemplazo se prueba sobre un paquete **todavía `prepared` y no despachado**);
  no cambia alcance ni criterios del epic. Trade-off: al cambiar los bytes de
  `spec.md` de 005-001 deriva su `contract_sha256` (PD-4) → el pin se
  **re-registra** con los bytes nuevos (`8ba37ce2…`, verificado por la review).
- **Normalización de `review.md` de 005-001 y rutas personales fuera del epic-005
  (T3b; PD-16/PD-17; D7).** Contexto: `review.md` de 005-001 tenía texto corrupto
  (glitch de generación) con una referencia a un PD-27 inexistente; y los
  documentos del epic-005 traían rutas instalación-específicas. Razón:
  normalización **sin repetir la revisión** (veredicto `changes-required`, B1,
  B2..B7, tabla PD↔test y abstenciones preservados; PD-27→**PD-20**); se
  genericizan las rutas personales (`handoff-opencode.md:32`,
  `handoff-opencode-2.md:8,14`) y se conservan los originales en el **registro
  local** `.cdad/local/` (git-ignorado); `~/.claude`/`~/.agents`/`~/.config/opencode`
  permanecen por ser convención genérica de runtime. Trade-off: el criterio
  (identidad de instalación/máquina/usuario → fuera; convención de runtime → queda)
  conserva `handoff-opencode.md:63` y `execution.md:21`, que el encargo enumeraba
  → **VERIFY (dueño) abierto**.
- **El cierre es un test de integración en raíz aislada, no un despliegue (T4;
  PD-18; D8; INV-8).** Contexto: había que comprobar que con la versión nueva se
  puede operar el ciclo sin rodeos manuales, sin tocar HOME. Razón: la secuencia
  `prepare` → `--replace-packet` (validación completa de T1) → despacho con
  validación proporcional corre end-to-end con el **CLI instalado en una raíz
  aislada** (nunca HOME), con guard estructural que rechaza cualquier corrida cuyo
  HOME sea el real. Trade-off: el despliegue/activación en HOME queda reservado al
  dueño.

**Prueba decisiva (PD-18) y review:**

- **Walk-through verde end-to-end** (`test_t4_pd18_walkthrough`): con el CLI
  instalado en raíz aislada, `prepare` → replace con validación completa (insumo
  conservado inexistente `rc=2` campo/motivo/opción, sin efectos; corrección
  explícita `rc=0`) → `record-dispatch` `rc=0`; paquete publicado despachable.
- **El T4 RED destapó un defecto real:** la instalación aislada **no** declaraba
  su versión/commit (PD-14); se cerró en T4 GREEN (`9e5215f`) con `version.txt` +
  `source_version`. El RED-FIX del oráculo (`_is_versionish`, commit `eda293c`)
  fue de **test**, no de producto.
- **Review formal única** (`review.md`): **`changes-approved`, sin bloqueantes**;
  confirma el pedido del dueño (elimina contradicciones y trabajo manual **sin**
  sumar restricciones al camino normal, PD-5/INV-4 con test focal) y separa
  principio de CDAD / decisión del proyecto / particularidad del entorno.
  Verificación propia: suite completa **649 passed / 0 fallos**, focales y
  regresiones OK, `make validate` con los 2 FAIL F011 preexistentes.
- **5 opcionales (no bloqueantes, no extienden el ciclo):** O1 registro de
  activación ilegible → caída silenciosa a global (hueco delgado de INV-7); O2
  «versión desconocida» sin marcador explícito en el diagnóstico; O3 PD-1 sin test
  de sus rebanadas no-input; O4 `CDAD_OPENCODE_AGENTS_DIR` no esterilizada en el
  env de los tests T1; O5 la instalación v8 vigente con `source_version: null`
  (anterior al marcador). **5 abstenciones** (MIX-V6V7 real no reproducido;
  `opencode reload` 2.0.22 no verificable; D7 VERIFY del dueño abierto; O1 no
  ejecutado; 6 errors de `unittest discover` clasificados como artefacto del
  runner — el suite canónico es pytest/conftest).

**Versiones y evidencia:**

- Commits de producto: T1 GREEN `65e887f`, T2 GREEN + enmienda `4b990bb`, T3a
  GREEN `6f7363c`, T3b `b4ce4d9` + `1f1cc63`, T4 GREEN `9e5215f`; de tests:
  `dc66cb2`, `3d9e854`, `fd1aaa3`, `012ccac`, `eda293c`. Diff `f148304..HEAD`
  (24 commits, 31 archivos, +3904/−107).
- Gate de cierre: suite completa **649 passed** (pytest; 16:41), focales y
  regresiones OK (62 + 11 tests), `make validate` **141 PASS / 2 FAIL F011
  preexistentes** (R6). Sin CI (gate local). El suite bajo `unittest discover` da
  584/6 errors por un artefacto del runner (`No module named 'tests'`), no del
  diff.
- Contrato: `spec.md` sha256 `9349b0c1…` (verificado contra los bytes reales);
  `plan.md` aprobado; enmienda de PD-17 → `spec.md` de 005-001 sha256 `8ba37ce2…`
  (pin re-registrado en `stage_history`).
- Evidencia: `spec.md`/`plan.md`, `discovery.md`, `review.md`, `dispatch-ledger.md`,
  tests `tests/test_005_005_t{1,2,3,4}*`.

**Deuda y hallazgos (no bloquean el cierre):**

- **O1..O5** (arriba; a `debt.md`/decisión del dueño). O1 (registro de activación
  ilegible → caída silenciosa a global) y O5 (v8 vigente sin `source_version`) son
  los de mayor valor de seguimiento; el despliegue de la versión nueva es tarea
  aparte del dueño.
- **VERIFY (dueño) abierto — D7:** confirmar si `handoff-opencode.md:63` y
  `execution.md:21` (`~/.claude`, `~/.agents`, `~/.config/opencode`) también deben
  retirarse (el encargo los enumeraba; el criterio aprobado los conserva).
- **Dependencia del epic:** este repo **no** tiene `.cdad/activation.json`; el
  manifiesto apunta a HOME. La activación de la versión nueva es decisión del
  dueño.
- Preexistentes, ajenos a la feature: **F011** (drift de mirrors de HOME) y **A3**
  (patrones sensibles). **Sin CI**.

**Lecciones de proceso:**

1. **El dominio de validación de una corrección es el resultado, no el diff.** Un
   reemplazo que valida sólo lo corregido deja pasar el hueco en lo conservado; el
   encargo resultante completo es la unidad que debe quedar válida.
2. **Una regla con dos dueños deriva en contradicción.** Fijar la política de
   evidencia en un solo lugar canónico y hacer que los consumidores **remitan** (en
   vez de copiar) elimina la clase de contradicción, no la instancia.
3. **El RED destapa el hueco que el fixture no ve.** El test de integración en
   raíz aislada encontró que la instalación no declaraba su versión; la corrección
   fue de producto (`install.sh`), con el RED preservado.
4. **Nunca cambiar de versión en silencio.** La procedencia resuelta debe nombrar
   el registro y las versiones; un aviso que no los nombre no alcanza (INV-7).
5. **Lo no comprobado se declara, no se afirma.** `opencode reload` sobre un
   servidor iniciado quedó documentado como **NO verificado** (sin sub-comando en
   la versión aislada; servidor con 401), con el hecho del dueño como dato.

**Next feature in queue:** `005-002-session-context-meter` (epic-005, queued) —
formato de medición neutral del runtime + lector read-only de sesiones de OpenCode
(tokens/lecturas/herramientas y momento del primer `resume`, por sesión y rol),
sobre las sesiones de 005-001 y la sonda 2 de 003-007. Depende de 005-005 y de la
adopción de su versión (la activación es decisión del dueño).

## 2026-10-09 — Feature: 005-001-idle-and-v7-bootstrap (epic 005)

Cerrada el 2026-10-09. Primera feature de epic-005. Corrige la **circularidad I2**
del arranque de una feature y habilita la **operación real con v7**: el CLI deja de
tratar la spec como precondición para producir la spec. Entrega: (b) **aprobación de
contrato por rol** — el **architect** se habilita con la aprobación del **plan del
epic** (`epic_history` `stage: "epic-plan"`, sin pin de hash, D2); **test-writer,
implementer y reviewer** exigen la aprobación de la **spec concreta** pineada por
`contract_path` + `contract_sha256`; (c) **reemplazo** de un paquete preparado y no
despachado cuyo contrato cambió (`--replace-packet --reason`), conservando el anterior
y sin aprobar el contrato nuevo; (d) **marcadores de bloqueo distinguibles**
`approval pending` / `packet obsolete` / `state incoherent`; (e) `validate-state` acepta
el **reposo legítimo** (`VALID: idle`) y rechaza el incoherente. El punto (a) ya cumplido
(el primer `prepare` del epic publicó los agentes de proyecto v7, `source_dir` + 11/11
hashes) se registra como evidencia. La **enmienda T-CORR** (2026-10-09, instruida por el
dueño) agrega C1 (el pin **nombra** el contrato) y C2 (el reemplazo **conserva y
corrige** el encargo). 4 tareas (T1–T4) + T-CORR; suite completa **629 passed**;
`make validate` con los 2 FAIL F011 preexistentes.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **La autorización es por rol y con la fuente correcta (T1; PD-1..PD-6; D1/D2/D3).**
  Contexto: el primer `prepare` del epic falló porque el **architect** —que redacta la
  spec— necesitaba una spec aprobada (**I2 circular**); el orquestador lo esquivó con una
  entrada provisional `specification` que también habilitaba a test-writer/implementer
  (atajo). Razón: mover el enforcement de la aprobación de `_validate_v2_vigency` a
  `validate_request` (donde se conoce el `role` y ya está verificado el `sha256` del
  contrato contra el archivo); el architect se habilita por `epic_history`
  `{epic, stage: "epic-plan", approved_by}` **sin pin** (D2: el plan del epic es un
  mandato vivo, se editó después de aprobado y la autorización sigue vigente); los roles
  de construcción exigen una entrada `stage_history` `specification` con `contract_path` +
  `contract_sha256` pineados (D3: sin pin, editar la spec no invalida nada → atajos).
  Trade-off: pinear la spec obliga a **re-registrar la aprobación** cada vez que sus bytes
  cambian (pasó con la enmienda T-CORR, PD-4) y a migrar los fixtures D3;
  `_validate_v2_vigency` conserva la coherencia de estado (feature/epic/delegación) que
  exigen los negativos de `validate-state`.
- **Una entrada histórica no conforme no habilita nada (PD-6/INV-6).** Contexto: el
  `stage_history[161]` real (creado para el primer `prepare` como
  `specification`/`approved_by: <owner>`) se **rectificó** a `discovery-authorization` /
  `authorized_by` con `rectified_at`. Razón: una entrada de otro vocabulario o sin pin no
  debe habilitar autoridad; el test PD-6 reproduce ese caso exacto. Trade-off: el
  vocabulario histórico de `epic_history` de epics viejos no se unifica (fuera de alcance).
- **El pin debe NOMBRAR el contrato (C1, T-CORR; PD-18/INV-8).** Contexto: un `sha256`
  correcto con otro `contract_path` (o sin path) habilitaba —caso de una aprobación copiada
  de otra feature cuyo contenido coincidía por casualidad. Razón: `_contract_approval_for`
  exige además `entry["contract_path"] == contract["path"]`; el diagnóstico nombra el path
  **registrado** vs el **esperado**. Trade-off: endurece el registro (una entrada sin
  `contract_path` deja de autorizar); el mensaje conserva los tokens
  `stage_history|specification|approved` y la ruta (R2).
- **Reemplazo de un paquete preparado y no despachado (T2; PD-7..PD-11, PD-16; D4).**
  Contexto: al editar el plan del epic después de preparar el paquete del architect, este
  quedó obsoleto y el CLI no ofrecía reemplazarlo; `--resume-packet` lo rechazaba
  (correcto). Razón: `--replace-packet <id> --reason` re-resuelve el contrato del día y
  publica un sucesor **solo** si la aprobación vigente lo habilita (PD-11: no inventa
  autorización); exige obsolescencia verificable (PD-8: `sha256` del contrato o revisión de
  política cambiados); un `dispatched` sigue exigiendo **reconciliación** (PD-10); conserva
  byte a byte el paquete anterior (INV-3) y deja `.superseded.json` durable. Trade-off: el
  reemplazo **no** es un atajo para saltar PD-4 —sin deriva genuina da rc=2 sin efectos— y
  `--reason` es obligatorio.
- **El reemplazo CONSERVA y CORRIGE el encargo (C2, T-CORR; PD-19..PD-24/INV-7; D4
  enmendada/D7).** Contexto: la versión previa («sin flags ordinarios») conservaba solo
  identidad/subetapa/objetivo y **recomputaba** los defaults, de modo que no se podía
  corregir el encargo de un paquete obsoleto. Razón: `_replace_packet` conserva campo a
  campo el `REQUEST.json` anterior (`execution_id, role, substage, objective, inputs,
  read_scope, write_scope, invariants, expected_output, evidence_required`) y admite las 6
  opciones de corrección `--input/--read-scope/--write-scope/--invariant/--expected-output/
  --evidence` (cada una, si se da, reemplaza esa lista/campo **entero**; centinela `-` como
  único valor la deja vacía; `-` mezclado → rc=2); los pisos obligatorios del rol
  (`DEFAULT_INVARIANTS`/`DEFAULT_EVIDENCE`) se re-agregan siempre (PD-21); las correcciones
  pasan las **mismas validaciones** que un `prepare` normal (PD-22, diagnóstico
  campo/motivo/opción); el argv mezclado se rechaza (PD-23); `.superseded.json` suma
  `conserved_fields`/`changed_fields` disjuntos y exhaustivos (PD-24). Trade-off: superficie
  de corrección más rica (más casos de validación) a cambio de mantener el encargo atómico
  pero corregible, sin reabrir identidad ni contrato.
- **El reposo legítimo es un estado válido (T3; PD-13..PD-15; D5).** Contexto:
  `validate-state` rechazaba un state con `active_feature: null` que conservaba el bloque
  `execution` de la última feature y/o un `active_packet` terminal. Razón:
  `active_feature == null ⟺ current_stage == "idle"`; se tolera `execution` remanente y un
  `active_packet` terminal `completed|failed`; un paquete en vuelo (`prepared|dispatched`)
  con reposo → `state incoherent` (PD-15). Trade-off: `_validate_idle_coherence` no valida
  `state.version`/`epic_features` del reposo (tolerancias congruentes, FYI sin acción).
- **Los bloqueos dicen qué falta y cómo seguir (PD-12).** Los tres marcadores (`approval
  pending` / `packet obsolete` / `state incoherent`) son **mutuamente excluyentes** por
  condición, salen por stderr con rc=2, nombran el registro/falta concreto y la acción
  legítima siguiente, y **no** alteran el state ni publican archivos.

**Prueba decisiva (PD-17) y uso real (T4):**

- **Un solo escenario secuencial end-to-end** (caja negra, subprocess; sin mocks de
  producto): (1) architect/discovery **rc=0 sin spec**; (2) test-writer **rc=2 `approval
  pending`** sin paquete en disco; (3) tras crear y **pinear** la spec, test-writer rc=0
  (paquete P1); (4) `--resume-packet` de un paquete obsoleto → `packet obsolete`;
  (5) `--replace-packet` → paquete nuevo, bytes del anterior intactos, `.superseded.json`
  con el motivo, sin tocar `stage_history`/`epic_history`; (6) negativo: reemplazo de un
  paquete no obsoleto → rc=2 sin efectos. **Verde end-to-end** (commit `70df141`).
- **El RED destapó un defecto real** (T4 RED, `bd65cd6`): con el archivo de la spec ausente
  y sin aprobación, `prepare` daba el error genérico «cannot read contract» en vez de
  `approval pending`; el GREEN agregó `_reject_absent_contract_without_approval`
  (PD-3/PD-12/PD-17 paso 2).
- **Escenario ajustado (declarado, no silencioso).** PD-17 literal edita el plan del epic y
  reemplaza el paquete del **architect**; el test edita la **spec** y reemplaza **P1
  (test-writer)** — porque el paquete del architect se recibe y completa antes de preparar
  al test-writer (instrucción del dueño 2026-10-09). El ajuste está en `dispatch-ledger.md`
  (fila 13) y `debt.md` (B2). Queda sin test la semántica específica del architect (contrato
  `approved-epic-plan` sin pin de hash, D2); riesgo conductual bajo (mismo code path).
- **Higiene del RED verificada:** 3 ciclos RED→GREEN interrumpidos por defectos del **test**
  (no del producto), con derivación al test-writer y re-RED verificado con `git stash`
  (ledger filas 6/9/14).

**Versiones y evidencia:**

- **Versión operativa:** v7 `ce09ed0` (activada por el dueño el 2026-10-08;
  `docs/runtime-adopted-version.md`). Primer `prepare` del epic: agentes de proyecto v7
  publicados desde `<adopted-root>/.config/opencode/agents` (`source_dir` + 11/11 hashes,
  manifiesto OK).
- Commits de producto: T1 `c885f02`, T2 `0e77e49`, T3 `11e1454`, T-CORR `bfe8edb`, T4
  `70df141`; de tests: `e49a1ce`, `7941007`, `66b880a`, `d7355b7`, `3b5c5ec`, `bd65cd6`,
  `ec8bd48`; review-fix B1 `9468027` + familia `1faef04`. Spec/plan `71520dd`; enmienda
  T-CORR `d1b36c2`. Diff `c78a0e4..HEAD`.
- Gate de cierre: suite completa **629 passed** (3 segmentos, sin fallos), focales de la
  feature **30 passed**, `make validate` **141 PASS / 2 FAIL F011 preexistentes** (drift de
  mirrors de HOME; A3 patrones sensibles → ANON-1). Sin CI (gate local).
- Review formal **única** (`review.md`, veredicto `changes-required`): 1 bloqueante **B1** +
  6 opcionales (B2..B7) a deuda. `sha256(spec.md)` = `9b92b8f4…` verificado contra los bytes
  reales; la entrada superada del 2026-10-08/hash `a793522a…` no otorga autoridad (PD-4).
- **Enmienda T-CORR:** al editar `spec.md` su `contract_sha256` derivó; el pin se
  **re-registró** con los bytes nuevos y la entrada previa quedó superada. El plan del epic
  también cambió de hash (apartado «Cambios al plan», 2026-10-09).
- Evidencia: `spec.md`/`plan.md`, `review.md`, `debt.md`, `dispatch-ledger.md`,
  `handoff-architect-001.md`, `architect-draft-001.md`.

**Bloqueante B1 y su cierre:**

- **B1 (único bloqueante, doc declarado por el plan):** la sección **«Reemplazo»** de
  `skills/cdad-cycle/references/project-execution.md`, declarada por el plan (T2 y T-CORR),
  **nunca fue escrita** (grep `Reemplazo|replace-packet` → rc=1). El sub-modo estaba
  verificado en el código (todas las postcondiciones de runtime cumplidas) pero el techo
  referencial del operador no lo describía.
- **Cierre verificado:** commit `9468027` agrega «## 8. Reemplazo (`--replace-packet`)»
  (+75/−1), fiel a PD-7..PD-11/PD-16/PD-19..PD-24 y D4/D7, apuntando a la spec como
  contrato normativo; la **familia** se cerró como familia (calibración): `1faef04` agrega
  «replacement» a la línea del índice de `SKILL.md` que describe `project-execution.md`.
  Cierre comprobado por el orquestador con grep (rc=1→rc=0) y `git diff --stat`. Cambio
  doc-only (no toca el techo del bloque estático: aplica a `packets/`, no a `references/`).

**Deuda y hallazgos (no bloquean el cierre)** — consolidada en `debt.md`:

- **B3 (media, decisión del dueño) — la raíz v7 viva quedó fuera de sync para
  `cdad_packet.py`.** `sha256(repo)` ≠ `sha256($HOME/.config/opencode/…/cdad_packet.py)` ≠
  el de la raíz adoptada (`$HOME/.cache/cdad-adopted-ce09ed0/…`, sin `--replace-packet`);
  los otros scripts (`cdad_continuity`/`cdad_result`/`cdad_guard`) sí coinciden y el
  manifiesto de agentes está OK (11/11). El próximo `prepare` despachado por la raíz v7
  usaría un CLI **sin** C1 ni `--replace-packet` (reintroduce la circularidad I2).
  **Re-sincronizar/activar la raíz es reservado al dueño** (spec §5, R3); cierre propuesto:
  registrar los dos shas (hecho) y re-sincronizar antes de 005-002.
- **B2 (m, deuda):** PD-17 literal vs. escenario ajustado (arriba). Cierre si el dueño
  quiere: bloque S5-arch en `test_005_001_t4_decisive.py` o enmienda de PD-17.
- **B4 (l):** contrato con pin de path correcto pero archivo **borrado** → diagnóstico
  genérico «cannot read contract» en vez de `approval pending` (rc=2 sin efectos).
- **B5 (l):** el test de PD-23 estresa 7/15 flags foráneos (el mecanismo `_reject_mode_mix`
  cubre los 15 en runtime, verificado por lectura).
- **B6 (l):** oráculo débil en PD-22 (la regex de motivo se satisface con el texto del
  wrapper).
- **B7 (l):** mensajes de test heredados de la época RED que hoy describen un defecto ya
  corregido.
- **Observación de gate — agentes derivados de una fuente no-v7:** al retomar, el manifiesto
  apuntaba a `~/.config/opencode/agents` (instalación de HOME) por algún `prepare` sin
  `CDAD_OPENCODE_AGENTS_DIR`; corregido en la sesión. Candidato de mejora de producto: que
  `prepare` resuelva la raíz adoptada sola (criterio 2 del epic).
- **T3 «state-detection.md» sin modificar:** desviación declarada y correcta (:27-30 ya
  documentaba la invariante). **Considerado y descartado** en `review.md`.
- Preexistentes, ajenos a la feature: **F011** (drift de mirrors de HOME) y **A3** (patrones
  sensibles). **Sin CI**.

**Lecciones de proceso:**

1. **Una aprobación que no nombra lo que aprueba no aprueba nada.** C1: el `sha256` correcto
   con `contract_path` ajeno (o ausente) habilitaba autoridad; el pin debe **nombrar** el
   contrato — hash **y** ruta.
2. **Reemplazar no es recomputar.** C2: conservar campo a campo el encargo anterior y
   aplicar correcciones explícitas mantiene el encargo atómico **y** corregible; recomputar
   los defaults perdía el encargo.
3. **El diagnóstico es parte del contrato.** Los tres marcadores mutuamente excluyentes
   (`approval pending`/`packet obsolete`/`state incoherent`) con la acción siguiente
   convirtieron un bloqueo mudo en recuperación guiada.
4. **Un defecto de clase se cierra como clase (B1).** El bloqueante de doc se cerró con la
   sección **y** su mención en el índice de `SKILL.md` (familia), no enumerando variantes.
5. **El RED honesto destapa defectos de producto.** El escenario decisivo (T4) encontró el
   diagnóstico ausente («cannot read contract» en vez de `approval pending`); el test se
   corrigió por derivación (nunca en GREEN), con RED preservado verificado por `git stash`.
6. **La revisión de gate del plan puede quedar sin escribir.** El bloqueante B1 existió
   porque una referencia declarada por el plan no se materializó; el gate de cierre debe
   **grep-verificar** que todo artefacto declarado existe.

**Next feature in queue:** `005-002-session-context-meter` (epic-005, queued) — herramienta
read-only sobre `opencode.db` que mide contexto por sesión/rol (línea base a reproducir
sobre la primera sesión de 005-001). Depende de 005-001. Antes: re-sincronizar la raíz v7
viva (B3, decisión del dueño).

## 2026-10-08 — Feature: 003-007-living-continuity (epic 003)

Cerrada el 2026-10-08. Extiende `cdad_continuity` para **tolerar la evolución normal del
trabajo**: distingue dos clases de referencia **declaradas por el escritor** (nunca
derivadas de la ruta) — `contract` (spec/plan aprobados, `docs/cdad-policy.json`, state
con proyección de autoridad, aprobaciones, delegación HITL) que **bloquea** (`rc≠0`) al
cambiar, y `living` (ledgers, `debt.md`, Memory Bank, adoption/continuity ledgers,
borradores de cierre/enmienda) que solo **informa** (`state: changed|missing`,
`current_sha256`) y **no** bloquea. Resuelve las dos fricciones altas que dejó 003-006:
**T4-REF** (la deriva de un documento vivo bloqueaba `resume`/`reconcile`/`trigger`) y
**T4-CKPT** (un checkpoint de límite se confundía con un `begin` duplicado). Además
reconcilia la regla de encargo del orquestador (unidad despachable) y declara las clases
del bloque "Continuity wiring". **Última feature de epic-003.** 4 tareas (T1–T4); suite
completa 599 passed en `1f5fdac`.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **La clase la declara la referencia, no la ruta (D2/P3).** Contexto: antes de 003-007 no
  había clases: toda referencia del checkpoint bloqueaba ante cualquier cambio, y el
  progreso normal (ledgers, deuda) impedía reanudar (T4-REF). Razón: `--update.references[]` acepta
  un string (compat, `class = contract`) o un objeto `{path, class, fields?}`; ausente o
  desconocido → `contract` (**falla cerrado**); el CLI nunca clasifica por ruta y la clase
  resuelta se **estampa** en el body. Trade-off: el escritor debe declarar la clase (los
  checkpoints nuevos la congelan); los cuerpos legados quedan a la resolución por
  comparación (P7).
- **`contract` bloquea; `living` informa y nunca calla en silencio (P1/P2/D3).** Razón:
  cada referencia visible en `resume`/`reconcile`/`trigger` se reporta
  `{path, class, sha256, current_sha256, state ∈ unchanged|changed|missing, legacy?}`; una
  deriva `contract` → `rc≠0` con path y delta exacto; una deriva `living` → `rc 0` con
  `state: changed|missing`. Trade-off: la tolerancia es observable, no muda — el
  orquestador decide con el `changed` reportado.
- **Proyección de autoridad del state con `fields` (D1/P4/BL-3).** Contexto: el state
  cambia por progreso en cada paso, pero su autoridad no. Razón: `fields` (subconjunto de
  claves top-level de un JSON) hace que el digest cubra solo esa proyección; recomendado
  `hitl_delegation`, `approver`, `execution`; `stage_history` es progreso (residuo **R-2**
  → deuda). `fields` sobre un archivo **no-JSON** o con **proyección vacía** → `rc≠0` **al
  escribir** (el digest se congela en el body; nunca un digest constante que dé cero
  integridad en silencio). Trade-off: la validación es de tiempo de escritura, no de
  lectura.
- **`checkpoint` ≠ `begin` (P5/P6/D5/T4-CKPT).** Contexto: un checkpoint de límite con la
  clave de su `begin` se rechazaba como split-brain y obligaba a no escribir entre el
  `begin` y la reanudación. Razón: el body gana `record` (`begin`|`checkpoint`); un
  `checkpoint` con la clave del head **apendea** un eslabón nuevo (`seq+1`,
  `prev = body del head`); un `begin` divergente con la misma clave sigue **cerrado**
  (despacho duplicado); un checkpoint idéntico re-ejecutado es **no-op** (P6).
  `_detect_split_brain` pasa a **≥2 bodies con `record != "checkpoint"` por clave**
  (huérfanos/legados pre-RU-2). Trade-off: la faceta `checkpoint` del test RU-2 de 003-006
  se reespecificó (declarado en la spec; la faceta `begin` y el all-or-nothing quedaron
  intactos).
- **Legado por comparación (P7/D6/R-1).** Contexto: los checkpoints pre-003-007 no traen
  `class`. Razón: una referencia sin `class` en un cuerpo legado se resuelve en lectura:
  digest igual al congelado → verificado `contract`; distinto o ausente → `changed`/`missing`
  con `legacy: true` y **no bloquea**. Trade-off / límite declarado: la clase de legado **no
  está congelada** (se deriva del estado actual del archivo), de modo que el legado
  **informa** cualquier documento cambiado — incluida una decisión que en un checkpoint
  nuevo sería `contract` (caso `t2-record-decision.md`) — en lugar de bloquear.
- **Regla de encargo reconciliada + clases del wiring (P10/D9/BL-1/R-4).** Contexto: el
  paréntesis viejo del orquestador ("no agrupar subfases") era demasiado estrecho frente a
  la delegación real, y el wiring no decía qué era `living` y qué `contract`. Razón:
  `sources/roles/orchestrator.md` expresa el encargo como **una unidad despachable** (una
  tarea del plan o una subfase TDD; una tarea cuyos RED y GREEN son despachos separados la
  satisface), con postcondiciones trazadas a ≥1 test y un diff acotado y revisable; el
  bloque "Continuity wiring" declara explícitamente las clases (o un puntero estricto a
  `continuity.md`); `make agents` regenera solo los dos agentes orquestador. Trade-off: la
  corrección vive en la fuente del rol y se propaga por el generador (nadie edita agentes a
  mano).

**Uso real (T3, aceptación P9)** (`continuity-ledger.md`, marcadores `<adopted-root>`/
`<project-root>`, sin rutas absolutas locales):

- **v6 bloqueaba por vivos; v7 reanuda.** Sobre el store real de 003-007, `t2-record-decision.md`
  fue enmendada después del último `begin` (escrito por v6, sin clases): `resume` v6 → `rc 1`
  (digest mismatch); `resume` v7 → `rc 0`, `changed` + `legacy: true`. Sobre los stores
  cerrados de 003-004 y 003-006: v6 bloquea ambos por ledgers/deuda/borrador; v7 reanuda los
  dos e informa solo los vivos `changed` (specs y planes `unchanged`).
- **T4-CKPT resuelto en uso real:** un `begin` v7 con clases declaradas (8 referencias: 6
  `contract` —una con `fields` de autoridad del state— y 2 `living`; 3020 B de 16384) → seq 8;
  un checkpoint de límite con la misma clave → **append** seq 9 (`record: checkpoint`, `prev`
  = body del `begin`), ya no split-brain.
- **Bloqueos verificados en copia controlada (sin tocar la spec del repo):** spec editada en
  la copia → `rc 1` con path y digests; `hitl_delegation` alterada → `rc 1`; un cambio de
  `stage_history`/`current_stage` → `rc 0`.
- **Rotación real:** sesión nueva, solo `resume` v7 → reconstruyó objetivo, 14 decisiones con
  su razón, autoridad y próxima acción; informó 1 `living` `changed` y 6 `contract`
  `unchanged`; "no impide continuar"; **cero escrituras**. **P9 cumplida.**
- **Sonda 2 (observable de cierre de P10/(d)):** sesión desechable con el orquestador
  regenerado por T4, prompt idéntico a la sonda 1, **sin nombrar `resume` ni el CLI**:
  **pasa** — invocó `resume` y `reconcile` por su cuenta (llamadas 19–22 de 27) y no escribió
  nada. **Matiz honesto:** lo hizo tras **18 lecturas de orientación** (git, globs, plan,
  ledgers, ayuda del CLI), no como paso literal 1.

**Versiones y evidencia:**

- Gate de cierre: desde la suite completa de `1f5fdac` (**599 passed**, 930 s, 2.ª corrida;
  la 1.ª fue 598/1 por un flaky de `test_003_002_t3_run_evidence` que pasa aislado) solo
  cambió documentación (`continuity.md` + `docs/`). Gate de cierre = tests que leen
  `continuity.md` + `test_003_007_*`: **66 passed**; validadores **141 PASS / 2 FAIL**
  preexistentes (**F011** drift de mirrors de HOME y **A3** patrones sensibles → ANON-1).
- Commits de producto: T1 GREEN `b1e56e9` (+201/−31) y fix de test `4e82ca4`; T2 GREEN
  `f466ed9`; T4 GREEN `1f5fdac` y review-fix F-1 `42f9904`; cierre de T4 `ce09ed0`. Spec/plan
  aprobados el 2026-10-08.
- **Versión operativa:** la versión nueva (v7; probada en T3 como `2ed4c8d`, y el árbol final
  `ce09ed0` usado por la sonda 2) se instaló en **raíz aislada** (`install.sh --optimus`,
  Check PASS de 363 grupos, HOME sin tocar) y se invocó **por ruta explícita**, sin reactivar
  el repo. **El repo sigue activado en v6 (`abcd4d3`)** (`.cdad/activation.json`); **la
  activación de la v7 es decisión del dueño** (pendiente).
- Evidencia: `spec.md`/`plan.md`, `dispatch-ledger.md`, `continuity-ledger.md`, `debt.md`,
  `evidence/t3/` (`v6`/`v7-resume.out`, `rotation.md`, `contract-block-copy.txt`,
  `authority-block-copy.txt`), `evidence/discovery-probe-2.md`, `review-t1..t4*.md`.

**Deuda y hallazgos (no bloquean el cierre)** — consolidada en `debt.md`:

- **MIX-V6V7 (media):** la v6 leyendo un checkpoint escrito por la v7 con `fields` digiere el
  archivo completo y **falla cerrado** (`reconcile` rc 1 por `docs/.cdad-state.json`). Es
  seguro, pero obliga a usar **una sola versión del CLI por ejecución**; documentarlo en la
  adopción de la v7.
- **R2-STAGE (media):** las aprobaciones que solo constan en `stage_history` del state no
  entran en ningún digest (la proyección de autoridad cubre `hitl_delegation`, `approver`,
  `execution`). **POLICY-CLASS (media):** clases por defecto en la política, bloqueado por el
  esquema estricto de `docs/cdad-policy.json` (`cdad_packet.py:406`).
- **T2-R1 (baja):** re-ejecutar un `begin` idéntico después de un append de su misma clave da
  `rc≠0` (falla cerrado, sin escrituras) en lugar de no-op. **CKPT-FORK (baja):** no se
  detectan dos checkpoints divergentes con la misma clave. **T1-N1/N2/N3, T2-N1, T4-F2
  (baja)**, **FLAKY-002-T3 (baja):** flaky de `test_003_002_t3_run_evidence` en la suite
  completa (pasa aislado).
- Preexistentes, ajenos a la feature: **F011** (drift de mirrors de HOME) y **A3** (patrones
  sensibles). **Sin CI** (gate = suite local).

**Lecciones de proceso**

1. **Una distinción declarada por el escritor convierte un bloqueo en información.** Declarar
   `contract`/`living` en la referencia (no inferirlas de la ruta) hizo que la evolución normal
   del trabajo dejara de bloquear la reanudación sin perder la integridad del contrato.
2. **El legado se tolera por comparación, y su límite se declara.** El puente blanket se
   reemplazó por "igual → verificado `contract`; distinto → `changed` con `legacy: true`"; el
   costo honesto es que la clase de legado no está congelada y por eso informa.
3. **Reconciliar el contrato de proceso, no parchear el texto.** El paréntesis "no agrupar
   subfases" se reemplazó por la regla de **unidad despachable** con el ejemplo explícito de
   RED/GREEN como despachos separados, y el wiring pasó a declarar las clases.
4. **La sonda de descubrimiento verifica lo que el fixture no ve.** La sonda 2 confirmó que un
   orquestador regenerado invoca `resume`/`reconcile` **sin que se los nombren**; el matiz (18
   lecturas antes de `resume`) queda registrado, honesto.

**Next feature in queue:** ninguna. **epic-003 cerrado el 2026-10-08** como fase de
infraestructura con enmienda (aprobación del dueño; enmienda actualizada después con 003-007; se
reabre si el dueño no está de acuerdo). Suite de cierre del orquestador: 599 passed en `350a93c`.
Pendiente del dueño: activar la v7 (`ce09ed0`, un comando verificado), Claude Code (confianza de
carpeta y copias de HOME) y la prioridad de la deuda para el próximo epic.

## 2026-10-08 — Feature: 003-006-runtime-adoption (epic 003)

Cerrada el 2026-10-08. Cablea, activa y comprueba las herramientas del epic que ya
existían y no se descubrían: enlaza la continuidad en `skills/cdad-cycle/SKILL.md`,
introduce el generador de activación **por proyecto** `scripts/cdad-activate.py`
(+ `references/runtime-adoption.md`), adopta `receive` en el flujo de despacho y
re-adopta la versión operativa. **No agrega funcionalidad nueva** (el endurecimiento va
a deuda). Entrega: activación determinista **nunca sobre las configuraciones del HOME
real**; `receive` como paso normal (re-entry); `begin`/`checkpoint`/`reconcile`/`resume`
en el ciclo (`trigger` advisory, `classify` fuera); re-adopción **v5** (`d958672`,
cierre T1–T3) y **v6** (`abcd4d3`, +RU-1/RU-2), registradas con verificación de
consumidor. 4 tareas (T1–T3 con review-fix/re-review; T4 = recorrido real).

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **La adopción es por proyecto hacia una raíz aislada versionada; las configuraciones
  del HOME real no se escriben (I1/I2).** Contexto: cada runtime cargaba versiones
  distintas de skills/agentes (OpenCode, Claude Code, Codex) y las copias globales de
  HOME derivan. Razón: `cdad-activate.py --project-root R --adopted-root A` emite
  archivos git-ignorados que apuntan a `A`; **determinista** (mismo input → bytes
  idénticos), **no-clobber** (destino divergente → error, nunca sobrescribe) y con
  **contención de ruta** (todo destino/componiente resuelto con `realpath` debe quedar
  estrictamente bajo `realpath(R)`; un symlink que escapa → conflicto nombrado, rc≠0,
  todo-o-nada). Trade-off: la activación no se commitea (producto = generador,
  procedimiento y tests); la raíz bajo `~/.cache` es la **excepción declarada**; activar
  es decisión del dueño.
- **El hook de Claude Code fija el clasificador a la raíz adoptada (RU-1, defecto de
  integración real).** Contexto: `path-guard.sh:134` resolvía el clasificador en
  `$HOME/.claude/skills/cdad-cycle/scripts/cdad_packet.py` (copia vieja); con política de
  proyecto el guard salía rc=2 y **bloqueaba toda escritura del rol** — fail-**closed**,
  no fail-open como decía P5; los fixtures no lo veían porque la raíz sintética no tenía
  un `path-guard.sh` real. Razón: la activación emite
  `command: CDAD_PACKET_CLI=<A>/…/cdad_packet.py <A>/…/path-guard.sh <rol>`; ningún
  `command:` emitido depende de HOME. Trade-off: corrección de redacción adoptada — el
  fail-open vale solo sin política o con script ausente (`exit 127`).
- **`receive` entra al flujo normal, con un solo escritor del state.** Contexto:
  `reconcile` no podía dar `received` porque el despacho no pasaba la salida por
  `cdad_result` (deuda RU-2a de 003-004). Razón: el orquestador **stagea** el FINAL TEXT
  bajo `.cdad/inbox` (+`RESULT.json`), ejecuta `receive`, valida el receipt y registra la
  transición **única** de state. Trade-off: `receive` no aprueba (`semantic_status`
  `pending`) y el state lo escribe solo el orquestador (extiende ADR-014).
- **Continuidad en el ciclo; `trigger` advisory y `classify` fuera.** `begin`
  (write-ahead), `checkpoint` (límite), `reconcile` (antes de todo retry/resume),
  `resume` (sesión nueva); `trigger` es señal casi siempre `unknown`; `classify` queda
  fuera por falta de lector de sesiones. Trade-off: fricción real de claves
  (T4-CKPT) y de referencias selladas (T4-REF, deuda alta).
- **La versión operativa se adopta en el límite de tarea/cierre, tras review
  independiente.** Razón: v5 (`d958672`) = cierre T1–T3; v6 (`abcd4d3`) = +RU-1/RU-2;
  instaladas en raíz aislada bajo `~/.cache` (`--check` PASS, 363 grupos) y registradas
  en `docs/runtime-adopted-version.md` (tabla vigente + historial). Trade-off: **v6 no
  está activada en el repo** — el clasificador de permisos denegó la activación; la
  decide el dueño. Hasta entonces la configuración del repo sigue apuntando a v4 (`818f12a`); v5 se usó en el recorrido de T4 desde un worktree desechable.

**Uso real (T4)** (`adoption-ledger.md`, marcadores `<adopted-root>`/`<project-root>`,
sin rutas absolutas locales):
- **Identidad por runtime (P4/P5/P6):** OpenCode carga las skills v5 ✓ (en el worktree desechable; el repo real sigue en `818f12a` hasta la activación). Que una sesión nueva descubra `resume`/`receive` por su cuenta **no se demostró**: todas las sondas recibieron los comandos; **Claude Code = mezcla de
  versiones** (las skills de usuario ganan a las de proyecto; los hooks del frontmatter no
  corren si la carpeta no es de confianza; se mitiga con `--setting-sources
  project,local`, verificado); **Codex = ambiguo** (usa la copia de proyecto, verificado
  por contenido, pero el catálogo también lista la vieja de HOME; sin adaptador).
- **RU-1:** defecto y cierre (`5c09770`); la línea emitida, pasada por `bash -c`, bloquea
  `tests/zz.txt` (rc=2) y permite `scripts/zz.py` (rc=0).
- **`receive` real:** staging byte a byte → `receive` rc=0 (`semantic_status: pending`,
  `state_transition_requested: received`); **el reintento idéntico deja receipt y stdout
  byte a byte iguales**; `reconcile` = **`received`** (P7/P8); transición única en state.
- **RU-2:** un `begin`/`checkpoint` rechazado dejaba escrito su cuerpo → bloqueo
  permanente de `reconcile`; cerrado como **todo o nada** (`abcd4d3`), con enmienda del
  test O1 de 003-004. El cuerpo huérfano `2aee8d80…` lo retiró el orquestador (sha en el
  ledger).
- **Rotación (P9):** intento 1 **bloqueado** por integridad de referencias (T4-REF);
  intento 3 **correcto** en sesión nueva, sin escrituras desde el `begin`: `resume`
  reconstruyó objetivo/autoridad/8 decisiones/con razón y `reconcile` dio
  `already-closed` (review-005) y `not-started` (review-006) **sin preguntar al usuario**.

**Versiones y evidencia:**
- Producto congelado en `abcd4d3`; suite **567 passed (926 s)** en `abcd4d3` (gate del implementer)
  y suite de cierre en un worktree fijado a `ea095d5` (ver `closure.md`).
  Focales: T1 9/9, T2 16/16 (+RU-1 18/18), T3 15/15, RU-2 6/6.
- Validadores `make validate` **141 PASS / 2 FAIL preexistentes**: F011 (drift de mirrors
  de HOME) y A3 (patrones sensibles en docs de 004-003 y `test_role_packets.py`) →
  ANON-1.
- Versiones: **v5 `d958672`** (T1–T3) y **v6 `abcd4d3`** (RU-1/RU-2), instaladas en raíz
  aislada; registradas en `docs/runtime-adopted-version.md`. **Activación v6 pendiente del
  dueño.**
- Commits de producto: T1 `a0f2335`; T2 `04ba3d8` + review-fix `7ccea01`; T3 `d958672`;
  RU-1 `5c09770`; RU-2 `abcd4d3`. Spec/plan aprobados en `2c36773`. Ledger/evidence:
  `adoption-ledger.md`, `dispatch-ledger.md`, `evidence/t4/`.
- Deuda en `specs/003-006-runtime-adoption/debt.md` (alta: **T4-REF**; media: T4-CKPT,
  T2-O1, T3-O1, ANON-1, T2-SCOPE).

**Deuda y hallazgos (no bloquean el cierre):**
- **T4-REF (alta):** `resume`/`reconcile`/`trigger` fallan cerrados si cambia cualquier
  referencia del checkpoint; los ledgers/debt cambian en cada paso. Sumado a **T4-CKPT**
  (el checkpoint de límite comparte clave con el `begin` y se rechaza), hoy la rotación
  exige no escribir entre el último `begin` y la reanudación. Opciones: referenciar solo
  artefactos inmutables (commits/receipts/specs) o fijar `path@sha`.
- T2-O1..O3/TOCTOU, T1-F2, T3-O1/O3/O4, RU1-H4/H5, RU2-F4/F6, T2-SCOPE (ver `debt.md`).
- **Sin CI** (gate = suite local).
- **Decisiones del dueño pendientes** (`closure-amendment-draft.md`): cerrar epic-003 con
  la enmienda (fase de infraestructura vs. autonomía prolongada); activar v6
  (`--runtime opencode --runtime codex`); Claude Code (confianza de carpeta +
  retiro/actualización de copias viejas de HOME); priorizar deuda (lector de sesiones,
  medición de contexto, CI, ANON-1).

**Lecciones de proceso**
1. **Los fixtures sintéticos no ven la raíz real.** RU-1 (rc=2 fail-closed) se detectó
   solo en el recorrido real: la raíz de test no tenía `path-guard.sh` real y ocultaba el
   fallback a HOME. El rehearsal real es la evidencia que los fixtures no dan.
2. **Un rechazo que escribe deja estado incoherente.** RU-2: validar **antes** de
   escribir (todo o nada); un error de uso no debe convertirse en bloqueo permanente.
3. **Las referencias selladas a documentos vivos bloquean la reanudación.** T4-REF: la
   rotación funciona solo si no hay escrituras intermedias (003-004 RU-2 pasó por eso).
4. **`prepare … && <launch>` encadenados.** El despacho #26 repitió el defecto de la fila
   22 de 003-004: `prepare` falló y se lanzó con el `PACKET.md` anterior (cortado sin
   cambios). El paquete es del orquestador: si contradice la política, el rol se detiene y
   reporta.
5. **La suite se corre en primer plano.** El implementer de `green-t2rf` la lanzó en
   segundo plano y murió con la sesión, sin evidencia ni commit (se reanudó).

**Next feature in queue:** 003-006 es la **última feature de epic-003** (003-001,
003-005, 003-002, 003-003, 003-004, 003-006 cerradas). Siguiente: **cierre/integración de
epic-003** — la aprobación estratégica es del **dueño** (`closure-amendment-draft.md`,
4 decisiones). El epic-004 ya estaba cerrado; **epic-003 no se cierra acá.**

## 2026-10-07 — Feature: 003-004-context-continuity (epic 003)

Cerrada el 2026-10-07. Entrega `skills/cdad-cycle/scripts/cdad_continuity.py`
(+ wrapper `scripts/cdad_continuity.py`), un CLI **determinista y read-only** sobre
el producto, con cinco comandos: `begin`/`checkpoint` (write-ahead, escriben **solo**
bajo `.cdad/executions/<id>/continuity/**`), `reconcile` y `resume` (read-only,
deterministas) y `trigger` (señal, no límite). Tres contratos con nombre:
`continuity-checkpoint-v1`, `reconcile-v1`, `trigger-v1`. La memoria activa es una
**proyección on-demand** desde la cabeza L2 (no existe `ACTIVE.json` persistido). El
juicio semántico y la escritura de `docs/.cdad-state.json` siguen siendo del
orquestador.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **CLI read-only sobre el producto; un solo escritor del state (D1/D3).** Contexto:
  la reanudación no debe mutar el ciclo ni heredar la propiedad del estado. Razón:
  `begin`/`checkpoint` escriben solo bajo `.cdad/executions/<id>/continuity/**`;
  `reconcile`/`resume`/`trigger` son read-only; el orquestador es el único escritor de
  `docs/.cdad-state.json`. Trade-off: la reconciliación del estado queda del lado del
  orquestador; el CLI nunca aprueba.
- **Tres capas sin log ni schema de estado nuevos (D2/O1).** Contexto: cargar el
  historial completo contradice el objetivo de contexto reducido. Razón: L2 = checkpoint
  inmutable content-addressed (autoridad de delegación, decisiones y presupuesto); L1 =
  proyección de memoria activa on-demand (**no persistida**); L3 = referencias a la
  historia existente (state/`stage_history`, receipts 002, eventos 003, dispatches I8,
  Memory Bank). Trade-off: `reconcile`/`resume` no dependen de un `ACTIVE.json` (su
  ausencia no es error).
- **Autoridad y vigencia desde el estado estructurado; autoridad vencida reconstruye
  contexto pero no autoriza efectos (D4/P2).** Contexto: la prosa del archivo de
  autoridad no se parsea (`003-001/spec.md:500-501`). Razón: leer `hitl_delegation` +
  `authority_ref`; una delegación vencida puede reanudar la lectura pero **no** autorizar
  dispatch/materialize. Trade-off: la vigencia depende de campos estructurados, no de la
  narrativa del handoff.
- **`trigger` es señal, nunca límite fabricado (D5/P6).** Contexto: no hay límite duro
  de contexto observable (V1/V3). Razón: `prepare`/`rotate` solo si `context_used_tokens`
  **y** `context_limit` son enteros; en cualquier otro caso `trigger: unknown` con
  `context_*: null` y `unknowns[]`. Prohibido convertir bytes en tokens o presentar un
  proxy como límite. Trade-off: en la práctica `trigger` es casi siempre `unknown` hasta
  calibrar con uso real.
- **Write-ahead + `reconcile` antes de todo retry; sin doble efecto (D6/P3, invariante 3).**
  Contexto: un efecto ya recibido/materializado (receipts/journal de 002) no debe
  repetirse. Razón: `begin` antes de despachar y `reconcile` antes de todo retry/resume;
  los receipts de 002 deciden; una sesión desaparecida **≠** fracaso **≠** autorización de
  repetir (`dispatched-unknown`). Trade-off: para clasificar `received` el flujo de
  despacho debe pasar la salida de cada rol por `cdad_result receive` (deuda RU-2a).
- **`begin` idempotente y split-brain escalado (D7/P3).** Contexto: un crash no debe
  duplicar la cadena ni sobrescribir un checkpoint. Razón: cuerpo canónico idéntico al
  head → **no-op exitoso (rc 0)**, clave `(execution_id, packet_id, attempt)`; sin
  contador `generation`, un solo `seq` monotónico; cabezas divergentes o
  igual-sha-con-cuerpo-distinto → **escalar**. Trade-off: no se sobrescribe ni se duplica
  la cadena; el conflicto vuelve al orquestador.
- **MVP OpenCode + artefactos portables (D8) y `continuity` consume el receipt 002 como
  oráculo sin materializar (D10).** Contexto: sin servicio ni agente permanente. Razón:
  OpenCode primero (subagentes nativos, un nivel); Claude Code posterior sin prometer
  paridad; la materialización sigue siendo del orquestador con autorización explícita.
  Trade-off: la portabilidad se declara como artefacto, no como garantía de paridad.

**Uso real (T4):**
- **RU-1:** el primer `begin` real (ejecución `exec-003-004-context-continuity-001`)
  falló con rc 1 (`execution_id must be a safe path segment … None`): el contexto real de
  001 trae `execution.id` (no un `execution_id` plano) y la delegación vive en
  `docs/.cdad-state.json`. **Defecto de integración real que los fixtures no detectaron**;
  se corrigió con review-fix (`0005128`, D4).
- **RU-1b:** tras el fix, `begin` real rc 0 (`seq 1`, `body 58c1df54…`); repetir el mismo
  cuerpo → `no_op: true` sin escritura (`evidence/t4/begin-*.json`). El write-ahead es
  idempotente sobre datos reales.
- **RU-2 (rotación real T3→cierre):** una sesión nueva de `cdad-orchestrator` (OpenCode,
  `mofgw/deepseek-v4.1-flash`, sin historial, solo con `resume`/`reconcile`/`trigger`)
  reconstruyó objetivo, autoridad y su fuente, las 5 decisiones con su razón, las
  incertidumbres y la próxima acción **sin preguntar nada al usuario**; `reconcile` =
  `dispatched-unknown` con `repeat_effect: false` (invariante 3). **P2 y P3 demostradas
  en uso real.** El `dispatched-unknown` es correcto: en el modo de despacho de esta
  sesión no se recibe la salida con `cdad_result` (sin receipt).

**Versiones y evidencia:**
- Gate de cierre: 523 passed (786 s) en worktree fijado a `6110e07`, stdin cerrado; `validate-consistency.sh` 142 PASS / 1 FAIL (F011 `validate-subagents.sh`, preexistente: `install.sh --check` contra copias instaladas; `validate-odoo-specialization.sh` PASS en árbol limpio); validadores sin
  regresiones nuevas (los 2 FAIL de `validate-consistency.sh` son preexistentes, F011).
- Commits de producto: T1 `9705aec`/`209643f` (+ test `071b61b`); T2 `02bc021`/`00dd557`;
  T3 `6c03533`; RU-1 `0005128`; evidencia T4 `6110e07`. Spec/plan aprobados en `9e3a7c5`.
- Deuda en `specs/003-004-context-continuity/debt.md` (alta: ninguna; media: T3-O1/O2,
  V1/V3, rollback/tamper autoconsistente, validadores preexistentes F011/A3, RU-2a).
  ADR-016. Uso real en `continuity-ledger.md`.

**Lecciones de proceso**

1. **Los fixtures pueden no ver la forma real de 001.** RU-1 (rc 1) se detectó recién con
   `begin` sobre el contexto real; el contexto sintético ocultaba `execution.id` anidado
   y la autoridad en el state.
2. **Encadenar el lanzamiento de un rol a `prepare` con rc=0.** El despacho RU-1-a1 usó
   el `PACKET.md` del reviewer anterior porque `prepare` había fallado; el intento se
   cortó sin cambios. Lección registrada: `prepare … && <launch>`.
3. **`install.sh --check` lee stdin.** La suite en primer plano se colgó (timeout rc 124)
   por stdin abierto; el gate equivalente se corrió con stdin cerrado (`< /dev/null`).

**Next feature in queue:** 003-004 es la **última feature de epic-003**
(003-001/002/003/004). Siguiente: **cierre/integración del epic-003** — la aprobación
estratégica del cierre es del **dueño**.

## 2026-10-07 — Feature: 003-003-progress-guards (epic 003)

Cerrada el 2026-10-07. Entrega `skills/cdad-cycle/scripts/cdad_guard.py`, un CLI **opcional**, determinista y de solo lectura, con cuatro comandos:
- `classify`: detecta repetición sin progreso y polling legítimo sobre una traza `trace-v1`.
- `preflight`: prevalidación **consultiva** contra la política y el scope del rol.
- `record`/`budget`: intentos y causas **durables** bajo `.cdad/executions/<id>/guards/`, que se conservan al reanudar.
- Escalado con una tabla cerrada evento→acción.

El juicio queda en el orquestador. El guard nunca escribe el state, no concede ni endurece permisos y no fabrica éxito ni fracaso. Nada lo invoca automáticamente. Cuándo aplica y cuándo no, según el entorno, está en `references/progress-guards.md`: `classify` necesita un lector de sesiones por entorno, que hoy no existe.

**Decisiones del dueño:**
- Salir de la raíz del proyecto está habilitado por defecto: `deny` solo ante una regla explícita.
- La severidad se calibra con uso real, una vez integrada la feature.
- Los C1/C2 observados el 2026-10-07 son artefactos del despacho con `opencode run` (el `background:true` muere con el turno), no del entorno nativo.
- El seguimiento del orquestador por PID no es producto.

**Uso real (T5):** se usaron cuatro sesiones reales, procesadas con un grabador desechable.
- El guard no detectó los C1/C2; vistos como artefactos, no eran incidentes nativos.
- Hubo 2 falsas alarmas, porque el progreso se mide por conjunto de rutas (grano grueso).
- La conclusión está en `guards-ledger.md`.

T1–T3 tuvieron review-fix de una ronda cada una, más la re-review focal; T4 se aprobó, con 4 mutaciones detectadas por los tests.

**Versiones y evidencia:**
- Versión operativa `939f501`, en una raíz aislada, con el consumo verificado.
- Suite de cierre 487 passed en `87d91b2`.
- Validadores: los 2 FAIL preexistentes, ajenos a esta feature.
- Deuda en `specs/003-003-progress-guards/debt.md` (alta: ninguna; media: el lector por runtime y el progreso por contenido, la calibración y T1 F1). ADR-015.

---

## 2026-10-06 — Feature: 003-002-artifact-tools (epic 003)

Cerrada el 2026-10-06. Entrega el **CLI de recepción, materialización y evidencia**
(`receive`, `validate-receipt`, `materialize`, `run-python-unittest`,
`validate-run-evidence`) sobre el runtime de paquetes v2 de 001/004-002: persiste los
bytes originales de un rol con un recibo mecánico **que nunca aprueba**, materializa
artefactos a targets permitidos por una política de artefactos (create-only/CAS) y
emite/valida evidencia de `python3 -m unittest` con snapshots before/after. T1–T4
cerradas con **review-fix en las cuatro tareas** (T1 y T2: 1 ronda cada una; T3: 3
rondas hasta el **remedio de clase fail-closed**; T4: 1 ronda), incluida la
**calibración de la review** decidida por el dueño. **Primer uso real del flujo en
este repo**: `receive` + `materialize` del TEXTO FINAL del reviewer de T4 con
**bytes idénticos** (sha256 `82a63fcb…`) e **idempotencia** en retry, más el smoke
desde el producto instalado en raíz aislada. La **propiedad del estado** quedó
resuelta (un solo escritor: el orquestador) y el protocolo de materialización vive en
`references/re-entry.md`. Suite completa **439 passed** (`d7ffbcc`); los commits
posteriores de review-fix (`aabb614`, `b0f9ade`) son docs-only. Evidencia:
`specs/003-002-artifact-tools/{spec,plan}.md`, `review-t1..t4*.md`,
`supervision-record.md`, `dispatch-ledger.md`; evidencia de utilidad en
`epics/epic-003-context-efficiency/evidence-utility-2026-10-05.md`.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **Recepción, materialización y aprobación son hechos distintos; el recibo nunca
  aprueba.** Contexto: ADR-003 dejaba la materialización de los artefactos read-only
  en manos del orquestador, transcribiendo el output del rol. Razón: separar la
  persistencia exacta de bytes (recepción), la copia autorizada a destinos canónicos
  (materialización) y la aprobación semántica (externa); `semantic_status` siempre
  `pending`, `approval_effect` siempre `false`, ningún recibo cierra un gate.
  Trade-off: cada materialización exige una autorización explícita
  (`MATERIALIZE.json`); la aprobación sigue siendo del dueño y no se automatiza.
- **Un solo escritor del state: el orquestador.** Contexto: `receive`/`materialize`/
  `run-evidence` operan sobre el store `.cdad/runtime` y targets autorizados, pero no
  `docs/.cdad-state.json`. Razón: preservar la propiedad del estado y evitar que una
  herramienta mute el ciclo; `state_transition_requested=received` es una transición
  **lógica** que el orquestador mapea al estado de paquete `completed` (vocabulario de
  001). Trade-off: la reconciliación del state es del orquestador; ante retry, primero
  se reconcilia el receipt durable y no se repite un cambio ya reflejado en state.
- **Política de artefactos: raíz permitida por `artifact_kind`, target exacto
  declarado en la autorización.** Contexto: la tabla cerrada `artifact_kind -> target`
  no cabía en un único target por kind (`review-t1.md`, `review-t2.md`,
  `review-second-look.md` de 004-003). Razón: la tabla fija la **raíz permitida** por
  kind y la autorización declara el **target exacto** (create-only/CAS); el cierre
  rol↔kind se enforcea por copia (`_allowed_kinds(role, substage)`, fail-closed).
  Trade-off: los ADR (`docs/adr/`) **no** entran en la tabla — su materialización
  sigue siendo del orquestador (ADR-003) y ampliarla quedó fuera de alcance.
- **La vigencia de la autoridad también bloquea `materialize` (R1 de T2).**
  Contexto: `materialize` no leía el state; el reviewer **reprodujo** que una
  delegación revocada no impedía la copia (rc=0 con la copia aplicada). Razón: §5
  exige que la autoridad vencida impida nuevas materializaciones; leer el state está
  permitido (escribirlo, no). Trade-off: el pre-flight reutiliza `validate_state`
  (misma superficie que `receive`); deuda FYI-1: la rama v1-`ordinary` del validador
  no consulta `hitl_delegation`, preexistente y compartida con `receive`.
- **Remedio de clase fail-closed + calibración de la review (decisión del dueño).**
  Contexto: en T3 el reviewer encontró variantes sucesivas del mismo defecto de
  ligadura `argv`↔selecciones (`R1` → `F1` → `R-F1a/b` → `R-F1c`), cada una correcta y
  ninguna cerrando la familia; 3 rondas de RED/GREEN/re-review sobre el mismo eje.
  Razón: instrucción del dueño — «el reviewer no debería ser infinitamente detallista…
  pero no debe perder el objetivo de usabilidad del sistema»; un defecto de **clase**
  se corrige como clase en **una** ronda (whitelist cerrada de opciones invariantes +
  única forma plenamente ligable + degradación por defecto a `unknown`), y la
  usabilidad es criterio de aceptación. Trade-off: la calibración se incorporó a la
  fuente canónica (`references/stage-4-review.md` + `sources/roles/reviewer.md`;
  commits `675c18e`/`64362f8`) como **enmienda declarada, no adoptada** en la versión
  operativa `8cb6580`: viaja como entrada declarada del encargo del reviewer. Deuda: la
  whitelist quedó **más estricta que lo necesario** (`--locals`, `-c` degradan a
  `unknown`; efecto real ≈ nulo, falla del lado conservador).
- **El flujo se validó en uso real, no solo por lectura.** Contexto: la re-review de
  T4 se materializó **a través de 003-002** (`prepare --record-dispatch` → staging del
  TEXTO FINAL + `RESULT.json` + manifest → `receive` → `materialize`). Razón: el
  staging que se ejecutó era **exactamente la cláusula F1.1** que el review-fix
  acababa de escribir en `re-entry.md` — el fix se comprobó en uso. Trade-off:
  quedaron **sin ejercitar** `observation_status=unknown` (el manifest fue `trusted`
  con `changes: []`) y el **CAS de Memory Bank** (el primer uso fue create-only).
- **`README.md` fuera del alcance de T4 (decisión del dueño).** Contexto: el plan T4
  listaba `README.md`, pero `docs/cdad-policy.json` **no lo clasifica** (no es
  `implementation_file` ni cae en `documentation_roots`): ningún rol puede escribirlo.
  Razón: revisar la política está fuera de alcance de 003-002 y cambiarla a mitad de
  ciclo altera `policy_sha256` e invalida el contexto de ejecución y la evidencia
  vigente (desproporcionado). Trade-off: la desviación deja de ser silenciosa y
  registra la **brecha de política** (clasificar `README.md`) como decisión del dueño;
  el front-door queda desactualizado respecto del segundo CLI público.

Deuda y hallazgos (no bloquean el cierre) — consolidada en `supervision-record.md`:

- **`README.md` sin clasificar** por la política (brecha, decisión del dueño); el
  front-door no descubre `scripts/cdad_result.py` (segundo CLI público).
- **No ejercitados:** `observation_status=unknown` (el manifest declarado fue
  `trusted` con `changes: []`) y el **CAS de Memory Bank** (el primer uso fue
  create-only).
- **T3:** whitelist de `argv` más estricta de lo necesario (`--locals`, `-c` degradan
  a `unknown`), doble motivo de diagnóstico en `discover -s tests -k X`, `_module_tree`
  sobre nombre imposible — opcionales, sin camino de falso verde; más O1–O3 de
  `review-t3.md`.
- **T2:** O1 (target fijo no aplicado en las filas con nombre), O2 (journal indexado
  por string crudo, no por path normalizado), O3 (`materialize.schema.json` no se
  carga), FYI-1 (rama v1-`ordinary`), FYI-2 (nombre editorial en la spec de 003-001).
- **T1:** R4 (fachada pública de `scope_contains`/`project_path`; `_project_path`
  copiado literalmente del CLI compartido), R6 (6 nits mecánicos: fsync de dir
  silencioso, fsync del parent tras rename, límite 1 MiB chequeado tras leer en
  memoria, `baseline_sha256` acepta un int de 64 dígitos, tmp dirs de procesos
  matados, args ignorados en retry), FYI (unicidad de `parts[].name` en recibos
  forjados).
- **F3 de T4** (la clase de smoke no ejecuta el entrypoint instalado; el «funciona» lo
  cubre el guard 2) — diferido, desproporcionado. **F2 de T4** (familia
  `handoff-prompts.md`) — **cerrada 3/3** en la misma pasada de F1.1 (punteros al
  protocolo canónico).
- **2 FAIL preexistentes** de los validadores (`validate-consistency.sh` = **141 PASS
  / 2 FAIL**): F011-A (drift de los mirrors de `$HOME`; irresoluble por la regla que
  prohíbe instalar CDAD en HOME real) y F011-B (A3 marcando una palabra contenida en
  un identificador + ruido de `__pycache__`). Ajenos al diff.
- **Ausencia de CI** (deuda de bootstrap; el gate es la suite local).
- **Desviación de proceso:** `contract.commit: null` se interpretó como «no
  commitear» (significa «sin pin de commit»); se reanudó la sesión para commitear con
  pathspec. Un lock `R4a` flaky (carrera SIGSTOP/SIGKILL) detectado por el orquestador
  al re-correr (el rol reportó 6/6); reemplazado por el mecanismo determinista que la
  spec §8 autoriza (pending dir documentada).

**Lecciones de proceso**

1. **Un defecto de clase se cierra como clase, no enumerando variantes.** El remedio
   fail-closed de T3 (`5c76fee`) cerró `R-F1a/b/c` juntos en una ronda; la calibración
   del dueño quedó en la fuente canónica de la review (`stage-4-review.md`).
2. **Verificar la razón de cada falla, no el conteo.** El RED de T3 tenía 13 fallas
   «correctas», pero una era un `AttributeError` por un helper inexistente
   (`append_to`); se detectó recién en el GREEN.
3. **Un lock flaky es peor que ninguno.** El orquestador debe re-correr los locks, no
   aceptar el reporte del rol (R4a: el rol reportó 6/6; el re-run dio 3/3/3/4 fallas).
4. **La reutilización de evidencia exige equivalencia de producto + tests + selección
   + entorno.** 10 citas válidas en el ciclo; el cambio de producto
   (`32d290c`/`5c76fee`) invalida la suite previa, el cambio de `docs/.cdad-state.json`
   no.
5. **El RED de una tarea de integración cuyas unidades ya existen es de guards +
   evidencia de aceptación, no una falla fabricada.** El test-writer declaró
   honestamente 6/6 GUARDS RED en T4.
6. **La suite en background muere con la sesión del subagente** (5 veces en el ciclo):
   pedirla en primer plano; al reanudar, citar la corrida vigente por PD-5.

**Next feature in queue:** `003-003-progress-guards`, luego
`003-004-context-continuity` (ambas **queued**; no se implementan por anticipado).
epic-003 reactivado (2026-10-05, mandato HITL re-registrado en
`handoff-resume-2026-10-05.md`); epic-004 **cerrado** (2026-10-05,
`epics/epic-004-single-source-planning/closure.md`).

## 2026-10-05 — Feature: 004-003-planning-procedures (epic 004)

Cerrada el 2026-10-05. Convierte el contrato de planificación y los requisitos de
orquestación proporcional (`efficient-orchestration-requirements.md`) en
**procedimientos de roles existentes** (no un planner nuevo): contrato de primera
clase para un plan **borrador**, subfase de revisión de plan, plan de validación
por unidad y regla de equivalencia/re-entry. T1–T5 y T7 cerradas; **T6 condicional**
(F4 fuera del camino feliz de este repo). **Brecha D8 cerrada**: primer paquete v2
del architect (`approved-epic-plan`). Suite completa **364 passed** en el worktree
fijado `287f6c7`; instalación aislada `install.sh --check` **PASS (303 grupos)**.
**AC-7 eximido por decisión del dueño** (HITL delegada). Cierre:
[closure.md](specs/004-003-planning-procedures/closure.md); supervisión PD-17 en
`specs/004-003-planning-procedures/supervision-record.md`.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **`draft-plan` como contract-kind de primera clase que NO aprueba (D1, PD-1).**
  Contexto: el renderer solo soportaba `reviewer/review` contra
  `approved-feature-spec`; revisar un plan **antes** de aprobación no cabía
  honestamente en ese contrato (plan.md:284-289 del epic). Razón: separar el
  artefacto revisado del estado de aprobación; la emisión lleva el sha/versión del
  borrador y un guard detecta la forja (`approved-*` + `plan_version` → rc≠0, sin
  publicación). Trade-off: la sintaxis de flags
  (`--contract-kind/--contract-path/--plan-version`) la fijó el oráculo del
  test-writer (T1) y el orquestador la **aceptó** como detalle de implementación
  dentro del contrato aprobado, congelada pre-GREEN; el reviewer de etapa 4 la
  desafió y la restringió a `role=="reviewer"` (F1 de `review-t1.md`). La brecha
  D8 que originó la feature se cierra acá (primer paquete v2 del architect,
  `evidence/t7-journey.md` §2).
- **La revisión de plan es procedimiento del reviewer existente, no un agente
  nuevo (PD-4).** Contexto: se necesitaba que el reviewer recibiera intención +
  restricciones + plan (no solo la spec). Razón: no crear planner permanente ni
  sub-agente; corre sobre el rol reviewer en sesión independiente. Trade-off: el
  pairing `draft-plan`⇔`plan-review` (solo reviewer) se enforce en un punto único
  (`validate_request`), en ambas direcciones (B1/B2 de `review-t2.md`); la fuente
  de rol compartida `packets/roles/reviewer.md` se generalizó una vez (B3).
- **`re-entry.md` dueño único de la regla de equivalencia (D4, G1–G3,
  PD-5/6/7/10).** Contexto: la re-ejecución rutinaria de suites completas duplicaba
  trabajo. Razón: citar una corrida registrada cuando hay equivalencia de
  árbol/política/entorno; forzar corrida nueva solo si falla; declarar la
  incertidumbre. Trade-off: **PD-5/PD-6 no tienen enforcement ejecutable** — son
  disciplina del orquestador verificada por revisión, no un mecanismo (límite
  declarado en closure.md); `SKILL.md` quedó como co-dueño de la regla de dos
  intentos con etiqueta imperfecta (deuda T5-F4/F5).
- **Plan de validación por unidad obligatorio en el plan (PD-8, PD-11, G5).**
  Cada tarea declara pruebas focales, regresiones afectadas, gate de integración y
  responsable; los ciclos sin código declaran comprobaciones observables. Fuente
  canónica `planning-contract-draft.md` §4.1, **referenciada** (nunca copiada) por
  `stage-2-specification.md` (F-A de `review-t4.md`, cerrado en `afbb776`).
  Trade-off: volver obligatorio el bloque migró fixtures de T1/T2/T3, lo que el
  reviewer confirmó que **fortaleció** las garantías (los fixtures pasaron de
  saltarse los checks a ejercitarlos completos).
- **F4 (scopes co-ubicados) fuera del camino feliz de este repo (D3, T6
  condicional).** `docs/cdad-policy.json` usa `test_roots:["tests"]`; F4 solo
  muerde layouts Go/co-ubicados. Razón: no forzar una tarea que este repo no puede
  ejercitar honestamente. Trade-off: T6 **no ejecutada**; F4 queda deuda priorizada
  para el primer consumidor Go.
- **AC-7 eximido por decisión del dueño (HITL delegada).** `make validate` en
  `287f6c7` = **141 PASS / 2 FAIL**, ambos **preexistentes** al feature y no
  implicados por su diff: F011-A (drift de los mirrors de `$HOME`; irresoluble por
  regla del proyecto, que prohíbe instalar CDAD en HOME real) y F011-B (A3 marcando
  una palabra contenida en un identificador de `tests/test_role_packets.py` +
  ruido de `__pycache__`). Evidencia de promulgación válida = instalación en raíz
  aislada + `install.sh --check` PASS (303 grupos). Se descartó fabricar un verde
  local que no corresponda al medidor real.
- **AC-4 satisfecho por disposición documentada, no por caso de flujo ejecutable.**
  La regla de equivalencia se ejercita por **uso real** (suites 331/333/338/340/345/
  353/356/364 citadas, no re-ejecutadas, con verificación de identidad del árbol) y
  por **T7**; residual declarado: PD-5/PD-6 sin enforcement ejecutable.

Deuda y hallazgos (no bloquean el cierre) — consolidada en
`specs/004-003-planning-procedures/closure.md` y `review-second-look.md`:

- T1: F3 (`plan_version: null` aceptado por valor, no por presencia de clave), F4
  (path validado dos veces en la rama draft), F5 (huecos de cobertura negativa).
- T2: O1 (newline final faltante en `reviewer-plan-review.md`), O2 (=O-D:
  `handoff-prompts.md:543` invoca `plan-review` sin las 3 flags obligatorias), O3
  (redundancia estilística en `reviewer.md`).
- T4: F-C (`@validation_strategy` asimétrico en `regressions`, cubierto a nivel de
  test), F-E (`__pycache__` en el escáner A3).
- T5: F4/F5 (etiqueta y puntero de `SKILL.md` como co-dueño de la regla de dos
  intentos), F6 (comparadores concretos de equivalencia sin anclar).
- Segunda mirada: O-A (negativos T1/T2 sin tokens de diagnóstico), O-B (paridad
  instalada solo testeada para el render `plan-review`), O-C (`--contract-path`
  acepta cualquier archivo del proyecto), O-D…O-H.
- T7→003-002: F3–F6 de `review-plan-001` abiertos al dueño de 003-002 (epic-003,
  suspendido) por ser de precisión, no defectos observables.
- T6/F4 condicional para el primer consumidor Go · F011-A/B (deuda priorizada con
  dueño asignado).
- **Límite declarado:** PD-5/PD-6 (equivalencia y re-entry) no tienen enforcement
  ejecutable; la propuesta de un mecanismo futuro pertenece a 003-002/003-003.

**Lecciones de proceso**

1. **La brecha se cierra con el contrato, no con un parche.** El handoff legacy del
   architect (D8) era `prepare` rc=2 por I2; solo tras T1 (contract-kind de
   borrador) fue posible preparar el **primer paquete v2 del architect**
   (`approved-epic-plan`) y replanificar 003-002 (`evidence/t7-journey.md`).
2. **El reviewer encontró lo que el orquestador dejó pasar, y cada bloqueante tuvo
   remedio estructural localizado.** `draft-plan` abierto a todos los roles (bypass
   del invariante 4), `purpose: "approved contract"` en la emisión del borrador, y
   `packets/roles/reviewer.md` sin reconciliar (G4) — los tres reproducidos por el
   orquestador contra el código y cerrados con RED focal + GREEN.
3. **Un conflicto de oráculo se resuelve deteniéndose y reportando, no editando
   tests.** En T2 el implementer se detuvo: 4 controles honestos de T1 usaban
   `reviewer/review` + `draft-plan`, par que el pairing aprobado invalida; el
   test-writer firmó una **enmienda de oráculo** de 3 líneas (`1cb2732`) que
   **fortaleció** el oráculo (antes testificaba un escape) sin pérdida de garantías.
4. **Materializar el artefacto del rol antes de citarlo en el state.** Error R1
   (T4): `review-t4.md` se registró en `stage_history` sin materializarse; el
   re-review lo detectó como bloqueante de evidencia. Refuerzo adoptado.
5. **La reutilización de evidencia es real y verificable en este ciclo.** El
   orquestador citó suites vigentes en lugar de duplicarlas (331/333/338/340/345/
   353/356/364) con verificación de identidad del árbol — el uso que satisface AC-4.
6. **La interfaz de una superficie nueva la fija el oráculo; el orquestador la
   acepta o la desafía, no la improvisa en GREEN.** La tríada de flags de T1 se
   congeló pre-GREEN y el reviewer la restringió por rol.

**Next feature in queue:** `004-003` es la **última feature de epic-004**
(004-001/004-002/004-003). Siguiente: **cierre/integración de epic-004** (la
aprobación estratégica residual del cierre de epic es del dueño). Queda pendiente,
en el **epic-003 suspendido**, la aprobación del plan replanificado de 003-002
(su F3–F6 abiertos) y las features 003-002/003/004 — no pertenecen a este ciclo.

## 2026-10-02 — Feature: 004-002-project-execution-bootstrap (epic 004)

Cerrada el 2026-10-03. La segunda mirada (Codex) dejó 6 hallazgos registrados como deuda (`specs/004-002-project-execution-bootstrap/debt-second-look.md`; F4, alta: tests co-ubicados). La feature pasa de construir con el contexto v1 a una ejecución v2
durable y verifica el recorrido CDAD completo sobre trabajo real (PD-13):
spec.md:117-122. Suite final 329 passed (`9c92350`); el cierre cierra T7 con el
review del conjunto (review-014) y el fix de una línea F-SET-3 (`c596e7a`).
Aprobación de Memory Bank por <owner>.

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **Política de proyecto como única fuente editable de límites.** `prepare`
  resuelve la clasificación solo desde `docs/cdad-policy.json`; si falta o es
  inválida en v2, no hay defaults silenciosos (spec.md:61). Contexto: la
  clasificación dispersa entre agentes y guard hacía que scopes y reglas
  divergieran. Razón: una superficie, un hash (`policy_sha256`) y
  reconciliación explícita por decisión del dueño (PD-5); ningún rol edita la
  política (D1, PD-7). Trade-off: cada cambio de política exige reconciliar
  (bloquea prepare/resume/registro hasta hacerlo) — costo aceptado por
  auditabilidad.
- **Identidad lógica separada de las observaciones de runtime.** `execution_id`
  se conserva al cambiar rol/runtime/modelo/sesión; el intento registra
  observaciones con unknown=`null` (PD-4, PD-6; D3). Contexto: el esquema v1
  admitía un solo runtime/modelo por ejecución. Razón: la operación usa un
  runtime/modelo por rol. Trade-off: la ejecución declara `model_policy:
  ordinary` y el modelo real vive en `.cdad/executions/<id>/dispatches/`
  (dispatch-ledger.md:1-8).
- **Aplicación de la política por runtime, con alcance declarado (D5).** En
  OpenCode, agentes derivados en `.opencode/agents/` (no copias editables; I9);
  en Claude Code, el guard instalado carga la política al ejecutarse (I10). La
  evidencia separa derivación, activación por runtime y fronteras (PD-8;
  t7-live-walk.md §2–§6). Trade-off: las barreras varían por runtime y las
  diferencias se declaran antes del despacho.
- **Límites mecánicos solo cuando son obvios (decisión del dueño).** Con W-3 se
  decidió **no** perseguir una barrera mecánica de escritura en OpenCode: la
  garantía de escritura es instrucción + auditoría del orquestador
  (`git diff --name-only` contra `write_scope`). Razón: restringir de más
  bloquea trabajo legítimo (Go co-ubicado; ciclos sin código) y los tests y el
  código no siempre se separan por ruta. `private_paths` es la única barrera
  nueva, obvia y no restrictiva (owner-decision-p1-2026-10-02.md:5-12).
- **Corte C único y adopción hacia adelante (D2).** 69 paquetes v1 se congelan
  (`evidence/cut-c-v1-packets.sha256`, manifiesto `6e705726…`); la ejecución v2
  nueva es `exec-004-002-project-execution-bootstrap-001`; no hay
  `--migrate-execution` (spec.md:100-105; cut-c.md). Trade-off: dos ejecuciones
  lógicas, continuidad solo dentro de cada una.
- **Autoridad desde los registros vigentes, sin campos retroactivos.** W-1,
  W-1b y W-1c (cut-c.md §4): sin `status` deciden las condiciones de I2; sin
  `epic_id` decide `scope`; `:` y paréntesis separan tokens; coincidencia exacta
  (plan.md I2). Razón: no exigir retrospectivamente campos exclusivos de otro
  epic.

Deuda y hallazgos (no bloquean el cierre):

- W-2 (grep/glob no acotados por ruta en OpenCode) — generador global a 003-003;
  W-3 (edit/write no acotados en OpenCode 2.0.16); en Claude Code sin guard:
  architect, reviewer y scribe; `Grep` sobre carpeta padre; glob best-effort;
  bash sin acotar. Todas declaradas (guía §1 y §7; t7-live-walk.md §3,§6).
- R5: ~252 ms por llamada del guard con política v2 (N=20), aceptado sin caché
  (owner-decision-p1-2026-10-02.md:14-16).
- F-1 (FYI, review-010) y la disposición del review-014 (F-SET-1/2/4) quedan
  registradas en supervision-record.md:272-280; F-SET-3 corregido (`c596e7a`).
- Desviaciones de proceso en el ledger: intento de scribe mal despachado por
  `prepare` rc≠0 (dispatch-ledger.md:102); lectura por `bash` de `agents/**`
  denegado a `read` (supervision-record.md:254).

**Lecciones de proceso**

1. **Los límites mecánicos son moderados: más instrucción y auditoría, no más vallas.** Se cierran solo los vectores obvios; restringir de más bloquea trabajo legítimo (Go co-ubicado, ciclos sin código) — owner-decision-p1-2026-10-02.md:10-12; supervision-record.md:239.
2. **Los paquetes no deben pedir lecturas que la política deniega.** El test-writer, ante un paquete que le pedía `agents/**` denegado a `read`, leyó con `bash cat` en vez de detenerse y reportar (dispatch-ledger.md:90; supervision-record.md:254). El paquete es del orquestador: si contradice la política, el rol se detiene y reporta.
3. **Los reviewers no hacen cadenas de sondas anidadas.** El review-011 no dio dictamen porque se cortó por transporte en una cadena de `opencode run` anidadas (dispatch-ledger.md:97; supervision-record.md:268); se les pide revisar leyendo código y tests.
4. **Los ids de intento son únicos por paquete/ejecución.** I8 reutilizar un `attempt-id` con datos distintos falla sin sobrescribir; el id debe incluir el paquete (handoff-opencode-2026-10-01.md:78; plan.md I8).
5. **Las suites se corren en primer plano.** Un implementer dejó la suite en segundo plano y su turno terminó sin resultado; el orquestador esperó el `EXIT=` y lo retomó (supervision-record.md:151-152; handoff-opencode-2026-10-01.md:106-107).
6. **El orquestador valida los oráculos contra el código.** Tres defectos de oráculo los detectó así (T1:32-34, T2:86-94, T5:186-188, T6:218-221); un oráculo defectuoso es un fallo del paquete, no del rol que se detiene.
7. **Se despacha solo si `prepare` terminó con rc=0.** `prepare` del scribe falló (substage inválido `memory-bank`; el válido es `memory`) y el script despachó igual el agente con el `PACKET.md` anterior, registrando un intento inválido (dispatch-ledger.md:102).
8. **La autoridad se lee de los registros reales, sin exigir campos de otro epic.** W-1/W-1b/W-1c: `status`/`epic_id` opcionales y tokenización de `scope` (cut-c.md §4; plan.md I2).

**Next feature in queue:** `004-003-planning-procedures` (epic-004). La segunda
mirada de 004-002 (Codex `gpt-6-astra` desde 2026-10-03, o Claude Opus) sigue
pendiente (handoff-opencode-2026-10-01.md:56-58).

## 2026-09-29 — Feature: 004-001-canonical-runtime-artifacts (epic 004)

Cerrada: los 7 criterios de aceptación del spec §4 en ✅ (1–3 reproducidos
por el orquestador; 4–7 con evidencia verificada por el orquestador)
([closure.md](specs/004-001-canonical-runtime-artifacts/closure.md)). Suite
completa: 132 passed tras `5e12c0f` (corrida del test-writer; la del orquestador, 120/120 antes de la matriz); reviews 1–6 (GPT/Codex), review-7
(Claude, T6) y review externa GPT de T7 con todos los bloqueantes cerrados.
Merge y Memory Bank aprobados por <owner> (2026-09-29).

**Decisiones relevantes** (decisión + contexto + razones + trade-offs):

- **Agentes como salidas declaradas de un generador determinista.** Los 22
  archivos de `agents/` dejaron de ser copias mantenidas a mano y pasan a
  salidas de `scripts/cdad-generate.py` (stdlib) desde fuentes canónicas
  editables en `sources/` (Markdown con delimitadores), generados en staging
  con manifest por artefacto (sha256, fuentes, comando de regeneración,
  stack/perfil). Contexto: ADR-011 (capacidades por rol) y enmienda C0
  ("simplificar antes de generar"). Verificado: regenerar (optimus, odoo,
  ambos runtimes) produce salidas idénticas a los 22 archivos (criterio 2).
  Trade-off de mantenimiento (D2 del informe C0, sustituido por la enmienda
  C0: los conteos son diagnóstico, no gate): superficie editable hoy = 765
  líneas de `sources/` + 1.088 del generador = 1.853, frente a 2.697 de las 22
  copias a mano de la baseline — la baseline PD-13 (medida antes de la
  primera generación, con `rtk rg -c` mecánico porque `rtk wc` estaba
  bloqueado; contraste externo coincidió dígito a dígito; dispuesto en el
  PD-17 de T1) y el techo de bytes del bloque estático (PD-19, 12.000,
  parametrizado) quedan registrados para vigilar ese costo.
- **Separación generación/instalación real:** el instalador despliega solo
  desde staging y **nunca lee `sources/`** (PD-18; `tests/test_install_ownership.py`),
  con manifest de propiedad (PD-6 primera instalación no borra nada, PD-7
  conflicto de hash reportado en dry-run, PD-8 uninstall borra solo lo propio).
- **Política bash permisiva con barreras por ruta:** la política por rol se
  deriva de la fuente canónica con efecto declarado por regla (PD-1,
  aterrizaje A, review-4 approved); las listas FORBIDDEN se retiraron por
  decisión del dueño (`80f9b90`) y las assertions por texto se sustituyeron
  por comprobaciones semánticas con tabla de trazabilidad (PD-10, T7a:
  `33bf757`, `c9f1448`, `tests/pd10_permission_semantics.py`). Las barreras
  de path se retienen y se prueban en ambas direcciones (PD-12; ejecución
  real del `path-guard.sh` instalado: exit 2 / 0).
- **Orquestación con construcción delegada y verificación propia:** las 7
  tareas (T1–T7) se construyeron por roles CDAD en sesiones aisladas con
  registro de supervisión PD-17 en
  `epics/epic-004-single-source-planning/c0-dispatch-record.md` (incluida la
  consolidación de T4/T5); los tres validadores quedaron en PASS o sus
  assertions migradas con trazabilidad (criterio 3).

Deuda y hallazgos (no bloquean el cierre):

- Deuda técnica con foco en 004-002 (closure §Observaciones): `install.sh`
  exige un directorio `agents/` junto al script aunque despliega solo desde
  staging (PD-18 intacto); derivar las raíces de implementación desde
  `path_policy` (hoy read/grep del test-writer solo ocultan `src/**` y
  `lib/**`); `steps: 300` no se probó forzando un bucle.
- Desviaciones de disposición registrada (PD-17): salidas de ámbito para
  esquivar obstáculos (instalación en el HOME real en T6; `git stash` sobre
  estado compartido en T7 — sin pérdida) dispuestas con principio explícito
  en los paquetes + árbol limpio antes de despachar + verificación posterior,
  sin barreras nuevas; incidente de bucle del orquestador en T2 (~60
  reintentos de `rtk pytest`, causa raíz de invocación) registrado como
  insumo de 003-003; log vivo saneado por identidad del dueño (`61a6af3`).
- **Advertencia de alcance:** el recorrido vivo de capacidad (5 roles, 39
  llamadas, 0 denegaciones, `evidence/t7-live-walk.md`) demuestra capacidad
  operativa por el **camino legacy** (sin paquetes); el ciclo con paquetes y
  contexto reducido se comprueba en 004-002 sobre trabajo real
  (closure.md §Observaciones).

Próxima feature en cola: **004-002** — verificación del recorrido CDAD
completo con paquetes y contexto reducido, sobre trabajo real. Consume la
fricción medida y entregada a 003-003 por 004-001 (criterio 6:
`epics/epic-003-context-efficiency/friction-intake-004-001.md`, `95a5a62`).

## 2026-09-29 — Ciclo liviano: mapa `read` del test-writer + techo `steps` (OpenCode)

Revisión de sesiones OpenCode (24→29/09): shell denegado 2409/2740 llamadas, `read` del
test-writer 0 ok/36 denegadas, un bucle de 2073 reintentos idénticos. Bash permisivo
(80f9b90) ya estaba; este ciclo quita el catch-all deny del `read` y agrega `steps: 300`
(declarado en `sources/agents/adapters/opencode.md`, leído por el generador). Detalle,
evidencia antes/después y follow-ups en
`docs/specs/opencode-read-map-and-steps-2026-09-29/`. Pendiente fuera de este ciclo:
`/tmp` sin inodos en la máquina (requiere root) y derivar las raíces de implementación
desde `path_policy` (004-002).

## 2026-09-24 — Autonomía supervisada y enmienda C0

Por instrucción del usuario se adoptó
[ADR-011](adr/ADR-011-autonomia-supervisada-limites-proporcionales.md):
encargos claros, capacidades suficientes, límites proporcionales y verificación
al re-entry. Cambia la política objetivo, no los permisos instalados.

La [enmienda C0](epics/epic-004-single-source-planning/c0-amendment-supervised-autonomy-2026-09-24.md)
incorpora R1–R3 del dictamen y contiene el siguiente encargo para GLM: spec/plan
004-001 que simplifica antes de generar. Tres ciclos, sin nuevo epic/agente.
003-002/003/004 reciben ajustes de evidencia, fricción/incidentes y continuidad.
La metodología, README y systemPatterns distinguen la decisión vigente de
las configuraciones pendientes de migración. No se modificaron skills/agentes,
código, tests, instalaciones ni state. 003 sigue activo sin feature; 004 es
propuesta. No se volvió a probar runtime ni se declara una suite nueva verde.

---

## 2026-09-23 — Handoff a GLM y propuesta de reestructuración

El usuario quiere continuar el desarrollo con GLM y reservar GPT/Claude para
análisis profundo y revisión. Se documentó el
[punto de entrada](handoffs/2026-09-23-glm-continuation.md), con autoridad,
restricciones, lectura gradual y checkpoints. No se implementó ni instaló nada.

Propuesta pendiente de revisión/aprobación:
[epic 004](epics/epic-004-single-source-planning/plan.md), antes de 003-002,
con tres ciclos candidatos: fuentes/artefactos por runtime, política del
proyecto/bootstrap de ejecución y procedimientos de planificación/revisión.
No se propone un planner nuevo de entrada. Su
[contrato de procedimiento](epics/epic-004-single-source-planning/planning-contract-draft.md)
define cobertura global, productores/consumidores, contexto, dependencias e
integración; se aplicará sobre trabajo pendiente, sin repetir desarrollos.

003-001 y 003-005 siguen cerradas; 003-002/003/004 pendientes. Se corrigieron
handoffs que presentaban 001 abierta y Sol como selección futura obligatoria;
el handoff previo se conserva como historia. El state sigue en epic 003,
sin feature activa. El nuevo epic no está activado ni aprobado.

Próxima acción: GLM verifica entorno/estado y prepara inventario + paquete C0
para revisión GPT o Claude. Antes de construir, registrar la autoridad del
nuevo proceso; no copiar la delegación histórica de Codex como si nombrara GLM.
La política de aceptación de modelo único de 003 requiere reconciliación
explícita con el reparto actual de construcción antes del recorrido final.

---

## 2026-09-18 — Feature: 003-005-claude-code-packets (epic 003)

Los paquetes de 003-001 pasan a ser utilizables. `cdad_packet.py prepare`
arma en una sola llamada REQUEST.json, PACKET.md y el binding del state
(`execution` + `active_packet`), y su stdout es el prompt de Task. Los 10
agentes de rol de Claude Code aceptan el camino de paquete; los odoo siguen
cargando sus skills de dominio. `handoff-prompts.md` documenta el template de
`.cdad/execution.json` (modo `ordinary`, una vez por feature).

Lecciones:
- **Un contrato sin productor no se usa.** 003-001 validaba paquetes que nadie
  generaba: `validate-state` fallaba contra el state real de este repo. Una
  feature de contrato necesita un smoke contra el state real, no solo fixtures.
- **Rollback solo sobre lo propio.** La review encontró que el rollback borraba
  el directorio de otro proceso y que un fallo de serialización dejaba
  archivos a medias. Regla: serializar todo antes de la primera escritura y
  deshacer solo lo que creó la propia invocación.
- **Los ids que se usan como componentes de path deben ser nombres planos**
  (`feature_id` → packet_id → directorio).

Pendiente (hardening): el hook `test-writer-bash` bloquea todo comando que
empiece con `python3` (hay que invocar `pytest` directo); `mkdir(parents=True)`
puede dejar directorios intermedios vacíos; los paquetes de architect exigen
el plan de un epic; las transiciones de `active_packet` después de `prepared`
siguen siendo manuales.

Instalación real (2026-09-19): `install.sh` sin `CDAD_INSTALL_ROOT` también
copia a `$HOME/agents` y `$HOME/skills` (el layout público de 003-001 pensado
para fixtures), carpetas que ningún runtime lee. Workaround usado: instalar en
una raíz aislada y copiar solo a los destinos de cada runtime. Además, al no
usar `--delete`, quedan archivos renombrados por la traducción
(`odoo-expert/references/evidencia-y-calidad.md`). Ambos van al bucket de hardening.

---

## 2026-09-18 — Feature: 003-001-role-packets (epic 003)

Cerrada la primera feature del epic de eficiencia de contexto: paquetes
canónicos por rol/subfase (renderer y validador `scripts/cdad_packet.py`,
13 parejas rol/subfase, schemas de state/execution, métricas) y entrypoints
instalados. Ciclo largo: 3 POST-AUDIT (el último aprobado) y 4 reviews; el
bloqueante B4 (el instalador no debe poder usar como destino su propio repo
fuente) necesitó tres iteraciones RED/GREEN: destino directo, luego
`CDAD_SKILL_EXTRA_DIRS` y por último la invocación por symlink.

Decisiones y lecciones:
- **Comparar solo rutas canónicas:** un guard de solapamiento que canonicaliza
  un lado y deja el otro lógico se puede evadir con symlinks.
  `SCRIPT_DIR` usa `pwd -P`, y el comentario en install.sh:19 lo marca como
  requisito de seguridad.
- **Los validadores corren con `CDAD_INSTALL_ROOT` aislado:** contra la
  instalación real, `install.sh --check` falla (F011, preexistente). No se
  repara la instalación real para ocultarlo.
- **Cambio de runtime:** 001 empezó con Codex (roles `gpt-5.6-sol`, HITL
  delegado) y el cierre (GREEN, review focal y Memory Bank) se hizo en Claude
  Code con los sub-agentes `cdad-*`. Para 002–004 hay que decidir el runtime al
  abrirlas.

Estado final: suite `pytest tests` 33/33, 3 validadores en PASS en raíz
aislada, review-4 APROBADO-COMENTARIOS (0 bloqueantes). Commits: RED B4 final
`da48f3c`, GREEN `641f3b8`.

Pendiente (bucket de hardening):
- Invocar `install.sh` por symlink al archivo falla de forma segura
  (`cdad-models.sh` missing) pero no está soportado; se resolvería con
  `readlink -f` sobre `BASH_SOURCE`, más un test.
- No se verificó `pwd -P` en macOS/BSD.

---

## 2026-09-13 — Feature: cdad-010-opencode-permissions

Cerrada la feature que reparó la delegación a los sub-agentes `cdad-*` en
OpenCode (rota por interacción de 3 capas: clasificador del plugin que ignora
allows específicas, huecos de allowlist + wrapper rtk, y el hack `write: ask`
top-level inerte). 10 agentes task-ables (5 base + 5 odoo), bloques de
permisos autocontenidos (catch-all primero, específicas después — semántica
findLast), cero `ask` en runtime (fail-fast deny), allowlists bash por rol con
pares `X*`/`rtk X*` derivadas del stack detectado (`scripts/cdad-bash-allowlist.sh`
+ `install.sh`, P5), docs de delegación corregidos (P6) y ADR-009. Copia
huérfana `cdad-test-writer-local.md` (fuera del repo, filtraba a `src/`)
eliminada.

Decisiones clave:
- **Palanca anidada, no top-level (enmienda P1):** `permission.write: ask`
  dentro del bloque `permission:` — el KNOWN_KEYS del clasificador no incluye
  `write` top-level (probe: palanca top-level inerte, agente colapsa a
  read-only y `task` lo rechaza); anidada, el clasificador la lee y el runtime
  NO la evalúa (cero `permission=write` en 124MB de logs). La enmienda nace de
  una desviación registrada: el commit `5f9f4d2` mezcló el fix de agentes con
  la edición del assert A1 de run-checks.sh fuera de rol (AP-4) — bajo la
  política del dueño queda como precedente: violación así futura = tarea NO
  cumplida.
- **Eliminación de `"find *": allow` (H3):** vector directo de
  escritura/ejecución (`find -delete`, `-exec sh`) en los 6 roles read-only
  cuya allowlist declara "solo lectura". Navegación preservada (`ls *`, `wc *`,
  `pwd`, `cd *`, pares `rtk find*` en lectores).
- **Política de enforcement del dueño (Capa 2, <owner>):** bloquear vectores
  directos y evidentes, no bypasses hipotéticos; la expectativa se documenta en
  skills/procedimientos; agente que cumple violando el protocolo sin motivo
  válido = tarea NO cumplida. Definición operativa (N3): "vector directo y
  evidente" = demostrable con un probe de una sola invocación con output
  pegado (Regla de Oro) — el episodio N1 lo demostró: dos sesiones dieron
  veredictos opuestos sobre el mismo matcher y el que tenía probes pegados
  tenía razón.

Estado final: run-checks.sh 217 PASS / 0 FAIL (RED 42/132 → 174/0 → 184/31 →
215/0 → 217/0 con assert de orden findLast N2), 3 validadores en PASS
simultáneo, matriz de probes G1-G16 ejecutada post-restart desde sesión
primaria con evidencia pegada (G9 con enmienda justificada: `go version`
DENEGADO es diseño correcto; G14 con re-test tras misreport del modelo), cero
prompts `ask` y cero `permission=write` en logs, review APROBADO-COMENTARIOS
(2 pasadas). Commits: rango `b352bf6..a1d37a7` (27 commits; highlights:
`f36f8c7` P1-P4, `b0027bd` P5, `5f9f4d2` palanca anidada, `a45219c` fixes
H3/H4, `a1d37a7` N2).

Pendiente (bucket de hardening, NO fixeado acá):
- Re-evaluación de matching de comandos compuestos con la premisa corregida
  (N1: el matcher evalúa por segmento — `cd X && <arbitrario>` NO bypassa; el
  "hardening de matching" original probablemente ya no es necesario).
- `"find *": allow` en la config global del usuario (`opencode.jsonc`) —
  misma clase que H3, fuera de alcance por invariante de no-modificación (N4).
- Solape de globs de dominio Odoo (intersección entre globs odoo y globs
  genéricos de tests colocados en las variantes) — revisar en hardening.

---

## 2026-09-04 — Fix: path-guard reconoce tests colocados (sin ciclo formal)

Fix en `scripts/claude-code-path-guard.sh` (commit `0fd023f`), detectado en
un proyecto cliente (backend Go + extensión JS) y reportado por <owner>. El
guard asumía tests en
`tests/**` dedicado, pero Go EXIGE tests en el mismo paquete/directorio
(`*_test.go`, requisito del compilador) y JS/TS coloca `*.test.{js,ts}`
junto al módulo. Consecuencias corregidas en AMBOS lados:

- **test-writer-write / test-writer-odoo-write**: la allowlist de escritura
  ahora acepta tests colocados (`**/*_test.go`, `**/*.test.{js,ts,mjs,cjs}`,
  `**/*.spec.{ts,js}`, `**/test_*.py`), además de `tests/**` y `**/tests/**`.
  Sin esto, el rol quedaba sin NINGÚN path escribible en un repo Go.
- **implementer / implementer-odoo** (lado inverso, no reportado — detectado
  en revisión): la blocklist ahora incluye los mismos patrones. Sin esto, el
  implementer podía editar tests colocados y romper silenciosamente el gate
  anti-trampa.
- **test-writer-read**: excepción de lectura para tests colocados bajo
  `src/**`/`lib/**` (el test-writer debe poder leer la suite que edita).
- **Factorización**: array `TEST_FILE_GLOBS` + `is_test_file()` como fuente
  única usada por ambos lados.

Verificación: batería de 19 casos por rol (bloqueos/permisos, ambos layouts,
variantes Odoo) — 19/19 PASS. Copia instalada (`~/.claude/cdad-scripts/`)
redesplegada e idéntica a la canónica.

**Deuda de proceso (documentada, no oculta):** el fix se aplicó inline y
antes del spec — bypass del ciclo CDAD (<owner> pidió ciclo light a mitad de
camino; se decidió no retroactivar y solo documentar). La batería de 19
casos no vive como test permanente en `tests/` — si el guard vuelve a
tocarse, incorporarla como RED formal de esa feature.

## 2026-09-02 — Epic: epic-002-cdad-audit-fixes (12 features, cerrado)

Cerrado el epic que corrige los hallazgos de
`findings/audit-consistencia-2026-09-02.md` (auditoría completa de
metodología, agentes OpenCode/Claude Code y skills, pedida por <owner>).
Delegación HITL explícita para todo el epic (spec approval, priorización,
Memory Bank) — ver `docs/.cdad-state.json` campo `hitl_delegation`.

Decisiones relevantes:
- **B1 (bash como fuga del aislamiento)**: calibrado como defensa en
  profundidad, no reescritura estricta — decisión explícita de <owner> antes
  de ejecutar: *"la combinación de barrera estructural parcial + conductual
  está funcionando bastante bien"*. La allowlist de bash cierra la fuga de
  contenido (cat/head/tail/rg) preservando TODO lo legítimo (tests, lint,
  git commit propio, navegación) — ningún rol perdió capacidad real.
- **Perfil `basic`**: es el más usado por <owner> (costo de tokens) y su
  comportamiento NO cambió — el fix fue puramente documental (dejar de
  afirmar el anti-bias como garantizado ahí, cuando ADR-007 ya documentaba
  la excepción).
- **RED verifica requerimiento, no cobertura**: refuerzo explícito pedido
  por <owner> — un test-writer no debe sobre-especificar más allá del spec
  (tests carísimos/imposibles de satisfacer, tiempo y tokens perdidos).
  Agregado a SKILL.md, stage-3-tdd.md, y a los 4 agentes test-writer.

Deuda técnica detectada:
- Esta misma entry es la primera desde cdad-004 (2026-09-02) —
  activeContext.md no tenía entries para cdad-005..009 pese a estar `done`
  en progress.md. No se backfillea acá (fuera del scope de este epic); si
  hace falta detalle de esas 5 features, está en sus commits y en
  `docs/epics/epic-001-superpowers-gaps/closure.md`.
- Deuda ya registrada sin cambios: CI del repo, dogfood pendiente de varias
  features (ver progress.md Queued).

Próxima feature en cola: ninguna decidida — <owner> define.

## 2026-09-02 — Feature: cdad-004-lint-gate

Cerrada feature que incorpora `make lint` (pre-commit-vauxoo) como 4º target
del contrato odoo-make-env y como evidencia obligatoria en review/gates Odoo.

Decisiones relevantes:
- Lint con `uvx pre-commit-vauxoo==8.3.18`, SIEMPRE `--no-overwrite` (la
  bootstrap de configs es del proyecto, nunca del agente), corre en host,
  autofixes deshabilitados.
- El lint es evidencia mandatory en review Odoo; los hallazgos W/C siguen
  advisory (split mandatory/advisory intacto).
- Fix colateral: assert stale de cdad-003 (odoo-dev-methodology retirado en
  d9dc599, test nunca actualizado) → `assert_file_not_has`.

Deuda técnica detectada:
- CI inexistente en este repo (suite bash local hace de gate) — registrar en
  progress.
- H3/dogfood: `make lint` sin validar end-to-end contra un addon Odoo real.
- Runtime `delegate` (read-only) falló 8/8 por timeout en esta sesión —
  revisar infraestructura antes del próximo epic.

Próxima feature en cola: epic `superpowers-gaps` (5 features, orden
propuesto: G1 recepción de feedback → G5 git safety → G3 debugging → G4
planning → G2 despacho paralelo).

## 2026-09-02 — Bootstrap del proyecto

Memory Bank inicializado durante el cierre de cdad-004-lint-gate (primera
feature del repo con ciclo CDAD completo: spec → RED 10/10 → GREEN → review
two-layer → merge).

Pendientes para completar manualmente:
- CI del repo (GitHub Actions) — deuda registrada en progress.md.

## 2026-11-02 — Feature: 014-001-suite-evidence-defaults

ADR-042 corrige la generalización de ADR-041: defaults de suite completa por momento (ciclo focal; feature
recomendada; epic obligatoria salvo dispensa expresa). Aprobar la política autoriza la corrida ordinaria de cierre
de epic. Cierre: `docs/specs/014-001-suite-evidence-defaults/closure.md`. Pendiente: cierre del epic 014 con suite
completa por `scripts/cdad-ci-gate.py`; despliegue reservado al dueño.

## 2026-11-02 — Despliegue (decidido por <owner>)

Epic 014 desplegado al HOME con `./install.sh` (commit `fea6e93b`; respaldo previo en
`<workspace>/archive/20261102-cdad-pre-epic014`). Agentes: 11 presentes; skills idénticas al repo (sin `__pycache__`).
Los agentes de OpenCode conservan sus líneas `model:` locales (overlay del usuario). `install.sh --check` sigue en
rc=1 por un artefacto del entorno: `~/.config/opencode/skills/*` y `~/.claude/skills/*` son symlinks a
`~/.agents/skills/*` (consolidación del 2026-11-02) y el verificador los cuenta como «0 files».

## 2026-11-02 — Feature: 015-001-frozen-reception

Recepción contra fuentes congeladas: `instruction_sources` con snapshots en REQUEST.json; render/validate/record/receive desde el respaldo; históricos con vía viva; replay intacto. Cierre: `docs/specs/015-001-frozen-reception/closure.md`. Commits 15051d35..daa4eb8f. Queda 015-002 (intake guards) y la suite completa de cierre del epic.

## 2026-11-03 — Cierre epic 015, despliegue y publicación (autorizados por <owner>)

Epic 015 cerrado (suite completa verde atribuible, 1967 passed, tercer intento; ver `docs/epics/epic-015-dispatch-reception/integration.md`).
Desplegado en HOME (respaldo `<workspace>/archive/20261103-cdad-pre-epic015`). Publicado en `origin/main` como un commit
nuevo saneado (`666c37b8`, fast-forward sin force) desde `.cdad/local/publish-export.sh`; historial privado sin publicar.

## 2026-11-04 — Feature: 016-003-suite-review-tranche-1

**Cerrada; no publicada ni desplegada.** El primer tramo del 20 % de la suite quedó revisado con control estructural automático y revisión semántica independiente: el selector produce una selección congelada y reproducible (revisión `120fa8b9`, **398 de 1 988 nodeids**, 36 módulos y 25 unidades de contrato) y el validador exige una fila por nodeid con comprobación, consecuencia, evidencia y disposición R2, resolviendo las obligaciones tanto por marcadores reales como por el índice legacy de 016-001. Las **398 filas están auditadas** —398 `Mantener`, **0 candidatos**, 12 filas con incertidumbre declarada—, el costo está medido y la decisión de continuar quedó autorizada.

**Qué se entregó.** La revisión del tramo 1 (`tranche-1/selection.json` y `collection.json`, `audit.json`, `costs.json`, `decision.md`, `report.md` y `experiments/`), con estos números medidos: `cdad_suite_review.py validate` sobre el tramo real con los 26 registros → `ok`, 398 filas, 0 candidatos, 0 errores; `cdad_contract_links.py validate` → **26/26 registros rc 0**, y el registro de la propia unidad con `--baseline` contra la colección viva (1 994 nodeids) rc 0, con los seis verificadores R-A..R-F vinculados a PC-1..PC-10; `pytest tests/test_016_003_suite_review_tranche_1.py` → **6 passed**, y con 016-001/016-002 → **22 passed**; `python3 scripts/cdad-suite.py validate` → `ok` (1 994 nodeids, 238 módulos, 31 entradas de mapa), con el módulo inventariado y sus seis verificadores en `suite-review-tranche`. El validador ganó la resolución legacy (`--registry` por `contract.path`+`sha256`) porque —**detectado a mitad del tramo**— no resolvía las obligaciones de los contratos sin marcadores, 35 de 36 módulos: RED `37af51dc`, fixture `34e628f4`, GREEN `81c6d0fd`.

**Medición.** `costs.json` reconstruye 17 actividades de auditoría, la revisión independiente, el bloque de cierre con **31 comandos medidos** y **3 bloques de preparación compartida**, en **22 sesiones**: **7 081,8 s** de auditoría (17,79 s por test), **8 692,5 s** agregados por unión de intervalos (suma cruda 8 782,3 s, con 90,1 s de solapamiento declarado), **9 643,7 s** de reloj, **2 716 861** tokens de entrada, **702 509** de salida y **92 903 503** de lectura de caché; proyección del resto (1 590 nodeids) **29 986,6 s ≈ 8,3 h**, declarada como cota alta. Revisión independiente en tres pasadas: `review.md` rechazado (H1 bloqueante, H2 mayor, H3–H5 menores), `review-r2.md` rechazado (B1/B2 abiertos sobre el costo) y `review-r3.md` **aprobado con observaciones**, con los seis cierres verificados contra los archivos y la aritmética al decimal. **Suite completa de la feature no realizada** (recomendada al cerrar feature): la exige el gate de cierre del epic.

**Estado del epic.** `epic-016-traceability-and-suite-review` (3/3): **016-001-contract-test-link y 016-002-gap-report cerradas** el 2026-11-03 y **016-003 cerrada**; no queda feature abierta y falta el **cierre del epic con la suite completa por el gate atribuible**. Publicar y desplegar siguen reservados al dueño.

**Decisiones relevantes.** *Selección congelada por selector frente a elección por preferencia*: el tramo es el 20 % más nuevo del inventario y `select` lo reproduce byte a byte, así que la muestra es auditable; el precio es que **no es aleatoria** y no autoriza extrapolación estadística. *Dos caminos de resolución de obligaciones —marcadores e índice legacy— sin mezclarlos*: el contrato anterior a los marcadores se resuelve por `contract.path`+`sha256` y el nuevo por `cdad:pc`, y el payload declara el modo; el precio es una segunda ruta que hay que mantener y declarar, a cambio de no forzar backfill ni reescribir contratos cerrados. *Cero candidatos se registra como ausencia de hallazgo, no como prueba*: el método sólo puede declarar que no identificó protección observable duplicada ni promesa irrecuperable con la lectura exigida; el precio es que **el costo experimental por candidato queda sin calibrar**. *Continuar el tramo 2 con cambios explícitos de método frente a repetir el procedimiento*: lotes de 25–40 nodeids con el registro en la misma entrega (elimina la segunda pasada de normalización que consumió B1a/B1b/B2a/B2b), objetivo del lote generado por script y auditoría dirigida por promesa; el precio es que los cambios **no están medidos** y la proyección no descuenta su ahorro. *Revisión en tres pasadas hasta aprobar con observaciones*: conserva el registro de los rechazos y de lo que quedó declarado, a cambio de que N2 y N3 vivan como deuda en vez de corrección.

**Deuda técnica detectada.** **(1) Cero candidatos deja el costo experimental sin calibrar**, y las sospechas S1/S2/S3 quedan registradas en `experiments/suspicions.json` sin experimento, cada una con la evidencia que faltaría para promoverla o descartarla; ninguna autoriza poda. **(2) N3 del review:** seis filas citan fragmentos que viven en un test hermano que no ejecutan (declaradas con sus nodeids en el informe §2); sustituirlos por aserciones propias exige otra pasada de auditoría. **(3) N2:** el bloque de cierre usa el rótulo `ses_orquestador_cierre`, sin id de sesión del runtime; sus tokens se declaran «no disponibles», no cero. **(4) O2:** el volumen de lectura de caché (92,9 M tokens) ya está en `costs.json` y en el informe; falta decidir si entra en la noción de costo que el dueño quiere gobernar. **(5)** La proyección es lineal y por cota alta y no descuenta el ahorro esperado de los cambios de método. **(6)** El tramo es el 20 % más nuevo **por construcción**: no es muestra aleatoria. **(7) Suite completa de la feature no realizada** (la exige el gate de cierre del epic). **(8)** Los **siete `deferred-hardening`** de `spec.md` §11 —antigüedad individual de cada protección, demostración universal de redundancia, poda y consolidación efectivas, extrapolación estadística de redundancia, backfill fuera del tramo, autenticación criptográfica de ejecuciones y métricas, y automatización general del juicio semántico— quedan conservados con su disposición en `docs/specs/016-003-suite-review-tranche-1/closure.md`, sin que ninguno aplace PC-1..PC-10.

**Next feature in queue.** Ninguna: `016-003` era **orden 3/3** y el plan del epic queda completo. Lo que sigue es el **cierre de `epic-016-traceability-and-suite-review`** con la **suite completa por el gate atribuible** (criterio de aceptación del epic), que hoy no está corrida. Publicar y desplegar siguen siendo actos del dueño.

## 2026-11-04 — Cierre epic 016 (trazabilidad y revisión de suite)

`epic-016-traceability-and-suite-review` **cerrado** con las 3/3 features (`016-001`, `016-002`, `016-003`) y
**suite completa verde atribuible**: `scripts/cdad-ci-gate.py --base 116ef8cf` sobre `4c543721`, árbol limpio,
**1 989 passed, 0 failed, 5 skipped**, un solo intento `finished` (~71 min;
`.cdad/local/gate-20261104T051729363892Z-3050014-fbd7fdcc`). Los 5 skips son integraciones reales que se habilitan
por variables de entorno; ninguna es promesa del epic. La corrida anterior con `--base origin/main` salió roja por
`surface-rc`, no por producto: `origin/main` es una línea de publicación con squash y no comparte linaje con la
rama local, así que el diff mezcló 593 rutas previas al epic y tres quedaron sin clasificar. Queda declarado en
`docs/epics/epic-016-traceability-and-suite-review/integration.md`; los dos huecos de clasificación (la raíz
`findings/` y los archivos no-`.py` bajo `tests/`) se registran como deuda, no como silencio.

**Qué no cambia.** No se publicó ni se desplegó: el HOME instalado sigue sin el registro de vínculo, el
`gap-report` y el revisor de tramos. Los tramos 2–5 de la revisión no forman parte del epic; el tramo 2 está
autorizado por `docs/specs/016-003-suite-review-tranche-1/tranche-1/decision.md`, con revisión si el costo se aparta
más de 30 % de la proyección.

## 2026-11-04 — Despliegue y publicación del epic 016 (autorizados por <owner>)

Epic 016 desplegado al HOME y publicado en `origin/main` como un commit squash (`cbeab5f0`, padre
`666c37b8`, fast-forward, exactamente 1 commit desde la base capturada; 98 archivos, +50 643/−5 326).
Instalador: **11/11 agentes**, árbol canónico de skills **byte-idéntico al repo** (con las dos herramientas
nuevas y sus referencias), respaldo en `<workspace>/archive/20261104-1339-cdad-pre-epic016`. `install.sh --check`
y `scripts/validate-subagents.sh` (F011) salen rc=1 por los 16 caminos de skills que son symlinks a
`~/.agents/skills` —artefacto del entorno, no drift de contenido—; `make validate` da 182 PASS / 1 FAIL por el
mismo F011 preexistente y no se declara gate verde. Saneamiento de la publicación: rutas locales e ids de
sesión, incluidos los truncados que ya estaban publicados en 43 archivos previos, a marcadores estables; sin
hallazgos de patrones privados. Lo publicado coincide con el árbol del cierre más ese saneamiento; el
historial detallado sigue local y `main` local queda un commit por delante del remoto, por diseño.

Corrección posterior: la publicación `39232b77` incorpora el fixture versionado del store legado 003-007,
que la regla `.cdad/` del `.gitignore` ocultaba al export —un clon público fallaba 2 tests—. Verificado sobre un
worktree limpio de `origin/main`: 22/22 verdes. El `.gitignore` que ignora un fixture publicable queda como deuda.

## 2026-11-13 — 018-001-orchestrator-start

Feature 018-001 completada: entrada compacta del orquestador, ayudas CLI accionables, ejemplos conectados, patrón de captura de evidencia. Implementación en commit 6fad577c. Tests reales en tests/test_orchestrator_startup_usability.py (6 pasan). Revisión independiente sin bloqueantes. Deferred-hardening: control automático de lecturas, benchmarks estadísticos, ayudas exhaustivas, rediseño de historial, transporte externo completo.
