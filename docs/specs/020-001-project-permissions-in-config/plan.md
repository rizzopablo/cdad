# Plan — 020-001 project-permissions-in-config

**Status: Approved by the CDAD orchestrator under <owner>'s delegated HITL for epic-020 on 2026-11-21.** It implements the spec in `spec.md` under D1–D17 (D6, D11, D12, D15 and D16 amended on 2026-11-21). This is the final text pass ordered by the owner after plan-review-002; it is not a third review round (see §7).

## 1. Plan decisions

**P1 — Where the renderer lives.** A stdlib-only module: `skills/cdad-cycle/scripts/cdad_opencode_config.py`.
- `cdad_packet.py` imports it as a sibling (`_SCRIPT_DIR` at `:24-26`), the same way it imports `cdad_layout` (`:29`).
- `scripts/cdad-activate.py` imports it through `_SCRIPT_DIR.parent/"skills"/"cdad-cycle"/"scripts"` (`cdad-activate.py:24-31`).
- If the import fails, activation raises `ActivationError` and writes nothing. It no longer falls back to `None`.
- The module ships inside the `cdad-cycle` skill: `install.sh` syncs each skill per file (`install.sh:69`, `:1183-1200`), so an install deploys it next to `cdad_packet.py`; no installer change is needed.

The module owns:
- strict-JSON parsing;
- the merge;
- the F2/F4 checks;
- the record;
- serialisation (`indent=2, sort_keys=True` + `\n`);
- the frozen `RUNTIME_LEADING_RULES` constant (D6-a), labelled with its runtime version.

**The real layout (D15, amended).**
- `prepare` and `republish-agents` run from the installed CLI and import the module in the installation's `skills/cdad-cycle/scripts/`.
- Activation runs as `python3 scripts/cdad-activate.py` from the product checkout (`runtime-adoption.md:12`); `install.sh` does not install `cdad-activate.py`. It imports the module in the checkout's `skills/cdad-cycle/scripts/`.
- The two trees can be different versions. No identity check is added (no pin mechanism, D17). The divergence is bounded: activation renders only `$schema` and `skills`, `prepare` owns `agents`, and both call the same function contract.
- U4 tests the layout that occurs:
  - activation from a copy of the checkout layout (`scripts/` + `skills/cdad-cycle/scripts/`) imports the module in its own `skills/` tree;
  - with the module missing, activation fails closed and writes nothing;
  - an install into a temp root deploys the module next to `cdad_packet.py` (`tests/install_harness.py:126`).
- U4 does not test "activation from an installed layout": that layout does not occur.

**P2 — The render record and the activation registry.**
- The record is `<operational_dir>/opencode-agents.json`. Only the module writes it.
- For `.opencode/opencode.jsonc`, activation records the sha of the managed-keys projection (`$schema`, `skills`) and marks the record `"projection": "managed-keys-v1"`.

**Migration of old records (D15).** A record without that marker is a pre-change whole-file sha. On the first activation after the change, activation accepts the file if either holds:
- the whole file still matches that sha;
- the current managed keys equal the planned ones.

It then rewrites the record in projection form. Anything else is the existing conflict.

**Pruning (D15).**
- `prune_candidates` (`cdad-activate.py:278-301`) never removes `.opencode/opencode.jsonc` while the file carries any `agents` entry.
- When activation retires its own keys, it removes only `$schema`/`skills`, through the module.
- It deletes the file only when no key remains.

## 2. Units

| # | Unit | Depends on | Files | Verification |
|---|---|---|---|---|
| U1 | Fixtures, the leading-rules fixture and the evaluator (RED first) | — | `tests/fixtures/installed-agents/`, `tests/fixtures/runtime-leading-rules-v2.3.0.json`, `tests/_opencode_eval.py`, `tests/test_020_001_eval.py` | `test_020_001_eval.py` |
| U2 | Renderer module | U1 | `cdad_opencode_config.py` | PC-1, PC-3, PC-8 (F2–F4), PC-10, PC-11 |
| U3 | `prepare`: entries (reset + leading + derived + D7), transaction, retirement, source resolution, F1, F5, F6, F7 | U2 | `cdad_packet.py` | PC-2, PC-4..7, PC-8 F1/F5/F6/F7, PC-12, PC-16 |
| U4 | Activation, record migration, pruning, module layout; combined PC-9 (D12) | U3 | `scripts/cdad-activate.py`, `tests/test_020_001_activation.py`, `tests/test_003_006_t2_activation.py` | PC-9, PC-11, PC-13 |
| U5 | `republish-agents`; rework `test_007_006`; retire `test_lite_derived_model_overlay` | U3 | `cdad_packet.py`, the two tests | PC-14 |
| U6 | Delegation adapter (D10) | U3 | `cdad_delegate_opencode.py`, `test_005_010_t2`/`t4`, `test_005_009_t2` | PC-15 |
| U7 | Remaining test rework and the amendment notes | U4, U5, U6 | the §5 rework list | Focal tests + the unaffected files as regressions; the complete suite at feature closure |

