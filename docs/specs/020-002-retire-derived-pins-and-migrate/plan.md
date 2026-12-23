# Plan — 020-002 retire-derived-pins-and-migrate

**Status: Approved by the CDAD orchestrator under <owner>'s delegated HITL for epic-020 on 2026-11-22**, together with `spec.md`; the author does not approve its own plan. The draft family ran 4 rounds of ceiling 4 (§5 records the authorized round 4).

## 1. Feature ficha

Feature: 020-002-retire-derived-pins-and-migrate, epic-020; depends on closed 020-001. Observable result: no owned OpenCode project pin/copy mechanism; truthful installation coherence and current guidance; this checkout migrated safely. Promises A–G and PC-1–13 are defined only in spec.md §2; this plan assigns their production/verification without redefining them. Deferrals and accepted residual risks are spec.md §§4/6.

Global constraints: OpenCode-only retirement; Claude Code copies, guard and adopted-root provenance stay. One permission renderer from 020-001. No model selection, new project version pins, external-project sweep, legacy-layout conversion, publication or deployment.

Consumes: adjudicated decisions.md D1–D10 including the D8 amendment, plan-review-002.md and plan-review-adjudication-001.md (F1–F7 closed; N1/O1/O2 accepted); approved epic scope/mandate, 006-005 barriers and 020-001 behavior. Source revisions/snapshots are identified in spec.md §1. Produces: removed legacy interface/machinery, three-leg coherence evidence, unchanged permission barriers/parity, aligned operative guidance and this checkout's migration evidence. Consumers: prepare/status callers, current orchestrator instructions and the epic closer.

Acceptance of use: **020-002 contract / integration / use**, owned in spec.md §5. The closer must distinguish executable evidence, structural controls and independent semantic review. This plan does not authorize tests or writes beyond a role's eventual packet.

## 2. Units, boundaries and delivery

U1–U4b are the next fully specified batch; serialize them because cdad_packet.py and shared test fixtures overlap. Each production dispatch delivers one bounded result, never a whole-feature implementation handoff. U3 is retained as a verification-only control: test-writer AUDIT plus independent reviewer, with no implementer dispatch and no production permission change. RED/AUDIT and independent review still use their separate role dispatches. Test-writer edits tests only; implementer never edits tests. U5 is planned until the actual next request and migration preconditions can be accredited; its objective and dependencies are fixed, its operational packet identity is not fabricated.

