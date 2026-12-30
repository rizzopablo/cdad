# Test audit — 020-001 project-permissions-in-config

**Role:** test-writer (AUDIT) · **Packet:** `020-001-project-permissions-in-config-test-writer-audit-001` · **Contract:** `docs/specs/020-001-project-permissions-in-config/spec.md`, sha256 `4e88c71f2bf539caa83e9577d9a8a206be578a6e948c3e402f4f2dc8fd908010` (matches) · **Substage:** audit · **Round:** 1 of 2 (ceiling 2; spec §4 “Audit: 2”; packet id suffix `-001`) · **Baseline HEAD:** `06e8d77077d80de033a5fff26f6796973f82aaa9` · **Files modified by this audit:** none · **Commit:** none.

**What this audit did.** Validated the Route C dispatch (automated `intake`, then `validate-request` and `validate-packet`, both rc=0), read the approved contract, plan, decisions, both plan reviews and the discovery report, inspected `tests/` only, and ran the 31 classified files plus the U4 activation file to establish the pre-change baseline. It read no implementation code (`agents/`, `skills/`, `scripts/`, `sources/`, `install.sh` were not read).

**Baseline evidence (exact commands in §11):**
- 11 files classified unaffected/020-002: **79 passed** in 178.62 s.
- 20 files classified rework/retire: **206 passed, 1 skipped** in 553.25 s. The skip is the declared, environment-gated integration omission in `test_005_010_t4` (`TestPd8RealOpenCodeIntegration`), not a failure.
- U4’s extra file `test_003_006_t2_activation.py`: **18 passed** in 4.85 s.
- Full suite not run: not required at AUDIT; selection and limits recorded in §11.

---

## 1. Gate notes that must be resolved before RED

These are not reasons to redo the audit; they are conditions the orchestrator/owner must settle before stage-3 RED can start.

**G-1 — Contract self-description contradicts the packet.** `spec.md:3` and `plan.md:3` say **“Status: DRAFT, not approved.”** The packet declares `kind: approved-feature-spec` and the sha256 matches the file. The audit proceeds because the packet is the execution contract, but the approval premise is contradictory on the face of the approved bytes. Someone must confirm that approval binds these exact bytes (and, if so, the status line is stale) or repair the contract before RED. This is the only finding that can invalidate the whole audit premise.

**G-2 — Fixture-capture resource lies outside the declared read scope.** U1 requires frozen copies of the 11 installed agents and the v2.3.0 leading-rules capture. Those bytes live in the runtime’s installation (`~/.config/opencode/agents`, `opencode debug agents`), while this packet’s read scope is `docs/specs/020-001-...` and `tests/`. The test-writer must not read HOME or probe the live runtime on its own. Before RED, the orchestrator must either (a) authorize and perform the one-time capture into `tests/fixtures/installed-agents/` + `tests/fixtures/runtime-leading-rules-v2.3.0.json` with a provenance manifest (source paths, sha256, date, runtime version, producing command), or (b) supply the captured bytes as declared inputs. Without this, U1 is blocked; the evaluator and parity oracle cannot be built.

**G-3 — Plan reason for `test_004_002_t6_landing.py` is not measured.** The plan says the test “declares the variable inside the installed root (D11/F6)”. Inspection shows the test does declare `CDAD_OPENCODE_AGENTS_DIR` at the installed root (`tests/test_004_002_t6_landing.py:538-547`), but the consumer project has **no `activation.json` / registered adopted root** (`rg -n 'activation|adopted'` finds none in the file). F6 refuses only the *registered* adopted root’s agents directory, so this fixture does not trip F6. The file still needs rework for PC-2/PC-14 (it asserts copies + manifest), but no F6 case should be built on it.

**G-4 — Bounded rounds.** This is audit round **1 of 2**. A deficient audit consumes round 2; no third round. If the findings in §8–§9 are not adjudicated, RED must not start; at the ceiling, remaining findings go to the owner for adjudication.

---

## 2. Method and scope

**Read:** `docs/specs/020-001-project-permissions-in-config/{spec,plan,decisions,plan-review-001,plan-review-002,discovery}.md`; all 31 files returned by `rg -l -e 'opencode/agents|cdad-derived' tests`; the helpers they import (`tests/pd10_permission_semantics.py`, `tests/test_opencode_read_map_and_steps.py`, `tests/test_004_002_t5_runtime.py`, `tests/test_004_002_t2_bootstrap.py`, etc.); `tests/test_003_006_t2_activation.py` (U4’s extra file, outside the 31).

**Not read:** implementation code (`agents/`, `skills/`, `scripts/`, `sources/`, `build/`, `install.sh`), the real HOME, or the live runtime. The plan’s implementation line references were read only as plan text.

**Comparison facts verified:**
- The 31-file set from `rg` is exactly the plan’s 31 rows: 19 rework + 1 retire + 1 `020-002` + 10 unaffected (`plan.md:101-139`). No file is missing or extra.
- The plan’s units and file lists are internally consistent with the 31 inventory: U7 takes 15 rework files, U6 takes 3, U5 takes 1 rework + the retire, and U4 takes the extra activation file.
- `tests/test_020_001_*`, `tests/_opencode_eval.py`, `tests/fixtures/installed-agents/` and `tests/fixtures/runtime-leading-rules-v2.3.0.json` do **not** exist yet. That is correct for AUDIT: they are `Añadir` tests, not existing protections.

---

## 3. Verified classification of the 31 files

Plan class is quoted from `plan.md` §5 and verified against the measured occurrence. **Audit disposition** uses the single-disposition vocabulary; where a file’s tests split, the per-test exceptions are in §6. Every test in the file inherits the file disposition unless named in §6.