- U5 and U6 can run in parallel: they touch disjoint product files.
- `test_003_006_t2_activation.py` belongs to U4: U4 changes activation, so it takes both the file and its regression (plan-review-002 finding 5). U3 does not touch activation and no longer declares it.

```plan-tasks
{"validation_strategy": "Focal tests of the unit plus the regressions of the modules it touches during the cycle; the complete suite (python3 -m pytest tests -q) once at feature closure, per the common full-suite policy (skills/cdad-cycle/references/stage-3-tdd.md, Test evidence policy). No unit declares as a regression a test that the same unit breaks (D13).", "tasks": [{"id": "U1", "objective": "Frozen fixtures: the 11 installed agents, the write-ask, catch-all-allow, catch-all-ask, catch-all-deny and rule-less-with-grep variants, the runtime leading-rules fixture taken from opencode debug agents under v2.3.0, the two policies and the PC-4 path set (with the .env paths and .opencode/opencode.jsonc); plus the last-match-wins evaluator.", "produce": [{"artifact": "installed-agent-fixtures", "contract": "fixtures-v2"}, {"artifact": "opencode-eval", "contract": "eval-v1"}], "consume": [], "depends_on": [], "parallel": [], "detail": "next", "files": ["tests/fixtures/installed-agents/", "tests/fixtures/runtime-leading-rules-v2.3.0.json", "tests/_opencode_eval.py", "tests/test_020_001_eval.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_eval.py"], "observable_checks": ["evaluator unit cases: last match wins, action * matches every action, nested ** matches, edit and write evaluated together (support for PC-4, PC-5)", "fixtures are byte copies taken on the recorded date, never read from HOME at test time; the leading-rules fixture records its runtime version and the command that produced it (PC-4 limit)", "the installed fixtures include a catch-all of each effect (allow, ask, deny) for read, grep and glob (support for F5)"], "regressions": [], "integration_gate": "@validation_strategy", "owner": "test-writer (fixtures and evaluator are test helpers)"}, {"id": "U2", "objective": "Stdlib-only renderer module cdad_opencode_config.py: strict-JSON parse, merge of owned agents.<id> plus $schema/skills, ownership and hand-edit checks, render record, byte-stable serialisation.", "produce": [{"artifact": "opencode-config-renderer", "contract": "render-api-v1"}], "consume": [{"artifact": "installed-agent-fixtures", "contract": "fixtures-v2", "producer": "U1"}], "depends_on": ["U1"], "parallel": [], "detail": "next", "files": ["skills/cdad-cycle/scripts/cdad_opencode_config.py", "tests/test_020_001_renderer.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_renderer.py"], "observable_checks": ["PC-1: each owned entry is exactly {permissions}", "PC-3: a role with empty maps has no entry", "PC-8 (F2-F4): refusal names the cause; opencode.jsonc and the record keep bytes and mtime", "PC-10: second render gives the same bytes and no write", "PC-11: foreign top-level keys and agents.<other> preserved"], "regressions": [], "integration_gate": "@validation_strategy", "owner": "RED: test-writer; GREEN: implementer"}, {"id": "U3", "objective": "Prepare builds per-id entries (derived maps + D6 resource reset + leading-rule re-emission + D7 deny) instead of .md payloads and publishes opencode.jsonc, the record and the D4 retirements in one transaction; agents resolve from CDAD_OPENCODE_AGENTS_DIR or the runtime's global agents directory, with the registered adopted root out of the agents source (D11 amended); F1 on a missing installed agent; F5 on any catch-all for read/grep/glob; F6 on a declaration inside the registered adopted root; D9 refusal when no source exists but owned copies do.", "produce": [{"artifact": "prepare-entry-builder", "contract": "entries-v2"}], "consume": [{"artifact": "opencode-config-renderer", "contract": "render-api-v1", "producer": "U2"}, {"artifact": "installed-agent-fixtures", "contract": "fixtures-v2", "producer": "U1"}, {"artifact": "opencode-eval", "contract": "eval-v1", "producer": "U1"}], "depends_on": ["U2"], "parallel": [], "detail": "next", "files": ["skills/cdad-cycle/scripts/cdad_packet.py", "tests/test_020_001_prepare.py", "tests/test_020_001_parity.py", "tests/test_020_001_source.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_prepare.py tests/test_020_001_parity.py tests/test_020_001_source.py"], "observable_checks": ["PC-2: no cdad-*.md or manifest written", "PC-4/PC-5/PC-6: equal verdicts for 11 roles x {read, edit, write, grep, glob, shell} x path set (with .env paths and .opencode/opencode.jsonc), leading-rules fixture on both sides, both policies, write-ask fixture; the only difference allowed is PC-7", "PC-7: edit on .opencode/opencode.jsonc resolves deny for every role with an entry", "PC-8 F1/F5/F6/F7: missing installed agent; a catch-all of each effect for read/grep/glob; a variable naming the registered adopted root's agents directory; no source with owned copies: each refuses naming the cause, nothing changed", "PC-16: a project activated against an isolated root, without the variable, prepares with rc=0 against the runtime's global directory", "PC-12: owned intact copies and manifest retired, foreign files kept, modified owned copy refuses", "contextual: opencode debug agents on one role under v2.3.0 shows installed body/mode/model and the block last, plus one real denied read where practical"], "regressions": [], "integration_gate": "@validation_strategy", "owner": "RED: test-writer; GREEN: implementer; contextual debug-agents capture: implementer, checked by reviewer"}, {"id": "U4", "objective": "Activation imports the shared module from its own tree (the checkout layout; fail closed on import error), migrates pre-change whole-file records, checks conflicts on the managed-keys projection, never prunes a file carrying owned entries, and calls the renderer for $schema/skills while keeping owned agents entries; PC-9 combined with U3.", "produce": [], "consume": [{"artifact": "opencode-config-renderer", "contract": "render-api-v1", "producer": "U2"}, {"artifact": "prepare-entry-builder", "contract": "entries-v2", "producer": "U3"}], "depends_on": ["U3"], "parallel": [], "detail": "next", "files": ["scripts/cdad-activate.py", "tests/test_020_001_activation.py", "tests/test_003_006_t2_activation.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_activation.py tests/test_003_006_t2_activation.py"], "observable_checks": ["PC-9: activation then prepare and prepare then activation both succeed with no destino en conflicto (combined check after U3)", "PC-11: activation preserves owned agents entries and foreign keys", "PC-13: a pre-change whole-file record is accepted once and rewritten as a projection record; a file carrying owned entries is never pruned", "activation from a copy of the checkout layout imports the module in its own skills/ tree; with the module missing it fails closed and writes nothing; an install into a temp root deploys cdad_opencode_config.py next to cdad_packet.py"], "regressions": ["python3 -m pytest -q tests/test_003_006_t2_activation.py"], "integration_gate": "@validation_strategy", "owner": "RED: test-writer; GREEN: implementer"}, {"id": "U5", "objective": "republish-agents uses the same entry builder and renderer and writes no .md copies; test_007_006 is reworked and test_lite_derived_model_overlay is retired in this unit because U5 changes their behaviour.", "produce": [], "consume": [{"artifact": "prepare-entry-builder", "contract": "entries-v2", "producer": "U3"}, {"artifact": "opencode-config-renderer", "contract": "render-api-v1", "producer": "U2"}], "depends_on": ["U3"], "parallel": ["U6"], "detail": "next", "files": ["skills/cdad-cycle/scripts/cdad_packet.py", "tests/test_020_001_republish.py", "tests/test_007_006_withdraw_and_republish.py", "tests/test_lite_derived_model_overlay.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_republish.py tests/test_007_006_withdraw_and_republish.py"], "observable_checks": ["PC-14: republish-agents produces no .md files and leaves the same block prepare would render", "test_007_006 asserts the new publication; test_lite_derived_model_overlay no longer exists"], "regressions": [], "integration_gate": "@validation_strategy", "owner": "RED: test-writer; GREEN: implementer"}, {"id": "U6", "objective": "The OpenCode delegation adapter validates the packet agent from the owned agents.<id> entry in opencode.jsonc or the installed agent in the resolved runtime directory, with its own fail-closed case when neither exists (D10).", "produce": [], "consume": [{"artifact": "prepare-entry-builder", "contract": "entries-v2", "producer": "U3"}], "depends_on": ["U3"], "parallel": ["U5"], "detail": "next", "files": ["skills/cdad-cycle/scripts/cdad_delegate_opencode.py", "tests/test_020_001_delegation.py", "tests/test_005_010_t2_load_mode_invocation.py", "tests/test_005_010_t4_integration.py", "tests/test_005_009_t2_opencode_adapter.py"], "focal_tests": ["python3 -m pytest -q tests/test_020_001_delegation.py tests/test_005_010_t2_load_mode_invocation.py tests/test_005_010_t4_integration.py tests/test_005_009_t2_opencode_adapter.py"], "observable_checks": ["PC-15: a delegation passes the pre-dispatch check in a project with no .opencode/agents/", "PC-15: with neither an owned entry nor an installed agent the adapter refuses before dispatch, names the agent and never falls back to a generic agent"], "regressions": [], "integration_gate": "@validation_strategy", "owner": "RED: test-writer; GREEN: implementer"}, {"id": "U7", "objective": "Rework the remaining existing tests of the D13 classification to the new location and record the amendment notes of spec §5: 009-002, 006-005, 004-002, 005-005, 005-008, 005-009, 005-010, ADR-017, 003-006 §2.2 and references/runtime-adoption.md, 008-001 §4, and the epic plan notes (D4 in the feature table; the Scope bullet and the 020-002 row corrected by D17).", "produce": [], "consume": [{"artifact": "prepare-entry-builder", "contract": "entries-v2", "producer": "U3"}], "depends_on": ["U4", "U5", "U6"], "parallel": [], "detail": "next", "files": ["tests/test_packet_prepare.py", "tests/test_004_002_t5_runtime.py", "tests/test_004_002_t5_reviewfix.py", "tests/test_004_002_t6_landing.py", "tests/test_004_002_t7_l1_derived.py", "tests/test_005_005_t3_provenance.py", "tests/test_005_005_t4_integration.py", "tests/test_005_008_t1_nested_tests.py", "tests/test_005_008_t2_language_commands.py", "tests/test_005_008_t3_acceptance.py", "tests/test_005_011_t3_view_action.py", "tests/test_006_005_reviewfix.py", "tests/test_006_005_u3b_derived_temporary_permission.py", "tests/test_006_005_u6fix7b_derived_strips_write.py", "tests/test_006_005_u6fix7_write_lever.py"], "focal_tests": ["python3 -m pytest -q tests/test_packet_prepare.py tests/test_004_002_t5_runtime.py tests/test_004_002_t5_reviewfix.py tests/test_004_002_t6_landing.py tests/test_004_002_t7_l1_derived.py tests/test_005_005_t3_provenance.py tests/test_005_005_t4_integration.py tests/test_005_008_t1_nested_tests.py tests/test_005_008_t2_language_commands.py tests/test_005_008_t3_acceptance.py tests/test_005_011_t3_view_action.py tests/test_006_005_reviewfix.py tests/test_006_005_u3b_derived_temporary_permission.py tests/test_006_005_u6fix7b_derived_strips_write.py tests/test_006_005_u6fix7_write_lever.py"], "observable_checks": ["reworked tests assert the same verdicts at the new location (opencode.jsonc block) and none asserts a cdad-*.md copy (PC-1, PC-2)", "the ten files classified unaffected pass unchanged", "the amendment notes of spec §5 exist for every listed document; the epic plan records D4 in 020-001 and the D17 correction"], "regressions": ["python3 -m pytest -q tests/test_004_001_acceptance_matrix.py tests/test_004_001_t6.py tests/test_004_001_t7_capacity.py tests/test_004_002_t7_limits_rule.py tests/test_010_001_documentary_contracts.py tests/test_install_ownership.py tests/test_install_review5_regressions.py tests/test_role_packet_consumers.py tests/test_role_packet_review_regressions.py tests/test_role_packets.py tests/test_005_004_t3_version_check_cc.py"], "integration_gate": "feature closure: complete suite python3 -m pytest tests -q per the common full-suite policy; otherwise suite completa no realizada with motive, selection and limits", "owner": "test-writer (tests); orchestrator materializes amendment notes; reviewer checks"}]}
```

