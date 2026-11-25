# U1 GREEN — role report

U1 (PC-1/PC-2) is implemented and committed as `d0afa5fd`. The RED test now passes and the regressions are green. Two follow-ups are outside this unit and are still open (see below).

**Intake (route C)**
- `intake --project-root … --received …` returned rc=0 with `route: C`, `packet_id` and `execution_id` matching the identification block.
- `validate-request` and `validate-packet` both returned rc=0.
- Caveat: I had no file of the dispatch, so I wrote the identification block verbatim from the prompt into `~/clawd/tmp/cdad-intake-020-002/received.md` and passed that file to `intake`. The text is my copy, so the origin of the capture is not independently verified.

**Baseline before editing**
- The 7 required files: 1 failed (`test_020_002_retirement.py`, the RED test), 86 passed.

**Change** (`skills/cdad-cycle/scripts/cdad_packet.py` only, 483 deletions, 0 insertions)
- Removed the `republish-agents` parser block, its dispatch branch, and `republish_agents` with its only helper `_same_bytes`.
- Removed the dead chain, each with zero remaining references (AST and grep checked before deletion): `_build_derived_payloads`, `_derived_source_dir`, `_registered_agents_dir`, `_installation_root`, `_installation_version`, `_describe_installation`, `_previous_derived_source`, `_warn_origin_contradiction`, `_rewrite_derived_agent`, `_derived_permission_rules`, `_v2_permission_lines`, `_yaml_scalar`, `_frontmatter_model`, `_set_frontmatter_model`, `_project_models`, `_retired_derived_names`.
- Removed constants used only by those: `INSTALL_VERSION_MARKER`, `V2_PERMISSIONS_KEY`, `_YAML_PLAIN_SCALAR_RE`.
- Kept untouched: `_derived_maps` (the `.opencode/agents/**` deny stays in the maps and in `_opencode_block`), `_derived_role`, `_opencode_agents_sources`, `_opencode_retirement`, `_load_union_sources`, `_load_derived_sources`, `_activation_registry`, `_default_derived_source`, `withdraw_transition`, `cleanup_stale_transactions`, and the frontmatter/permission parsers. `_build_opencode_plan`, which `prepare` reaches via `_publish_generation`, is unchanged.
- The `cleanup_stale_transactions` call removed from the diff sits inside `republish_agents`, not in `prepare`.

**Verification**
- `pytest tests/test_020_002_retirement.py tests/test_007_006_withdraw_and_republish.py tests/test_008_001_home_xdg_isolation.py tests/test_020_001_prepare.py tests/test_020_001_source.py tests/test_020_001_renderer.py tests/test_005_005_t4_integration.py`: **87 passed**, rc=0 (baseline 1 failed, 86 passed).
- Extra proportional regression, because the module is shared: `test_020_001_activation`, `test_006_005_u3b_derived_temporary_permission`, `test_006_005_u6fix6_model_parity`, `test_006_005_u2_opencode_module`, `test_010_000_continuity_relative_root`, `test_packet_prepare`, `test_019_004_layout`: **61 passed**, rc=0.
- `ruff check --select F`: no new findings (one pre-existing F841 at L937 is unchanged).
- `git diff --check`: clean.
- `python3 scripts/cdad_packet.py republish-agents --project-root /tmp` → rc=2, `invalid choice`. `--help` no longer lists the verb.
- Suite completa no realizada: this unit runs focal plus proportional regression only (113 test files import `cdad_packet`; I ran 14 of them).

**Left open, outside U1 scope (not changed)**
1. `_version_verdict` (~L9423–9435) still tells users to run `republish-agents --project-root ROOT` when the only divergent leg is `project`. That command now fails with `invalid choice`. Spec PC-6 assigns this to U2, so I did not touch it. Until U2 lands, that remediation points at a nonexistent verb.
2. Operative references still prescribe republishing: `skills/cdad-cycle/references/orientation.md:157`, `project-execution.md:321–335`, `sources/roles/orchestrator.md:271–281`, and the generated `agents/`. These are U4a (PC-11), and generated files must be regenerated with `make agents`, not edited by hand.
3. `install.sh:632` has a comment naming `_installation_version`. It is comment-only and sits in U4a.
4. `tests/test_008_001_home_xdg_isolation.py:17` mentions `_derived_source_dir` in a docstring only. The code no longer references it, and the test passes.
5. `docs/.cdad-state.json` was already modified before I started. I did not stage or touch it.