| # | File | Plan class (unit) | Measured reference | Audit disposition | Reason / surviving protection |
|---|---|---|---|---|---|
| 1 | `test_packet_prepare.py` | rework (U7) | exact added set includes `.opencode/agents/*` + `.cdad-derived.json`, `:263-283` | **Extender** | The packet-publication promise survives; the exact-set assertion must add `opencode.jsonc` + the record and drop the copies, keeping equality (not subset). |
| 2 | `test_004_002_t5_runtime.py` | rework (U7) | `DERIVED_DIR`/`MANIFEST` `:102-103`; `require_derived` `:181-190`; publication `:388-490` | **Extender** | Publication/manifest/body-copy promises are retired; path-verdict tests move to the config block. CC-guard tests (`:715+`) are unaffected and stay `Mantener`. |
| 3 | `test_004_002_t5_reviewfix.py` | rework (U7) | `DERIVED_AGENT_REL`/`MANIFEST_REL` `:93-94`; B1 `:357`; R2 `:453`; R7 `:503`; R9 `:519` | **Extender** | B1/B3 move to the block (PC-7 / path capabilities); R2/R7 retire; R3/R9 keep with the new artifact. |
| 4 | `test_004_002_t6_landing.py` | rework (U7) | `installed_oc_agents` `:272`; variable `:538-547`; copy assertions `:550-554` | **Extender** | The consumer-flow and isolated-install promises survive; the copy/manifest assertions retire. Not an F6 case (G-3). |
| 5 | `test_004_002_t7_l1_derived.py` | rework (U7) | derived body text `:95-155` | **Retirar / Consolidar** | D4 removes the project agent body; the L-1 rule reaches the user through the *installed* agent, already protected by `test_004_002_t7_limits_rule.py`. Re-asserting it on the installed fixture duplicates the canonical test. |
| 6 | `test_005_005_t3_provenance.py` | rework (U7) | `DERIVED_DIR`/`MANIFEST` `:115-116`; PD-12/13/14 `:311-557` | **Retirar** | Spec §5 retires the manifest and `source_version` and says “no project-side provenance remains”. PD-12/13/14 have no surviving projection; a negative provenance test would duplicate PC-1. |
| 7 | `test_005_005_t4_integration.py` | rework (U7) | `DERIVED_DIR`/`DERIVED_MANIFEST` `:120-121`; PD-14 `:681-740` | **Extender** | PD-14 retires; the PD-18 walkthrough and PD-08/09/10 installed-doc tests survive and stay `Mantener` inside the file. |
| 8 | `test_005_008_t1_nested_tests.py` | rework (U7) | docstring `:17`; `require_derived` `:228` | **Extender** | The absolute path-capability verdicts (PD-1..PD-9) survive; re-point them to `leading + installed_fixture + block`. W-2 needs the scoping caveat in §8 (T-5). |
| 9 | `test_005_008_t2_language_commands.py` | rework (U7) | docstring `:20`; `require_derived` `:158` | **Extender (minimal)** | The policy-schema test is `Mantener`; only PD-10(a)’s incidental “prepare published copies” assertion changes. |
| 10 | `test_005_008_t3_acceptance.py` | rework (U7) | `require_derived` `:255, :295, :332, :389` | **Extender** | The isolated-install acceptance promise survives at the block. |
| 11 | `test_005_011_t3_view_action.py` | rework (U7) | `MANIFEST_REL` `:85`; manifest fixture `:158-170`; project-drift `:317-350` | **Extender** | The view-shape tests for surviving legs stay; the project-leg DRIFT test retires (T-4). The observed `NO-PROJECT-AGENTS` output is recorded as evidence, not fixed (spec §7). |
| 12 | `test_006_005_reviewfix.py` | rework (U7) | derived paths `:226-227`; B1 `:329-476`; R2 `:453`; R7 `:503`; R9 `:519` | **Extender** | B-1/B-3 absolute role barriers survive at the block; R2/R7 retire; R3/R9 keep. |
| 13 | `test_006_005_u3b_derived_temporary_permission.py` | rework (U7) | `require_derived` `:176`; `published_derived` `:247` | **Consolidar → POST-AUDIT** | The surviving promise is PC-6 (temporary-roots policy). The new parity test owns it; keeping/reworking this file duplicates one observable result. |
| 14 | `test_006_005_u6fix7b_derived_strips_write.py` | rework (U7) | `published_derived` `:152`; `require_derived` `:286, :350-380` | **Consolidar → POST-AUDIT** | The surviving promise is PC-5 (installed `write: ask` neutralized). The parity write-ask case is the single test; original stays until that destination is green + sensitive. |
| 15 | `test_006_005_u6fix7_write_lever.py` | rework (U7) | generated tests `:305+`; derived tests `:491+` | **Extender + Consolidar** | Generated-agent write-lever tests are unaffected (`Mantener`); the derived-project tests consolidate into PC-5 parity. |
| 16 | `test_005_009_t2_opencode_adapter.py` | rework (U6) | fake `agent_found_in_project` `:829-830`; `assert_derived_agents_published` `:1049-1058` | **Extender** | The adapter contract survives; the fixture oracle must read the config entry or installed agent, and the positive must run without `.opencode/agents/`. |
| 17 | `test_005_010_t2_load_mode_invocation.py` | rework (U6) | `:167` (copy precondition); `:491` (comment) | **Extender** | The positive test must lose the copy precondition; the refusal test remains a control, not evidence of D10 (§7 AG-1). |
| 18 | `test_005_010_t4_integration.py` | rework (U6) | minimal agent `:261-275`; prepare `:277-305` | **Extender** | The integration may keep a minimal *installed* agent; no project copy is needed. |
| 19 | `test_007_006_withdraw_and_republish.py` | rework (U5) | `MANIFEST_REL`/`DERIVED_DIR_REL` `:111-112`; manifest `:1328-1338`; model test `:1347-1397` | **Extender + Retirar** | Republish state/continuity/foreign/idempotency survive; the model-inheritance promise (PC-09) and the manifest `source_version`/`source_dir` + version-COHERENT clause retire (T-3). |
| 20 | `test_lite_derived_model_overlay.py` | retire (U5) | model-pin assertions `:42-82` | **Retirar** | Asserts a project `model:` pin on copies the feature no longer writes; PC-1/I-1 withdraws the promise. |
| 21 | `test_005_004_t3_version_check_cc.py` | 020-002 (—) | `_project` builds its own manifest `:83-104` | **Mantener** | Version-check code is unchanged by 020-001; the test builds its own legacy manifest, so it stays green. It is a U7 regression and a legacy-shape fixture; 020-002 retires it with the version leg. |
| 22 | `test_004_001_acceptance_matrix.py` | unaffected | `:98` install-destination constant | **Mantener** | Installed/product-side only. |
| 23 | `test_004_001_t6.py` | unaffected | `:68, :203, :332` installed dirs | **Mantener** | Installed-product assertions. |
| 24 | `test_004_001_t7_capacity.py` | unaffected | `:255, :364` installed agents | **Mantener** | Installed-bytes capacity walk. |
| 25 | `test_004_002_t7_limits_rule.py` | unaffected | docstring `:7` | **Mantener** | Canonical generated-agent text only. |
| 26 | `test_010_001_documentary_contracts.py` | unaffected | `:188` install-destination constant | **Mantener** | Documentary/install surface. |
| 27 | `test_install_ownership.py` | unaffected | `:791` installer destination | **Mantener** | Installer ownership. |
| 28 | `test_install_review5_regressions.py` | unaffected | `:819` installer destination | **Mantener** | Installer regressions. |
| 29 | `test_role_packets.py` | unaffected | `:302` dry-run destinations | **Mantener** | Installer dry-run. |
| 30 | `test_role_packet_consumers.py` | unaffected | `:56` installed dir | **Mantener** | Installed consumer entrypoint. |
| 31 | `test_role_packet_review_regressions.py` | unaffected | `:114, :204` installed dirs | **Mantener** | Installed agent contract text. |
| 32 | `test_003_006_t2_activation.py` *(outside the 31)* | U4 file | whole-file sha assertion `:314-320` | **Extender** | The activation registry assertion must move to the managed-keys projection + marker; the rest of the activation contract stays. |