## 3. Fixtures, evaluator and parity oracle

**Fixtures:**
- frozen copies of the 11 installed agents, plus the `write-ask`, `catchall-allow`, `catchall-ask`, `catchall-deny` and `rule-less-with-grep` variants;
- `runtime-leading-rules-v2.3.0.json`: `* * allow`, `read *.env ask`, `read *.env.* ask`, `read *.env.example allow`, with the producing command and the runtime version;
- three policies: a copy of the product's, one with temporary roots, and one empty-map variant (PC-3);
- the PC-4 path set, including the `.env` paths, `src/x.env` and `.opencode/opencode.jsonc`;
- the F6 fixture: a project with a registered adopted root and `CDAD_OPENCODE_AGENTS_DIR` naming that root's agents directory.

**Evaluator:** last match wins; action `*` matches every action; `edit` and `write` are evaluated together.

**Oracle:** `eval(leading + fixture + block) == eval(leading + _rewrite_derived_agent(fixture))` for 11 roles × 6 actions × the path set. The only allowed difference is the PC-7 path.

**Contextual check:** `opencode debug agents` on one role in a scratch project, plus one denied read where practical. If `*`/`**` behave differently in config than in frontmatter, stop and send the issue back to spec.

## 4. Transaction, rollback, D9 and D11

