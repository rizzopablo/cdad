Mapping is done. Here is the discovery report.

# Discovery report: 020-001 project permissions in config

## Intake
- Route C was validated by hand. The identification block in the dispatch matches byte for byte the output of `render --route C`, the stored `PACKET.md` matches the full render (`cmp` says `PACKET_MATCH`), and the contract's sha256 matches.
- **Limit:** I did not run automated `intake`, because I had no file or stdin with the exact message I received.

**Evidence**
- **Files modified:** none. My only write was a failed attempt to put a render in `/tmp/r.md` (permission denied).
- **Commands:**
  - `cdad_packet.py render [--route C]`
  - `cmp`
  - `sha256sum`
  - `rg`, `sed`, `awk` reads
- **Commit:** none.

## Where things are today
| Area | Location | What it does |
|---|---|---|
| Constants | `skills/cdad-cycle/scripts/cdad_packet.py:158-182` | Agent source variable, `.opencode/agents` path, manifest name, the actions the derivation owns (`read/grep/glob/edit`) and the retired one (`write`) |
| Where installed agents come from | `cdad_packet.py:4870-4894` | Order: environment variable, then activation registry, then `~/.config/opencode/agents` |
| Role classification | `cdad_packet.py:4833` | File name → role, in four classes: reader (architect, reviewer, scribe), test-writer, implementer, orchestrator. Covers all eleven agents (base and `-odoo`) |
| **Rules from the policy** | `cdad_packet.py:5047-5149` (`_derived_maps`) | Rules per role, last match wins. Private-path denies come last, the policy file and locator are protected, and no grep/glob rules are emitted (they would have no effect, W-2) |
| Rewriting the agent file | `cdad_packet.py:5288-5392` | **Replaces** the installed agent's read/grep/glob/edit rules and drops its `write` rules |
| Model and version pins (to retire) | `cdad_packet.py:5395-5475` (`_project_models`, hand-edit detection), `:5547-5556` (`source_version` in the manifest) | |
| Callers | `cdad_packet.py:6691` (`_publish_generation`, inside the prepare transaction), `:8369` (`republish_agents`) | |
| Agent id for a packet | `cdad_packet.py:6880` (`_packet_agent`) | `cdad-<role>[-<stack>]` |
| Activation | `scripts/cdad-activate.py:38,130-147` | Writes **the whole** `.opencode/opencode.jsonc` (only `$schema` + `skills`) and records its sha256 in the registry. `detect_conflict` (`:245-276`) refuses if the file differs from the planned content and from the recorded hash. It also copies `.claude/agents/*.md` into the project (`:150-170`; retiring that belongs to 020-002) |
| Version check | `skills/cdad-cycle/scripts/cdad-version-check.py:8-10,189` | Its project leg reads `source_version` (020-002 removes it) |

**Installed agents measured** (`~/.config/opencode/agents`):
- **test-writer:** denies reads on `src/**` and `lib/**`, then re-allows test files there. It also carries the inert grep rules on `src/**` and `lib/**` and its own `model:`.
- **architect:** edit `*` deny.
- **implementer:** edit `*` allow, then its test denies.
- **orchestrator:** `* * allow`.

## Findings that shape the design

**1. Appending is not the same as today's derivation — this is the main risk.**
- Today the installed read/edit rules are **replaced**. In the new design they **stay**, and the project rules are added after them.
- Example: the installed test-writer's `read src/** deny` would survive in any project whose policy does not re-allow `src/`. Today's derived agent does not carry that deny.
- Proposed fix: for each action the derivation owns, the rendered block starts with a catch-all reset (`read * allow`, `edit * allow`) and then the current role rules.
  - With last-match-wins, every installed rule for that action is shadowed.
  - The rules for other actions (shell, `*`) stay where they are, exactly as today.
- **VERIFY:** that the OpenCode wildcard `*` matches nested paths in config permissions the same way it does in agent frontmatter.

**2. `write`.**
- Today the installed `write` rules are dropped.
- With appending, any `write: ask` left in an installed agent would survive. Our `edit` rules come last, so they would probably still decide the outcome (OpenCode evaluates edit and write together, per `:5353-5359`).
- **VERIFY:** this needs one effective-rules test with a `write` rule in the installed agent.

**3. Reader roles with no private paths.**
- `_derived_maps` returns `{}` for them, so the block would be empty.
- Decision: render no entry for that id (simple), or render an explicit empty one.

**4. Collision with activation.**
- If the renderer adds `agents` to `opencode.jsonc`, the sha that activation recorded no longer matches. The next activation run would fail with "destino en conflicto", and today it would overwrite the whole file if it were allowed to.
- The owner must pick one of three options (Q1 below).

**5. Failing closed.**
- `_packet_agent` and the list of installed `cdad-*.md` files already give the ids to check.
- The renderer must refuse, writing nothing, if any id it would declare is not in the installation. The probe showed that an unknown id silently becomes an empty primary agent that allows everything.
- **VERIFY:** where the renderer gets the list of installed ids. File presence in the agents directory is cheap; `opencode debug agents` is authoritative but needs the runtime binary.

