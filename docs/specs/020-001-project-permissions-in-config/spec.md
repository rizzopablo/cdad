# Spec — 020-001 project-permissions-in-config

**Status: Approved by the CDAD orchestrator under <owner>'s delegated HITL for epic-020 on 2026-11-21.** It follows decisions D1–D17 (with D6, D11, D12, D15 and D16 amended on 2026-11-21). There are no open questions left.

## 1. What it does

For OpenCode — and only OpenCode — the project keeps permission rules and nothing else. When `prepare` runs, and when activation runs, CDAD writes into `.opencode/opencode.jsonc` the `agents.<cdad-id>.permissions` entries, computed from `docs/cdad-policy.json`. Activation keeps writing `$schema` and `skills`. The installed agent keeps supplying its body, description, mode and model.

In the same change, the OpenCode agent copies the product owns are retired (D4):
- `.opencode/agents/cdad-*.md`;
- `.opencode/agents/.cdad-derived.json`.

Files the product does not own are left alone. The OpenCode delegation adapter checks the agent against the new publication instead of the retired copy (D10).

Claude Code is out of this feature (D17). Its `.claude/agents/*.md` copies and their adopted-root provenance stay as they are; 020-002 does not retire them. ADR-017 remains in force for Claude Code.

## 2. Contract

**Single renderer (D1).** One module function owns:
- the `agents.<id>` keys whose id is a classified CDAD id present in the installation;
- the `$schema` and `skills` keys, which only activation passes in.

Everything else is preserved: other top-level keys and `agents.<other>`. Activation, `prepare` and `republish-agents` all call it. Callers pass the entries already computed; the module never computes rules.

**Installed-agent source (D11, amended by D17).** The source of installed ids and rules is the directory OpenCode loads its agents from. It resolves in this order:
1. `CDAD_OPENCODE_AGENTS_DIR`, when set and non-empty: the operator's explicit declaration of that directory. It is used as given (after `~` expansion) and is not compared with the default.
2. The runtime's global agents directory: `<HOME>/.config/opencode/agents`, with the HOME in effect at call time.

The registered adopted root is **not** an agents source (ADR-017 as amended for OpenCode); it keeps supplying `skills` through the activation file. A project activated against an isolated root therefore loads its agents from the runtime's global directory.

The U3 measurement (2026-11-21, opencode v2.3.0, `opencode --standalone debug agents` with an isolated HOME and a decoy `XDG_CONFIG_HOME`) supersedes the earlier "HOME only" reading: when `XDG_CONFIG_HOME` is set, the runtime also loads `<XDG_CONFIG_HOME>/opencode/agents`, and for the same id the XDG copy wins over the HOME one (an XDG-only id was visible, the HOME-only ids stayed visible, and an XDG variant of an id replaced its HOME file). The global view is therefore the union of `$XDG_CONFIG_HOME/opencode/agents` (when set to an absolute, non-empty path; a relative value is ignored per the XDG base-directory specification) and `$HOME/.config/opencode/agents`, deduplicated by resolved absolute path (`realpath`), with the earlier directory winning for a repeated id. 008-001 §4 keeps `XDG_CONFIG_HOME` inside test isolation; that is test infrastructure, not the resolution rule.

**The variable's bound.** `CDAD_OPENCODE_AGENTS_DIR` is a declaration, not a proof: the renderer cannot see what the runtime loads. It is trusted, with three bounds:
- every declared id is validated there (F1), and the parity proof uses the rules it carries (PC-4);
- with the variable set, parity is proven against the declared set; a deployment must declare the directory the runtime actually loads;
- F6 refuses the one declaration the product knows to be wrong: the registered adopted root's agents directory, which the runtime does not load (ADR-017 as amended).

Tests use the variable to point at isolated copies; that is its supported use, and it never widens a rule by itself — the rules always come from the policy.

**Accepted consequence (D17).** For OpenCode, skills can come from the adopted root while agents come from the global installation. No identity or version of either is recorded or compared (no pin mechanism). A project that wants one version either activates without an adopted root or declares the runtime's directory.

**Each role's block (amended D6, D7, D8).** For each owned id whose `_derived_maps(...)` is not empty, the block is built in this order:

1. **Reset (D6).** For each owned action `a` in {read, grep, glob} and each resource `R` that the *installed agent* declares for `a`, emit `(a, R, allow)`.
   - It never emits a catch-all. The W-2 no-grep-path rule applies to the derived map region only; the reset's grep entries are expected.
   - For the agents installed today, this resets only `cdad-test-writer` and `cdad-test-writer-odoo`: read and grep on `src/**`, `lib/**` and the test globs, and on `**/models/**` etc. for Odoo.
