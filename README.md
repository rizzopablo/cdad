# Contract-Driven AI Development (CDAD)

**Make AI-assisted work easier to specify, verify and hand over.**

An agent can produce convincing work without meeting the need behind it. Reviewing
everything afterward is expensive, and a new session can lose the decisions that
made the work understandable.

CDAD is a methodology and a set of skills, role definitions and command-line tools
for addressing that problem. Agree on the outcome before implementation, separate
production from verification, and keep decisions and evidence available for the
next session. It adds discipline and traceability, not a guarantee of correctness.

## Is it for you?

CDAD fits teams and individuals who regularly delegate to AI agents, maintain
work over time, or need to explain why a change is acceptable. It is useful when
requirements, independent checks and continuity matter more than the shortest
path to a first draft.

The full cycle may be excessive for disposable experiments or small, low-risk
edits. The smaller `cdad-spec-and-test` skill provides a focused spec-and-check
workflow; choose the scope deliberately rather than scoring a project against
an arbitrary threshold. CDAD complements TDD, BDD and domain modeling rather than
replacing them.

## How the work happens

1. **Discovery:** understand the existing system, constraints and actual need.
2. **Specification:** describe the promised behavior, limits and acceptance evidence;
   obtain the required approval before implementation.
3. **Anti-gaming TDD:** inspect existing protection, write discriminating checks for
   new behavior, implement, and refactor. Select checks by the promise they protect,
   not quotas per postcondition or a coverage target.
4. **Review:** a separate reviewer challenges the result and reports prioritized
   findings; the authorized decision-maker determines their disposition.
5. **Merge and memory:** verify the required evidence, obtain approval, and preserve
   decisions, remaining risks and next steps in the project's Memory Bank.

An orchestrator coordinates; an architect investigates and specifies; a
test-writer checks; an implementer builds; a reviewer challenges; a scribe drafts
the memory update. Separate sessions and scoped context reduce shared blind
spots, but **they are not a sandbox or proof of independence**. Runtime permissions
and deployment controls still matter; ignore files are not access controls.

**You decide the objective, privacy boundaries and authority.** Agents can research,
draft, test and coordinate. Approval checkpoints remain with you unless you
explicitly delegate the applicable decisions with recorded limits. A receipt,
successful command or completed agent session never grants approval. Publication,
deployment and model changes need their own authority.

There is an operational cost: more preparation, evidence and review. Tests can miss
semantic defects, reviews can miss defects, and instructions cannot force a model
to read correctly. See the [methodology](CDAD_metodologia.md) and
[supervised-autonomy decision](docs/adr/ADR-011-autonomia-supervisada-limites-proporcionales.md).

## First steps

Start with one bounded piece of work and a person available to decide its scope.
After installation, ask your agent to **initialize this project with CDAD and run
its preliminary analysis**. It should preserve existing conventions, identify
what is missing, ask only for decisions it cannot infer, and prepare the first
useful delegation. The [guided start](skills/cdad-cycle/references/project-start.md)
owns that procedure; existing work must be resumed rather than initialized again.

### Requirements and installation

Use a local checkout of this repository, **Bash 4 or newer, Python 3**, and **Make** to generate
staging. The packet tools use Python's standard library; the installer does not
download Python dependencies. Your chosen runtime and the project's own test
environment must already be available. CDAD does not install either for you.

Run these commands **from the repository root**, after reviewing the installer:

```sh
bash install.sh --help
make staging
bash install.sh --dry-run
bash install.sh
bash install.sh --check
```

`make staging` generates the OpenCode and Claude Code agent sets (the current
Makefile includes the Odoo stack). The installer consumes `build/staging/manifest.json`,
not the role sources directly. It deploys owned copies into runtime directories
under HOME: `.config/opencode/`, `.claude/` and `.agents/skills/`; it does not install
into a public `agents/` or `skills/` directory at the install root.

To install into a separate adoption root, outside the source tree, and activate
it for OpenCode, Claude Code or Codex, follow
[project adoption](skills/cdad-cycle/references/runtime-adoption.md). Codex activation exposes skills;
it is not a claim that all runtimes have identical agent or transport support.
`CDAD_SKILL_EXTRA_DIRS` adds colon-separated skill destinations for other
environments; it does not configure their runtime integration.