**Counts (verified):** 19 rework / 1 retire / 1 `020-002` / 10 unaffected = 31. The plan’s totals are correct. Adding U4’s activation file gives 32 files with a disposition; the 31-file inventory itself is unchanged.

---

## 4. Postcondition map (PC-1..PC-16)

“Existing protection” is the test that today protects a comparable observable result. For a new feature most entries are **none**; the point is to avoid pretending the old publication tests protect the new artifact.

| PC (promise) | Existing protection | New protection (planned) | Contribution — without it, the user … | Gap/risk |
|---|---|---|---|---|
| **PC-1** entry exactly `{permissions}`; no model/mode/prompt/version/commit in `.opencode/` | None. `test_lite` asserts the **inverse** (retire). | Renderer: `test_owned_entry_exactly_permissions`, `test_record_has_no_version_or_model`; Prepare: `test_no_agent_metadata_in_project`. | … can get a stale model/version pin back in the project, breaking I-1 and the epic’s single-source promise. | PC-1’s grep over `.opencode/` conflicts with foreign files that PC-11/PC-12 preserve; scope to owned artifacts or use a clean fixture (T-6). |
| **PC-2** no `cdad-*.md` or manifest written | All 19 rework files assert the **inverse** (copies/manifest exist). | Prepare: `test_prepare_writes_no_agent_copies_or_manifest` (tree-wide, not just `.opencode/agents/`). | … keeps two definitions and a silent precedence question; D4’s purpose fails. | A check limited to `.opencode/agents/` misses a copy written elsewhere; assert the whole project tree. |
| **PC-3** empty-map role has no entry | None. | Renderer: `test_empty_map_role_has_no_entry` with an **expected entry set** (not just an absence). | … gets an empty entry that becomes a second place to reason about (D3). | The plan’s fixture list names two policies, neither guaranteed to yield an empty map; add an empty-map policy/variant (T-7). |
| **PC-4** verdict parity, 11 roles × 6 actions × fixed path set; only PC-7 differs | Absolute verdict tests exist at the old `.md` artifact (`005-008`, `006-005`, `pd10`), but no parity of the appended block. | Parity: `test_verdict_parity_all_roles_actions_paths` + `test_020_001_eval.py` calibration. | … can have a permission leak/widening on `.env`, private paths, temporary roots or `src/x.env` while the suite is green. | Must assert the **exact diff set** equals the PC-7 paths (T/AG-4); leading rules on both sides (AG-5); frozen path set, not per-test paths. |
| **PC-5** installed `write: ask` gives the `edit` verdict | `test_006_005_u6fix7b` at the old copy. | Parity write-ask case (Consolidar). | … can let an installed `write: ask` survive and change edit decisions. | Do not duplicate: the old test and the parity case are one observable result; schedule the replacement as Consolidar (POST-AUDIT) or extend one of them, never both. |
| **PC-6** product policy and temporary-roots policy covered | `test_006_005_u3b` at the old copy. | Parity with both policies (Consolidar). | … can make the test-writer’s temporary-root policy diverge from the product policy silently. | Same duplication rule as PC-5. |
| **PC-7** `edit .opencode/opencode.jsonc` = deny for every role with an entry; the only PC-4 exception | `test_004_002_t5_reviewfix` B1 checks `edit .opencode/agents/**`, not `opencode.jsonc`. | Parity: `test_opencode_config_edit_denied_for_every_entry` + exact-diff assertion. | … can let any role edit the file that holds all permissions — a self-widening hole. | “For every role with an entry” is vacuous with zero entries; assert the expected non-empty entry set (AG-8). |
| **PC-8** F1–F7 refuse, name the cause, keep bytes+mtime; legitimate activation not blocked | Old failure/guard tests cover the old artifact (`test_packet_prepare` failures, `test_004_002_t5_reviewfix` R3/R9, `test_007_006` guards), not F1–F7 on the new artifact. | Renderer F2/F3/F4; Source F1/F5/F6/F7; Prepare transaction/no-write. | … can get a fail-open: an unknown id becomes an allow-all primary agent, a hand edit is overwritten, or a parity risk is ignored. | Every refusal needs the named cause and the no-write check; refusal tests need their acceptance counterparts (F2 record-matching, F4 matching orphan) or an implementation that refuses everything passes (AG-2, AG-3). |
| **PC-9** activation→prepare and prepare→activation both succeed, no “destino en conflicto” | None combined. `test_003_006_t2` covers activation twice; `test_packet_prepare` covers prepare. | Activation: `test_activation_then_prepare_and_reverse` after U3/U4. | … gets a cycle that stops on the first order switch (the D12 risk). | Must include a negative control: a genuinely foreign conflict still refuses. |
| **PC-10** second render same bytes, no write | Activation determinism (`test_p2_deterministic_two_runs_identical`); republish idempotency at the old artifact. | Renderer: `test_second_render_same_bytes_no_write` (mtime, not only bytes). | … gets churn that invalidates the activation record and forces rewrites on every prepare. | Assert mtime unchanged; equal bytes rewritten still violates “no write” (AG-16). |
| **PC-11** foreign top-level keys and `agents.<other>` preserved | Activation preserves `$schema`/`skills`; no test for foreign config keys or `agents.<other>`. | Renderer + Activation: `test_foreign_keys_and_other_agents_preserved`. | … can lose hand-written project configuration. | Check both top-level foreign keys and an `agents.<other>` entry; a test that only checks `$schema` is insufficient. |
| **PC-12** intact owned copies + manifest removed; foreign stay; modified copy refuses; manifest last; dir removed only if empty | Publication/foreign-survival tests (inverse). No retirement test. | Prepare: `test_retirement_intact_modified_foreign`, `test_retirement_transaction`. | … keeps the old copies and the model pin the feature exists to remove. | Prime the copies+manifest and assert the pre-state; otherwise the test is vacuous (AG-9). The “manifest last” order may need fault injection or must be recorded as a limit. |
| **PC-13** pre-change whole-file record accepted once, rewritten as projection; pruning never removes a file carrying owned entries | `test_003_006_t2::test_p3_activation_registry` asserts the old whole-file sha `:314-320`; no migration/pruning test. | Activation: `test_prechange_record_migrated_once`, `test_pruning_never_removes_agents_carrier`. | … gets “destino en conflicto” on the first activation after upgrade, or loses the config that carries the agents. | Assert the rewritten record has the projection marker and the new sha; merely not failing is not migration. |
| **PC-14** republish writes no `.md` and the same block `prepare` would | `test_007_006` republish tests at the old artifact (copies, model, manifest). | Republish: `test_republish_no_copies_same_block`, idempotency. | … keeps two writers that diverge, or republish keeps publishing copies. | “Same block” is vacuous if both are empty; assert expected entries/bytes (AG-10). Keep state/packets/continuity invariants in the reworked 007-006, not in both files. |
| **PC-15** adapter accepts owned entry or installed agent; refuses with the agent named when neither; no fallback | `test_005_010_t2` and `test_005_009_t2` require the `.md` copy; their refusal side already passes on old code (docstring `test_005_010_t2:40-42`). | Delegation: `test_delegation_accepts_entry_or_installed`, `test_refuses_when_neither`. | … blocks every external delegation after D4 retires the copies. | The refusal test is **non-discriminating** on old code; the positive without `.opencode/agents/` is the only evidence of D10 (AG-1). Update the fake runtime’s `agent_found_in_project` oracle too (AG-15). |
| **PC-16** an ADR-017-activated project (registered isolated root, no variable) prepares rc=0 against the global directory | None. The old PD-12 test (`test_005_005_t3`) requires the **registry** as the source, which D11 reverses. | Source: `test_activated_isolated_root_prepares_against_global`. | … stops the CDAD cycle for every project activated as the installed reference documents. | rc=0 alone is not discriminating; make the isolated root’s agents differ from HOME’s and assert the block uses HOME (AG-11). |