```plan-tasks
{
  "validation_strategy": "Focal tests plus proportional regression during the cycle; feature closure complete suite recommended, otherwise record suite completa no realizada with reason, selection and limits; epic closure actual complete suite required unless the owner expressly exempts that closure. Independent contextual review for semantic promises. See spec.md section 5 and the packet common policy.",
  "tasks": [
    {
      "id": "U1",
      "detail": "next",
      "objective": "Deliver promise A (PC-1/2): remove republication and dead pin machinery while retaining prepare and withdraw.",
      "depends_on": [],
      "parallel": [],
      "produce": [{"artifact": "retired-interface", "contract": "020-002-A"}],
      "consume": [],
      "files": ["skills/cdad-cycle/scripts/cdad_packet.py", "tests/test_020_002_retirement.py", "tests/test_007_006_withdraw_and_republish.py", "tests/test_020_001_republish.py", "tests/_020_001_support.py", "tests/test_008_001_home_xdg_isolation.py"],
      "focal_tests": ["python3 -m pytest -q tests/test_020_002_retirement.py tests/test_007_006_withdraw_and_republish.py tests/test_008_001_home_xdg_isolation.py"],
      "regressions": ["python3 -m pytest -q tests/test_020_001_prepare.py tests/test_020_001_source.py tests/test_020_001_renderer.py tests/test_005_005_t4_integration.py"],
      "integration_gate": "Parser usage refusal is real; valid prepare and withdraw remain green; independent reference review confirms removed dead chain and retained migration readers; AUDIT dispositions authorize obsolete republish test retirement and replace 008-001 PC-2's helper hook with _opencode_agents_sources while proving the same lazy-HOME promise.",
      "owner": "AUDIT/RED and tests: test-writer; production: implementer; evaluation: independent reviewer"
    },
    {
      "id": "U2",
      "detail": "next",
      "objective": "Deliver promise B (PC-3–6): effective-view version check and truthful status without the project leg.",
      "depends_on": ["U1"],
      "parallel": [],
      "produce": [{"artifact": "installation-coherence", "contract": "020-002-B"}],
      "consume": [{"artifact": "retired-interface", "producer": "U1", "contract": "020-002-A"}],
      "files": ["skills/cdad-cycle/scripts/cdad-version-check.py", "skills/cdad-cycle/scripts/cdad_packet.py", "tests/test_020_002_version_check.py", "tests/test_005_004_t3_version_check_cc.py", "tests/test_005_011_t3_view_action.py"],
      "focal_tests": ["python3 -m pytest -q tests/test_020_002_version_check.py tests/test_005_004_t3_version_check_cc.py tests/test_005_011_t3_view_action.py"],
      "regressions": ["python3 -m pytest -q tests/test_020_001_source.py tests/test_020_002_retirement.py"],
      "integration_gate": "Subprocess checker/status tests establish source winners, named root/id conflicts and absence, surviving rc/legs, removed flag, read-only trees and unchanged packet routing; no majority inference or false repair remains.",
      "owner": "Tests: test-writer; production: implementer; evaluation: independent reviewer"
    },
    {
      "id": "U3",
      "detail": "next",
      "objective": "Verification-only control for promise C (PC-7/8) and preservation of D/F (PC-9/10/12); no production change and no implementer dispatch.",
      "depends_on": ["U2"],
      "parallel": [],
      "produce": [{"artifact": "permission-preservation-evidence", "contract": "020-002-CDF"}],
      "consume": [{"artifact": "installation-coherence", "producer": "U2", "contract": "020-002-B"}],
      "files": ["tests/test_020_002_retirement.py"],
      "focal_tests": ["python3 -m pytest -q tests/test_020_001_parity.py tests/test_020_002_retirement.py tests/test_006_005_u3b_derived_temporary_permission.py tests/test_006_005_reviewfix.py"],
      "regressions": ["python3 -m pytest -q tests/test_020_001_prepare.py tests/test_020_001_source.py tests/test_020_001_renderer.py tests/test_020_001_activation.py tests/test_020_001_delegation.py tests/test_005_004_t3_version_check_cc.py tests/test_install_ownership.py tests/test_005_004_t2_installer_claims.py"],
      "integration_gate": "AUDIT plus independent review establishes PC-7/8 preservation: directory deny explicitly present for all five installed agents; exact parity difference for product, temporary and private is only the existing 020-001 PC-7 config exception; baseline, matcher and block-shape expectation unchanged. 006-005 PD-24/O-4 collision and B-1 DENY_PROBES pass without modification. Ownership, refusal, rollback, activation/delegation, installer and Claude Code boundaries remain established. No production permission diff is admitted.",
      "owner": "Test-writer AUDIT and any missing preservation assertions in the declared test file only; independent reviewer evaluates preservation and logs. No implementer dispatch."
    },
    {
      "id": "U4a",
      "detail": "next",
      "objective": "Deliver promise E (PC-11) and the documentary part of F (PC-12): align operative guidance and installer rationale, regenerate agents and correct the stale test publication docstring.",
      "depends_on": ["U3"],
      "parallel": [],
      "produce": [{"artifact": "current-guidance", "contract": "020-002-EF"}],
      "consume": [{"artifact": "permission-preservation-evidence", "producer": "U3", "contract": "020-002-CDF"}],
      "files": ["skills/cdad-cycle/references/project-execution.md", "skills/cdad-cycle/references/orientation.md", "skills/cdad-cycle/references/project-start.md", "skills/cdad-cycle/references/runtime-adoption.md", "skills/cdad-cycle/references/capabilities.md", "README.md", "sources/roles/orchestrator.md", "agents/cdad-orchestrator.md", "agents/claude-code/cdad-orchestrator.md", "build/staging/agents/opencode/cdad-orchestrator.md", "build/staging/agents/claude-code/cdad-orchestrator.md", "install.sh", "docs/runtime-adopted-version.md", "tests/test_005_003_t2_examples_execute.py", "tests/test_006_005_u3b_derived_temporary_permission.py"],
      "focal_tests": ["make agents; git diff --check; make validate (structural controls only, not semantic acceptance)", "python3 -m pytest -q tests/test_005_003_t2_examples_execute.py tests/test_006_005_u3b_derived_temporary_permission.py"],
      "observable_checks": ["Independent contextual review of every discovery section 4 operative surface against spec PC-11/12 and D1–D10/D17"],
      "regressions": ["Retain existing entry/orientation/installer structural guards; AUDIT any guard whose premise is explicitly superseded, rather than making prose keyword counts the semantic oracle."],
      "integration_gate": "First an isolated test-writer dispatch performs AUDIT and authorized test changes: retain 005-003 PD-4 absence versus incoherence with UNKNOWN/DRIFT, retire only NO-PROJECT-AGENTS, and correct the stale module docstring without changing collision assertions or DENY_PROBES. Only after those changes are verified does a separate implementer dispatch change prose/source, installer comment and generated outputs. Independent contextual review establishes PC-11/12 on every operative surface against D1-D10 including the D8 amendment, D17 and implemented interfaces; no contradictory operative guidance remains. Generation and consistency support but never replace semantic acceptance.",
      "owner": "First isolated test-writer AUDIT/test-change dispatch; then separate implementer prose/source, installer-comment and regeneration dispatch; semantic evaluation: independent reviewer. Implementer never edits tests."
    },
    {
      "id": "U4b",
      "detail": "next",
      "objective": "Record spec section 3 supersessions as additive notes in closed contracts/ADRs and the epic plan, preserving their historical approvals and evidence.",
      "depends_on": ["U4a"],
      "parallel": [],
      "produce": [{"artifact": "supersession-record", "contract": "020-002-supersession"}],
      "consume": [{"artifact": "current-guidance", "producer": "U4a", "contract": "020-002-EF"}],
      "files": ["docs/specs/007-006-withdraw-and-republish/spec.md", "docs/specs/005-011-common-entry/spec.md", "docs/specs/005-004-claude-code-roles/spec.md", "docs/specs/005-005-adoption-coherence/spec.md", "docs/specs/003-006-runtime-adoption/spec.md", "docs/specs/008-001-home-xdg-isolation/spec.md", "docs/specs/005-003-orientation-reduction/spec.md", "docs/specs/020-001-project-permissions-in-config/spec.md", "docs/specs/006-005-native-path-parity/spec.md", "docs/adr/ADR-017-activacion-por-proyecto-raiz-aislada.md", "docs/adr/ADR-020-politica-unica-de-evidencia-y-procedencia-declarada.md", "docs/adr/ADR-027-entrada-al-proceso-por-la-vista-compacta-en-skills-y-prompt-del-orquestador.md", "docs/epics/epic-020-project-agents-from-system/plan.md"],
      "focal_tests": ["git diff --check (structural only; no fabricated semantic prose test)"],
      "observable_checks": ["Independent contextual contrast of each additive note with spec section 3, D1-D10/D17 and the adjudicated test dispositions; historical approval bodies and hashes remain historical, not rewritten"],
      "regressions": [],
      "integration_gate": "Independent contextual review establishes every declared note and its bounded scope: preserve 006-005 PD-24/O-4/INV-16 and B-1 controls; record withdrawal of the directory-deny retirement in 020-001 section 7; retain 008-001 PC-2 and 005-003 PD-4, only the existing 020-001 PC-7 three-policy parity exception, and owned-OpenCode/actual-checkout epic acceptance. Closed approval bodies and historical hashes are not rewritten.",
      "owner": "Reserved contract/epic materialization: orchestrator under approved supersessions; independent reviewer evaluates semantic fidelity. Memory Bank drafts remain with the scribe at closure, outside this production unit."
    },
    {
      "id": "U5",
      "detail": "planned",
      "objective": "Deliver promise G (PC-13): migrate this repository with its own updated prepare and assemble contract/integration/use evidence, including execution path_policy and accepted temporary-roots values/digests for both actual prepares.",
      "depends_on": ["U4b"],
      "parallel": [],
      "produce": [{"artifact": "checkout-migration-evidence", "contract": "020-002-G"}],
      "consume": [{"artifact": "current-guidance", "producer": "U4a", "contract": "020-002-EF"}, {"artifact": "supersession-record", "producer": "U4b", "contract": "020-002-supersession"}],
      "uncertainty": "The legitimate next request/execution state and installed source availability at migration time are not facts available in this draft; edited legacy copies may require a disposition.",
      "owner": "Orchestrator prepares the operational dispatch; independent reviewer evaluates preservation/use; delegated approver accepts or blocks.",
      "resolves_when": "U1–U4b are integrated, current state and ownership hashes are inspected, a legitimate approved request is identified, scopes include the actual prepare outputs and evidence, both prepares have their execution path_policy and accepted temporary-roots digest recording specified, and every named preflight refusal has a lawful disposition. Expand U5 before dispatch; never invent a throwaway packet or silently delete copies."
    }
  ]
}
```

