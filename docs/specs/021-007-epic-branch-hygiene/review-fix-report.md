## Implementer review-fix report — 021-007-epic-branch-hygiene (round 2 of 2)

### Intake (Route C — manual validation)
- `validate-request` and `validate-packet` on the named packet/request/context: both **exit 0** (no output).
- `render --route C` produced the identification block byte-identical to the one received (compared by reading); contract sha256 recomputed `36b93962…4ca34`, matching `REQUEST.json`/`PACKET.md`.
- I did not run `intake`: no verbatim file of the received message exists and retyping is not allowed, so I do not claim automated received-dispatch validation.

### Modified files (3, same authorized surfaces; README not needed)
| File | Finding | Change |
|---|---|---|
| `skills/cdad-cycle/references/stage-5-merge.md` | O5 | "current destination" → "project's integration base" at lines 94, 95 and 126 (no other occurrences remain). |
| `skills/cdad-cycle/references/stage-5-merge.md` | O2 | Option 2 now reads `**Push + PR** (apply Step 4 first)`; the four menu choices are unchanged. |
| `skills/cdad-cycle/references/stage-5-merge.md` | O1 | New-destination bullet appends: "If the integration base is not on the remote, publish it first or confirm the base with the user." |
| `skills/cdad-epic/references/epic-closure.md` | O3 | Now: "Closure does not authorize a push. Before any owner-authorized push, the push-hygiene rule is owned by …" (dropped "Publishing the merged result is not part of closure"). |
| `skills/cdad-epic/references/epic-discovery.md` | O4 | "the coordinator has the epic's own **branch** created…"; "The per-push hygiene rule is owned by …" (placement instruction removed). |

Tests, `README.md`, `docs/.cdad-state.json` and all other files untouched. The state file was already modified before this task and remains uncommitted.

### Exact commands and outputs
```text
python3 -m pytest -q -p no:cacheprovider tests/test_021_007_epic_branch_hygiene.py
→ 3 passed in 0.25s

python3 -m pytest -q -p no:cacheprovider tests/test_005_006_t3_epic_features.py tests/test_005_005_t2_docs_policy.py tests/test_005_006_t4_readme.py tests/test_005_006_t1_start_procedure.py tests/test_014_001_suite_evidence_defaults.py tests/test_006_002_u2_neutral_skill.py tests/test_006_002_u3_runtime_references.py tests/test_006_004_u4_decisions_table.py tests/test_role_packet_consumers.py tests/test_005_006_t6_owner_reviewfix.py tests/test_006_002_reviewfix.py tests/test_021_006_minimal_contract.py::test_pc3_default_reaches_runtimes_shipped_guidance_and_repository
→ 65 passed in 15.31s

git diff --check
→ no output (rc=0)

bash tests/validate-consistency.sh
→ Assert PASS: 182 / Assert FAIL: 1 / FAIL: F011: scripts/validate-subagents.sh (active profile) / rc=1
   (same pre-existing installed-vs-repository drift as the GREEN baseline)

git add skills/cdad-cycle/references/stage-5-merge.md skills/cdad-epic/references/epic-closure.md skills/cdad-epic/references/epic-discovery.md
git commit -m "fix: refine epic branch and push hygiene wording (021-007)"
→ [main 3755d1ad] fix: refine epic branch and push hygiene wording (021-007)
  3 files changed, 8 insertions(+), 8 deletions(-)
```

### Commit
`3755d1ad0682953ec5c6370b6c97920635b1f9cd` — `fix: refine epic branch and push hygiene wording (021-007)`; contains only the three authorized files.

### Risks and limits
- Wording-only change; the three tests check concepts/location, so semantic adequacy is for the round-2 re-review.
- `validate-consistency.sh` keeps the single pre-existing F011 failure (installed copies differ); no reinstall performed (outside scope).
- **Suite completa no realizada** (feature inside epic 021): selection run is the 3 focal tests + 65-test audit selection + consistency script (182/183, only pre-existing F011).
- No push, install, branch creation or epic closure performed.