**Update by regenerating staging and repeating install/check.** Valid user-owned
`model:` overlays survive updates. Other local modifications and conflicting
symlinks are preserved and reported, not silently overwritten. Exit code 1 can
mean pending conflicts, removals or drift: partial deployment is **not** a clean
success. Resolve the named items and check again. `--force` skips confirmation;
it is not an overwrite-conflicts switch. Uninstall is `bash install.sh --uninstall`
and follows recorded ownership. The [installer](install.sh) owns options and details.

### Runtime, model and delegation choices

Installing definitions is not the same as configuring delegation. External CLI
delegation uses **`runtimes.json` for execution settings** and **`delegation.json`
for model selection and the credential-file reference**. These are deployment
configuration, not choices an installer or agent should invent. The installer
preserves existing runtime configuration; deprecated model-profile options do
not select a model.

Follow the [delegation guide](skills/cdad-cycle/references/cli-delegation.md) for
configuration locations, destination adapters, execution modes, migration and
`capabilities` verification before dispatch. Use the runtime's own supported
configuration for permissions; do not copy configuration syntax between versions.

## Guided start

One brief instruction is enough to start a project from rest, up to the first
useful delegation: CDAD composes the existing primitives for you. The short
procedure is in
[project start](skills/cdad-cycle/references/project-start.md).

## Operating an adopted project

This section is for the human supervising work and the agent carrying it out.
`<skill-dir>` means the actual directory reported when `cdad-cycle` is loaded,
not an assumed machine path. Each CLI and subcommand provides `--help`.

- **Orient and continue:** start with `<skill-dir>/scripts/cdad_packet.py status`; it reports the
  situation and next operation, not authorization. `open-unit` opens eligible
  queued work; continuity checkpoints, `reconcile` and resume preserve the
  execution boundary. See [orientation](skills/cdad-cycle/references/orientation.md)
  and [continuity](skills/cdad-cycle/references/continuity.md).
- **Delegate and receive:** prepare a canonical packet and transmit its bytes
  unchanged. Routes A/C have different delivery forms; neither permits manual
  reconstruction of the packet. Receive, validate the durable receipt and
  materialize only authorized artifacts before the applicable state transition.
  Reception is mechanical, not acceptance. See
  [execution](skills/cdad-cycle/references/project-execution.md) and
  [re-entry](skills/cdad-cycle/references/re-entry.md).
- **Recover without repeating effects:** withdraw a prepared assignment that
  will not be dispatched; reconcile uncertain delivery before retrying. These
  operations are owned by the execution and continuity references above.
- **Permissions, agents and version:** a project declares its permissions only.
  When it has a policy and the installed OpenCode agents are found, `prepare`
  publishes their permissions into `.opencode/opencode.jsonc`; no derived agent
  copies are published into the project. The agents a session loads are the
  installed ones, resolved from `CDAD_OPENCODE_AGENTS_DIR` when set, otherwise from
  the XDG and HOME OpenCode agents directories. `<skill-dir>/scripts/cdad-version-check.py`
  compares the agents, the CLI and, when detectable, Claude Code: COHERENT (rc 0),
  DRIFT (rc 1, all markers present, and versions differ or one agent id has different bytes in two sources)
  or UNKNOWN (rc 3, version evidence absent). A project leg does not exist.
- **Choose evidence by promise:** reuse existing checks where they protect the
  obligation, explain each addition, and declare property-test budgets. Full-suite
  policy distinguishes focal work, feature closure and epic closure; CI hosting
  is not a universal installation prerequisite. See
  [TDD](skills/cdad-cycle/references/stage-3-tdd.md) and
  [closure](skills/cdad-cycle/references/stage-5-merge.md).
- **Use the right domain:** documentary engagements use evidence-backed
  [documentary contracts](skills/cdad-cycle/references/documentary-contracts.md).
  Odoo roles and skills apply when the product or actual change is Odoo-related,
  not merely because the coordinator runs in that environment. See
  [Odoo architecture](skills/odoo-architect/SKILL.md).

## Maintaining CDAD itself