**Traceability statement.** Every PC has at least one new test; PC-1..PC-3 and PC-9..PC-16 have no existing test, and the files that appear to protect them either assert the inverse artifact or a retired promise (§3). No PC is protected twice by equivalent tests without a named distinct observable result.

---

## 5. New tests the plan requires

These are `Añadir` for new behaviour (RED), except the two marked Consolidar, which follow the PC-6 sustituto rule (POST-AUDIT, green + sensitivity, originals stay until then). Proposed names are intents; the RED session fixes the final identifiers.

### 5.1 Oracle and fixtures — U1

| Planned file | Tests / checks | PC trace | Oracle and fixtures | Contribution (without it…) |
|---|---|---|---|---|
| `tests/_opencode_eval.py` | Evaluator helper, **not a test file** | support PC-4/5/7 | Reuse `evaluate` + `glob_to_regex` from `tests/test_opencode_read_map_and_steps.py`; compose `leading + installed + block`; expand action `*`; evaluate `edit`/`write` together; model `grep`/`glob` probes as search patterns, not paths (the W-2 semantics). | … a second evaluator drifts from the runtime and the existing oracle. |
| `tests/test_020_001_eval.py` | E1 last match wins; E2 action `*`; E3 nested `*`/`**` (`sub/.env`, `src/x.env`); E4 edit/write together; E5 leading fixture is frozen and records runtime version + producing command, used on both sides. | PC-4/PC-5 (calibration) | No user artifact; the oracle itself. Keep minimal (no coverage quota). | … PC-4 can pass while the runtime’s leading `.env` rules are mis-modelled — exactly review-001 finding 1. |
| `tests/fixtures/installed-agents/` | Byte copies of the 11 installed agents + variants: `write-ask`, `catchall-allow`, `catchall-ask`, `catchall-deny`, `rule-less-with-grep`; a manifest with source path, sha256, date, runtime version. | PC-4/5/8 | Frozen; never read from HOME at test time. | … tests read a changing installation or silently iterate an empty directory (AG-12). |
| `tests/fixtures/runtime-leading-rules-v2.3.0.json` | `* * allow`, `read *.env ask`, `read *.env.* ask`, `read *.env.example allow`; producing command and version. | PC-4 | Frozen. | … the oracle misses the rules that keep `.env` at ask. |