**6. JSONC format.**
- Activation writes plain JSON (`json.dumps`), not JSONC. A file the owner edited by hand may contain comments.
- Recommendation: parse strict JSON only, and refuse (fail closed, write nothing) on comments or anything that does not parse. No JSONC round-tripper, so nothing gets clobbered silently.

## Proposed contract (draft, not approved)

**Promise A — the project carries only permission rules.**
1. After `prepare` in a project with a policy, `.opencode/opencode.jsonc` contains `agents.<id>.permissions` for each CDAD role that has rules, and nothing else under those entries (no `model`, `mode`, `prompt` or version).
   - Method: executable (parse the JSON).
2. No `.opencode/agents/cdad-*.md` file and no manifest is written by this path.
   - Method: executable.

**Promise B — the same effective verdicts as today (epic invariant).**

3. For each of the eleven roles, the rules are computed as installed rules + rendered block, then evaluated with last-match-wins over a fixed set of paths. The set covers implementation, tests, co-located tests, policy file, locator, private paths, temporary roots, a test file inside an implementation root, and `src/**`. The results must equal the verdicts of today's `_rewrite_derived_agent` output.
   - Method: combined. An executable test against a local evaluator of the rules, plus one real denied-path check under OpenCode v2.3.0 where practical.
   - Limit: the local evaluator imitates OpenCode's matcher (VERIFY).
4. The case of an installed `write` rule is included in 3.

**Promise C — fail closed.**

5. If an id to be declared is missing from the installation, prepare stops with an error naming the id, and `opencode.jsonc` stays unchanged byte for byte.
   - Method: executable.

**Promise D — idempotent, and foreign content is kept.**

6. Rendering twice gives the same bytes, and the second run does not rewrite the file (mtime unchanged).
7. Keys outside the owned block (`skills`, `$schema`, foreign `agents.<other>`, other top-level keys) are kept exactly. Content that cannot be parsed, or an owned id whose permissions were edited by hand, makes the renderer refuse without writing (see Q2).
8. Activation and rendering in either order both succeed, according to the option chosen in Q1.
   - Method for 6–8: executable.

**Deferred hardening**
- Full JSONC (comments) support, with the reason given in finding 6.
- Checking the merge order on runtimes other than OpenCode v2.3.0.

**Correction rounds** (provisional; the orchestrator applies them and the approver adopts them):
- **Draft: 2.** The design is narrow, but parity and ownership of the shared config file are coupled.
- **Audit: 2.**
- **Results: 3.** Parity bugs are subtle and their consequence is a permission leak.

## Contracts and tests affected
- **Specs:** 007-006 (republish), lite-derived-agent-model-overlay, 006-005 U3b (temporary permissions), 009-002 (V2 shape), 004-002 T5/T6.
- **Tests to rework or retire:**
  - `test_packet_prepare.py`
  - `test_006_005_u3b_derived_temporary_permission.py`
  - `test_006_005_reviewfix.py`
  - `test_004_002_t5_runtime.py`, `test_004_002_t5_reviewfix.py`, `test_004_002_t6_landing.py`
  - `test_005_009_t2_opencode_adapter.py`
  - `test_005_005_t3_provenance.py`, `test_005_005_t4_integration.py`
  - `test_005_011_t3_view_action.py`
  - These four belong mainly to 020-002: `test_007_006_withdraw_and_republish.py`, `test_lite_derived_model_overlay.py`, `test_005_004_t3_version_check_cc.py`, and part of the provenance tests.
- **Keep:** `_derived_maps` as the single source of rules. The rendered block reuses it unchanged.

## Migration and risks
- During 020-001 the old `.opencode/agents/` folder still exists. If it stays alongside the new block, the runtime loads both (**VERIFY** which one wins). Either 020-001 stops writing the old folder and leaves deleting it to 020-002, or the two features ship together.
- The parity proof depends on the installed agents as they are today. A new installation version means re-checking parity, so the test must use its own fixed installed agents, not the ones in HOME.
- `opencode debug agents` is version-sensitive (v2.3.0).

## Open questions for the owner
1. **Who owns `opencode.jsonc`.**
   - (a) Activation becomes the single writer and also renders `agents`. This breaks the rule that 020-001 is the single writer, unless activation calls the same renderer.
   - (b) The renderer merges the `agents` keys it owns, and activation learns to tolerate or merge them.
   - (c) Agents go into a separate file. **VERIFY:** whether OpenCode loads a second project config file.
   - **My recommendation is (b):** one renderer function, which activation calls too. It is the general option: one writer, with the merge owned in one place.
2. **When an owned agent's permissions were edited by hand:** overwrite them, or refuse? I recommend refusing, consistent with today's rule against hand edits.
3. **Reader roles with no rules:** leave them out, or declare an explicit empty entry?
