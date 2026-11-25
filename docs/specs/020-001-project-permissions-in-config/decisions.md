# 020-001 — Governing decisions (owner-delegated, 2026-11-21)

These decisions answer the open questions of the discovery report
(`discovery.md`) under the HITL delegation recorded in
`docs/epics/epic-020-project-agents-from-system/execution.md`. They govern the
specification draft and may be refined by it only with an explicit, recorded
amendment.

## D1 — One renderer for the `agents` block

Activation and `prepare` share **one** renderer function that owns the `agents`
entries of `.opencode/opencode.jsonc`; activation keeps writing `skills` and
calls the renderer instead of writing the whole file blindly. Rationale: one
writer, one merge rule, no divergent copies of the ownership logic (discovery
Q1, option b).

## D2 — Hand-edited owned permissions are refused

If an owned agent entry's permissions differ from what the renderer would
produce, the renderer refuses and writes nothing, naming the entry. It never
overwrites a hand edit silently. Rationale: the same fail-closed rule the
product applies today to hand-modified derived agents (discovery Q2).

## D3 — Roles without rules get no entry

A role whose policy produces no rules is omitted from the `agents` block.
Rationale: the installed agent already carries its own rules; an empty entry
adds nothing and creates a second place to reason about (discovery Q3).

## D4 — No stale project pin survives 020-001

When 020-001 starts rendering the config, it also retires the
`.opencode/agents/cdad-*.md` files and the `.opencode/agents/.cdad-derived.json`
manifest **that the product owns**, leaving foreign files untouched. Rationale:
keeping both definitions during the epic would preserve the old `model:` pin and
create a silent precedence question; the feature must leave the project without
its agent copies, which is the owner's intent. The retirement is part of the
same change, not deferred to 020-002.

## D5 — Strict JSON, fail closed

The renderer parses the existing `.opencode/opencode.jsonc` as strict JSON. A
file with comments or any content it cannot parse makes the renderer refuse
without writing. No JSONC round-trip is attempted. Rationale: silent comment
loss is worse than an explicit refusal (discovery finding 6).

## D6 — Reset effect: `allow`, with a declared limit

The reset rule emitted before each role's derived block uses `allow` for the
actions the derivation owns (`read`, and `grep`/`glob` when the installed agent
carries them). Rationale: today's derivation drops the installed rules for those
actions, so the effective verdict for an unmatched path is the runtime default;
the measured default in OpenCode v2.3.0 is allow. **Declared limit:** parity
assumes that default. If an installed agent carries an explicit catch-all `deny`
for an owned action, the renderer refuses (F5) instead of guessing.

## D7 — Protect the new artifact

Every role's rendered block ends with an `edit` deny on
`.opencode/opencode.jsonc`, the file that now holds the permissions. This
narrows permissions only and amends I-3 by one rule.

## D8 — Fail closed for rule-less roles with installed owned-action rules

D3 stays: a role with no policy rules gets no entry. If such a role's installed
agent carries `write` or `grep`/`glob` rules — which today's derivation would
drop — the renderer refuses (F5) instead of leaving a behavior difference
unproven. It does not happen in the installed agents measured today.

## D9 — No source directory: refuse only when copies would be left behind

If there is no installed source to render from and the project still owns
derived copies, `prepare` refuses instead of retiring them: retiring the copies
without writing the block would widen permissions. When there are no owned
copies, the existing rc=0 warning (R9) stays. This confirms the plan's proposal
in §4.

## D6 — Amendment after review round 1 (2026-11-21)

D6 as originally written emitted `read * allow` as the reset, which shadows the
runtime's leading `read *.env ask` rules and widens access to secrets. The
amended rule: **the reset never emits a catch-all.** It neutralizes only the
resources the installed agent itself declares for the owned actions
(`read`/`grep`/`glob` where present); the runtime's leading rules stay in force.
The parity oracle includes a frozen fixture of those leading rules, taken from
`opencode debug agents`, and the path set includes `.env`, `sub/.env`,
`x.env.local` and `.env.example`.

## D10 — The delegation adapter must follow the new publication

`cdad_delegate_opencode.py` currently refuses to dispatch unless
`.opencode/agents/<agent>.md` exists. D4 retires those copies. The adapter must
validate the agent from what the project now declares (the owned
`agents.<id>` entry in `opencode.jsonc`) or from the installed agent, with its
own fail-closed case when neither exists; its tests (`test_005_010_t2`, `t4`)
are reworked. A delegation test must pass in a project with no
`.opencode/agents/`. This is a unit of 020-001, not of 020-002.

## D11 — The installed-agent source must be the set the runtime loads

F1, D6 and D8 validate against `_derived_source_dir` (env var, registered
adopted root, HOME). The spec must state that source and require it to equal the
directory the runtime loads; when the registered adopted root differs from the
runtime's global agents directory, `prepare` refuses and names both. A test uses
an adopted root that is not HOME.

## D12 — U4 depends on U3

Activation's cross-order check (PC-10) is meaningless before `prepare` writes the
block. U4 depends on U3; PC-10 is a combined check after both.

## D13 — Complete the test inventory before the correction

The plan must classify all 31 test files that mention `.opencode/agents` or the
manifest as rework / unaffected / 020-002 with a reason, and move
`test_007_006_withdraw_and_republish.py` into 020-001 because U5 changes its
behaviour. No unit may declare as a regression a test the same unit breaks.