2. **Leading rules (D6-a).** If the reset emitted any rule for action `a`, re-emit the runtime's leading rules for `a`, except the `* * allow` catch-all.
   - Under v2.3.0 these are `read *.env ask`, `read *.env.* ask` and `read *.env.example allow`.
   - Reason: without them, a path matching both `R` and `*.env` (for example `src/x.env`) would move from "ask" to "allow" when no derived rule matches it.
   - Grep and glob have no non-catch-all leading rules, so nothing is re-emitted for them.
   - The rules are a constant in the module, taken from the same frozen fixture the oracle uses and labelled with its runtime version.
3. **Derived rules.** Today's maps, in `DERIVED_MAP_KEYS` order (`read`, `grep`, `glob`, `edit`; today's maps populate only `read` and `edit`), unchanged (I-3).
4. **D7 deny.** `(edit, ".opencode/opencode.jsonc", deny)` comes last.

Notes on the block:
- **No reset for `edit`:** every `edit` map already starts with `*`.
- **`write`:** never emitted; the final `edit *` region shadows it (PC-5).

**Fail-closed cases.** In each case the renderer refuses, writes nothing (same bytes, same mtime) and names the cause:
- **F1 — missing agent.** The packet's agent, or any id that would be declared, has no file in the source. The probe showed that such an entry would otherwise create an allow-all primary agent.
- **F2 — hand edit (D2).** An owned entry differs both from the new render and from the recorded hash. This also covers an owned entry carrying any key other than `permissions`.
- **F3 — unparseable file (D5).** The file is not strict JSON (comments included), or its top level or `agents` is not an object.
- **F4 — orphaned entry.** An entry is recorded but its installed id no longer exists. If it still matches its record, it is removed; if it was edited, the renderer refuses.
- **F5 — parity not guaranteed:**
  - the installed agent has an explicit catch-all rule for an action the reset covers (`read`, `grep` or `glob`), of **any** effect — `allow`, `ask` or `deny` (D6, second amendment);
  - or it has an action-`*` rule after its first owned-action rule;
  - or a role without rules (D3, no entry) carries installed `write`/`grep`/`glob` rules (D8).
  - `edit` is exempt: every derived edit map starts with `*`, so a catch-all there is shadowed by rule 3 (PC-4). The installed architect's `edit * deny` is such a rule.
  - None of these occurs in the agents installed today.
- **F6 — declared source is the retired isolation path (D11, amended).** `CDAD_OPENCODE_AGENTS_DIR` names the registered adopted root's agents directory. The message names the declared directory, the registered root and the remedy: OpenCode loads agents from its global agents directory, the adopted root supplies only skills, so install the agents there or declare the runtime's directory — never the adopted root.
- **F7 — no source with owned copies left (D9).** There is no source directory and owned derived copies exist: refuse and write nothing. With no copies, the existing rc=0 warning (R9) stays and no config or record is written.

**Render record.** `<operational_dir>/opencode-agents.json` holds `{"schema": 1, "entries": {"<id>": "<sha256 of canonical JSON>"}}`. It holds no version, commit or model.

**Retirement (D4).** Inside the `prepare` transaction:
- manifest-listed files whose sha still matches are retired;
- a listed file that was modified makes the run refuse;
- unlisted files are left alone;
- the manifest is removed last;
- the directory is removed only if it ends up empty.

With the manifest gone, the origin-contradiction warning (005-005 PD-13) has no project record left; it retires with the manifest, by design (no version pin).

**Delegation (D10, amended by review F-1).** Before dispatch, the adapter requires the packet agent's installed body:
- it accepts when an installed `<id>.md` exists in the source resolved as above;
- an owned `agents.<id>` entry in `opencode.jsonc` declares the rules but never replaces the body: without the installed file the dispatch is refused.

If the installed file is missing, it refuses before dispatch, names the agent and never falls back to a generic agent. A missing `.opencode/agents/` no longer blocks it.

## 3. Promises, postconditions and verification