### 5.2 Renderer — U2 (`tests/test_020_001_renderer.py`)

| Test intent | PC | Anti-vacuous condition |
|---|---|---|
| Owned entry is exactly `{"permissions": [...]}`; no extra keys | PC-1 | Assert the expected non-empty entry set first. |
| Rule-less role has no entry | PC-3 | Use a policy with exactly one empty-map role; assert the other entries exist. |
| F2: hand edit (differs from render **and** record) refuses; extra key refuses; record-matching difference is accepted and updated | PC-8 | Prime the record; assert the accepted path, not only refusals. |
| F3: comments, non-object top level, non-object `agents` refuse; bytes+mtime unchanged | PC-8 | Assert the named cause, not only rc≠0. |
| F4: orphan matching its record is removed; an edited orphan refuses | PC-8 | Both directions; assert the record update. |
| Second render gives the same bytes and no write | PC-10 | Assert mtime unchanged. |
| Foreign top-level keys and `agents.<other>` preserved | PC-11 | Assert both. |
| Render record holds no version, commit or model | PC-1/I-1 | Parse the record and assert its exact schema. |

### 5.3 Prepare, transaction, retirement — U3 (`tests/test_020_001_prepare.py`)

| Test intent | PC |
|---|---|
| Prepare writes the config entries + record and **no** `.md`/manifest (tree-wide) | PC-1/PC-2 |
| Prepare with the frozen 11 real agents is rc=0 and produces the expected entry set | PC-4/PC-16 (support) |
| Retirement: intact copies+manifest removed; foreign files kept; modified owned copy refuses; dir removed only if empty | PC-12 |
| Transaction: a failure leaves bytes+mtime unchanged (fault injection where available; otherwise the observable atomicity is recorded as a limit) | PC-12/PC-8 |
| Exact added-file set (reworked `test_packet_prepare`; equality, never subset) | PC-2/PC-10 |
| Second prepare after completing the active packet does not rewrite | PC-10 |
| PC-1 metadata grep over the owned artifacts and the record | PC-1 |

### 5.4 Parity — U3 (`tests/test_020_001_parity.py`)

| Test intent | PC |
|---|---|
| 11 roles × {read, edit, write, grep, glob, shell} × the frozen path set; leading rules on both sides; **exact diff set** equals the PC-7 paths | PC-4 |
| Write-ask fixture → the `edit` verdict equals today’s | PC-5 **Consolidar** |
| Product policy and temporary-roots policy | PC-6 **Consolidar** |
| `edit .opencode/opencode.jsonc` = deny for every role with an entry; the diff set contains exactly that path per role | PC-7 |
| The `.env`/private/temporary/unmatched probes as named subtests | PC-4 |

### 5.5 Source, F6, PC-16 — U3 (`tests/test_020_001_source.py`)

| Test intent | PC |
|---|---|
| F1: missing packet agent / missing declared id → refuse naming it, no writes | PC-8 |
| F5: installed catch-all for read/grep/glob of **each** effect (allow, ask, deny); action-`*` after the first owned rule; D8 rule-less role with installed write/grep/glob | PC-8 |
| F6: variable = the registered adopted root’s agents dir → refuse naming declared dir, registered root, remedy | PC-8 |
| PC-16: activated isolated root, no variable → rc=0; the isolated root’s differing agents are ignored; entries match the global HOME fixture | PC-16 |
| F7: no source + owned copies → refuse; no copies → rc=0 warning; define what happens to `opencode.jsonc`/the record (T-8) | PC-8 |
| The 11 frozen real agents (no catch-all) prepare rc=0 — F5 is not over-refusing | PC-4 support |
| Do **not** assert detection of symlink/alternate spellings: F6 compares the expanded declaration text (documented limit) | — |

### 5.6 Activation, record migration, pruning — U4 (`tests/test_020_001_activation.py`)

| Test intent | PC |
|---|---|
| Activation→prepare and prepare→activation both rc=0; no “destino en conflicto”; negative control: a real foreign conflict still refuses | PC-9 |
| Activation preserves owned `agents` entries and foreign keys | PC-11 |
| Pre-change whole-file record accepted once, rewritten with the projection marker and projection sha; second run is a no-op | PC-13 |
| Pruning never removes a file carrying owned entries; only `$schema`/`skills` are removed; the file is deleted only when no key remains | PC-13 |
| Checkout-layout import; missing module fails closed with no writes; an install into a temp root deploys `cdad_opencode_config.py` next to `cdad_packet.py` | U4 layout |

Update (not duplicate) `test_003_006_t2_activation.py:314-320` to the projection record. The new file owns migration/pruning; the old file owns the record shape and the activation contract.

### 5.7 Republish — U5 (`tests/test_020_001_republish.py`)

| Test intent | PC |
|---|---|
| Republish produces no `.md` and the same parsed `agents` block `prepare` would | PC-14 |
| Second republish: same bytes, no write (mtimes) | PC-14 |
| Foreign files/keys preserved; a source update changes the block; a removed role’s entry is removed | PC-14 (+ F4 analogue) |

Keep the state/packets/continuity/foreign invariants in the reworked `test_007_006`; do not duplicate them here.

### 5.8 Delegation — U6 (`tests/test_020_001_delegation.py`)

| Test intent | PC |
|---|---|
| No `.opencode/agents/`, owned entry exists → dispatch reaches `completed`; fake runtime called; no generic fallback | PC-15 (discriminating) |
| No copy, no owned entry, installed agent exists → dispatch reaches `completed` | PC-15 (discriminating) |
| Neither exists → `blocked` before dispatch, names the agent, no session/receipt/generic fallback | PC-15 (control; **non-discriminating on old code**) |

Update the fake runtime’s `agent_found_in_project` oracle (`test_005_009_t2:829-830`) to the new source, or remove the field if it is no longer used.

