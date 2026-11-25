# plan-review-003: 020-002 retire-derived-pins-and-migrate, DRAFT-003

**Recommendation: block DRAFT-003 as written.** N1, O1 and O2 are all closed, and U3 really is verification-only. But one item fails: U3's test command, exactly as the plan writes it, makes pytest silently drop 5 of the 6 parity tests. So two of PC-8's three policies are never checked. The fix is a single change: delete the extra test name from that command.

**What I reviewed** (a review, not an approval):
- `docs/specs/020-002-retire-derived-pins-and-migrate/plan.md`, DRAFT-003, sha256 `7a550f1c088ff0b119b2c3c3e192a41f1470a26b393c50ea5927aaf177e2752b`
- `docs/specs/020-002-retire-derived-pins-and-migrate/spec.md`, DRAFT-003, sha256 `936b4776bb205251d292aabe902573bfbcbc0aaae6091f048eaddb06c7e99861`
- Repository HEAD `a3a68495`

**Round:** draft family, round 3 of a ceiling of 3. This is the last round. The remaining finding goes to orchestrator adjudication. I authorize no extra round, and running out of rounds does not downgrade the finding.

## Intake and evidence

**Intake (route C, checked by hand).** I had no saved copy of the message as received, so I did not run `intake` on a retyped copy.
- `validate-request` returned rc=0, and so did `validate-packet`.
- `render` matched `PACKET.md` byte for byte (`cmp`, exit 0).
- I compared the output of `render --route C` with the identification block I received by eye, not with `cmp`. They match.
- The execution context is v2 (`schema_version: 2`).
- `sha256sum` of both contract files matches the packet.

**Commands I ran.** None changed the product. I ran pytest in the product tree; `git status` shows only orchestrator-side changes that were already there (`docs/.cdad-state.json` and untracked docs), nothing in `tests/` or the source.
1. `python3 -m pytest -q <U3 focal command, minus the file that does not exist yet>`, that is `tests/test_020_001_parity.py tests/test_020_001_parity.py::ParityCase::test_pc4_private_paths_policy_parity tests/test_006_005_u3b_derived_temporary_permission.py tests/test_006_005_reviewfix.py`. Result: **12 passed**.
2. The same command with `--collect-only`, grouped by file. Result: **1** test from `test_020_001_parity.py`, 2 from u3b, 9 from reviewfix.
3. `--collect-only tests/test_020_001_parity.py` on its own. Result: **6** tests (`pc4_dot_env_family`, `pc4_private_paths`, `pc4_verdict_parity_all_roles_actions_paths`, `pc5_write_ask`, `pc6_temporary_roots_policy_parity`, `pc7_config_edit_denied_for_every_entry`).
4. The three files without the extra test name: 17 collected. With the test name placed first: 18 collected, so that test runs twice. pytest version 8.3.5.
5. `grep parity plan.md`: `test_020_001_parity.py` appears only in U3's command (plan.md:60). No other unit runs it (U1 :33, U2 :47, U3 regressions :61).
6. I read `_derived_maps` (`cdad_packet.py:5100-5150`): the `derived_pattern` deny is present for test-writer, implementer and orchestrator. `agents/` contains exactly those five installed variants (there is no orchestrator-odoo).

**Modified files:** none. **Commit:** none. **Complete suite:** not run (draft review).

## Verdict per item