| Promise | Postconditions | Method | Acceptance | Evidence | Limits |
|---|---|---|---|---|---|
| **A. The project carries only permissions** | **PC-1:** every owned entry is exactly `{"permissions": [...]}`; no `model`, `mode`, `prompt`, version or commit appears in the owned artifacts (clean fixture; foreign files preserved by PC-11/PC-12 excluded). **PC-2:** no `cdad-*.md` or manifest is written. **PC-3 (D3):** with the empty-map policy variant, a role with empty maps has no entry and the other entries exist. | executable | The JSON parses; the key set is `{permissions}`; a grep for `model`/`source_version`/`project_model` in `.opencode/` is empty | test log | OpenCode only; Claude Code is out of this feature (D17) |
| **B. Verdict parity (epic invariant)** | **PC-4:** for each of the 11 roles, `eval(leading + installed_fixture + block)` equals `eval(leading + _rewrite_derived_agent(fixture))`. This holds for {read, edit, write, grep, glob, shell} over the fixed path set: impl, tests, co-located tests, a test inside an impl root, `src/**`, `lib/**`, `**/models/**`, policy, locator, legacy locator, `.opencode/agents/**`, `.opencode/opencode.jsonc`, private paths (literal and subtree), temporary roots, an unmatched path, `.env`, `sub/.env`, `x.env.local`, `.env.example`, `src/x.env` and `lib/.env.example`. The only allowed difference is PC-7. **PC-5:** a fixture with an installed `write: ask` gives the `edit` verdict. **PC-6:** both the product policy and a test-writer policy with temporary roots are covered. | **combined:** (1) executable, with a last-match-wins evaluator and the frozen leading-rules fixture (taken from `opencode debug agents`, v2.3.0) on both sides; (2) contextual: `debug agents` on one role shows the installed body/mode/model and the block last, plus one real denied read where practical | All verdicts are equal outside PC-7; the `debug agents` output matches PC-1 | test log, `debug agents` capture, the denied-read capture | Valid for OpenCode v2.3.0's leading rules. The evaluator imitates the matcher (VERIFY: `*`/`**` over nested paths, checked in the contextual step). Fixtures are frozen and never read from HOME |
| **C. The new artifact is protected (D7)** | **PC-7:** for every role with an entry, `edit .opencode/opencode.jsonc` resolves to deny. This is the declared exception to PC-4's full parity: it changes from allow to deny for the implementer and the orchestrator, and stays deny for the rest. | executable | Verdict is deny for every role with an entry; PC-4 lists exactly this exception | test log | Rule-less roles (D3) keep their installed blanket edit deny |
| **D. Fail closed, and a legitimate activation is not blocked** | **PC-8:** F1–F7 each refuse and name the cause. `opencode.jsonc`, `.opencode/agents/` and the record keep their bytes and mtime. F1 is tested with an id absent from the source; F2 with an edited owned entry; F3 with comments and a non-object top level; F4 in both directions; F5 with a catch-all fixture of each effect (allow, ask, deny), the action-`*` fixture and the D8 fixture; F6 with a registered adopted root whose agents directory is the declared variable; F7 under D9 in both directions. **PC-16:** a project activated per ADR-017 (registered isolated root, no variable) prepares with rc=0, and its entries validate against the runtime's global directory. | executable | rc≠0 and the message names the id or cause for F1–F7; rc=0 for PC-16; files unchanged in every refusal; rc=0 warning when there are no copies | test log | F6 compares the resolved declaration path (`realpath`), so a symlink reaching the registered adopted root's agents directory is detected; an alternate spelling that resolves elsewhere is not, and the variable's declaration is never verified against the runtime (bound in §2). F1 and F4 overlap for a recorded id that the source no longer holds: F4 removes an intact entry, F1 covers a declared id never recorded. PC-16 is OpenCode only |
| **E. Ownership, idempotency, migration** | **PC-9 (D12):** activation then prepare, and prepare then activation, both succeed with no "destino en conflicto". This is checked after U3 and U4. **PC-10:** a second render gives the same bytes and no write. **PC-11:** foreign keys and `agents.<other>` are preserved. **PC-12 (D4):** owned intact copies and the manifest are removed; foreign files stay; a modified owned copy makes the run refuse. **PC-13 (D15):** a pre-change activation record (whole-file sha) is accepted once and rewritten as a projection record; pruning never removes a file that carries owned entries. **PC-14:** `republish-agents` produces no `.md` copies and the same block `prepare` would. | executable | Exact comparison of trees and bytes | test log | Only the `.cdad-execution` layout; the legacy `.cdad/` layout is out of scope |
| **F. Delegation works without copies (D10, amended by review F-1)** | **PC-15:** in a project with no `.opencode/agents/`, the adapter's pre-dispatch check accepts an agent whose **installed file exists** in the resolved source, with or without an owned entry; it refuses with the agent named when the file is missing, even if an owned entry remains, because an entry without a body makes the runtime build an allow-all primary agent. An owned entry alone is never accepted (review F-1). | executable | Pre-dispatch verdict as stated; no fallback agent | test log | The pre-dispatch check only; a live dispatch is not required |

**Invariants:**
- **I-1:** no agent version, commit or model is written in the project (PC-1).
- **I-2:** parity for all 11 roles is proven by test, except for PC-7 (PC-4).
- **I-3:** `_derived_maps` stays the single source of rules and is not modified. D7 adds one rule after it.

## 4. Correction rounds (provisional, to be adopted by the approver)

