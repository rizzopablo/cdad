The packet passed my manual route-C check, and I reviewed only the exact bytes it fixes. **This draft is not ready for approval: it has five blocking findings.** The most serious is that the design reverses OpenCode's "ask" rule for reading `.env` files, while the planned parity test cannot see that difference.

# Plan review — 020-001 project-permissions-in-config (round 1 of 2)

**What was reviewed**
- Plan: `docs/specs/020-001-project-permissions-in-config/plan.md`, version 1, sha256 `49149d38…bec83e`.
- Companion spec: `spec.md`, draft-001, sha256 `eb487472…e531`.
- I checked both hashes against the files with `sha256sum`.

**Packet intake (route C, by hand)**
- The identification block I received is byte-identical to `render --route C`.
- `validate-request` and `validate-packet` both returned 0.
- `render | cmp - PACKET.md` gave `SAME`.
- **Limit:** I did not run the automated `intake`, because I had no verbatim file or stdin copy of the message I received.

## Findings, by severity

### 1. Critical — the reset rule turns the runtime's "ask" on `.env` reads into "allow", and the parity test is built so it cannot notice
**Verdict: BLOCKING · Bucket: h**

**What happens today.** I ran `opencode debug agents` under v2.3.0 in the probe's `empty/` directory. Every CDAD agent starts with the same runtime rules, *before* its own:
- `* * allow`
- `read *.env ask`
- `read *.env.* ask`
- `read *.env.example allow`

None of today's derived `read` maps starts with `*` (`cdad_packet.py:5096-5099`, `:5129`, `:5139`, `:5142`). I confirmed this in the project's own `cdad-test-writer.md` copy. So today, reading `.env` resolves to **ask**.

**What D6 does.** It appends `read * allow` after the installed agent's rules. Since the last matching rule wins, `.env` now resolves to **allow**. That widens access to secrets. D6's reasoning ("the unmatched verdict is the runtime default, measured as allow") is wrong: what sits before the agent rules is a list of runtime rules, not one default.

**Why the test misses it.** The oracle compares `eval(fixture_rules + block)` with `eval(_rewrite_derived_agent(fixture))` (plan §3, around line 176):
- Neither side includes the runtime's leading rules.
- The path set in spec PC-4 has no `.env` path.
- So the test would pass while the real permissions diverge.

**Where the drafts disagree.** D6 makes the `read` reset unconditional. The spec only adds it "when the installed agent has rules for that action" (`spec.md:39`). Under D6's wording the widening reaches every role that gets an entry, including the implementer and the orchestrator.

**Correction needed:**
1. Add the measured runtime leading rules to both sides of the oracle, as a frozen fixture taken from `debug agents` output.
2. Add `.env`, `sub/.env`, `x.env.local` and `.env.example` to the path set.
3. Change the reset so verdicts stay the same. Two ways the owner could amend D6:
   - (a) after the reset, re-emit the runtime's leading rules for each owned action, read at render time or refused when they cannot be read (the alternative already considered for O1);
   - (b) reset only the resources the installed agent actually matches for owned actions, and prove that is enough.
4. This changes a decision in force, so it needs a recorded amendment.

**Done when:** the oracle includes the runtime rules and `.env` paths, and returns equal verdicts.

### 2. Critical — 020-001 breaks OpenCode delegation, and neither feature fixes it
**Verdict: BLOCKING · Bucket: h**

**The problem.** The OpenCode delegation adapter refuses to dispatch unless the agent copy exists:
- `cdad_delegate_opencode.py:446-465` requires `.opencode/agents/<agent>.md`.
- Otherwise it fails closed: "the derived agent … is not published".
- `test_005_010_t2_load_mode_invocation.py:160-180` pins that behaviour.

D4 retires those copies inside 020-001. After the first `prepare`, every external OpenCode delegation would be blocked.
- The adapter appears in none of the plan's units.
- It is not in the 020-002 list either (plan §5, `spec.md` §7).
- So the gap between the two features is not coherent.

**Correction needed:** add a unit, or a step in U3, that makes the adapter check what the config now declares:
- the owned entry in `opencode.jsonc`, or the installed agent being present;
- with its own failure case for a missing agent;
- and rework `test_005_010_t2` and `t4` to match.