| Item | Verdict | Where I checked it |
|---|---|---|
| (1) N1 as adjudicated | **Closed** | **The deny is kept:** PC-7 is a preservation control that names the five agents and authorizes no production change (spec.md:33). It matches `_derived_maps` (:5115, :5137, :5146) and `agents/`. **PC-8's delta is exactly the existing 020-001 PC-7 exception:** same roles, same path, same actions, "no new difference … including none on `.opencode/agents/cdad-test-writer.md`" (spec.md:34). **006-005 is untouched:** PD-24/O-4/INV-16 and B-1 stay green without changes, and only a note is added (spec.md:73; plan.md:62, 92, 117). **The 020-001 §7 note is additive:** spec.md:74 and plan.md:117 match the item at 020-001 spec:146. The 006-005 note does not weaken PD-24 (spec.md:73, 83). |
| (2) O1 — order inside U4a | **Closed** | The gate and owner say: first an isolated test-writer dispatch, "only after those changes are verified" a separate implementer dispatch (plan.md:77-78). §3 repeats it (:119). |
| (3) O2 — PC-13 render inputs | **Closed** | Both digests, the serialization (sorted keys, compact, UTF-8, no newline), `temporary_roots` taken from the accepted execution snapshot, and a changed execution identity alone treated as neutral (spec.md:59; plan.md:141, 98, 105). |
| (4) U3 is verification-only | **Closed** | No implementer dispatch. Its only file is a test file. Its gate admits no production diff (plan.md:54-63, 119, 153). Its gate can fail if the rule is missing: the collision test and `TestB1RoleBarrierWins::test_b1_derived_implementer_denies_tests_inside_implementation_roots` are still in the collected set, and review 002 measured that both turn red when the rule is removed. |
| (5) No new defect | **Open: N2, BLOCKING** | The extra test name in the command is not harmless (below). No unit claims a production change it lacks (coverage at plan.md:147 matches the units). The 006-005 note does not weaken PD-24. |

## Finding

### N2 — U3's test command skips the product and temporary parity checks
**Required.** Verdict: BLOCKING · Bucket: h

**Evidence:**
- plan.md:60 passes the file `tests/test_020_001_parity.py` followed by its own test `::ParityCase::test_pc4_private_paths_policy_parity`.
- With pytest 8.3.5 in this tree, that order collects **only the named test** from that file: 1 instead of 6 (commands 2 and 3). The real run gave 12 passed instead of the 17 expected (command 1).
- It silently drops:
  - `test_pc4_verdict_parity_all_roles_actions_paths` (the product policy)
  - `test_pc6_temporary_roots_policy_parity` (the temporary policy)
  - `test_pc7_config_edit_denied_for_every_entry` (the existing exception itself)
  - `pc4_dot_env_family` and `pc5_write_ask`
- PC-8 requires the exact difference set for all three policies (spec.md:34, 36), and U3's gate says the same (plan.md:62).
- No other unit runs this file (command 5), so between U1 and closure, product and temporary parity have no command that executes them.
- The test name came in with DRAFT-002's F1 fix. The defect was there before this round; it is found now, not introduced now.

**Consequence:**
- A parity regression in the product or temporary policy could pass U3's gate with a log showing all green.
- Removing the rule would still be caught, through the private-policy test and the 006-005 tests.
- An exception widened beyond 020-001 PC-7 for product or temporary would not be caught.

**Done when:**
- plan.md:60 lists `tests/test_020_001_parity.py` once, without the separate test name. The prose at §3:135 can keep naming the private-policy test.
- Reordering is not a fix: with the test name first, collection gives 18 and that test runs twice.
- Verify with `python3 -m pytest --collect-only -q <U3 command>`: it must list all 6 `test_020_001_parity.py` tests.

## Round status

- N2 continues the correction loop, but the draft family is at its ceiling (round 3 of 3).
- Under the adjudication rule (plan-review-adjudication-001.md:89-92), it goes to the orchestrator: supported dismissal, accepted residue, or block/replan.
- It is not harmless residue: it is missing verification for a current promise (plan.md:149).
- The verification needed to close it is the `--collect-only` check above.

## Abstentions

- I did not compare the table of current decisions with `docs/adr/`.
- I did not run the complete suite.
- I did not repeat the rule-removal experiment. For that, I rely on the measurement in plan-review-002 (command 3).
- `tests/test_020_002_retirement.py` does not exist yet (it is created in U1), so I could not judge its future preservation assertions, including the check for all five agents.
- I observed the pytest collection behavior only with pytest 8.3.5 in this environment.