Everything is computed before staging:
- the entries;
- F1–F7;
- the D4 retirement set.

Staging happens under `TXN_DIRNAME/<packet_id>` and the commit runs under the existing lock, in this order:
1. write `opencode.jsonc`;
2. write the record;
3. move the retired `.md` files into staging;
4. remove the manifest;
5. remove the directory if it is empty;
6. rename the state file (the commit point).

Rollback before step 6 restores the bytes and the staged files.

**D9:** no source with owned copies → refuse; no copies → R9 rc=0 warning.

**D11 amended:** agents resolve from the variable or the runtime's global agents directory; the registered adopted root no longer participates and no longer causes a refusal. F6 refuses a declaration naming the registered adopted root's agents directory and names the remedy. One test covers both sides: that project prepares with rc=0 without the variable (PC-16) and refuses with the variable (PC-8/F6). Fixtures that declare the variable inside a registered adopted root move to HOME (D16, U3/U7).

## 5. Classification of the 31 test files (D13)

Measured with `rg -l -e 'opencode/agents|cdad-derived' tests` = 31 files.

| File | Class | Unit | Reason |
|---|---|---|---|
| `test_packet_prepare.py` | rework | U7 | asserts the published `.opencode/agents` tree |
| `test_004_002_t5_runtime.py` | rework | U7 | `prepare` publishes copies; hosts the `require_derived` helper used by 005-008 |
| `test_004_002_t5_reviewfix.py` | rework | U7 | derived copy + manifest + `.opencode/agents/**` edit deny |
| `test_004_002_t6_landing.py` | rework | U7 | publishes copies from the installed agents; copy/manifest assertions retire for PC-2/PC-14 (not an F6 case, audit G-3) |
| `test_004_002_t7_l1_derived.py` | rework | U7 | derived copies come from canonical sources |
| `test_005_005_t3_provenance.py` | rework | U7 | manifest provenance from the registered root; D4 retires the manifest, D11 amended changes the source |
| `test_005_005_t4_integration.py` | rework | U7 | manifest `.cdad-derived.json` |
| `test_005_008_t1_nested_tests.py` | rework | U7 | maps read through `require_derived` |
| `test_005_008_t2_language_commands.py` | rework | U7 | same |
| `test_005_008_t3_acceptance.py` | rework | U7 | publishes `cdad-*.md` |
| `test_005_011_t3_view_action.py` | rework | U7 | reads `MANIFEST_REL` |
| `test_006_005_reviewfix.py` | rework | U7 | B-1 published copies |
| `test_006_005_u3b_derived_temporary_permission.py` | rework | U7 | temporary roots in the copies |
| `test_006_005_u6fix7b_derived_strips_write.py` | rework | U7 | `write` stripping in the copies |
| `test_006_005_u6fix7_write_lever.py` | rework | U7 | asserts `cdad-test-writer.md` in the project |
| `test_005_009_t2_opencode_adapter.py` | rework | U6 | `agent_found_in_project` reads the `.md` copy |
| `test_005_010_t2_load_mode_invocation.py` | rework | U6 | pre-dispatch check needs the `.md` copy (D10) |
| `test_005_010_t4_integration.py` | rework | U6 | `prepare` publishes the copy before delegation |
| `test_007_006_withdraw_and_republish.py` | rework | U5 | U5 changes republish (D13) |
| `test_lite_derived_model_overlay.py` | retire | U5 | asserts a project `model:` pin on copies U5 no longer writes; the promise is withdrawn by the epic |
| `test_005_004_t3_version_check_cc.py` | 020-002 | — | builds its own manifest; the version-check leg is 020-002's |
| `test_004_002_t7_limits_rule.py` | unaffected | — | docstring mention only |
| `test_004_001_acceptance_matrix.py` | unaffected | — | installed dir `.config/opencode/agents` only |
| `test_004_001_t6.py` | unaffected | — | installed dir only |
| `test_004_001_t7_capacity.py` | unaffected | — | installed dir only |
| `test_010_001_documentary_contracts.py` | unaffected | — | installed dir only |
| `test_install_ownership.py` | unaffected | — | installer destination |
| `test_install_review5_regressions.py` | unaffected | — | installer destination |
| `test_role_packets.py` | unaffected | — | installed dir only |
| `test_role_packet_consumers.py` | unaffected | — | installed dir only |
| `test_role_packet_review_regressions.py` | unaffected | — | installed agents' contract text |

