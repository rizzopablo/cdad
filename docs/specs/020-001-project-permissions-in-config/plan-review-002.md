**Verdict: BLOCKERS REMAIN.** One blocker is left, and closing it is a recorded owner decision plus some text, not a design change. All six blockers from round 1 are closed as asked. The remaining blocker is a side effect of the fix for finding 5, and it conflicts with a decision that is still in force (ADR-017). This was round 2 of 2, the last one, so it goes to the owner to decide. I don't authorise a third round, and this review doesn't approve anything.

# Plan review — 020-001 project-permissions-in-config (round 2 of 2, focused)

**What I reviewed**
- Plan version 2, sha256 `9122ea594a7e32efcedb23e899e5a331a0d7555718fa861e6f81d7d7931dc8aa`.
- Spec version 2, sha256 `c00b340af410c45767573a429cb1701a5319ea1dd9dd01905ef5705558393411`.
- `sha256sum` matched both against the contract. This verdict covers only these exact bytes; any edit changes them.

**How I checked the packet (route C, by hand)**
- The execution context is version 2, as route C requires.
- `validate-request` and `validate-packet` both returned 0.
- The packet rendered from the request is byte-identical to `PACKET.md`.
- The identification block I received matches the route C render; I compared them by eye.
- **Limit:** I did not run the automated `intake`, because I had no verbatim copy of the message I received.

## Round-1 blockers: each one checked against its "done when"

| # | Done when | Status | How I checked |
|---|---|---|---|
| 1 | The reset no longer widens `.env` reads; the runtime's leading rules are re-emitted; the test includes them and the `.env` paths | **Closed** | Spec §2 steps 1–2: the reset only covers paths the installed agent declares, then re-emits the runtime's `.env` rules. Both sides of the PC-4 test carry those rules, and the path set has the `.env` paths plus `src/x.env`. The installed test-writers' rules are all specific paths, so `src/x.env` stays "ask". |
| 2 | The delegation adapter checks the config entry or the installed agent, with a test without `.opencode/agents/` | **Closed** | Spec §2 (Delegation), PC-15, unit U6 (`plan.md:141-154`), which reworks `test_005_010_t2`/`t4` and `test_005_009_t2`. |
| 3 | The spec reflects D1–D16, closes O1–O3, gives D7 its own postcondition with the parity exception, includes D9 and D11 | **Closed** (wording nits in finding 4) | Open questions closed (`spec.md:3`). PC-7 is D7's own postcondition and is the only exception PC-4 allows. D9 is F7, D11 is F6. D16 shows up in the plan (`plan.md:206`), not the spec. |
| 4 | All 31 test files classified; `test_007_006` moved into 020-001 | **Closed** | `rg -l -e 'opencode/agents\|cdad-derived' tests` gives 31 files, exactly the set in `plan.md:212-244`. Totals: 19 rework + 1 retire + 1 for 020-002 + 10 unaffected = 31. `test_007_006` is in U5. The 11 non-rework files are U7 regressions. |
| 5 | The installed-agent source equals the runtime's; F6 is tested with an adopted root other than HOME | **Closed as written**, but the fix creates blocker 1 below | `spec.md:23-31`, F6, PC-8. |
| 6 | U4 depends on U3 | **Closed** | `plan.md:46` and the task block (`"depends_on": ["U3"]`). PC-9 is a combined check (D12). |

**Other items in the objective**
- **Findings 7 and 8 (optional): closed.** Old-record migration and the pruning guard are specified (`plan.md:28-37`, PC-13). The documents are clean: `85d6f077` appears 0 times, and there is no role preamble and no evidence section.
- **Finding 9 (optional): not closed.** See finding 2.
- **Plan task block: valid.** `_plan_tasks_from_contract` plus `_check_plan_tasks` returned `OK 7`.

## Findings, by severity

### 1. Required — F6 refuses every project activated the way ADR-017 says, and nothing records the conflict
**Verdict: BLOCKING · Bucket: m**

**Evidence**
- **ADR-017 is in force** (`docs/systemPatterns.md:26`). It says the operating install is an isolated, versioned root under `~/.cache` (`cdad-adopted-<rev>`) and "never the real HOME configuration" (ADR-017 §Decisión, lines 32-38).
- **The installed reference says the same thing** (`skills/cdad-cycle/references/runtime-adoption.md:18-24`):
  - `<adopted-root>` is an isolated root produced by `install.sh`;
  - OpenCode's agents reach the project as the `.opencode/agents/` copies that `prepare` publishes.