This repository also contains its **own development tooling**, not a mandatory
toolchain for every adopting project. Its suite inventory and capability/surface
selection are described in [suite maintenance](docs/suite-maintenance.md);
[contract links](skills/cdad-cycle/references/contract-test-links.md) and
[suite review](skills/cdad-cycle/references/suite-review.md) distinguish structural
traceability from semantic protection. A valid inventory is not proof that every
promise is adequately tested.

The repository's [CI gate](docs/ci-gate.md) records attributable evidence.
Suite profiling, reconciliation and parallel execution have recorded results and
limits in the [performance closure](docs/epics/epic-017-suite-performance/closure.md);
those measurements are not a speed guarantee for another project or host.

**Minimal contract default.** This repository applies the methodology default by
reference: the architect role's R1 and the reviewer role's R3 own the
minimal-but-sufficient contract rule, in
[the architect role](sources/roles/architect.md) and
[the reviewer role](sources/roles/reviewer.md) and in the generated architect
and reviewer role instructions that carry it. R1 keeps only the conditions
indispensable to each observable promise, with reasoned `deferred-hardening`,
and R3 assesses minimality and sufficiency in independent draft review without
weakening acceptance; the approved contract remains the result-review baseline.
This note adds no competing definition.

### Epic branch and push hygiene for this repository

This repository applies the methodology default by reference: a new epic gets
its own epic branch from the project's integration base, owned by
[epic discovery](skills/cdad-epic/references/epic-discovery.md), and each
authorized push prepares a single squashed, sanitized commit following the
rule owned by [stage 5](skills/cdad-cycle/references/stage-5-merge.md). The
repository's specific publication procedure remains owned by its
[publication policy](docs/publication-policy.md).

### Evidence cadence for this repository

This declaration applies to development of this repository only. Adopting projects
keep the general methodology defaults in
[stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md) §"Test evidence policy";
this repository's application of that policy is:

| Moment | Ordinary verification |
|---|---|
| Each task | Focused verification and proportional regression over the affected surface; no routine complete suite during iteration, debugging or a role handoff. |
| Feature inside an epic | Proportional integration, including affected shared contracts; the full suite is omitted by default. The closure records `suite completa no realizada`, the reason, the selection actually executed and its limits. A named risk can justify broader evidence, subject to sufficient authorization. |
| Standalone feature | One ordinary full-suite run at closure, subject to sufficient authorization. Approving the implementation or having the command available does not authorize it. Without sufficient authorization, the closure records `suite completa no realizada`, the reason, the selection actually executed and its limits; the omission is not a green result. |
| Epic closure | One ordinary complete run; the policy approval authorizes it. Omitting it requires the owner's express dispensation, recorded with its reason for that closure. |

The general methodology recommendation of a complete suite at feature closure, and
its permitted recorded omission, remain distinct from this repository's choice for a
feature inside an epic: omit the complete suite by default and record the omission as
above. [Suite maintenance](docs/suite-maintenance.md) remains authoritative for
selection mechanics, and the [CI gate](docs/ci-gate.md) describes its own full-run
gate; neither changes this ordinary cadence.

**Reuse and repetition.** Cite an equivalent registered run under
[re-entry.md](skills/cdad-cycle/references/re-entry.md) §"Equivalence of a registered
run"; a change of role or gate alone is not a reason to repeat it. Repeat only for a
recorded named risk or invalidated evidence, at the breadth that risk or invalidation
requires; complete repetition is justified only when that breadth is warranted, and
retry conditions and authorization still apply. An omission, failure, stale or
non-attributable result is never presented as green; relevant skips and instability
stay visible, and missing evidence for a committed obligation blocks acceptance
rather than being excused by this cadence or its budget.

**Commands and environment.** Run from the repository root in this repository's
Python/pytest environment. Focused selections use `python3 -m pytest -q` with the
selected test paths or nodeids. The complete selection is `tests/`, identified by the
existing documented single-process command:

```sh
CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite python3 -m pytest -q tests
```