Totals: 19 rework, 1 retire, 1 for 020-002, 10 unaffected. The unaffected files and the 020-002 file are U7 regressions, so the classification is checked by running them, not only by inspection.

## 6. Boundary with 020-002

**020-001 covers:** everything above, the amendment notes of spec §5, and the epic plan notes (the feature-table note that D4 moves the retirement of the owned copies into 020-001; the Scope bullet and the 020-002 row that D17 supersedes). The notes are recorded by the orchestrator; the code units do not edit docs or skills.

**020-002 keeps:** the version-check leg, `project_model`/`source_version`, retiring `republish-agents`, docs/skills/prompts beyond those notes, and dropping the `.opencode/agents/**` edit deny.

Claude Code is modified by neither feature: it keeps its `.claude/agents` copies and adopted-root provenance (D17).

020-001 is the single writer of the `agents` block.

## 7. Correction rounds

These are the same as the spec: draft 2 (both allowances used by plan-review-002), audit 2, results 3, all provisional. This text is not a third review round: it applies the owner's decision on the last blocker (D17) and closes the optional findings 2–6 of plan-review-002.

**What this correction needs verified:** each finding of plan-review-002 closed with its "done when", D17 reflected in the documents, and the task block passing structural validation (`OK 7`).

## 8. VERIFY items still open, and how each is bounded

| Item | How it is closed or bounded |
|---|---|
| `*`/`**` over nested paths: config = frontmatter | The contextual check in U3; if it differs, stop and send back to spec |
| `edit`/`write` evaluated together | The `write-ask` fixture (PC-5) and the contextual check |
| The runtime's global agents directory (D11) | Measured on v2.3.0 (2026-11-21, `opencode --standalone debug agents`, isolated HOME plus decoy `XDG_CONFIG_HOME`): the global view is the union of `$XDG_CONFIG_HOME/opencode/agents` (when absolute and non-empty) and `$HOME/.config/opencode/agents`, with XDG winning for a repeated id. U3 resolves that union; the earlier "HOME only" reading is superseded and recorded in `decisions.md` (D11 amendment) |
| Version-check output with no manifest | Recorded as observed, not fixed (020-002) |
