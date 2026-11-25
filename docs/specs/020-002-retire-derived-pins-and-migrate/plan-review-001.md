# plan-review — 020-002 retire-derived-pins-and-migrate, DRAFT-001

**What was reviewed:** the spec and plan below, at these exact bytes. This is a review, not an approval.
- `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, sha256 `de7b1083511fdd1de500bd4ad76a39929ce7c8d945356eaa4d5851f12c98af47`
- `docs/specs/020-002-retire-derived-pins-and-migrate/plan.md`, sha256 `668109b69c97af9723034c14c99063edf9db9c62a8f9f29503ee85148c8b51dd`

**Round:** this is round 1 of the draft allowance that spec and plan share. The proposed ceiling is 3 per family. It is provisional and has a stated reason (spec.md:92, plan.md:120).

## Verdict

**Three blocking findings.** All three come from the same cause. The list of changes in spec §3 leaves out tests that pass today and that the plan's own changes will break. The plan also names no role or disposition for them. The permission change (D8) is exactly right in substance, but it is only declared for two of the three policies the parity oracle checks. I found nothing smuggled out of scope and no weakened 020-001 invariant.

## Intake and evidence

**Intake:** route C, checked by hand. No verbatim capture of the received message existed, so I did not run `intake` on a retyped copy.
- `validate-request` and `validate-packet` both returned rc=0.
- `render` matched `PACKET.md` byte for byte (`cmp`).
- `render --route C` matched the identification block I received.
- The execution context is v2.
- Both contract digests match the files on disk (`sha256sum`).

**Repository state:** HEAD is `f072bec0`, not `a420e82`. The only commit between them is the docs commit that materialized these drafts, so the discovery's line locators still hold.

**Commands I ran** (all read-only):
1. **Measured the D8 change.** I used the parity test helpers in memory on the frozen baseline, for each policy (`product`, `temporary`, `private`), across 11 roles × 6 actions × the fixed path set. I compared the frozen copies with and without the `edit .opencode/agents/** deny` rule.
   - **Result:** five agents carry the rule (test-writer, test-writer-odoo, implementer, implementer-odoo, orchestrator).
   - **Result:** in all three policies the change is exactly 6 differences: implementer, implementer-odoo and orchestrator × edit/write on `.opencode/agents/cdad-test-writer.md`, going from deny to allow. Test-writer's verdicts do not change.
2. `pytest tests/test_005_003_t2_examples_execute.py::test_pd4_… tests/test_008_001_home_xdg_isolation.py::TestPC2LazyOrigin` → **3 passed** today.
3. Searched `tests/` for the identifiers this feature retires. Searched `Makefile`, `scripts/` and `install.sh` for callers of `republish-agents` and of the checker's `--install-root`: **none found**.

**Modified files:** none. **Commit:** none. **Complete suite:** not run (draft review).

## Findings

### F1 — The permission change is not declared for the private-paths policy
**Required.** Verdict: BLOCKING · Bucket: h

- **Where:** spec.md:34 (PC-8) says the declared difference holds "for both product and temporary policies".
- **Why it matters:**
  - The frozen baseline has three policies: `private`, `product` and `temporary`.
  - The existing test `tests/test_020_001_parity.py:256-300` (`test_pc4_private_paths_policy_parity`) asserts that the private policy differs only by the old 020-001 exception.
  - I measured that the private policy gains the same 6 new differences.
  - So after U3 that test fails, and no approved text allows the test-writer to change its expectation. The other choice is to leave a protected regression red. Either way, the exact-difference oracle that D8 requires does not cover all its inputs.
- **Done when:** PC-8 names every policy in the frozen baseline (`product`, `temporary`, `private`), and U3's integration gate (plan.md:62) names the private-paths parity test.

### F2 — The 008-001 test calls a function that U1 removes, and §3 does not list it
**Required.** Verdict: BLOCKING · Bucket: h

- **Where:**
  - `tests/test_008_001_home_xdg_isolation.py:17` and `:415` call `mod._derived_source_dir(...)` directly. The test says that name and signature come from 008-001's own spec.
  - The spec (spec.md:18, PC-2) and D7 retire that function.
  - The 008-001 tests pass today (command 2).
  - Neither spec §3 (spec.md:63-74) nor U1's file list (plan.md:31) mentions 008-001.
- **Why it matters:** U1 will break a protected test outside its declared files, with no authorized disposition. The promise behind that test (the agent source follows the HOME in effect now, read lazily) still exists in the surviving resolver `_opencode_agents_sources` (cdad_packet.py:5602-5628). Only the function name the test hooks into disappears.
- **Done when:**
  - §3 lists 008-001 PC-2 with its disposition: either point it at the surviving resolver, or retire it with a reason.
  - U1's files and focal tests include `tests/test_008_001_home_xdg_isolation.py`, under the test-writer's AUDIT.

### F3 — The 005-003 guard needs `NO-PROJECT-AGENTS`, which U4 removes, and nobody is assigned to change the test
**Required.** Verdict: BLOCKING · Bucket: h

- **Where:**
  - `tests/test_005_003_t2_examples_execute.py:665-690` (`test_pd4_…`) requires orientation.md to name `NO-PROJECT-AGENTS` and to call it absence. It passes today.
  - PC-5 and PC-11 remove that verdict and its rc.
  - §3 does not list 005-003. U4's files do not include the test, and U4's owners include no test-writer (plan.md:73, :78).
  - U4's regression line ("AUDIT any guard whose premise is explicitly superseded", plan.md:76) depends on a supersession that is never declared. spec.md:65 says approval authorizes only the declared changes.
- **Why it matters:** U4 cannot finish green without either an undeclared test edit or keeping the verdict in the prose. The second option contradicts PC-5.
- **Done when:**
  - §3 adds 005-003 PD-4: the absence-versus-incoherence distinction stays, and `NO-PROJECT-AGENTS` retires.
  - U4 names that test and a test-writer AUDIT step.

**Applies to F2 and F3 together:** these two are the same class of problem. The §3 list was built from the discovery's §4, which did not search the tests for the retired identifiers.

**Done when (for the class):** §3 or the plan records one declared search of `tests/` for:
- `republish-agents`
- `NO-PROJECT-AGENTS`
- `_derived_source_dir`
- `_installation_version`
- `_build_derived_payloads`
- `_project_models`
- the checker's `--install-root`

Every hit gets a keep / replace / retire disposition.

### F4 — How status reads the checker's output is an undeclared contract
**Consider.** Verdict: OPTIONAL · Bucket: m

- **Where:**
  - Status reads the checker's stdout line by line with a regex over the leg names (`_version_legs`, cdad_packet.py:9826-9843).
  - `_divergent_legs` (:9846-9858) only compares the printed values. An agents-internal conflict whose markers match the CLI would therefore not appear, even though PC-6 (spec.md:27) requires naming `agents` in that case.
  - PC-4 also needs the conflicting roots and ids carried through to status.
  - Plan §3 (plan.md:98) declares the checker's rc and the status fields, but not the output format status depends on.
- **Why it is not blocking:** the planned status tests in U2 can still catch the problem.
- **Done when:** plan §3 names the checker output that status consumes as part of the public CLI contract, such as a conflict or absence marker per leg.

### F5 — Idempotency of the real migration (PC-13) has no named way to observe it
**Consider.** Verdict: OPTIONAL · Bucket: m

- **Where:** spec.md:59 and :61 require "idempotency evidence". They also forbid working around the packet replacement and identity guards to force a repeat, but they don't say which legitimate observation counts instead.
- **Done when:** PC-13 names the observation. One option is the next ordinary prepare in this checkout leaving config and record bytes and mtimes unchanged. The other is to point idempotency at the existing executable test for 020-001 PC-10 and state that limit.

### F6 — U4 has no real gate and mixes three production authorities
**Nit.** Verdict: OPTIONAL · Bucket: l

- **Where:**
  - plan.md:77 sets U4's gate to `"@validation_strategy"`, which only points at the global strategy. U4's actual acceptance is the contextual review in its `observable_checks`.
  - U4 combines implementer prose and regeneration, orchestrator supersession notes, and scribe drafts (plan.md:78). plan.md:17 asks for one bounded result per dispatch.
- **Done when:** U4's gate states the contextual review. Optionally, split U4 into an implementer part (operative prose, `make agents`, install.sh comment) and a part with the orchestrator notes and scribe drafts.

### F7 — The two runtimes will disagree about `.opencode/agents/`, and the spec does not say so
**FYI.** Verdict: OPTIONAL · Bucket: h

- **Where:** `scripts/claude-code-path-guard.sh:209` keeps denying edits on `.opencode/agents/*` for Claude Code, while PC-7 drops the OpenCode rule.
- **Assessment:** this matches D17 (the Claude Code guard stays unchanged). But after this feature, an OpenCode implementer can edit that directory and a Claude Code implementer cannot, and the spec never states it.
- **Done when:** spec §4 states that the asymmetry is intentional, or lists it under deferred-hardening.

## Answers to the six review questions

- **(a) Can each promise's check fail for the right reason, with the right method?**
  - PC-1 to PC-7 and PC-9 to PC-12: yes, and the methods fit (executable, combined or contextual). PC-11 is correctly contextual, with grep and generated output treated only as structural checks.
  - PC-8: incomplete (F1).
  - PC-13: one piece of evidence has no observable source (F5).
- **(b) Is the D8 change declared exactly?** Measured, it is exactly right. Five agents carry the rule, and the only new differences are the 6 above, going from deny to allow. Removing the rule does not change test-writer's verdict, as the spec says. It is under-declared only on which policies it covers (F1). I confirmed that no generated or installed agent body contains the rule (grep found nothing). It exists only in `_derived_maps`.
- **(c) Is each unit one reviewable dispatch without hidden coupling?**
  - U3's apparent mix is acceptable. Its production change is a single rule. The real risk to retirement and F1–F7 comes from U1, and U1's regression set already covers it: `test_020_001_prepare`, `source` and `renderer`, which hold the retirement and F1–F7 tests.
  - Real coupling problems: F4 (checker output read by status) and F6 (U4 authorities).
  - The regressions are proportionate and do not demand the complete suite.
- **(d) Anything out of scope, or an under-specified migration?** Nothing out of scope: publication, deployment, Claude Code and external projects all stay excluded (plan.md:112). U5 is an honest deferral, with an owner, a stated uncertainty and a clear resolution condition. It does not invent a packet.
- **(e) Are the supersessions in §3 precise enough?** The seven listed are precise enough. Two live pieces of coverage are missing: 008-001 PC-2 and 005-003 PD-4 (F2, F3). Without them those tests would be lost silently or left red.
- **(f) Is any 020-001 invariant weakened?** No finding.
  - One renderer: kept.
  - F1–F7: kept, with existing tests as regressions.
  - Installed body required for delegation: kept (PC-10).
  - D17: kept.
  - I-3 is changed only by PC-7, and that change is declared.

## Abstentions

- `test_005_005_t4_integration.py`, `test_004_002_t5_runtime.py`, `test_006_005_reviewfix.py` and `test_007_003_continuity_at_edges.py` mention the manifest, `source_version` or "republish". I did not run them, so I cannot say whether U1, U2 or U4 break them. The class search requested under F2/F3 should settle it.
- I did not check the OpenCode runtime's real matcher. That is a limit inherited from 020-001 and is not reopened here.
