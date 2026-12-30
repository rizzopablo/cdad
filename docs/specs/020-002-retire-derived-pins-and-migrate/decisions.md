# Decisions — 020-002 retire the derived pins and migrate

Adjudicated by the orchestrator under <owner>'s delegated HITL for epic 020
(`docs/epics/epic-020-project-agents-from-system/execution.md`). Each decision
answers one open question of `discovery.md` §5, plus the items the discovery
report settled by reading the code. They govern the spec and the plan; the
spec's own §4 may renumber them.

## D1 — The version check compares the same effective view the renderer uses

The version check resolves OpenCode agents exactly as `prepare` does
(`CDAD_OPENCODE_AGENTS_DIR`, else the union `$XDG_CONFIG_HOME/opencode/agents` +
`$HOME/.config/opencode/agents`, deduplicated by `realpath`, XDG first). It
compares the **roots that actually supply agents** — the winning root of every
id in the effective view — and reports a difference when two roots supply the
same id with different content, naming the id and both roots.

- A root whose marker (`version.txt`) is absent is reported as **unknown** for
  that root, never as coherent: absence stays absence.
- No new project-side record of versions is created. The installation's own
  `version.txt` (written by `install.sh`) stays; it is installation metadata, not
  a project pin.
- No attempt is made to detect what an already-open session loaded: the check
  remains read-only and states that limit.

## D2 — The `project` leg and its exit code retire

The version check keeps three pieces and loses the fourth:

- **Retired:** the `project` leg, the manifest reader that fed it
  (`source_version`/`source_dir` of the project's derived manifest) and the
  `NO-PROJECT-AGENTS` verdict associated with that leg (`rc=4`). The verdict is
  an absence of a mechanism that no longer exists, so it stops being an outcome.
- **Kept:** the `agents` (installed OpenCode view), `CLI` (the running tree's own
  marker and its installation boundary) and `claude-code` (from the activation
  registry or the global install, only when detectable) legs.
- **Exit codes:** the retired `rc=4` disappears with the leg; the surviving
  verdicts keep their codes. `status` stops naming `project` in
  `divergent_legs` and stops offering a resolution for it.

## D3 — `--install-root` retires with the leg it substitutes

`--install-root` assigned the same marker to both the `agents` and `CLI` legs,
which substituted their comparison instead of proving it. With the `agents` leg
now resolved as the effective view (D1), the flag has no meaning left: a caller
that wants another installation declares `CDAD_OPENCODE_AGENTS_DIR` (agents) or
runs the check from that tree (CLI). The option is removed from the parser with
no alias and no shim; a caller that needs it gets the standard usage error.

## D4 — `republish-agents` retires from the parser; `withdraw` stays

The operation is removed from the CLI parser and its dispatch removed with it.
No alias, no writer, no "deprecated" stub: a stub that still exists is an
interface someone will call. `prepare` is the sole writer of the block it used
to publish (020-001 U5a made them share the plan), so nothing is lost.

`register-transition --transition withdraw` is **kept unchanged**: it retires a
prepared packet and is unrelated to republication (007-006 §2.3/§10).

The documentation that names the verb (`project-execution.md`,
`orientation.md`, `project-start.md`, `capabilities.md`, `README.md`, the
orchestrator role source and its generated agents) is updated or its passage
superseded; generated agents are regenerated from `sources/`, never hand-edited.

## D5 — The methodological trigger is an observed change, not historical detection

The obligation to consult `layout-migration.md` when a project's layout changed
stays, but its trigger is an **observed present incoherence** (the check's
verdict and its named causes), never a promise to reconstruct a change that
happened while nobody was looking. The text that detected the trigger through
`source_version` is retired with the pin.

## D6 — "No project agents" is scoped to OpenCode-owned artifacts

The acceptance is stated over the artifacts the product itself owns:

- no `.opencode/agents/.cdad-derived.json`, no product-owned
  `.opencode/agents/cdad-*.md`;
- foreign files under `.opencode/agents/` survive;
- modified product-owned copies keep refusing (020-001 D4), they are not deleted
  or adopted silently;
- `.claude/agents/*.md` are out of scope and keep their behaviour (D17).

A literal universal ("no project has any agent file") contradicts both the
foreign-file preservation and D17 and is not adopted.

## D7 — Keep the readers that migrate; retire only the writers

Retired (the pin machinery): `_derived_source_dir` with the old precedence, the
version/source-dir computation and the origin-contradiction warning, the full
agent reconstruction and serialization, the `model:` reading/writing
(`_project_models`), the obsolete-name retirement of the old derivation, and
`_build_derived_payloads` (zero read references, confirmed by AST).

Kept (migration safety, not a pin): `_opencode_retirement` and its manifest
reading, because the manifest is the only proof of ownership that lets an
existing project's copies be retired safely and a modified copy be refused; the
transactional publication of 020-001; the old-transaction cleanup that mentions
a `derived` subdirectory.

Kept (the product's present function): the installed-agent loading, the derived
maps, the frontmatter/permission parsers, the source resolution, F6, the parity
checks and the current plan.

## D8 — The `.opencode/agents/**` edit deny is dropped and the parity baseline changes deliberately

The deny was added because the product wrote copies there. With no copies, the
rule protects a directory the product no longer owns. It is removed from
`_derived_maps` for the roles that carried it (test-writer, implementer,
orchestrator), keeping the policy and locator protection, the tests/private
barriers and the new `.opencode/opencode.jsonc` deny.

The parity oracle's frozen pre-change baseline is **not** re-baselined
silently: the spec declares the precise difference (which roles, which path,
which action/effect), and the test asserts exactly that declared set. A general
tolerance is rejected.

## D9 — The installer's metadata stays; its justification changes

`install.sh` keeps `version.txt` (the installation's own marker), the
installation manifest's `source_version`/`source_dir` (they describe the
installation, not the project), the agent deployment and its own drift
detection. Only the comment that justified them by the retired derived manifest
is corrected.

## D10 — This checkout is migrated as an explicit step, not by assumption

The discovery found that this checkout still carries
`.opencode/agents/.cdad-derived.json` and no `.opencode/opencode.jsonc`: the
delivery of 020-001 and the migration of this environment are different facts.
020-002's plan includes one explicit migration step for this repository's own
project, run with the product's own `prepare` after the code lands, and recorded
as evidence (before/after tree, the retirement outcome). No other external
project is touched, and no deployment is performed.

## D8 amendment — the `.opencode/agents/**` deny STAYS (plan-review-002 N1, 2026-11-22)

D8 said the deny was added because the product wrote copies there, so with no
copies the rule protected a directory the product no longer owned. Review N1
showed the premise is incomplete, and the measurement settles it:

- `docs/specs/006-005-native-path-parity/spec.md:187,321` records, measured with
  `opencode debug agents`, that **the runtime prefers a project-local
  `.opencode/agents/<name>.md` over the global agent of the same name**.
- The deny is therefore not an ownership artifact: it is the barrier that stops a
  role whose edit map is `* allow` (implementer, and the wildcard arms of
  test-writer and orchestrator) from **authoring
  `.opencode/agents/cdad-<role>.md` and shadowing its own installed agent** in
  later sessions — a permission self-escalation across sessions.
- 006-005 PD-24, O-4 and INV-16 depend on it, and two live tests
  (`test_006_005_u3b_derived_temporary_permission.py`'s overlap case and
  `test_006_005_reviewfix.py`'s `DENY_PROBES`) assert it. Removing the rule turns
  both red, and the removal also flips the verdict for a temporary root declared
  under `.opencode/agents/` — the case 006-005 measured, not a hypothetical.

Decision: **the `(edit, .opencode/agents/**, deny)` rule is preserved** for
test-writer, implementer and orchestrator and their installed stack variants. What
changes is its justification, not its effect: it is a role barrier over a
runtime-loaded directory, not a projection of product ownership.

Consequences for 020-002: PC-7 becomes a **preservation control** (the rule is
still present for the five installed agents); PC-8's delta stays exactly the
020-001 PC-7 exception — **no new parity difference** and the frozen baseline is
untouched; PC-8's "no test-writer verdict changes" sentence is limited to the
frozen oracle and withdrawn as a general claim. U3 loses its production change:
either it becomes a verification-only control or it merges into U1. 020-001 §7's
last pending item ("dropping the `.opencode/agents/**` edit deny") is withdrawn by
this decision; the closed spec gains an additive note, not a rewrite.

The options the reviewer listed are rejected for these reasons: (1) superseding
PD-24 opens the self-authoring vector; (2) refusing temporary roots that overlap
the directory closes only that collision, not a direct write by a `* allow` role;
(3) "a deny only for the overlap" is a narrower version of the rule that already
exists, and narrowing it would leave the direct vector open.

## D11 — The documentary-contracts reference does not govern this engagement

Two dispatches blocked because a documentary guard test made the role demand
`skills/cdad-cycle/references/documentary-contracts.md`, which is outside its read
scope. The reference scopes itself: *"It applies when an engagement declares a
documentary product — code work keeps the rules of its own role."* 020-002 retires
a verb and a pin chain: the product is executable code. A test that guards a prose
file is a documentation *guard*, not a documentary product, and PC-05 says a
documentary engagement creates no documentary variant.

Therefore, for every packet of this feature: that reference is **not required and
not in scope**, and its absence is by design. Packets that touch a documentation
guard carry this determination in their objective. The substantive rule for those
guards is the disposition in `u2-audit-001.md`: assert what the guidance must say,
never a word it must avoid.