- **The new design removes that path and blocks the alternative:**
  - D4 retires the copies;
  - F6 (`spec.md:30`, `:60`) refuses whenever the registered adopted root's agents directory is not the runtime's global directory. A `~/.cache/cdad-adopted-*` root never is.
- Several `~/.cache/cdad-adopted-*` directories exist. The one I listed (`cdad-adopted-818f12a`) is empty, so I could not tell whether any project currently uses them.
- Neither `decisions.md` nor the spec mentions ADR-017. The amendment notes (`spec.md:104-111`) leave out ADR-017, the 003-006 runtime-adoption spec and `runtime-adoption.md`.

**What happens to users**
- Anyone who activates a project as the installed reference describes gets a refusal on every `prepare`. The CDAD cycle stops for that project.
- The only remedy is to activate against HOME, which ADR-017 forbids.
- It fails closed with a clear message, so no permissions widen. The harm is losing the documented activation mode without that loss being recorded anywhere.
- This is a side effect of the round-1 fix for finding 5. A closing re-review must check those.

**Done when** the owner records how 020-001 relates to ADR-017:
- either D11 amends or partly replaces ADR-017 for OpenCode agents (they now load from the runtime's global directory, and isolated-root activation keeps only `skills`);
- or a mechanism lets the runtime load the adopted root's agents.

In either case:
- the amendment notes list ADR-017 and `runtime-adoption.md`, whether in this feature or in 020-002's docs list;
- F6's message names the remedy.

### 2. Consider — D15's premise ("both copies of the renderer come from the same installed tree") does not hold in the documented usage
**Verdict: OPTIONAL · Bucket: m**

- Activation runs as `python3 scripts/cdad-activate.py` from the product checkout (`runtime-adoption.md:12`). It imports from `_SCRIPT_DIR.parent/skills/cdad-cycle/scripts` (`cdad-activate.py:25-26`), which is the checkout's tree.
- `install.sh` does not install `cdad-activate.py`, so `prepare` imports the module from the installed skill instead.
- The two copies can therefore be different versions. U4's check ("activation from a copied installed layout", `plan.md:20-22`, `:122`) tests a layout that does not occur.
- The impact is limited, because activation only passes `$schema` and `skills`. A checkout without the module fails closed.
- **Consider:** compare a module identity (sha or version) between the two copies, or state the real layout and test that instead.

### 3. Consider — F5 refuses only an installed catch-all *deny*; a catch-all *allow* or *ask* on an owned action is neither reset nor refused
**Verdict: OPTIONAL · Bucket: h**

**The gap**
- The reset "never emits a catch-all" (`spec.md:36`), and F5 covers only a catch-all deny (`spec.md:56`).
- If an installed agent carried a catch-all `read * allow` and no other read rules:
  - no reset rule fires, so the `.env` rules are not re-emitted;
  - `.env` would move from "ask" (today: the derivation drops installed read rules, `cdad_packet.py:5305-5318`) to "allow".
- A catch-all `read * ask` would turn today's "allow" on unmatched paths into "ask".

**Why it doesn't block**
- No realistic path today: none of the 11 installed agents has one. I read their frontmatter.
- The orchestrator's `* * allow` is a rule for every action, not an owned-action rule. Its result is the same today and in the new design.
- Under the calibration rule, it is a new variant without a realistic path.

**Why it is worth fixing**
- It is the same class of risk as round-1 finding 1.
- The frozen fixtures cannot detect an installed agent that adds one later.
- **Consider:** one phrase in F5 / D6: refuse on *any* catch-all, of any effect, for an owned action. Otherwise, record it in `deferred-hardening` with that reason.

### 4. Nit — stale wording in the documents
**Verdict: OPTIONAL · Bucket: h**

- `spec.md:3` says the one point that "needs explicit confirmation" is D6-a, but D6-a is already confirmed (`decisions.md:133-140`).
- The spec and `plan.md:3` cite D1–D15; D16 exists and the plan applies it.
- `plan.md:3` says "the spec above", but the spec is a separate file.
- D12 (`decisions.md:110`) says PC-10, while the spec numbers the cross-order check as PC-9.
- `spec.md:43` reads "`DERIVED_MAP_KEYS` order (read, edit)", but the constant is `("read", "grep", "glob", "edit")` (`cdad_packet.py:173`). The maps only contain read and edit, so the output is unaffected.

### 5. Consider — U4 rewrites activation but runs no existing activation regression test
**Verdict: OPTIONAL · Bucket: m**

- U4 changes how activation writes, detects conflicts and prunes (`plan.md:110-125`), but declares `"regressions": []`.
- `test_003_006_t2_activation.py` is not among U4's files. It covers activation's no-clobber, identity, dry-run and conflict-message cases, and asserts the registered sha of the whole file (`:296-304`).
- Activation serialises with `indent=2, sort_keys` (`cdad-activate.py:135-141`), so that assertion *may* still pass. If it breaks, the file is outside U4's write scope, and the breakage would only show at feature closure.
- **Consider:** add it to U4's files and regressions.

### 6. Consider — the environment variable can bypass F6
**Verdict: OPTIONAL · Bucket: m**

- `CDAD_OPENCODE_AGENTS_DIR` is trusted as "the operator's declaration" of the runtime's directory (`spec.md:29`), but OpenCode never reads it.
- An operator who hits F6 and sets it to the adopted root's agents would pass F6. F1 and D8 would then check a different set of agents than the runtime loads, which is the problem round-1 finding 5 described.
- **Consider:** have F6 also compare the variable, or document it as test-only.

## Abstentions
- **`*`/`**` over nested paths.** I did not measure whether config permissions match these the same way frontmatter permissions do. The plan bounds this with a contextual check (`plan.md:266`).
- **XDG vs HOME.** If `XDG_CONFIG_HOME` points elsewhere, the HOME fallback could differ from the runtime's directory without F6 noticing. The spec bounds this with a check against `opencode debug config` in U3. I did not measure it.
- **`test_005_004_t3_version_check_cc` after D4.** I did not run it, so I can't say whether it stays green once the manifest is retired.
- **Live merge order in the runtime.** I relied on the probe's statement that project rules are appended last (`probe-2026-11-21.md:13-16`) and did not re-measure it.
- **Whether any project is activated against an isolated root today.** Not established. This affects how many users finding 1 reaches, not whether it is real.

## Rounds
- **Round:** 2 of 2, the maximum, declared with a reason (`spec.md:96`).
- **Loop:** finding 1 would keep the correction loop open, but no rounds remain, so it goes to the owner.
- **Verification run:** the hash checks, the packet validation, the task-block validation, the 31-file set comparison and the readings listed below.
- **Still needed:** the owner's decision on finding 1.

## Verdict
**BLOCKERS REMAIN** (finding 1 only), on plan `9122ea59…` and spec `c00b340a…`.

This is not an approval and authorises no implementation.

## Evidence
- **Product files modified:** none. Two scratch files were written outside the repository and could be removed: `/tmp/x31` and `/dev/shm/a31.txt`. A write to `/tmp/r.md` was denied (the file belongs to another user), and I redid that comparison through a pipe.
- **Reads outside the declared scope** (repository only):
  - `~/.config/opencode/agents/cdad-*.md`, to see how far the reset reaches;
  - a listing of `~/.cache/cdad-adopted-*`.
- **Commands:**
  - `cdad_packet.py validate-request` and `validate-packet`: rc=0 both
  - `cmp <(render) PACKET.md`: `RENDER_EQ`
  - `render --route C`: matches the received block
  - `sha256sum plan.md spec.md`: both match
  - `python3 -I -c` running `_plan_tasks_from_contract` + `_check_plan_tasks`: `OK 7`
  - `rg -l -e 'opencode/agents|cdad-derived' tests`: 31 files; `diff` against the plan's table: `SAME_SET`
  - `grep -c 85d6f077` on plan and spec: 0 and 0
  - read-only `sed`, `grep` and `ls` over `cdad_packet.py`, `cdad-activate.py`, `install.sh`, `runtime-adoption.md`, ADR-017, `systemPatterns.md`, `test_003_006_t2_activation.py`, the probe evidence and `stage-4-review.md` § "Review calibration"
- **Commit:** none.