## 3. Supporting contracts, files and verification steps

The public consume/produce signatures are CLI contracts, not private helper APIs: packet CLI prepare/register-transition/status; checker --project-root ROOT; surviving checker rc 0/1/2/3; compact status version.verdict/verified/cause with evidence-backed surviving divergent_legs; owned config entries exactly permissions and operational hash-only record. Their behavior is spec.md §2. U1 removes one verb; U2 removes one option and one version leg. The checker stdout consumed by status is also a contract: surviving per-leg lines are `leg: value`; a parenthesized placeholder denotes absent evidence, never a version. A conflict marker carries the conflicting id and both roots. Checker emission and status parsing must evolve together so an internal agents conflict remains expressible and names agents in divergent_legs even when its markers match CLI. Preserve the named absence/conflict evidence in cause; never infer a culprit by majority when CLI evidence is absent. Exact conflict-marker wording is an implementation choice tested end to end, not a guessed existing token. No private resolver signature is invented here.

Files in U1/U2 marked tests/test_020_002_retirement.py and tests/test_020_002_version_check.py are **Create/Test**; other tests/helpers are **Modify/Test** by the test-writer only. Implementation/source/reference files are **Modify**. Agent files are **Generated**, only through make agents. The frozen derived/installed/leading fixtures are protected acceptance inputs, not editable product. A removed test module requires an explicit AUDIT disposition and inventory update by the competent role.

