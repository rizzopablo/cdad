## CDAD test-writer report — 020-001 / substage **red**

### 1. Dispatch validation (Route C, explicit file backup)

- Received text written exactly as received to a temp file, then:
  - `python3 /home/<user>/.agents/skills/cdad-cycle/scripts/cdad_packet.py intake --project-root /home/<user>/<workspace>/projects/cdad/cdad --received <tmp>/received.txt` → `{"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "020-001-project-permissions-in-config-test-writer-red-001", "execution_id": "exec-020-001-project-permissions-in-config-001", ...}`
  - `validate-request` → rc=0; `validate-packet` → rc=0.
  - `render --request REQUEST.json` diffed against the published `PACKET.md` → **byte-identical**.
  - `sha256sum docs/specs/020-001-project-permissions-in-config/spec.md` → `975d61f9…58ba766c` = the packet contract.
- Limitation declared: the message was reconstructed from the received prompt (no native capture file); intake validated the reconstructed bytes.

### 2. Delivered files (commit `572f6bcc3a7f48307602eade2164186847a2b59f`, 37 files, +12,393)

- **Fixtures (byte copies + provenance):** `tests/fixtures/installed-agents/` (11 agents + `MANIFEST.json`, hashes verified 0 mismatches), `tests/fixtures/runtime-leading-rules-v2.3.0.json`.
- **New fixtures:** `tests/fixtures/variants/` (12 files + `VARIANT-MANIFEST.json`: 9 catch-alls 3 actions × 3 effects, action-`*`, `write-ask`, rule-less-with-grep) and `tests/fixtures/derived-copies-2026-11-21.json` (frozen RHS baseline captured from the **public** `prepare` publication for the product, temporary-roots and private-paths policies; provenance records method/source/command and that I-3 keeps it valid).
- **Helpers:** `tests/_opencode_eval.py` (single oracle: reuses the existing `evaluate`/`glob_to_regex`, action-`*` expansion, `edit`/`write` together, leading rules on both sides) and `tests/_020_001_support.py` (synthetic project/activation/delegation fixtures; no implementation read).
- **Test files:** `test_020_001_eval.py` (6), `_renderer.py` (9), `_prepare.py` (4), `_parity.py` (6), `_source.py` (9), `_activation.py` (7), `_republish.py` (3), `_delegation.py` (3).

### 3. RED evidence

Command (exact):
`python3 -m pytest tests/test_020_001_*.py -v --tb=line` → **37 failed, 10 passed in 23.66s**. Every failure is an `AssertionError` on missing behaviour; no `ImportError`/syntax/setup error appears in the failure section.

Per-test failure reasons (exact assertion lines, abbreviated):

