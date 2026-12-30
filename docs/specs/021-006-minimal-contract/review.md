# Stage 4 result review: 021-006-minimal-contract

**Verdict: no blocking findings.** There are two optional findings, two nits and three FYI notes. PC-1, PC-2 and PC-3 are supported within the limits the spec declares. This is a review, not an approval.

- **Round:** result family, round 1 of 2. Nothing here requires a correction, so round 2 is not opened.
- **Reviewed:** `f7dd5739..c43f642e`, 19 files, +234/-46. After `c43f642e`, only `docs/` changed.
- **Contract:** spec sha256 `aca349fb…4dd5a`, recomputed and matching.

## Closure by promise

| Promise | Executable evidence | Contextual review | Category |
|---|---|---|---|
| **A / PC-1** | Its test fails at base and passes now | R1 states the default, the decision test, reasoned deferral and "not a quota" (`sources/roles/architect.md:182-202`). All listed consumers agree. | Supported within declared limits |
| **B / PC-2** | Its test fails at base and passes now | R3 assesses both excess and omission (`sources/roles/reviewer.md:111-126`). The verdict checklist requires the minimality assessment (`re-entry.md:297`). | Supported within declared limits |
| **C / PC-3** | Its test fails at base and passes now; the agents match fresh generation | The template works without `sources/` or a generated agent. README names both owners. | Supported within declared limits |

## Review questions

**(a) R1 and R3 wording: holds for both witnesses.**
- **Coverage-only variant:** excluded. R1 says coverage objectives that add no indispensable condition "are not ordinary postconditions".
- **Removing a needed guarantee:** not accepted as simplification.
  - R1 keeps distinct committed outcomes and forbids weakening acceptance or reducing verification.
  - R3 makes such an omission blocking.
- A distinct promised failure outcome also passes R1's decision test, so it stays. No number of postconditions is imposed.

**(b) Shipped template and pointers: hold.**
- The application (`assets/spec-template/spec.md:50-53`) can be used on its own, and the manual Draft prompt pastes that template.
- Stage 2, stage 4, both packets, the handoff and both checklists name the rule and the role instructions that carry it. The legacy skill points to the template.
- I found no contradictory definition; see O1 and O2 on repeated text.

**(c) Consumers: coherent.** A draft verdict silent on minimality no longer satisfies the checklist.

**(d) README: holds** (`README.md:182-191`). It names R1, architect, R3 and reviewer, and defers to them.

**(e) Generated agents: hold.** All 22 tracked agents match fresh generation byte for byte. The eight affected ones carry the duty.

**(f) Invariants: hold.**
- The diff touches no tests, scripts, `Makefile`, `install.sh` or `docs/`.
- R2, R7, R4 and the evidence policy are unchanged. The existing missing-test rule in R3 and its R4 exception remain.
- There is no new role, mode, stage, gate, command, schema field or install requirement.

**(g) Headings and size: hold.** The tests that read the first matching heading pass. The largest static block is `reviewer/plan-review`, at 6,618 of 12,000 bytes.

## Findings

### Blocking
None.

### Optional

**O1 (Consider): the R1 criterion is paraphrased in five consumers besides the template.**
- `Verdict: OPTIONAL` · `Bucket: h`
- **Where:** `architect-draft.md:1`, `handoff-prompts.md:368`, `re-entry.md:267`, `stage-2-specification.md:41-47` and `skills/cdad-spec-and-test/SKILL.md:35-41`.
- **Rationale:** each repeats nearly the same four clauses. Spec §2 asked for short pointers, and for re-entry one "referring to the template application rather than duplicating the rule".
- **Consequence:** a future change to R1 must be repeated by hand, and the tests would not detect a stale copy. All copies agree today and defer to R1 or its template application, so the single-owner requirement is not breached.
- **Remedy:** keep the rule name, its carrier and "apply the template's *Application of R1*", and drop the clauses. The template keeps the operative text.