**Done when:** a delegation test passes in a project that has no `.opencode/agents/`.

### 3. Required — the companion spec still contradicts the decisions D6–D9
**Verdict: BLOCKING · Bucket: h**

1. **The reset effect.** `spec.md:46` takes the effect from "the last installed `*` rule … else allow". D6 says to use `allow` and to *refuse* on an installed catch-all `deny`.
2. **Open questions already decided.** `spec.md:141-148` still lists O1–O3 as open, and `spec.md:3` says the draft "follows D1–D5".
3. **D7 has no promise of its own.** There is no postcondition or test for the `edit` deny on `.opencode/opencode.jsonc`. Worse, PC-4 says "all verdicts equal", which D7 breaks on purpose: the implementer's edit of that path changes from allow to deny. The spec must declare that exception and test it.
4. **D9 is missing.** It appears only in the plan (§4).

Approving the spec as it stands would fix a contract that contradicts the decisions.

**Correction needed:** revise the spec to D1–D9 and close O1–O3. Then PC-4 states the D7 exception, and PC-7 covers F5 for a catch-all deny and for D9.

### 4. Required — the plan misses most of the tests the change will break
**Verdict: BLOCKING · Bucket: h**

**How big the gap is.** 31 test files mention `.opencode/agents` or the manifest. U6 reworks 13. Not covered anywhere, yet they assume published `.md` copies:
- `test_005_008_t1_nested_tests`, `t2_language_commands`, `t3_acceptance`
- `test_005_010_t2_load_mode_invocation`, `t4_integration`
- `test_006_005_reviewfix` (discovery listed it; the spec dropped it)
- `test_006_005_u6fix7_write_lever`

**The republish test is in the wrong feature.**
- U5 makes `republish-agents` stop writing `.md` files.
- Yet `test_007_006_withdraw_and_republish.py` (14 references to the manifest and directory) is assigned to 020-002 (`spec.md:107`).
- U5 also lists that same file as a regression that must pass (plan line 147).

A plan whose own regression gate is bound to fail is an unverifiable step. The complete suite at feature closure would come out red.

**Correction needed:**
- Rebuild the U6 list with a check over all 31 files, marking each as rework, unaffected, or 020-002 with a reason.
- Move `test_007_006_*` into 020-001, because U5 changes its behaviour.

### 5. Required — the "missing agent" check (F1) can look at a different agent set than OpenCode loads
**Verdict: BLOCKING · Bucket: m**

**Where the renderer looks.** `_derived_source_dir` (`cdad_packet.py:4881-4894`) takes the installed agents from three places, in order:
- the environment variable;
- the adopted root registered in `activation.json`;
- HOME.

**Where OpenCode looks.** Activation only puts `skills` into the project config (`cdad-activate.py:130-141`), not agents. So OpenCode resolves the agent from its own global config directory.

**Why it matters.**
- Today this is harmless, because the `.md` copy is in the project.
- With D4, whenever the registered adopted root is not HOME:
  - F1, D6 and D8 run against a different set of installed agents than the runtime uses;
  - a missing global agent would become the allow-all primary agent the probe found.

**Correction needed:**
- The spec must state where the renderer reads installed ids and rules, and that source must equal the one the runtime loads.
- Otherwise `prepare` must refuse when the registered source differs from the runtime's directory.
- Add a test with an adopted root that is not HOME.

### 6. Required — U4 is declared parallel to U3 but needs U3's result
**Verdict: BLOCKING · Bucket: h**

U4's PC-10 check is "activation then prepare and prepare then activation both succeed" (plan lines 126 and 130). That only means something once `prepare` writes `agents` into the config, which is U3. If U4 runs before U3, PC-10 passes against the old `prepare` and proves nothing.

**Correction needed:** either make U4 depend on U3, or move PC-10 to a combined check after U3 and U4. U4 would keep only the activation-against-module cases.

### 7. Optional — P2 leaves migration of existing activation records unspecified
**Verdict: OPTIONAL · Bucket: m**