| Test | Failure |
|---|---|
| activation::pc13_prechange_record_migrated_once | `'managed-keys-v1' not found in` the activation record |
| activation::pc13_pruning_keeps_config_with_entries | `[] != ['cdad-implementer', …]` (no owned entries after prepare) |
| activation::pc9_activation_then_prepare_and_reverse | `[] != [expected entries]` |
| activation::u4_checkout_layout_imports_own_module | `the renderer module must ship in skills/cdad-cycle/scripts/…; it is absent` |
| activation::u4_install_deploys_module_next_to_cli | same, shipped tree |
| delegation::pc15_installed_agent_dispatches_without_copies | `'blocked' != 'completed'` (the discriminating D10 failure) |
| delegation::pc15_owned_entry_dispatches_without_copies | config missing (entry branch unavailable) |
| parity::pc4_verdict_parity…, pc4_dot_env…, pc4_private…, pc5…, pc6…, pc7… | config missing (parity oracle cannot run before the artifact exists) |
| prepare::pc1_pc2… | config missing |
| prepare::pc12_directory_removed_only_if_empty | `True is not false` (directory survives) |
| prepare::pc12_refusal_is_atomic | `got rc=0` on a modified listed copy |
| prepare::pc12_retirement_intact_modified_foreign | `True is not false` (intact copy not retired) |
| renderer::pc1, pc3, f2, f4, pc10, record | config / record missing |
| renderer::f3 | `got rc=0` on a comments file (no F3 refusal) |
| renderer::pc11 (×2) | `[] != [expected entries]` |
| republish::pc14_no_copies…, pc14_second… | config missing |
| republish::pc14_source_update… | `[] != [expected entries]` |
| source::f1 (×2), f5 (×3), f6, f7_refuse | `got rc=0` (no refusal) |
| source::pc16 | `[] != [expected entries]` (activation's key-only config) |

**10 green tests are declared controls/calibration, not pending evidence:**
- `test_020_001_eval.py` (6): oracle calibration (findLast, action `*`, nested `.env`, edit/write together, frozen leading fixture, fixture completeness). A red here would mean a broken oracle.
- activation: `pc13_pruning_deletes_config_without_keys` (deletion rule already true today), `pc9_foreign_conflict_still_refuses` (negative control) — both must stay green before and after.
- source: `f7_no_source_no_copies_warns_rc0` (R9 control).
- delegation: `pc15_neither_exists_refuses_named` — audit **AG-1** control, explicitly non-discriminating on old code.

**Oracle achievability pre-verified (not in the product):** with a synthesized config block built to the spec (reset → leading → derived → D7) under the real fixture/policy binding, `parity_doc` yields **exactly the 6 PC-7 diffs** (implementer, implementer-odoo, orchestrator × `edit`/`write` at `.opencode/opencode.jsonc`) for the product, temporary-roots and private-paths policies — so a faithful implementation makes the parity green and proves the tests are not vacuous.

### 4. Audit dispositions applied / boundary

- AG-1..AG-17 applied to the new tests: exact diff set, leading rules both sides, non-vacuous entry sets (PC-3/PC-7), mtime checks (PC-10/14), named-cause refusals + no-write (F1/F3/F5/F6/F7), positive delegation without `.opencode/agents/`, fixture-count assertions, single evaluator, PC-1 key-scoped check (T-6/AG-6), PC-16 HOME fingerprint (AG-11), F2/F4 acceptance counterparts (AG-2).
- **Not modified, by design of this packet:** the 19 rework files, the retire file, and the two Consolidar originals (`test_006_005_u3b`, `test_006_005_u6fix7b`) — the latter stay until the new parity tests are green (adjudication §Consolidar). The audit dispositions remain the authority for U5/U6/U7 reworks; they must be scheduled with their units (the packet objective enumerates only the new files). This is the one open scheduling item.

### 5. Regression / scope evidence

- `python3 -m pytest -q tests/test_003_006_t2_activation.py` → **18 passed in 5.13s** (U4's existing file still green).
- `git show --stat HEAD` → only `tests/` files added; `git status` shows only the orchestrator's pre-existing `docs/` changes. No implementation file touched.
- Full-suite policy: **suite completa no realizada** — selection: the 8 new files + the existing activation file; the rest is outside this RED substage. Feature-closure suite remains the plan's U7/closure obligation.

### 6. Declared limits / assumptions

- The block shape is the contract's ordered construction (reset action-major → leading per covered action → derived maps → D7); the exact order is asserted, so the implementation must follow spec §2 steps 1–4.
- PC-1 metadata is key-scoped: resource strings such as `**/models/**` legitimately contain “model”; a blind grep would be unsatisfiable (AG-6/T-6).
- T-7: the empty-map condition is measured on the product policy (6 reader roles yield no entry); an invented “empty policy” is rejected by the layout classifier, so PC-3 asserts the exact 5-entry set instead (AG-7).
- The projection record sha is assumed to use the module's declared serialisation (`indent=2, sort_keys=True` + `\n`, plan P1). The marker is accepted per path entry or at the record root.
- F4 is interpreted per spec: a *recorded* id missing from the source is removed when it matches its record, and refused when edited; F1 covers declared ids that were never recorded.
- U6/AG-15 (`agent_found_in_project` fake field) belongs to the existing `test_005_009_t2` rework; the new delegation tests do not rely on that field.
- No live runtime was used; the evaluator is calibrated against the frozen v2.3.0 leading rules.

**Commit:** `572f6bcc3a7f48307602eade2164186847a2b59f` — `test(red): 020-001 project permissions in config — new RED suite`.