U4b has the orchestrator add the supersession notes named by spec §3 to the existing contracts for 007-006, 005-011, 005-004, 005-005, 003-006, 008-001 PC-2, 005-003 PD-4, 006-005 and 020-001, the named ADRs and the epic plan. The 006-005 note preserves PD-24/O-4/INV-16 and B-1 without changing their tests; the 020-001 §7 note withdraws the last pending directory-deny removal additively, with its local-shadowing evidence. These are **Modify, additive notes only**, not GREEN edits of approved acceptance inputs. Memory Bank current-state amendments use scribe drafts and normal approval. Do not give one implementer mixed authority over product and its oracle. The exact existing paths are declared in U4b; no duplicate contract owner is created.

U1/U2 executable changes use isolated test-writer RED followed by scoped GREEN and focused verification. U3 is verification-only, owned by test-writer AUDIT and independent reviewer; it may add missing preservation assertions in tests/test_020_002_retirement.py, never change production maps or dispatch an implementer. Inherited safety promises use AUDIT/existing tests, not a fabricated RED requirement for unchanged behavior. Every test that formerly requires a manifest, republish verb or four verdicts gets a preserve/replace/retire disposition linked to spec §3; unsupported test weakening blocks. U4a orders its isolated test-writer AUDIT/test change before the separate implementer prose change, preventing the PD-4 test from being invalidated by an uncoordinated guidance edit. U4a and U4b retain their separate owners and independent contextual gates; generator/consistency controls support them and are not invented prose tests.

Declared class-search evidence (not re-measured here): plan-review-adjudication-001.md:34–49 records the orchestrator's repository search across tests/, skills/, scripts/, sources/, agents/, install.sh and Makefile, excluding __pycache__, plus the reported historical planning hit. Every reported hit is dispositioned below; abbreviated test stems identify the existing modules in tests/, and references identify skills/cdad-cycle/references/.