That command identifies the complete selection, not the ordinary execution shape
below. Before execution, verify that the chosen temporary directory exists, is
writable and searchable, has sufficient capacity, is outside Git worktrees and has no
`version.txt` in its ancestors; an unusable override may silently fall back to
another temporary location, including `/tmp`. See
[suite maintenance](docs/suite-maintenance.md) for operational details. Structural
inventory validation (`python3 scripts/cdad-suite.py validate`) and `--collect-only`
inspection are not test execution.

**Cost and budget.** The attributable historical measurement is **73 min 47 s** for
two sequential halves (**21 min 33 s** and **52 min 14 s**), covering **255 files,
2,211 passed, 5 skipped and 0 failed** on 2026-11-22
([020-002 closure](docs/specs/020-002-retire-derived-pins-and-migrate/closure.md)
§"Full suite"). Separately documented non-parallel complete runs range from **46 to
103 minutes** depending on host load ([CI gate](docs/ci-gate.md)). Neither measurement
guarantees present duration or establishes a speedup between revisions or execution
shapes. The planning budget for one ordinary complete run is **120 minutes of
wall-clock execution for both halves together**; it is an operational allocation,
not an observed duration, a command timeout or authorization for additional runs. If
the environment or budget is insufficient, record the limitation and resolve it or
escalate before claiming completion.

**Ordinary execution strategy.** Run two sequential halves: derive and record two
disjoint file lists from the current complete collection, covering it exactly once,
and execute them sequentially against the same candidate and equivalent environment,
avoiding competing load where practicable. Each half uses the same environment
setting as the command above, including `CDAD_TEST_TMP_BASE`, and the same
`python3 -m pytest -q` invocation, with that half's explicit file list in place of
`tests`. Retain attributable commands, selections, outputs, outcomes and aggregate
duration; the halves are one logical complete run only when completeness and
attribution are established, and an interrupted or incomplete execution remains
identified as such. Two halves are ordinary because previous single-process runs
showed load-dependent failures in concurrency and kill tests. The single-process
command remains available with that known limitation.
`scripts/cdad-suite.py parallel` is an alternative when parallel execution is
deliberately selected under its
[documented conditions](docs/specs/017-001-suite-performance/performance/parallelism.md),
and the [CI gate](docs/ci-gate.md) applies when an attributable CI verdict is
required: its entry point is `scripts/cdad-ci-gate.py --base <ref>`, and
`scripts/cdad-suite.py close --all` is its internal pytest step; neither is the
ordinary local strategy, nor does either justify an automatic additional complete
run.

### Focused route for contained corrections

This declaration applies to development of this repository only. For one
contained correction, a maintainer may use the focused route instead of the
standard or complex procedure; the route is used only with explicit approval:
for each use, the owner or an expressly authorized delegate approves the choice
and specification. A delegation is bounded and does not carry over
automatically or grant an implicit exemption.

- **Entry and exclusions.** One bounded outcome qualifies with a known cause or
  authoritative source, identified affected consumers, settled design
  decisions, sufficient discovery and an available verification method;
  executable, semantic-only and mixed corrections qualify on the same terms,
  including contained tooling or test maintenance. Unknown impact, conflicting
  sources, multiple independently deliverable outcomes, or changes to
  methodology defaults, permissions or shared contracts exclude entry.
  Ineligibility leaves the existing
  [Trivial calibration](skills/cdad-cycle/references/stage-2-specification.md)
  §"Variants by size" and every other mode available.
- **Records, stop triggers and return.** Record scope, eligibility evidence,
  applicable checks and the competent decision in the existing unit and
  approval records. A discovered exclusion, expanding scope, unavailable
  verification or lost authority stops focused execution: record the trigger,
  preserve valid evidence and outstanding obligations, and resume the ordinary
  cycle at the earliest affected stage. Renew approval when the contract
  changes; do not resume without sufficient authority.
- **What is saved.** Reuse still-valid discovery and perform any missing
  investigation; settle scope in a short dialogue without a separate brainstorm
  dispatch when consultation is unwarranted; obtain one compact Trivial
  specification plus corrections within the bounded rounds instead of a
  standard-length specification or a separate complex-feature plan. Independent
  draft review is retained by default; it is omitted only by an explicit owner
  exemption recorded in the approval's `stage_history` entry (`exempted_by`,
  `delegated`, `requested_by`, `reason`) (see
  [stage-2-specification.md](skills/cdad-cycle/references/stage-2-specification.md)
  §"Draft review sub-phase"), and an exempted review is never credited as
  performed. These savings concern preparation, documentation and conditional
  consultation; for an executable fix they do not remove the independent
  failing test, implementation or result review. No additional saving over an
  already correctly calibrated Trivial execution is guaranteed.