## D14 — Approval binds clean documents

`spec.md` and `plan.md` must carry only the document text: no role-report
preamble and no evidence section. The received bytes stay in the inbox and in
the runtime results. Round 2 reviews the clean bytes; approval binds them.

## D15 — P2 migration and module identity

The plan states how pre-change activation records (whole-file sha) are read on
the first activation after the change and that pruning never removes a file
carrying owned entries. It also records that the renderer module's two installed
copies travel together (activation and prepare import from the same installed
tree), so D1's single function is not two divergent implementations.

## D6-a — Confirmed: re-emit the runtime's leading rules after the reset

Re-emitting the runtime's frozen leading rules for the owned actions (except the
`* * allow` catch-all) after the resource reset is approved as part of the
amended D6. The constant lives in the renderer module, carries its runtime
version, and is the same frozen fixture the parity oracle uses. This is the only
way to keep `.env` reads at `ask` while neutralizing the installed agent's own
rules.

## D16 — D11 harness rework is in scope

Existing test fixtures that register an install outside HOME and would now hit
F6 are reworked in U3/U7 to point at the runtime directory through
`CDAD_OPENCODE_AGENTS_DIR` or HOME. This is part of 020-001, not deferred.

## D17 — Owner scope amendment (2026-11-21): OpenCode only; Claude Code keeps its copies

The project agent copies existed because Claude Code's CLI needs `.claude/agents`
files, and because OpenCode had no per-project permission mechanism. The probe
proved the config-only mechanism; OpenChamber/OpenCode no longer need any agent
artifact in the project.

Therefore: 020-001 stays OpenCode-only and retires `.opencode/agents`. Claude
Code keeps its `.claude/agents` copies and its adopted-root provenance; 020-002
does **not** retire them. ADR-017 remains in force for Claude Code agents and is
amended only for OpenCode agents: they come from the runtime's global directory.
No pin mechanism is added; for OpenCode there is nothing left to pin. The
amendment notes list ADR-017, the 003-006 runtime-adoption spec and
`references/runtime-adoption.md`; F6's message names the remedy for OpenCode.

## D6 — Second amendment (round-2 review, finding 3)

F5 refuses an installed catch-all for an action the reset covers (`read`,
`grep`, `glob`) of **any** effect: a catch-all `allow` suppresses the re-emitted
`.env` rules, and a catch-all `ask` turns today's allow into ask. `edit` is
exempt: every derived edit map starts with `*` and PC-4 proves the shadowing;
the installed architect carries `edit * deny`, so refusing it would block every
role.

## D11 — Amendment (D17): the adopted root is not an agents source

Order: `CDAD_OPENCODE_AGENTS_DIR`, then the runtime's global agents directory
(`<HOME>/.config/opencode/agents`). The registered adopted root supplies only
`skills`; it is never an agents source for OpenCode (ADR-017 amended for
OpenCode). F1/D6/D8 validate against that source. F6 refuses a declaration
naming the registered adopted root's agents directory and names the remedy. A
project activated against an isolated root prepares without refusing (PC-16).
The variable is a trusted declaration, bounded as the spec states.

## D12 — Correction: PC-9

The cross-order check (activation→prepare and prepare→activation) is **PC-9**,
not PC-10.

## D15 — Amendment: the real two-tree layout

Activation runs from the checkout (`scripts/cdad-activate.py`) and imports the
module from `<checkout>/skills/cdad-cycle/scripts/`; `prepare` runs from the
installation and imports the module from its own `skills/cdad-cycle/scripts/`.
The two trees can be different versions; no identity check is added (no pin,
D17). U4 tests the checkout layout, the missing-module refusal and the install
deployment.

## D16 — Amendment: rework follows D11

Fixtures that declare the variable inside a registered adopted root are reworked
to declare the runtime's directory (HOME); registered roots outside HOME no
longer trip F6.

## D11 amendment — the XDG measurement (2026-11-21, U3)

The spec's VERIFY was executed with an isolated HOME and a decoy
`XDG_CONFIG_HOME`:

1. The decoy directory held an XDG-only agent (`cdad-decoy`) and an XDG variant
   of an installed id (`cdad-test-writer`, carrying a `*.probe-xdg` rule).
2. `opencode --standalone debug agents` listed `cdad-decoy` and kept every
   HOME-only id visible.
3. For `cdad-test-writer`, the reported rules were the XDG variant's (it carried
   `*.probe-xdg` and lost the HOME file's `src/**` rule).

Conclusion: the runtime reads both directories and, for the same id, the XDG
copy wins. The source is the union with XDG first, not HOME alone; the spec's
D11 source paragraph and its VERIFY note are amended accordingly. The
`CDAD_OPENCODE_AGENTS_DIR` override keeps its precedence.

## D10 amendment — the installed body is required (review F-1, 2026-11-22)

The adapter's first reading of D10 accepted an owned `agents.<id>` entry by
itself. Review F-1 showed the hole: with no installed source, `prepare` warns
(R9) and leaves the recorded entries in place, so the adapter would dispatch to
an id the runtime does not load — and the probe measured that an entry without
a body builds an allow-all primary agent. The rule is therefore: **the installed
file is required**; the owned entry is a declaration that the project wants the
rules, never a substitute for the body. The delegation test's accepted case is
"entry + installed"; "entry without installed" is `blocked`, named, with no
session. This amendment narrows D10; it does not widen any permission.