- **Draft: 2, one allowance shared by spec and plan.** Both were used: plan-review-002 was round 2 of 2. This text is not a third round; it applies the owner's decision on the last blocker (D17) and closes the optional findings 2–6.
- **Audit: 2.** The tests depend on a frozen evaluator and fixtures.
- **Results: 3.** Parity errors are subtle and leak permissions. Fixing them touches the module, `prepare`, activation, the adapter and the transaction.

**What this correction needs verified:** each finding of plan-review-002 closed with its "done when", D17 reflected in the documents, and the plan's task block passing structural validation (`OK 7`).

## 5. Affected specs and tests

- **Amendment notes:**
  - **ADR-017:** for OpenCode agents the source is the runtime's global agents directory and the isolated adopted root supplies only `skills`; Claude Code keeps the isolated-root route and its `.claude/agents` copies (D17).
  - **003-006 runtime-adoption spec §2.2 and `skills/cdad-cycle/references/runtime-adoption.md`:** OpenCode's activation emits `$schema` and `skills` only; `prepare` publishes no `.opencode/agents/`; the project keeps no manifest, `source_dir` or `source_version`; the project-agent provenance section is retired for OpenCode. The Claude Code section is unchanged.
  - **008-001 §4:** the OpenCode agents precedence loses the registered adopted root: the variable, then the runtime's global view — `$XDG_CONFIG_HOME/opencode/agents` when set to an absolute non-empty path (it wins for a repeated id) and `$HOME/.config/opencode/agents`, deduplicated by resolved path. 008-001's test isolation seeds both directories; its HOME-only seed is not the resolution rule.
  - **epic plan:** the Scope bullet that stops Claude Code's `.claude/agents` copies, and the 020-002 row's "Claude Code uses no project copies", are superseded by D17; the feature table records D4 in 020-001.
  - 009-002: the V2 shape now lives in the config;
  - 006-005 U3b and U6-7b;
  - 004-002 T5, T6 and T7;
  - 005-005 T3/T4: the manifest and `source_version` are retired (D4); no project-side provenance remains;
  - 005-008;
  - 005-009 T2;
  - 005-010 T2/T4: the D10 adapter.
- **Existing tests:** the full classification of the 31 files is in the plan, §5 (D13).
- **New tests:** eval, renderer, prepare, parity, source, activation, republish and delegation.

## 6. Migration

The first `prepare` after the change does three things in one transaction:
- retires the owned copies;
- writes the block;
- writes the record.

If any step fails, nothing changes. The first activation after the change migrates its old record (PC-13). No manual step is needed.

## 7. Left for 020-002

- the version-check project leg (`cdad-version-check.py:189`);
- the `project_model`/`source_version` code;
- retiring `republish-agents`;
- docs, skills and orchestrator prompts beyond the amendment notes of §5;
- dropping the `.opencode/agents/**` edit deny.

020-001 records the version-check output it observes once the manifest is gone, but does not fix it. Claude Code is not modified by 020-002 either (D17).

**Amendment — 020-002 (2026-11-22).** The last item above is **withdrawn**, not
delivered: dropping the `.opencode/agents/**` edit deny is withdrawn by the D8
amendment recorded in `020-002-retire-derived-pins-and-migrate/decisions.md`,
because 006-005 §2.9/V-14 measures that the runtime prefers a same-named
project-local agent over the global one and plan-review-002 §N1 records both
regressions that appear under removal. I-3 and the directory deny remain
unchanged, and PC-4/I-2 keeps exactly its existing PC-7 exception. The list
above is preserved as history, not rewritten. The other items were delivered by
020-002: the project leg, the `project_model`/`source_version` code, the
`republish-agents` verb and the operative documents. PC-14 and its republish
caller retire with the verb.

## 8. deferred-hardening

| Deferred | Reason |
|---|---|
| Re-deriving the leading rules from the live runtime at render time | The frozen constant is tied to v2.3.0 (an epic risk). If the runtime changes, re-verify and update the fixture and the constant together |
| Refusing an installed catch-all for `edit` | Every derived edit map starts with `*` and PC-4 proves the shadowing; the installed architect carries `edit * deny`, so refusing it would block every role |
| Comparing the renderer module between the checkout and the installation | D17 forbids a pin mechanism; the two-tree layout is stated in the plan and the same-tree path is tested |
| Verifying the declared agents directory against the runtime | The renderer cannot see what the runtime loads; the declaration is bounded in §2 and F6 refuses only the retired isolation path |
| `.opencode/opencode.json` or a root-level `opencode.json` that also declares agents | The gap exists today; it is not introduced by this feature |
| Runtimes other than OpenCode v2.3.0 | Out of scope; Claude Code is out of this feature (D17) |