- **Executable, semantic and mixed fixes.**
  [stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md) §"Routing by
  verification method" applies: pending executable behavior keeps the
  independent test-writer (AUDIT / POST-AUDIT where applicable, genuine RED)
  and GREEN by a separate implementer who cannot edit tests; semantic-only work
  is produced within scope against approved sources with independent contextual
  review and no fabricated RED; mixed commitments keep both routes, each on its
  own part, and neither substitutes for the other. The competent test-writer
  may add or legitimately adapt tests under the existing rules; maintenance of
  existing protection follows its applicable audit route without manufacturing
  pending behavior or unnecessary implementation; the producer never changes
  its acceptance oracle.
- **Retained safeguards.** Proportional regression follows the
  [evidence cadence for this repository](#evidence-cadence-for-this-repository);
  independent result review, applicable correction verification including
  contextual re-review, competent acceptance and ordinary closure with
  applicable Memory Bank work remain. Preserve required packets, receipts,
  re-entry and state registrations, findings, dispositions, correction history
  and attributable evidence for work performed; correction rounds stay bounded
  by
  [bounded-review-cycles.md](skills/cdad-cycle/references/bounded-review-cycles.md).
  Neither inline execution nor a draft exemption replaces independent result
  verification.
- **Post-closure findings.** When a defect is reported after a feature closure,
  the orchestrator first evaluates this focused route. This post-closure
  shortcut applies only when all six conditions hold: the cause is known and
  supported by recoverable evidence; the affected consumers and correction
  scope are identified and bounded; the required observable result is
  unambiguous; no new design decision is necessary; no sensitive risk is
  introduced; and a reliable existing test can demonstrate the reported defect
  and its correction. The exclusions, competent per-use approval and ordinary
  alternatives above still apply; these six conditions govern only this
  shortcut. If a condition is false, unknown or becomes invalid, or on
  uncertainty, changed scope or lost verification, stop the shortcut, record
  the reason, preserve valid evidence, renew approval when required and
  continue the existing applicable route at the earliest affected stage. The
  originating feature stays closed and is recorded as provenance, not as a
  reopened unit or a new authorization. An active unit may carry the correction
  only when its approved contract covers it; otherwise open a competently
  authorized unit through the existing mechanisms before dispatching the
  correction, and stop the shortcut and escalate if none is available.
  Eligibility never supplies authorization.
- **Compact contract and dispatch.** The compact contract is the carrying
  unit's one approved specification: an active unit uses its existing approved
  specification when it covers the fix, while a unit opened for the fix uses
  one compact Trivial specification. The ordinary correction dispatch pins that
  one specification by path and digest and carries it through the existing
  packet machinery; it is not a second specification, a replacement for
  approval or a supplement to an unrelated unit's contract. Without a
  separate duplicate diagnosis or parallel specification, the dispatch makes
  the originating finding and evidence, the eligibility decision, the carrying
  unit and its competent authorization, the exact correction boundary, affected
  consumers and exclusions, the expected observable result and protected
  verifier, existing failing evidence or the required pre-fix reproduction, the
  assigned role, verification obligations and stop conditions recoverable. The
  approved contract remains available in canonical form; do not alter a
  rendered packet, insert instructions into an inert preamble, omit required
  inputs or substitute an informal message for a required packet. Reuse valid
  investigation and accredited diagnosis and test evidence instead of
  dispatching another discovery or brainstorm solely to restate them, and
  retain the applicable specification, draft review, approval and
  correction-round requirements; missing investigation or evidence follows the
  existing applicable route.
- **Verification and implementation.** Verification retains the independent
  test-writer, AUDIT and RED obligations of
  [stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md) §"Routing by
  verification method": map the existing verifier to the promised result and
  reuse a suitable existing failing test unchanged rather than writing an
  equivalent test to manufacture RED. Establish that the failure is
  attributable to the promised defect, reusing an accredited run only under
  [re-entry.md](skills/cdad-cycle/references/re-entry.md) §"Equivalence of a
  registered run" and otherwise reproducing it before correction. Dispatch the
  bounded correction to an isolated implementer who cannot modify the protected
  oracle, run that same verifier against the correction for focal verification
  and apply the proportional regression required by the
  [evidence cadence for this repository](#evidence-cadence-for-this-repository),
  then obtain independent result review of the product, its evidence and its
  adherence to the approved boundary. Apply the existing correction and
  re-review rules of
  [bounded-review-cycles.md](skills/cdad-cycle/references/bounded-review-cycles.md),
  then complete competent disposition and ordinary closure. Semantic-only work
  continues through [stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md)
  §"Routing by verification method". A passing baseline, unrelated failure,
  ambiguous diagnosis, unavailable test or inadequate oracle invalidates the
  shortcut; do not fabricate failure, weaken the assertion, extend scope
  silently or treat contextual review as executable evidence.
- **Native recording and traceability.** For an eligible native child dispatch,
  use the existing `record --recover-native` procedure from `021-004`
  ([handoff-prompts.md](skills/cdad-cycle/references/handoff-prompts.md)
  §"Native child result recovery (021-004)") when applicable: retain its
  correlation data before dispatch and recover the completed result while its
  packet is active. Staging is not reception or acceptance; complete ordinary
  reception and its applicable checks before advancing. Record refusals
  accurately and use an existing legitimate alternative when available, without
  claiming automatic recovery or fabricating attribution; the other delivery
  modes remain available. Keep the finding, authorization, applicable test
  evidence, implementation revision, independent review, disposition and
  closure recoverable through the existing normal records, citing existing
  evidence instead of retranscribing it. No new mandatory artifact, schema, CLI
  operation, role, mode or exemption is introduced. This repository-specific
  procedure does not displace any existing focused, standard, complex, light,
  legacy, packet, documentary, native or external execution option.

### Lean closing evidence for this repository

This convention applies to development of this repository only and to new Memory Bank
entries; earlier entries stay as they are. It works with the neighbouring
[evidence cadence](#evidence-cadence-for-this-repository) and
[focused route](#focused-route-for-contained-corrections); neither policy changes.

- **Where closing evidence lives.** The feature closure
  (`docs/specs/<feature>/closure.md`) owns detailed delivery, gates, verification
  results, suite omission (`suite completa no realizada` with its required
  particulars) and debt dispositions. Both living entries (`docs/activeContext.md`,
  `docs/progress.md`) identify the feature and link to that exact repository-relative
  closure; neither repeats the verification report.
- **What each Memory Bank entry keeps.** The active-context entry keeps the outcome,
  relevant decisions with reasons and trade-offs, technical debt including every
  `deferred-hardening` disposition, and next work. Progress keeps current status, the
  dated Done outcome and any debt independently required there. The ordinary ADR
  decision is unchanged (see [stage 5](skills/cdad-cycle/references/stage-5-merge.md)
  and the [scribe role](sources/roles/scribe.md)).
- **How to read.** CDAD's own operators use the existing bounded operational view for
  orientation (`<skill-dir>/scripts/cdad_packet.py status`; see
  [orientation](skills/cdad-cycle/references/orientation.md)). For local questions,
  read the current or specifically relevant Memory Bank section. The scribe still
  reads the full diff and consults the current and relevant sections of the required
  Memory Bank sources, expanding on doubt. Missing context, conflicting evidence,
  recovery and explicitly required complete reads take precedence; no scope or
  packet-validation requirement is relaxed.

## Further reading

- [Full methodology](CDAD_metodologia.md)
- [Project brief](docs/projectbrief.md), [progress](docs/progress.md) and [changelog](CHANGELOG.md)
- [Specifications](docs/specs/) and [architecture decisions](docs/adr/)
- [Study resources on NotebookLM](https://notebooklm.google.com/notebook/c4a9bab2-d26d-49bd-9ec7-50d256ed1dec)

## License

See [LICENSE](LICENSE) for the GNU General Public License, version 3.
