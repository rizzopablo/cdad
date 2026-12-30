## Role report: 020-001 U3c (implementer, green)

**Result:** Both pending promises are implemented and committed as `c90f6f64` (2 files, +54/−19). The two target tests now pass, and the four focal files stay green. The wider selection has no new failures. Some pre-existing failures remain, and they are listed below. The full suite was not run.

### Intake and packet validation
- The dispatch was validated manually, as Route C. The packet CLI is `skills/cdad-cycle/scripts/cdad_packet.py`, and the product root is `/home/<user>/<workspace>/projects/cdad/cdad`.
- I first ran `intake` with only the JSON block. It was rejected, because the Route C declaration lines were missing. Rerun with the locator and declaration lines included, it passed (`route: C`, the packet and execution IDs match).
- The received dispatch was fed through stdin from my transcription, not from a natively captured message. Treat this as manual validation, not automated validation of the received dispatch.
- `validate-request` rc=0, `validate-packet` rc=0. The canonical render is byte-identical to PACKET.md (8953 bytes). The identification metadata matches.

### Modified files
- `skills/cdad-cycle/scripts/cdad_packet.py`
  - `_opencode_agents_sources()` replaces the single-path resolver. It returns `CDAD_OPENCODE_AGENTS_DIR` alone when set and non-empty. Otherwise it returns `$XDG_CONFIG_HOME/opencode/agents` (only when the raw value is absolute and non-empty) followed by the HOME agents directory, deduplicated by `realpath`, XDG first.
  - `_load_union_sources()` merges the directories, keeping the first file for each name.
  - F1 and F7 messages now name the directories searched. The F6 env-only gate is unchanged.
- `skills/cdad-cycle/scripts/cdad_opencode_config.py`
  - F2: an owned entry with no render record is refused, naming `opencode-agents.json` as missing or as not listing the entry, plus a remedy. Bytes and mtimes are unchanged.
  - The remedy wording is mine. The spec and adjudication do not fix the text. It follows the existing F2 remedy pattern (remove the entry, then prepare again).

No test files were edited. The `docs/epics` and `docs/evidence` untracked directories were not staged.

### Exact commands and outputs
1. Focal files, baseline at HEAD: `python3 -m pytest tests/test_020_001_source.py tests/test_020_001_prepare.py tests/test_020_001_parity.py tests/test_020_001_renderer.py -q` → **2 failed, 28 passed** (the two target tests).
2. Focal files after the change: same command → **30 passed in 25.42s**.
3. Extended selection, `python3 -m pytest tests/test_020_001_*.py tests/test_packet_prepare.py tests/test_004_002_t7_private_paths.py tests/test_006_005_u2_opencode_module.py tests/test_005_009_t2_opencode_adapter.py -q`:
   - At HEAD `33439c9d`: 36 failed, 70 passed.
   - With the change: 34 failed, 72 passed.
   - Comparing the failure lists: the only difference is the two target tests (now passing). No new failures. The 34 remaining failures are identical to the HEAD set; their cause was not diagnosed by this role.
4. XDG/provenance modules, `python3 -m pytest tests/test_008_001_home_xdg_isolation.py tests/test_005_005_t3_provenance.py -q`:
   - With the change: 5 failed, 6 passed.
   - At HEAD~1 `33439c9d`: the same 5 fail (`TestPC2LazyOrigin` ×2, `test_005_005` PD-12/PD-13/PD-14). Not new, not diagnosed.

### Method note
To take the HEAD baseline, I checked out the two script files from HEAD and then reapplied the saved patch. The working tree was therefore changed for that period. The current tree was restored to the commit, and the diff is empty.

### Evidence files
Under `<tmp>/cdad-020-001-green-003/`: `my-change.patch`, `baseline-failures.txt`, `after-failures.txt`, `baseline-xdg-modules.txt`.

### Full suite
**Suite completa no realizada.** Run: the focal and extended selections above. Limits: the selection was chosen by name and by grep for the environment variables and paths the change touches. It is not exhaustive, and many other modules set `XDG_CONFIG_HOME` or `CDAD_OPENCODE_AGENTS_DIR`.

### Items for the orchestrator
- **Spec conflict:** `spec.md:119` (008-001 §4 row) still says "the global fallback stays HOME-based and never XDG". This contradicts the amended D11 paragraph at `spec.md:31`. The architect should fix line 119. I did not edit docs.
- **Possible fixture conflict, not verified:** the PC-2 tests in `test_008_001` expect HOME's agent bytes to be used. `conftest` seeds canonical copies under the XDG path too, so under the union the XDG copies can win. This is a failure at HEAD~1 as well, so I did not change it. It needs adjudication.
- **Pre-existing failures:** the 34 failures in the extended selection and the 5 in the XDG/provenance modules are unchanged by this commit. I have not verified their causes.
