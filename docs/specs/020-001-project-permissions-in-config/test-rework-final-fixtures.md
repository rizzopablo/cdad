# test-writer report — POST-AUDIT, U7c of 020-001

**Packet:** `020-001-project-permissions-in-config-test-writer-post-audit-011`
**Route:** C (explicit file backup). The identification matches the validated `REQUEST.json` and `PACKET.md`; `validate-packet` accepted the request+packet against the canonical render (no output, exit 0). No inline packet was present, so route A/B intake is not applicable.

**Result:** the four named files are green, separately executed. Commit `3eadfcac` contains only the four test files; no verdict was weakened and no implementation code was read.

## What changed (tests only)

1. **`tests/test_006_005_u2_opencode_module.py`** (19 tests)
   - `setUp` seeds both global agents roots of the fixture's own environment — `$XDG_CONFIG_HOME/opencode/agents` and `$HOME/.config/opencode/agents` — with byte copies of the frozen `tests/fixtures/installed-agents/cdad-*.md` (never `agents/`).
   - `new_project` and `rewrite_request_and_packet` run `prepare`/`render` under that same fixture HOME/XDG (`packet_cli`), so the default D11 resolution is the surface exercised.
   - PD-14 "unpublished variant": asserts the owned `agents.cdad-test-writer-odoo` entry exists in `.opencode/opencode.jsonc` (with its permissions block), **then removes the config entry and the installed variant from both roots**, asserts both are gone, and only then dispatches. The refusal is attributed to the unpublished variant for the right reason: `blocked`, agent named, zero client invocations, no receipt.
   - The three PD-23 tests now dispatch (reviewer/architect/scribe have no config entry; the installed file is their acceptance route under D10) and keep their kind/materialization oracles unchanged.

2. **`tests/test_006_005_u6fix5_write_ahead.py`** (11 tests)
   - `seed_agents` seeds the same two global roots from the frozen fixture; `CDAD_OPENCODE_AGENTS_DIR` was removed from `prepare_env`, so the default resolution is exercised instead of a declared source.
   - `new_project` replaces the retired `.opencode/agents/cdad-test-writer.md` precondition with: the config entry `agents.cdad-test-writer` carrying permissions, plus the render record `.cdad-execution/opencode-agents.json` (`schema: 1`, entry present). All write-ahead oracles are untouched.

3. **`tests/test_010_002_documentary_role_integration.py`** (29 tests)
   - Added `install_fixture_agent(agent_id, role)`: copies the canonical frozen agent byte-for-byte under the suffixed name (e.g. `cdad-scribe.md` → `cdad-scribe-brofo-4lyx.md`) into the isolated global view.
   - `AgentBindingCase.publish` and `replace` install the agent derived from the project's current `stack` before `prepare`, keeping every derivation assertion. This also repairs `TestAgentBindingWriteAheadFinalization` (it inherits the U6fix5 fixture).

4. **`tests/test_010_002_documentary_role_properties.py`** (7 tests)
   - `_publish` installs the canonical derived agent (generic or `cdad-<role>-<stack>`) in the isolated global view before each publication; the 100 generated publications and the contextual bases keep their assertions.

## Evidence — each file run separately

```
$ python3 -m pytest tests/test_006_005_u2_opencode_module.py -q
...................                                                      [100%]
19 passed in 35.10s

$ python3 -m pytest tests/test_006_005_u6fix5_write_ahead.py -q
...........                                                              [100%]
11 passed in 33.78s

$ python3 -m pytest tests/test_010_002_documentary_role_integration.py -q
.............................                                            [100%]
29 passed in 47.84s

$ python3 -m pytest tests/test_010_002_documentary_role_properties.py -q
.......                                                                  [100%]
7 passed in 216.36s (0:03:36)
```

Baseline before the change (same commands): U2 4 failed/15 passed; U6fix5 11 failed (all in `setUp`); integration 1 failed/28 passed; properties 5 failed/2 passed. Every baseline failure had the same cause: the fixtures' own empty HOME/XDG after D10.

## Untouched tests — proportional regression

```
$ python3 -m pytest tests/test_007_004_termination_not_success.py -q
.....................................................................    [100%]
69 passed in 102.47s

$ python3 -m pytest tests/test_019_002_discovery_delivery.py -q
....                                                                     [100%]
4 passed in 9.74s
```

The full suite was not run (post-audit rule).

## Commit

```
3eadfcac test(020-001): seed the installed agents view in the U7c fixtures
 tests/test_006_005_u2_opencode_module.py           | 123 ++++++++++++++++++---
 tests/test_006_005_u6fix5_write_ahead.py           |  90 +++++++++++----
 tests/test_010_002_documentary_role_integration.py |  62 +++++++++++++++++-
 tests/test_010_002_documentary_role_properties.py  |  22 +++-
 4 files changed, 254 insertions(+), 43 deletions(-)
```

`git diff --name-only HEAD~1 HEAD` lists exactly the four test files.

## Limits and declarations

- **No implementation code was read.** The oracle derives from the approved spec, the adjudication and the public CLI behavior; `prepare`/`render`/dispatch were probed black-box on disposable projects.
- **One expected-message adjustment, declared:** PD-14's attribution regex now also accepts `not available`, the D10 adapter's contracted vocabulary. The verdict remains `blocked` + agent named + attribution to the missing publication; a static role mismatch is still rejected by the same assertion.
- Properties generation runs 100 publications in ~3.6 min; the fixed seed and budget are unchanged.

**Orchestrator verification (supervision):** the four files → **66 passed in 382.39s**.
