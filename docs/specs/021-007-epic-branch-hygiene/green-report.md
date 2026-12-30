## Implementer GREEN report — 021-007-epic-branch-hygiene

**Intake (Route C):** validated with the named packet CLI before working; structural dispatch admitted (`route: "C"`, packet `021-007-epic-branch-hygiene-implementer-green-001`, execution `exec-021-007-epic-branch-hygiene-001`).

### Modified files (committed, 4 only)

| File | Change |
|---|---|
| `skills/cdad-epic/references/epic-discovery.md` | Step 1: on confirmed new-epic start, coordinator has its own epic branch created from the project's integration base before features; epic branch is the integration point; doesn't assume `main`; unknown base → stage 5 §5.6 user confirmation, never silent inference; queries/resumption create no branch; short pointer to the per-push hygiene owner (`stage-5-merge.md` §5.6). |
| `skills/cdad-cycle/references/stage-5-merge.md` | §5.5: feature of an epic targets the epic's own branch when it exists (otherwise current destination + §5.6 confirmation); standalone keeps current destination; epic branch reaches integration base at closure per convention. §5.6 Step 2: base confirmation respects that distinction for local integration and PR destination. New Step 4 "Push hygiene": single squash commit before each authorized push, publication base = updated remote tip of existing destination, or updated remote tip of integration base on first publication of a new destination; successive publications add only new delta; local commits preserved; published history never rewritten; full candidate tree sanitized (secrets, private data, local paths); unresolved finding blocks publication; not after push / not deferred to PR; format does not authorize push, convert local commits, or impose squash on local integration; menu/alternatives/safeguards intact. |
| `skills/cdad-epic/references/epic-closure.md` | Only a pointer: closure doesn't authorize a push; push-hygiene rule owned by `stage-5-merge.md` §5.6. |
| `README.md` | One new section "Epic branch and push hygiene for this repository": declares adoption of epic branch per epic + single squashed, sanitized commit per push, linking `epic-discovery.md`, `stage-5-merge.md` and `docs/publication-policy.md`. |

Tests, `docs/publication-policy.md`, `CDAD_metodologia.md`, installation and all other files untouched. `docs/.cdad-state.json` was already modified before this task and was left untouched/uncommitted.

### Exact commands and outputs

```text
python3 skills/cdad-cycle/scripts/cdad_packet.py intake --project-root .../cdad --received /tmp/opencode/received-021-007-green-a1.txt
→ {"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "021-007-epic-branch-hygiene-implementer-green-001", "execution_id": "exec-021-007-epic-branch-hygiene-001", "project_root": "<repo>", "methodology_dir": "docs"}

python3 -m pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py
→ 3 passed in 0.21s   (baseline before edits: 3 failed)

python3 -m pytest -q -p no:cacheprovider tests/test_005_006_t3_epic_features.py tests/test_005_005_t2_docs_policy.py tests/test_005_006_t4_readme.py tests/test_005_006_t1_start_procedure.py tests/test_014_001_suite_evidence_defaults.py tests/test_006_002_u2_neutral_skill.py tests/test_006_002_u3_runtime_references.py tests/test_006_004_u4_decisions_table.py tests/test_role_packet_consumers.py tests/test_005_006_t6_owner_reviewfix.py tests/test_006_002_reviewfix.py tests/test_021_006_minimal_contract.py::test_pc3_default_reaches_runtimes_shipped_guidance_and_repository
→ 65 passed in 17.01s

bash tests/validate-consistency.sh
→ Assert PASS: 182
→ Assert FAIL: 1
→ FAIL: F011: scripts/validate-subagents.sh (active profile) → FAIL — run it directly to see details
→ rc=1

git diff --check
→ (no output)

git commit -m "feat: implement epic branch and per-push hygiene (021-007)"
→ [main a7d619c9] feat: implement epic branch and per-push hygiene (021-007)
  4 files changed, 38 insertions(+), 1 deletion(-)
```

### Commit

`a7d619c9` — `feat: implement epic branch and per-push hygiene (021-007)`; contains exactly the four authorized files (38 insertions, 1 deletion).

### Risks / limits

- `validate-consistency.sh`'s single failure is **F011**, the documented pre-existing installed-vs-repository drift in HOME (agents and skills copies), recorded as pre-existing and unrelated in the approved audit and in the 006-004 test reference; fixing it would require an installation change, which is outside this unit's scope. All other 182 asserts pass, including the 7-checkbox stage-5 exit gate and §5.4 upkeep checks.
- The three RED tests check location/concepts; semantic quality of the wording remains for Stage 4 contextual review.
- **Suite completa no realizada** (feature inside epic 021): executed selection is the 3 focal tests + 65-test audit focused selection + `validate-consistency.sh` (182/183, only pre-existing F011 failing).
- No push, real branch, installation or epic closure was performed.