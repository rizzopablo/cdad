# Role report — U2 GREEN

## Resultado: `ecb0dab7`

U2 is implemented and committed. All 18 previously failing assertions pass. The change is confined to the two implementation scripts; no tests were edited.

**Intake and packet validity.** This is a manual route C check, not automated received-dispatch validation. I wrote the received dispatch to a file and ran `intake` on that transcribed copy. It passed. The basis is:
- `PACKET.md` is byte-identical to the canonical `render` output.
- The route C identification render matches the dispatch block.
- The spec sha256 matches the contract (`7344…ee68`).

**Modified files**
- `skills/cdad-cycle/scripts/cdad-version-check.py`: rewritten to compare the effective agents view, and to drop the project leg, `NO-PROJECT-AGENTS`, rc 4 and `--install-root`.
- `skills/cdad-cycle/scripts/cdad_packet.py`: status side only. `project` is removed from the legs and regex, the majority fallback and the `resolution` text are gone, and the status reads the checker's `missing:`/`empty:`/`conflict:` lines into `cause`.

**Commit:** `ecb0dab7 feat: check installation coherence against the effective agents view`. It is unpushed, and no remote branch contains it. It amends `16a9a484`, which I replaced after a review finding (below).

**Commands and results**

| Selection | Result |
|---|---|
| Focal, before the change: `test_020_002_version_check`, `test_005_004_t3_version_check_cc`, `test_005_011_t3_view_action`, `test_007_006_withdraw_and_republish` | 18 failed, 50 passed |
| Focal, after the change | 68 passed |
| Regression: `test_020_001_source`, `test_020_002_retirement`, `test_005_005_t4_integration` | 16 passed |
| Extra modules that touch the checker or status (`test_005_003_t2`, `test_010_004_t5_e2e`, `test_020_001_activation`, `test_005_004_t2_installer_claims`, `test_003_002_t4_integration`, `test_010_000_continuity_relative_root`, `test_006_003_u7_prune_obsolete`, `test_role_packets`, `test_install_ownership`, `test_opencode_read_map_and_steps`) | 66 passed, re-run on the final code |

Limits: the packet's full suite was not run, and I did not run `test_004_001_acceptance_matrix`, `test_004_001_t7_capacity`, `test_004_002_t6_landing`, `test_006_003_rf_review_fixes`, `test_006_003_rf2_review_fixes` or `test_install_review5_regressions`. A grep shows none of them invokes the checker or reads its `version` fields. Their `install-root` hits are installer helpers.

**Real checkout (read-only run).** The checker reports `UNKNOWN`, rc 3, with `CLI: (no version.txt found)`. This is the F2 rule working: a development checkout does not borrow a marker. `--install-root` now exits 2 with "unrecognized arguments". An invalid layout declaration gives `UNKNOWN`, rc 3, with the named error.

**Review fix.** `LayoutError` derives from `ValueError`. My first version resolved the registry path inside the `try`, so an invalid declaration would have been swallowed and the check would have fallen back to the global install. I moved the path outside the `try`, re-ran the tests, and amended the commit.

**Deviations and choices for the reviewer**
1. **Registry fallback without the resolver.** When `cdad_layout.py` is not beside the checker, the checker now reads the registry under the default `.cdad-execution`. Before, it treated the registry as undetectable. `test_cc_installation_root_prefers_activation_registry` needs this, and no test pins the old behaviour. The limit: a copy without the resolver would read the wrong registry for a project that declares another operational directory.
2. **Output wording.** The spec left these to the implementer: the agents leg prints distinct contributing markers joined by `, `, and conflicts are printed as `conflict: <agent> differs between <dir> and <dir>`.

**Other notes**
- The scope mistake: one placeholder file was created under `/home/<user>/tmp/` by a mistaken relative path. I removed it. That directory holds other pre-existing files, which I left alone.
- Scratch files are in `/home/<user>/<workspace>/tmp/cdad-020-002-intake/`: the dispatch copy, the canonical render and the status block.
- `docs/.cdad-state.json` was already modified before I started. I did not touch it or stage it.
- The installed copy under `~/.agents/skills/` is unchanged. Deploying the commit is a separate decision.
