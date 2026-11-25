# plan-review-002 — 020-002 retire-derived-pins-and-migrate, DRAFT-002

**Recommendation: block approval of DRAFT-002.** All seven findings from review 001 are fixed in the text. But I found a new blocking problem of the same kind as F2/F3: removing the `.opencode/agents/**` deny turns two protected tests red. They belong to the approved 006-005 contract, and nothing in the spec or plan authorizes changing them.

**What I reviewed** (this is a review, not an approval):
- `docs/specs/020-002-retire-derived-pins-and-migrate/plan.md`, DRAFT-002, sha256 `b253d854ac1022d8aea4aa52905e1cc40a861691feaa759144cc21b97dc235bc`
- `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, DRAFT-002, sha256 `7077860b4e2e8a0bf1fe508707094f5e039f6cb5c2dd62b6c4d0561b2c657fe7`
- Repository HEAD: `d8e81c44`

**Round:** draft family, round 2 of a ceiling of 3. The new finding continues the correction loop, so the next correction is round 3, the last one. If findings remain at the ceiling, they go to the orchestrator for adjudication. I authorize no extra round.

## Intake and evidence

**Intake (route C, checked by hand).** I had no saved copy of the message as received, so I did not run `intake` on a retyped copy.
- `validate-request` and `validate-packet` both returned rc=0.
- `render` matched `PACKET.md` byte for byte (`cmp`).
- I compared the output of `render --route C` with the identification block I received by eye, not with `cmp`.
- The execution context is v2.
- Both contract hashes match the files on disk (`sha256sum`).

**Commands I ran.** All were read-only for the product. The scratch copies lived in `/tmp` and are deleted.
1. **Searched for the retired names.** `rg` for the identifiers the feature retires, over `tests`, `skills`, `scripts`, `sources`, `agents`, `build`, `install.sh`, `Makefile`, `README.md` and `docs/runtime-adopted-version.md`. The files found match the class-search table in plan §3 and the adjudication.
2. **Looked for callers of the checker's `--install-root`.** `rg 'install-root' tests` found none; the only hits are installer-root prose and helpers.
3. **Simulated U3's rule removal.** In a `git archive HEAD` copy, I removed the three `(derived_pattern, "deny")` entries in `_derived_maps` (`cdad_packet.py:5115,5137,5146`, the edit maps of test-writer, implementer and orchestrator). Then I ran two selections:
   - `pytest tests/test_006_005_*.py tests/test_020_001_parity.py tests/test_020_001_eval.py tests/test_020_001_prepare.py tests/test_020_001_renderer.py tests/test_004_002_t5_*.py` gave **5 failed, 187 passed**:
     - 3 are expected, because U3 already declares them: `test_020_001_parity` `test_pc4_private_paths_policy_parity`, `test_pc4_verdict_parity_all_roles_actions_paths` and `test_pc6_temporary_roots_policy_parity`.
     - 2 are **not declared**:
       - `test_006_005_u3b_derived_temporary_permission.py::TestPd24DerivedDirOverTemporaryRoot::test_pd24_derived_directory_overlapping_temporary_root_wins` (`'allow' != 'deny'`)
       - `test_006_005_reviewfix.py::TestB1RoleBarrierWins::test_b1_derived_implementer_denies_tests_inside_implementation_roots` (`'allow' != 'deny'`, `:349`)
     - On the unpatched copy, both pass.
   - `pytest tests/test_020_001_{source,delegation,activation}.py tests/test_005_005_t4_integration.py tests/test_opencode_read_map_and_steps.py` plus the other `tests/test_006_*` (not 006_005) gave 5 failed, 315 passed, 1 skipped. The same 5 fail on the unpatched copy too. The cause is the scratch copy itself: it has no staging manifest and no `.git`. They are not related to the change.
4. **Read the render code** (`cdad_packet.py:5785-5862`) to judge whether the PC-13 idempotency check is sound.

**Modified files:** none. **Commit:** none. **Complete suite:** not run, with or without the patch (draft review).

## Per-finding verdicts

| Finding | Verdict | Where I checked it |
|---|---|---|
| F1 — private-paths policy | **Closed** | PC-8 names `product`, `temporary` and `private` (spec.md:34). U3 names `test_pc4_private_paths_policy_parity` in its focal tests and gate (plan.md:60,62). The node `ParityCase::test_pc4_private_paths_policy_parity` exists (tests/test_020_001_parity.py:108,256). |
| F2 — 008-001 PC-2 | **Closed** | spec.md:69 gives the disposition. U1 lists the test in its files, focal tests and gate (plan.md:31-32,35). The table row is at plan.md:127. |
| F3 — 005-003 PD-4 | **Closed** | spec.md:70. U4a includes the test and a test-writer AUDIT (plan.md:73-74,77-78). The table row is at plan.md:126. |
| F4 — checker output contract | **Closed** | plan.md:113 names the per-leg lines, the absence placeholder and the conflict marker carrying the id and both roots. It also requires checker and status to change together. |
| F5 — PC-13 idempotency | **Closed** | spec.md:59 and plan.md:141. One refinement is suggested in O2 below. |
| F6 — U4 split and gate | **Closed** | U4a and U4b are split (plan.md:65-94). Each has its own contextual gate (:77, :92). |
| F7 — runtime asymmetry | **Closed** | spec.md:84. |
| N1 — undeclared 006-005 supersession | **New: Required, BLOCKING** | Below. |
| O1 — order inside U4a | **New: Consider, OPTIONAL** | Below. |
| O2 — PC-13 render inputs | **New: Consider, OPTIONAL** | Below. |

## New findings

### N1 — Removing the `.opencode/agents/**` deny breaks the approved 006-005 contract, and no unit covers its tests
**Required.** Verdict: BLOCKING · Bucket: h

**Evidence:**
- **The 006-005 contract requires the deny.** `docs/specs/006-005-native-path-parity/spec.md` says it in three places:
  - PD-24 (:224): "una raíz temporal que solapa el directorio de derivados (`.opencode/agents/`) ⇒ `deny` gana" (a temporary root overlapping the agents directory must still be denied).
  - The O-4 decision (:47 and :190) requires the oracle to test that collision.
  - INV-16 (:274) says the derived-agents directory gains no permission.
- **Two tests protect it today:**
  - `tests/test_006_005_u3b_derived_temporary_permission.py:232-253` checks that collision.
  - `tests/test_006_005_reviewfix.py:227-230,345-349` lists `.opencode/agents/cdad-implementer.md` and `.cdad-derived.json` in `DENY_PROBES` for both implementer agents.
- **Both turn red** under the U3 removal (command 3).
- **The spec never declares this change.** The 020-001 entry in spec §3 (spec.md:73) does not mention 006-005.
- **The plan misfiles both tests:**
  - It treats `006_005_u3b` as a docstring-only edit with "no behavioral change" (spec.md:78; plan.md:73,77,132).
  - It marks `006_005_reviewfix` as "keep" (plan.md:132).
- **U3's gate cannot see the break.** Neither test is in U3's files, focal tests or regressions (plan.md:59-61). U3 can pass its gate while both tests are red. U4a, which comes after U3, then cannot keep its "no behavioral change" promise.
- **PC-8 overstates one claim.** It says removing the rule changes no test-writer verdict (spec.md:34). That is true for the frozen oracle's paths and policies. It is false for a policy whose declared temporary root sits under `.opencode/agents/`: there the test-writer's verdict flips from deny to allow (measured). PC-8's "exactly six differences" itself is fine. Its union with 020-001 PC-7 is stated correctly and does not contradict it.
- **The class search had a blind spot.** The table in plan §3 matches the adjudication row for row and is complete for identifiers. But it only searches names. A removed permission rule is not a name, so its dependent tests were never searched for.

**Consequence:**
- A protected contract (006-005 PD-24/INV-16) would be retired silently.
- Or the feature cannot close green.
- And the verification of PC-7/8 cannot catch the break at the right moment.

**Owner decision needed.** I don't choose between these options:
1. Supersede the PD-24 collision explicitly: a temporary root under `.opencode/agents/` then becomes writable for the role.
2. Have the temporary-root validation refuse any root that overlaps `.opencode/agents/`.
3. Keep a deny only for that overlap.

Whether OpenCode loads agent files placed inside such a temporary root, and so whether option 1 matters for security, is not verified (see Abstentions).

**Done when:**
- (a) Spec §3 adds a 006-005 entry for the PD-24/INV-16/O-4 collision and for the agents-directory paths in B-1's `DENY_PROBES`, each with its disposition.
- (b) PC-7 and PC-8 reflect the owner's choice, and the test-writer sentence is limited to the frozen oracle.
- (c) U3 lists both tests in its files and regressions under the test-writer's AUDIT. The `006_005_u3b` change leaves U4a's docstring-only slot.
- (d) The search for every test that depends on the removed rule is recorded: either a scratch run of the rule removal over the permission tests, or a search for assertions on `.opencode/agents` verdicts.

### O1 — Inside U4a, nothing says the test-writer works before the implementer
**Consider.** Verdict: OPTIONAL · Bucket: m

- **Where:** "test-writer RED, then GREEN" is declared only for U1 to U3 (plan.md:119).
- **Why it matters:** `test_005_003_t2` PD-4 needs `orientation.md` to keep `NO-PROJECT-AGENTS` until the test is adapted. U4a declares no order between the test-writer's AUDIT and the implementer's prose change (plan.md:78).
- On paper, the owner split does keep the implementer out of tests (plan.md:17,78), which answers question (2a). It stops working only if one dispatch carries both roles.
- **Done when:** U4a states the order: test-writer AUDIT and test change first, then the implementer's prose change, each in its own dispatch.

### O2 — The PC-13 idempotency check should record what the render depends on
**Consider.** Verdict: OPTIONAL · Bucket: m

- **Where:** the render depends on the execution's `path_policy` and its accepted temporary roots, not on the request's identity (`cdad_packet.py:5813-5821`). PC-13 requires "unchanged render inputs" (spec.md:59; plan.md:141).
- **Why it matters:** if the next prepare runs under a different execution, the check could fail for the wrong reason.
- **Done when:** U5's evidence records those inputs for both prepares (for example a digest of the policy and the temporary roots), so "unchanged" can be shown.

## Answers to the three review questions

1. **Are F1 to F7 closed?** Yes, all seven (table above).
2. **Did the corrections introduce new defects?**
   - **(a) Implementer kept out of tests?** On paper, yes, through the owner split. The order inside U4a is undeclared (O1).
   - **(b) Is the class-search table accurate and complete?** It is accurate and complete against the adjudication's identifiers. It is incomplete for dependents of the removed rule (N1).
   - **(c) Does "exactly six differences" contradict 020-001 PC-7?** No. The contradiction is with 006-005 PD-24/INV-16 (N1).
3. **Can each promise's verification fail for the right reason?**
   - PC-1 to PC-6 and PC-9 to PC-12: yes.
   - PC-7/8: no. The undeclared tests stay outside the gate (N1).
   - PC-13: yes, once the render inputs are recorded (O2).

## Abstentions

- I did not compare the table of current decisions with `docs/adr/`.
- I did not check whether OpenCode loads nested `.md` files placed under `.opencode/agents/<temporary-root>/` as agents. The real security weight of N1's option 1 depends on that.
- I did not run the complete suite with the patch. My run covered only the selection listed in command 3, so other tests that depend on the rule may exist outside it.
- Five failures in the second selection come from the scratch copy (no staging manifest, no `.git`). I did not evaluate those tests in a real checkout.
- The OpenCode runtime's live matcher is a limit inherited from 020-001 and is not reopened here.