### 5.9 Reworked existing files (not new files)

- `test_003_006_t2_activation.py`: projection record; keep the rest.
- `test_007_006`: retire the model-inheritance and manifest/version clauses; keep state/continuity/foreign/idempotency; republish asserts the block.
- `test_005_009_t2`, `test_005_010_t2`, `test_005_010_t4`: no-copy preconditions; fake oracle; positive without `.opencode/agents/`.
- `test_005_005_t3`/`t4`: retire PD-12/13/14; keep PD-18 and the installed-doc tests.
- `test_005_008_t1`/`t2`/`t3`: absolute verdicts at the block; W-2 scoped.
- `test_006_005_reviewfix` and `test_004_002_t5_reviewfix`: B-1/B-3 absolute role barriers at the block; R2/R7 retire; R3/R9 keep.
- `test_004_002_t5_runtime`, `t6_landing`: publication/source rework; CC-guard and consumer invariants keep.
- `test_005_011`: observed version output; project-leg DRIFT retires.
- `test_packet_prepare`: exact-set update (add `opencode.jsonc` + record, drop copies).
- `test_006_005_u3b` / `u6fix7b`: Consolidar into parity (POST-AUDIT), not U7 rework.
- `test_lite_derived_model_overlay`: Retirar.

---

## 6. Per-test dispositions where the file splits

Every test not named here inherits its file disposition in §3. This list completes the “exactly one disposition per test” requirement for the mixed files.

| File | Test(s) | Disposition | Reason |
|---|---|---|---|
| `test_004_002_t5_runtime.py` | `TestPd8I10CcGuard` (`:715+`) | Mantener | Claude Code guard, not the project agent artifact. |
| | `TestPd8I9Publication` (`:388-490`), `test_without_maps_...` (`:246`) | Retirar | Copy/manifest/body promises retired by D4. |
| | `TestPd7I9DerivedMaps` (`:492-620`), `TestPd8I9DerivedLifecycle` (`:621-714`) | Extender | Path verdicts / lifecycle move to the block and the record. |
| `test_004_002_t5_reviewfix.py` | `test_reviewfix_b1_derived_edit_deny_on_agents_dir` (`:357`), `test_reviewfix_b3_...` (`:388`) | Extender | Move to `.opencode/opencode.jsonc` (PC-7) and the block. |
| | `test_reviewfix_r2_...` (`:453`), `test_reviewfix_r7_...` (`:503`) | Retirar | Orphan-copy retirement and manifest provenance retired. |
| | `test_reviewfix_r3_...` (`:480`), `test_reviewfix_r9_...` (`:519`) | Extender / Mantener | R3 (invalid source fails cleanly) survives; R9 warning stays under F7 (define the no-copies write set, T-8). |
| | CC guard tests (`:137-340`) | Mantener | Claude Code surface. |
| `test_004_002_t6_landing.py` | copy/manifest assertions (`:539-554`) | Retirar | D4/PC-2/PC-14. |
| | install/consumer-flow assertions | Mantener | Isolated install and consumer bootstrap. |
| `test_004_002_t7_l1_derived.py` | both tests (`:95-155`) | Retirar (or Consolidar into `test_004_002_t7_limits_rule.py`) | The project no longer carries an agent body; the canonical test protects the installed agent. |
| `test_005_005_t4_integration.py` | `TestT4Pd14ProvenanceInSitu` (`:681-740`) | Retirar | D4 retires the manifest/source_version. |
| | `TestT4Pd18Walkthrough` (`:472+`), `TestT4InstalledPolicyDocs` (`:748+`) | Mantener | Unrelated installed-CLI and docs promises. |
| `test_005_008_t2_language_commands.py` | `TestPd10bPolicySchemaThreeFields` (`:119+`) | Mantener | Policy schema, no artifact. |
| | `TestPd10aProjectMakefileCommands` (`:147-158`) | Extender | Replace the incidental `require_derived` assertion. |
| `test_005_011_t3_view_action.py` | `test_pd4_project_leg_drift_names_leg_and_resolution` (`:317-350`) | Retirar / transitional | The project-leg manifest premise is gone; record the observed `NO-PROJECT-AGENTS` output. |
| | remaining view-shape tests | Extender / Mantener | Surviving legs and route shape. |
| `test_006_005_reviewfix.py` | B-1/B-3 (`:329-476`) | Extender | Absolute role barriers at the block. |
| | R2 (`:453`), R7 (`:503`) | Retirar | Copy/manifest promises retired. |
| | R3 (`:480`), R9 (`:519`) | Mantener / Extender | See above. |
| `test_006_005_u6fix7_write_lever.py` | generated-agent tests (`:305-417`) | Mantener | Product `agents/` surface. |
| | derived tests (`:491-602`) | Consolidar (PC-5 parity, POST-AUDIT) | Same observable result as the parity write-ask case. |
| `test_007_006_withdraw_and_republish.py` | `test_republish_agents_inherits_installed_model_and_is_idempotent` (`:1347-1397`) | Retirar the model clause; Extender the idempotency | PC-1/I-1 withdraws the model pin. |
| | manifest `source_version`/`source_dir` + version-COHERENT clauses (`:1328-1345`) | Retirar | D4/§7: observed, not fixed; 020-002 owns the version leg. |
| | withdraw/state/continuity/foreign tests | Mantener / Extender | Unrelated or republish-block rework. |
| `test_packet_prepare.py` | `test_p1_prepare_writes_three_files...` (`:224-357`) | Extender | Exact-set update; do not weaken equality. |
| | packet-only tests (P2–P6) | Mantener | Unrelated to the agent publication. |
| `test_003_006_t2_activation.py` | `test_p3_activation_registry` (`:283-311`) | Extender | Projection record + marker. |
| | remaining activation tests | Mantener | Activation contract unchanged except the record. |

---

## 7. Anti-gaming findings — tests that would pass for the wrong reason