| Identifier | Reported hits | Keep / replace / retire disposition |
|---|---|---|
| republish-agents | _020_001_support.py; test_020_001_republish.py; test_007_006_withdraw_and_republish.py; fixtures/installed-agents/cdad-orchestrator.md; orientation.md; project-execution.md; sources/roles/orchestrator.md and generated agents; docs/planning/handoff-2026-10-24-epic-007.md | U1 AUDIT retires republish-only tests/helpers after relocating unique surviving coverage; keep withdraw. Keep installed fixture byte-identical as frozen oracle, not operative prose. Replace operative refs/source/generated in U4a. Keep historical planning handoff. |
| NO-PROJECT-AGENTS | test_007_006; test_005_004_t3; test_005_003_t2; test_005_011_t3; cdad_packet.py; cdad-version-check.py; capabilities.md; orientation.md; project-start.md | U1/U2 replace obsolete test premises, preserve surviving promises. U4a test-writer AUDIT replaces 005-003 PD-4's retired verdict only, keeping absence versus incoherence and UNKNOWN/DRIFT. U2 retires code verdict/rc; U4a replaces operative references. |
| _derived_source_dir | test_008_001_home_xdg_isolation.py:17,415; cdad_packet.py:4887,5512 | U1 retires helper/chain; test-writer AUDIT replaces the assertion with _opencode_agents_sources and keeps call-time HOME behavior. |
| _installation_version | cdad_packet.py:4914,4933,5560; install.sh:632 comment only | U1 retires the dead-chain helper/call. Keep installer behavior; U4a replaces only D9's obsolete comment. There is no installer function by this name. |
| _build_derived_payloads | cdad_packet.py only | U1 retires; the recorded AST evidence found zero read references. |
| _project_models | cdad_packet.py only | U1 retires. |
| checker --install-root | No test invocation found by the recorded version-check.*install-root search; install.sh guard_install_root/install_root_abs; tests' install-root-relative prose | U2 retires only the checker option (D3). Keep the installer's distinct root helpers and unrelated test prose; they are not that option. |
| .cdad-derived.json | 020-001 prepare/source/renderer/reviewfix/t5/runtime/private-path tests; 005_004_t3; 005_011_t3; 005_005_t4; 006_005_reviewfix; 006_005_u3b | Keep migration reader/safety (D7) and surviving provenance/integration assertions. U3 explicitly runs 006_005_reviewfix B-1 DENY_PROBES and 006_005_u3b's collision unchanged. U4a test-writer corrects only 006_005_u3b:14's stale module docstring; no behavioral weakening. U1/U2 replace only their declared obsolete premises under AUDIT. |
| source_version | 005_005_t4; 005_004_t3; 020_001_renderer; 005_011_t3; cdad_packet.py; cdad-version-check.py; references; install.sh installation manifest | U1/U2 retire project pin machinery and replace obsolete checker/status premises; keep migration readers. Keep renderer negative assertion (the record carries none). Keep 005_005_t4 surviving tests in U1 regressions. U4a replaces obsolete operative references. Keep installation manifest property (D9). |

For U2, use simulated installation roots and isolated HOME/XDG/explicit source fixtures, never the real HOME as an acceptance oracle. Preserve source precedence in effect and retain named contributing roots; shared implementation reuse is optional, semantic equality is mandatory. For U3, first record the frozen baseline digest, then assert PC-8's exact difference set and direction for product, temporary and private policies, explicitly including test_pc4_private_paths_policy_parity: only the existing 020-001 PC-7 exception, with no new 020-002 delta. Assert the explicit directory deny for all five installed agents, retain the block-shape oracle, and do not relax the matcher or rewrite fixtures to get green. Dependency evidence beyond identifier search is plan-review-002 §Intake command 3/§N1: the removal experiment made the agents-directory collision test and B-1 DENY_PROBES fail; the unpatched controls passed. That attributed focal experiment is not a complete-suite proof. The removal is withdrawn, and both test modules are explicit U3 controls; no new removal experiment or production patch is authorized.

All unit owners return modified paths, exact commands, outputs, commit, deviations and verification limits. Unexpected denials or missing required inputs stop that part; no scope detour. Inputs are the approved spec/plan, decisions, focal contract evidence and scoped files. Estimated context range is qualitative: bounded to these surfaces through multi-file reference inspection; actual token/time consumption is unmeasured and must not be presented as measured. Record material extra reads, retries and their causes at re-entry.