**O2 (Consider): the legacy skill calls the template application "the contract default".**
- `Verdict: OPTIONAL` · `Bucket: h`
- **Where:** `skills/cdad-spec-and-test/SKILL.md:40`.
- **Rationale:** the default belongs to R1, and the template only applies it. This passage also never names the architect as owner.
- **Consequence:** a reader using only this skill could take the template as the source of the rule. The action they would take is still correct.
- **Remedy:** for example, "That application follows R1, owned by the architect role".

### Nits

**N1: "R1" has two meanings in stage 4.**
- `Verdict: OPTIONAL` · `Bucket: h`
- `stage-4-review.md:102` cites R1 as the minimality rule, while the existing heading at `:185` uses "(R1)" for transmitting feedback. Writing "the architect's R1" at `:102` would settle it.

**N2: pointers name only the generic agent file.**
- `Verdict: OPTIONAL` · `Bucket: m`
- They cite `agents/cdad-architect.md` or `agents/cdad-reviewer.md`, but not the `-odoo` variants. The Odoo agents carry the same rule and the pointers also name the role, so no guidance is lost.

### FYI
- **Test reach:** the new tests look for nearby markers, not meaning. Text that contradicts the rule but keeps the words could pass. The spec declares this limit, and this review covers the current text only.
- **GREEN report:** its intake note shows a `--received` file but says the message was passed on stdin. This does not affect the product evidence.
- **Decisions table (pre-existing):** every ADR filename cited in `docs/systemPatterns.md` exists. Twelve ADR files are not cited there by filename: 012, 016, 025–030, 037–039 and 045. I did not determine whether that is deliberate, and this change does not touch it.

**Test-to-promise audit:** the three new tests map one to one to PC-1, PC-2 and PC-3. None is superfluous, and none mocks internal behaviour.

## Pending for closure
- Materialize this report as `review.md`, and record the decisions on O1, O2, N1 and N2. Any accepted residue goes to the epic's accumulation unit.
- Complete the Stage 5 Memory Bank entries and the feature closure document, which should record commands, revision, selection and limits.
- If any optional fix is applied, rerun the affected checks and repeat the contextual review of the changed text. Changes to role sources also need `make agents`.

## Abstentions
- **Future agent behaviour:** I cannot judge whether models will write shorter, sufficient contracts.
- **Installed copies and external adoption:** not examined. Only the checkout and fresh generation were checked.
- **Repository-wide integration:** `suite completa no realizada`. The approved cadence for this unit is focused, so these results do not show that the whole repository is green.
- **Model independence:** I did not verify which model the implementer used.

## Role report

**Intake:** Route C, validated manually. The canonical render matched `PACKET.md` byte for byte, and the rendered identification matched the one received. I had no verbatim file of the message, so I did not run `intake` and claim no automated validation.

**Commands and results** (from the product root; pytest runs used `python3 -m pytest -q -p no:cacheprovider --tb=short`, except where noted)

| Check | Result |
|---|---|
| `cdad_packet.py render --project-root . --execution-context <execution.json> --request <REQUEST.json>`, then `cmp` with `PACKET.md` | identical |
| `tests/test_021_006_minimal_contract.py` | `3 passed in 4.35s` |
| Same test on an export of `f7dd5739` (`--tb=line`) | `3 failed in 1.82s`, for missing behaviour |
| Ten modules of spec §6 | `80 passed in 40.24s` |
| Seven audit extension modules | `43 passed in 142.09s` |
| `tests/test_006_004_u3_principle_single_source.py -s -k Pd13StaticBlock` | `1 passed`; maximum 6,618 bytes |
| `make staging` on an export of `c43f642e`, then `cmp` per agent | 22 of 22 identical |
| `git diff --name-only f7dd5739 c43f642e -- tests scripts Makefile install.sh docs` | empty |
| `git diff --check f7dd5739 c43f642e` | clean |
| `python3 scripts/cdad-suite.py validate` | `status: ok`, 2,229 tests; three placeholder targets and pending timing, both already noted in the audit |

**Modified files:** none in the product. I left temporary exports and one render under `/tmp/opencode`. `docs/.cdad-state.json` was already modified, and I did not touch it.

**Commit:** none created. Reviewed product commit `c43f642e`, with `HEAD` at `d84d5528`.