**AG-1 — Delegation refusal is non-discriminating.** `test_005_010_t2:40-42` itself records that the refusal case “puede pasar hoy” on the old adapter for a different cause. Under D10 the new refusal will also pass on old code (old adapter refuses when the `.md` is absent). The refusal test is a **control**, never evidence of D10. The only evidence is the positive in a project with no `.opencode/agents/` (owned entry and installed-agent variants).

**AG-2 — F2/F4 refusals without acceptance counterparts.** An implementation that refuses every difference passes “F2 refuses” and “F4 edited orphan refuses”. Pair them with the record-matching accepted difference (F2) and the matching-orphan removal (F4).

**AG-3 — rc-only refusal tests.** `rc≠0` can come from a missing policy, a parse error, or F1 rather than the intended F5/F6/F7. Every refusal test must assert the **named cause** (id, declared directory/root/remedy, no-source) and the no-write condition (bytes + mtime).

**AG-4 — Parity “equality except PC-7”.** If the parity test only allows differences on the PC-7 path, an implementation may diverge arbitrarily elsewhere and still pass. Assert the **exact diff set** equals `{(role, edit, .opencode/opencode.jsonc)}` for the roles with entries, and no other difference.

**AG-5 — Leading rules on both sides.** A parity test over bare maps misses `read *.env ask`; that was review-001 finding 1, the most dangerous leak. The frozen leading fixture must be prepended on **both** sides, and the `.env` paths must be in the path set.

**AG-6 — PC-1 grep scope.** `PC-1` says a grep for `model`/`source_version`/`project_model` in `.opencode/` is empty, while PC-11/PC-12 preserve foreign files. A foreign file containing `model:` would make PC-1 unsatisfiable. The test must use a clean fixture and/or scope the grep to the owned artifacts; the contract should state which (T-6).

**AG-7 — PC-3 vacuous absence.** A test that asserts “role R has no entry” passes if the policy fixture yields no entries at all. Assert the expected non-empty entry set and choose a policy where exactly one role is empty.

**AG-8 — PC-7 vacuous deny.** “Deny for every role with an entry” passes with zero entries. Assert the entry set is non-empty and equals the expected roles before iterating.

**AG-9 — PC-12 vacuous retirement.** A retirement test passes if the fixture never had the copies/manifest. Prime them, assert the pre-state, then assert removal/refusal.

**AG-10 — PC-14 vacuous same-block.** Comparing republish to prepare passes if both are empty. Assert the expected entries and non-empty bytes.

**AG-11 — PC-16 non-discriminating rc=0.** rc=0 passes if prepare used the isolated root’s agents. Make the isolated and global agents differ; assert the block matches the **global** fixture, and that the isolated root supplies only `skills`.

**AG-12 — Empty fixture iteration.** `for name in sorted(dir.glob(...))` over a missing/empty directory is a false green. Add a fixture manifest with the expected 11 ids + variant list and assert the count before iterating.

**AG-13 — Second evaluator.** Do not reimplement findLast. `_opencode_eval.py` must reuse `evaluate`/`glob_to_regex` (the existing single-oracle rule). A second implementation can diverge and make parity pass on paper.

**AG-14 — `require_derived` empty loops after D4.** The helper returns `{}` when there are no copies. Every reworked test that iterates its result must assert the expected entry set is non-empty first; otherwise it silently tests nothing.

**AG-15 — Fake runtime oracle.** `test_005_009_t2:829-830` computes `agent_found_in_project` from `.opencode/agents/<agent>.md`. After D4 that is always false; a delegation test could fail or pass for the wrong reason. Update the fake to the new source (config entry or installed file) or drop the field.

**AG-16 — PC-10 bytes vs write.** Rewriting identical bytes still violates “no write”. Assert mtime unchanged (the existing republish idempotency test does this; copy that discipline).

**AG-17 — W-2 vs D6 reset (contract conflict, not just a test risk).** D6 step 1 emits `(a, R, allow)` for each resource the installed agent declares for `read`/`grep`/`glob`. Today’s test-writer carries inert `grep` rules on `src/**`/`lib/**`; the block can therefore contain `grep` reset entries. The W-2 tests (`test_005_008_t1::TestPd9NoSearchPathEntries` `:591`, `test_004_002_t7_l1_derived` `:136-155`) assert *no* grep/glob path entries. A mechanical rework that keeps that assertion on the whole block contradicts the approved step 1. Scope W-2 to the **derived map region** (I-3) or retire it in favor of parity; do not assert absence across the whole block.

---

## 8. Assumptions the approved contract no longer supports (adjudication required)

| # | Assumption in the existing suite/plan | What the approved contract says | Consequence / recommended resolution |
|---|---|---|---|
| **T-1** | `spec.md`/`plan.md` are approved | Both files say “DRAFT, not approved” (`spec.md:3`, `plan.md:3`) while the packet declares `approved-feature-spec` | Resolve G-1 before RED. If the status line is stale, correct it without changing the bound bytes; if not, approval must be recorded. |
| **T-2** | 005-005 T3/T4 protect project provenance (PD-12/13/14) | Spec §5: “the manifest and `source_version` are retired (D4); no project-side provenance remains” | Retire PD-12/13/14; do not rework them into a negative copy of PC-1. The plan’s “rework” class is retained in §3, but the disposition is Retirar. |
| **T-3** | 007-006 PC-08/PC-09 keep the installed model and the manifest version coherent | PC-1/I-1: no model/version/commit in the project; D4: manifest retired; §7: version-check output observed, not fixed | Retire the model-inheritance clause and the manifest `source_version`/`source_dir` + version-COHERENT clause. Keep state/continuity/foreign/idempotency. Record the observed version-check output as evidence; 020-002 owns the final leg. |
| **T-4** | 005-011 project-leg DRIFT is reachable (manifest `source_version`) | The manifest is retired; the project leg reports `NO-PROJECT-AGENTS`; §7 records the output, 020-002 fixes it | Retire `test_pd4_project_leg_drift_names_leg_and_resolution` or mark it transitional with a named expiry. Keep the surviving-leg view tests. |
| **T-5** | W-2: derived maps emit no grep/glob path entries | D6 step 1 emits installed grep/glob resources as reset allows | Scope W-2 to the derived map region or consolidate into parity (AG-17). |
| **T-6** | PC-1’s grep over `.opencode/` is meaningful with foreign files | §1/PC-11/PC-12 preserve foreign files; a foreign `model:` would break PC-1 | Use a clean fixture and scope the grep to the owned artifacts; state it in the spec or in the test’s declared limit. |
| **T-7** | PC-3 can be tested with the two planned policies | Neither named policy is guaranteed to yield an empty map | Add an empty-map policy/variant to U1; otherwise PC-3 has no non-vacuous test. |
| **T-8** | F7’s “no copies → rc=0 warning” has a defined artifact outcome | The spec says the warning stays but does not say whether `opencode.jsonc`/the record is written when there is no source | Define the no-source write set before the F7 test; otherwise R9 and the F7-positive test cannot assert a stable state. |
| **T-9** | The test-writer can build the frozen fixtures | Read scope is contract + tests; the installed agents/leading rules are outside it | Orchestrator captures/materializes the fixtures as in G-2, or authorizes the read explicitly. |
| **T-10** | The plan’s F6 reason for `test_004_002_t6_landing` | The fixture has no registered adopted root | Keep the rework for PC-2/PC-14; do not build an F6 case on this file (G-3). |