## 4. Integration, migration and closure

The use recipe remains spec §5. Its real-project evidence must show both the starting stale copies and the final permissions publication, with foreign/Claude Code preservation, actual request identity and code revision. A previous sibling test result or merely absent directory cannot satisfy it. Prepare must be the updated repository code, not an assumed newer installed copy. If using installed agents as its source would require deployment, stop and obtain a scoped lawful source arrangement; deployment is excluded. U5 expansion records the exact invocation from the accredited request rather than placing fabricated request flags in this plan. It also identifies the next ordinary approved prepare with unchanged render inputs for PC-13 idempotency: snapshot config and record bytes and mtimes around it, without bypassing packet guards. For both actual prepares record execution/request identity, accepted policy sha256, execution path_policy and accepted temporary_roots values and their separate digests using spec PC-13's serialization. The accepted execution snapshot supplies the roots; do not silently substitute the current policy file. Equality of both input digests is required before calling the observation an unchanged-input pass; changed execution identity alone is not a mismatch, and an actual input mismatch requires legitimate disposition. The executable 020-001 PC-10 test (spec §2 G) is fixture-level proof only, not this checkout observation.

The closer runs the existing suite inventory validation after test changes and records the selected installer/activation regressions and consistency results. Choose the ordinary supported suite-close invocation from scripts/cdad-suite.py help at that time; record command, full selection, revision/worktree, outputs, skips and limits. No routine full suite is attached to every GREEN. Feature/epic closure evidence follows spec §5; any split complete run must account for the entire collection without silently dropping nodes. A failed or unavailable required run is not green and does not become accepted merely because a correction allowance ended.

## 5. Coverage, bounded rounds and stopping

Coverage: U1 → PC-1/2; U2 → PC-3–6; U3 → verification-only PC-7–10 and regression portion of PC-12; U4a → operative PC-11 and documentary portion of PC-12; U4b → PC-11 declared supersession notes; U5 → PC-13. Every task has a named consumer: subsequent units and ultimately current prepare/status users and the epic closer. Source/guard preservation is checked where affected, not left to a final unscoped cleanup.

Maximum proposed for the feature and each listed unit: **3 rounds independently for draft, audit and result**, provisional until adopted, for the coupling/ownership/parity reasons in spec §6. Spec and plan share one draft allowance. Unit-specific justification: U1 couples dead-chain removal to ownership readers and preserved withdraw; U2 couples multiple winning sources, marker boundaries and status parsing; U3 must detect barrier loss without changing the frozen oracle; U4a couples ordered test changes with generated prose across runtimes; U4b must amend closed contracts without rewriting their authority; U5 risks user-file loss and false idempotency across two legitimate prepares. These are bounded correction risks, not authority to spend all rounds. Apply bounded-review-cycles.md from the ordinary records; redistribution, redispatch, changed digest and later U5 detail do not reset consumed rounds. At the ceiling the orchestrator adjudicates supported dismissal, optional accepted residue or block/replan; this draft grants no extension. Current unmet promises or missing verification cannot be classified as harmless residue. Any accepted optional residue keeps its originating unit/family/round and goes through the epic's existing accumulation rule, not a recursive cleanup chain.

Current dispatch is bounded draft correction round 4 of ceiling 4, authorized after exhaustion by plan-review-adjudication-001.md:94–128 and the validated packet, solely for N2. Rounds 1–3 remain consumed as recorded in that adjudication and plan-review-001.md through plan-review-003.md. Review 002 closed F1–F7; N1/O1/O2 were addressed in DRAFT-003. Required verification is structural validation and pytest --collect-only on the corrected U3 selection, listing all six parity tests; the independent closing mechanical check follows the adjudication. Structural validation alone does not close the round. Any further finding goes to orchestrator adjudication; this draft authorizes no extension.

Self-review: all PC-1–13 assigned; graph is U1 → U2 → U3 → U4a → U4b → U5 with no parallel conflicting writes; U3 produces verification evidence, not a phantom production change. Shared contracts use consistent names. The only planned uncertainty is U5's future lawful request/preconditions, with owner and resolution condition. Independent draft review must judge verification sufficiency and unit cost/boundaries before approval; this author's self-review is not that verdict.