Plan §1 P2 (lines 49-53) switches the recorded hash to the managed-keys projection. Two cases are not covered:
- **Existing records hold the hash of the whole file.** It is not defined how the first activation after the change reads them.
- **Pruning compares the whole file.** `prune_candidates` (`:278-301`) compares `sha256_file(dest)` with the record. Today that never deletes a file carrying an `agents` block, but only by accident.

**Correction needed:** state how old records are read, and that pruning never removes a file that carries owned entries.

### 8. Optional — the reviewed objects still contain the earlier role reports
**Verdict: OPTIONAL · Bucket: h**

- `plan.md:1-16` and `:241-252`, and `spec.md:1-12` and `:150-159`, are role-report preamble and evidence, not contract text.
- Both cite a sha `85d6f077…f1236` that belongs to another object.
- The plan itself admits this (lines 6-8).

Stripping them changes the hash. So the approval must bind the clean bytes, and a focused re-review must cover them.

### 9. Optional — two copies of the "single" renderer can drift
**Verdict: OPTIONAL · Bucket: l**

- Activation imports the module from `<adopted_root>/skills/cdad-cycle/scripts`.
- `prepare` imports it from the installed skill (P1).
- D1's single function exists as two copies that can differ in version.
- The risk is limited, because activation only passes `$schema` and `skills` through.

**Consider:** recording or comparing the module identity, or documenting that the two are installed together.

### 10. FYI — bounded rounds
- One allowance of 2, with a concrete reason. This review is round 1.
- The correction for findings 1–6 is round 2, which is the last.
- If blockers remain after it, they go to the owner for a decision; another round is not available.

## Answers to the objective's questions

| Question | Answer |
|---|---|
| Is each unit enough to deliver every postcondition? | No. Findings 2, 4 and 6. |
| Does the parity oracle prove parity of the effective rules? | No. It leaves out the runtime's leading rules and has no secret-file paths (finding 1). |
| Are P1 and P2 sound, and do they fail closed? | Mostly. Minor gaps (findings 7 and 9). |
| Are D4, D6, D7 and D9 correctly specified? | D6 has a wrong premise (finding 1). D7 and D9 are missing from the spec (finding 3). D4 breaks the adapter (finding 2). |
| Is the gap between 020-001 and 020-002 coherent? | No. Findings 2 and 4. |
| Are the bounded rounds justified? | Yes (finding 10). |
| Is any correction from the prior round still open? | No. The plan-tasks structural defect is closed: the packet was published. |

## Abstentions
- **Wildcards over nested paths.** I did not measure whether `*` and `**` behave the same for config-declared and frontmatter permissions. Finding 1 holds at least for a `.env` at the project root.
- **The version check without a manifest.** `cdad-version-check.py:189-200` returns `(None, None)` when the manifest is missing. I did not run it, so I do not judge what it reports.
- **Runtimes other than OpenCode v2.3.0.** Not evaluated.
- **D7's protection.** Not judged: `.opencode/opencode.json` or a root-level `opencode.json` could also declare agents. That gap exists today too.

## Verdict
The draft **cannot** move to approval as it is. It can, once these are done:
1. Findings 1–6 are closed with their stated conditions.
2. D6 is amended, with the owner's decision recorded.
3. The spec is revised to D1–D9.
4. The objects are cleaned and re-reviewed in round 2.

This review is not an approval and authorizes no implementation.

## Evidence
- **Files modified:** none. One attempt to write `/tmp/r.md` was denied, and I redid that comparison through a pipe.
- **Commands:**
  - `cdad_packet.py validate-request` / `validate-packet` (rc=0 both)
  - `render | cmp - PACKET.md` → `SAME`
  - `render --route C` → identical to the received block
  - `sha256sum plan.md spec.md` → both hashes match the contract
  - `opencode debug agents`, run in `~/clawd/tmp/cdad-probe-b-20261121/empty`, which showed the runtime's leading `read *.env ask` rules
  - read-only `sed`, `grep` and `git check-ignore` over `cdad_packet.py`, `cdad-activate.py`, `cdad_delegate_opencode.py`, `cdad-version-check.py`, `tests/` and `.opencode/agents/`
- **Commit:** none.