---

## 9. Bounded-round report

- **Round:** audit **1** of **2** (ceiling 2; spec §4). This report is the round-1 deliverable.
- **Verification already performed:** packet intake and validators (rc=0); contract sha256; the 31-file set equality with the plan; measured references; execution baseline (79 + 206/1 skip + 18 passed).
- **Verification still required:**
  1. G-1 approval/status resolution.
  2. G-2 fixture capture/materialization.
  3. Adjudication of T-2..T-8 (the retired promises and the W-2/PC-1/F7 precision gaps).
  4. After RED exists: every new test fails for the right reason (AssertionError on the missing behaviour, not import/syntax), and the two Consolidar items are scheduled in POST-AUDIT with green + sensitivity evidence.
  5. At U7: the reworked tests are run; the 10 unaffected + the 020-002 file are run as regressions (the plan’s own classification check).
- **Stop/escalation:** Red must not start while G-1, G-2 or the T-2..T-5/T-7/T-8 adjudications are open. If round 2 is consumed, no third round is available; remaining findings go to the owner.

---

## 10. Approval requested (user/orchestrator)

1. **Approve the verified 31-file inventory and the plan classes** (19 rework / 1 retire / 1 `020-002` / 10 unaffected), as measured, plus U4’s extra activation file.
2. **Approve the disposition refinements** in §3/§6: Retirar `test_005_005_t3`, `test_lite`, the 005-011 project-leg test, the 007-006 model/manifest clauses, and the `t7_l1_derived`/R2/R7 clauses; Consolidar `006-005_u3b` and `006-005_u6fix7b` into the parity cases (POST-AUDIT); Extender the rest.
3. **Resolve T-1..T-10** with the owner/orchestrator; in particular the DRAFT status, the 005-005/007-006/005-011 withdrawals, the W-2/D6 scope, PC-1’s grep scope, PC-3’s empty-map fixture and F7’s no-source write set.
4. **Authorize or perform the fixture capture** (G-2) with a provenance manifest; otherwise U1 is blocked.
5. **Approve the new-test inventory** in §5 and the anti-gaming conditions in §7 as RED entry criteria.
6. **Confirm the audit round** (1 of 2) and that no RED starts before 1–4.

---

## 11. Evidence

**Files modified:** none in the product. No test, doc or state file was edited. Temporary transport/evidence files outside the repository: `/tmp/cdad-received-dispatch-020-001-audit.txt` (the exact received dispatch used for `intake`), `/tmp/cdad31.txt` (the measured 31-file set). The repository’s `git status` shows only pre-existing feature documents/state created by the orchestrator, not this audit.

**Exact commands and outputs:**

1. Route C intake:
   - `python3 /home/<user>/.agents/skills/cdad-cycle/scripts/cdad_packet.py intake --project-root /home/<user>/<workspace>/projects/cdad/cdad --received /tmp/cdad-received-dispatch-020-001-audit.txt`
   - Output: `{"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "020-001-project-permissions-in-config-test-writer-audit-001", "execution_id": "exec-020-001-project-permissions-in-config-001", "project_root": "/home/<user>/<workspace>/projects/cdad/cdad", "methodology_dir": "docs"}`
2. `validate-request` and `validate-packet` on the packet files: rc=0 both.
3. `sha256sum docs/specs/020-001-project-permissions-in-config/spec.md` → `4e88c71f2bf539caa83e9577d9a8a206be578a6e948c3e402f4f2dc8fd908010`.
4. `rg -l -e 'opencode/agents|cdad-derived' tests | sort` → 31 files; diff against the plan table → `SAME_SET`; counts 19/1/1/10.
5. `python3 -m pytest -q` on the 11 unaffected/020-002 files → **79 passed in 178.62 s**.
6. `python3 -m pytest -q` on the 20 rework/retire files → **206 passed, 1 skipped in 553.25 s**; the skip is the declared environment-gated `TestPd8RealOpenCodeIntegration` in `test_005_010_t4`.
7. `python3 -m pytest -q tests/test_003_006_t2_activation.py` → **18 passed in 4.85 s**.
8. `git rev-parse HEAD` → `06e8d77077d80de033a5fff26f6796973f82aaa9`.
9. `git status --porcelain` → pre-existing `M docs/.cdad-state.json`, untracked `docs/epics/epic-020-...`, `docs/evidence/...`, `docs/specs/020-001-...`; no test changes.

**Full-suite policy:** suite completa no realizada — the audit runs the 31 classified files + the U4 file as its selection; the rest of the suite is outside this substage. The feature-closure complete suite remains the plan’s U7/closure obligation.

**Commit:** none (AUDIT does not commit; the orchestrator materializes this report).
