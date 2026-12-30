Stage 3 GREEN for 021-006-minimal-contract is complete. Report below.

## Intake
Route C dispatch validated with the named packet CLI before working:
```
python3 skills/cdad-cycle/scripts/cdad_packet.py intake --project-root <repo> \
  --received /tmp/opencode/received-021-006.txt
```
Output: `{"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "021-006-minimal-contract-implementer-green-001", "execution_id": "exec-021-006-minimal-contract-001", "project_root": "<repo>", "methodology_dir": "docs"}` (rc 0). Received message passed verbatim on stdin, not reconstructed.

## What changed
- **R1 owner** (`sources/roles/architect.md`): principal conditions indispensable for each observable promise, decision test, equivalent scenarios without quota, distinct committed outcomes explicit, reasoned `deferred-hardening`, minimality is not a quota and never weakens acceptance/R7.
- **R3 owner** (`sources/roles/reviewer.md`): draft review evaluates minimality against R1 and the declared intention, identifies excess detail and missing indispensable conditions, omission blocking under the sufficiency rule, excess detail optional by default, existing finding classification/verdict/R4 boundary preserved, approved contract remains the result-review baseline. Reviewer directive now routes the draft duty to R1/R3.
- **Template** (`skills/cdad-cycle/assets/spec-template/spec.md`): operative `**Application of R1:**` block (principal/indispensable, equivalent, distinct, deferred-hardening, reason; no `sources/` path).
- **Shipped pointers naming R1/R3 + generated role instructions**: `stage-2-specification.md` (drafting route + draft-review minimality assessment), `stage-4-review.md` (R3 pointer at the review boundary), `handoff-prompts.md` Draft prompt, `re-entry.md` architect spec-draft and reviewer draft-verdict checklists, `packets/substages/architect-draft.md`, `packets/substages/reviewer-plan-review.md`, `skills/cdad-spec-and-test/SKILL.md` (R1 near template).
- **README.md**: declares this repository applies the default by reference, naming R1, architect, R3, reviewer, without a competing definition.
- **Agents regenerated with `make agents`** (not hand-edited): the eight architect/reviewer outputs (`agents/` + `agents/claude-code/`, generic and `-odoo`) carry the duties and equal fresh generation.

## Commands and outputs
- Focused test:
  `python3 -m pytest -q -p no:cacheprovider --tb=short tests/test_021_006_minimal_contract.py` → `3 passed in 2.00s`
- Spec §6 focused regression (ten modules):
  `python3 -m pytest -q -p no:cacheprovider --tb=short tests/test_cdad_generate.py tests/test_role_packet_consumers.py tests/test_006_006_u2_review_procedure.py tests/test_004_003_t2_plan_review.py tests/test_006_006_u3_review_route_and_gate.py tests/test_005_007_t1_progressive_detail_rule.py tests/test_006_006_u4_reviewer_role_agents.py tests/test_005_007_t6_templates.py tests/test_006_004_u3_principle_single_source.py tests/test_014_001_suite_evidence_defaults.py` → `80 passed in 30.96s`
- Audit-named consumer extension (seven modules: generation idempotence, re-entry, docs policy, README, architect intake guard, packet render/12,000-byte ceiling):
  `python3 -m pytest -q -p no:cacheprovider --tb=short tests/test_005_004_t1_dispatch_tool_name.py tests/test_004_003_t5_reentry_equivalence.py tests/test_005_005_t2_docs_policy.py tests/test_005_006_t4_readme.py tests/test_010_004_t4_red.py tests/test_010_004_t6_b1_guard.py tests/test_role_packet_render.py` → `43 passed in 135.68s (0:02:15)`
- `make agents` → staged both runtimes (12 files each) and copied 11 agents per runtime; only the eight expected agent files differed.

## Commit
`c43f642e feat: implement minimal but sufficient contract (021-006 PC-1..PC-3)`
19 files, +234/-46: `README.md`, `sources/roles/{architect,reviewer}.md`, `skills/cdad-cycle/assets/spec-template/spec.md`, `skills/cdad-cycle/packets/substages/{architect-draft,reviewer-plan-review}.md`, `skills/cdad-cycle/references/{handoff-prompts,re-entry,stage-2-specification,stage-4-review}.md`, `skills/cdad-spec-and-test/SKILL.md`, and the eight `agents/` + `agents/claude-code/` architect/reviewer outputs.

## Risks / limits
- Tests are intact; no test, installation, publication, push or epic closure was touched. `docs/.cdad-state.json` was already modified before this task and was left unstaged/uncommitted.
- Semantic items remain for Stage 4 contextual review per the spec (wording really keeps only indispensable conditions; the two witness decisions; excess detail stays optional; no competing definitions; each route usable on its own).
- **Suite completa no realizada** (feature inside epic 021; executed selection recorded above, 3 + 80 + 43 tests passing).