# Plan review: 021-006-minimal-contract (draft family, round 1 of a provisional maximum of 2)

**Object reviewed:** `docs/specs/021-006-minimal-contract/spec.md`, `draft-1`, form `spec`, sha256 `0f615ba1f42019b6dc9c7614017befdc1a1851d67796b8d0f1e253fdaf3f45ed` (recomputed, matches).

**Verdict: 1 blocking finding, 5 optional.** The direction is sound: R1 and R3 as single owners, consumers by reference, no new gate or numeric limit. But the draft would remove working guidance from a file that ships, and replace it with a pointer that does not resolve for every adopter. This is a review, not an approval.

## Blocking

### B1. The template loses its shipped rule and points to a file adopters do not receive
**Verdict: BLOCKING · Bucket: m**

**Evidence**
- Spec §2, template row: "Replace the duplicated selection guidance with an owner pointer". The text in question is `skills/cdad-cycle/assets/spec-template/spec.md:43-48`, whose pointer names `sources/roles/architect.md`.
- The installer never reads or deploys `sources/` (`install.sh:10,97,294`). It ships the skills and the generated agents.
- R1 therefore reaches adopters only inside the generated architect agents.
- Skills can be used without those agents:
  - Codex activation "exposes skills" only (`README.md:91`, `runtime-adoption.md:34`).
  - The manual handoff tells a session to read the `cdad-cycle` skill, act as architect and use the pasted template (`handoff-prompts.md`, "Draft").
- The draft sees this risk for packets ("Do not require access to a methodology checkout in adopting projects"). It does not apply the same care to the template, the stage references or the legacy skill.

**Consequence**
- On those routes, the template is where the drafting session gets the rules on equivalent scenarios and distinct behaviours. The change deletes them and leaves an unreachable reference.
- The new default does not arrive there either. This falls short of D14's "methodology default" and of the draft's aim that adopting projects receive it.
- PC-3 would not detect it, because it checks only the generated agents and the README.

**Proposed correction (one fix for the whole family of pointers)**
- Keep R1 and R3 as the only normative owners.
- Keep a one- or two-sentence operative instruction in the template: only the principal conditions each promise needs, distinct committed outcomes stay, the rest goes to `deferred-hardening` with its reason. Mark it as an application of R1.
- Have shipped pointers name the rule as "R1/R3, carried in the generated architect/reviewer instructions", not only by a `sources/` path.
- If skills-only use is meant to be outside the promise, say so in PC-3's limits. The template's current guidance must still not be removed.

**Closure condition**
1. The corrected spec states that the shipped template keeps an operative instruction usable without `sources/` or a generated agent.
2. PC-3, or PC-1's acceptance, includes a check of the shipped skill files showing that no route depends solely on an undeployed path for the new criterion.

## Optional

### O1. The handoff and re-entry consumers are missing from the analysis
**Verdict: OPTIONAL · Bucket: m**

- The §2 table omits three relevant places:
  - the "Draft" prompt in `handoff-prompts.md`;
  - the draft checklist in `re-entry.md`, "Architect — spec draft";
  - the verdict checklist in `re-entry.md`, "Reviewer — draft review verdict".
- The last one checks verification sufficiency but not minimality. The orchestrator could accept a verdict that never assessed it.
- **Proposal:** add a short pointer to the verdict checklist and the Draft prompt, or record why they need no change.

### O2. The protection map does not name the tests that already guard these files
**Verdict: OPTIONAL · Bucket: m**

- Neither named test file directly checks the content of the template, the two packet substages or the stage references. `test_cdad_generate.py` also does not compare the tracked `agents/` files with fresh output. The separate generation comparison in PC-3 is therefore essential.
- Existing guards to name in §5 and §6:

| Surface | Existing test |
|---|---|
| Reviewer packet and its 12,000-byte limit | `test_006_006_u2_review_procedure.py`, `test_004_003_t2_plan_review.py` |
| Stage 2 and draft-review route | `test_006_006_u3_review_route_and_gate.py`, `test_005_007_t1_progressive_detail_rule.py` |
| Reviewer source and agents | `test_006_006_u4_reviewer_role_agents.py` |
| Specification template | `test_005_007_t6_templates.py` |
| Stage 4 and role sources | `test_006_004_u3_principle_single_source.py`, `test_014_001_suite_evidence_defaults.py` |

- This is not blocking because §6 already allows applicable focused checks. A trial edit in a disposable copy also passed all of them.

### O3. "Principal condition" needs a decision test
**Verdict: OPTIONAL · Bucket: m**

- R1 defines principal conditions as "indispensable", which is close to circular. The usable test is implied in the next sentence: "when losing them would weaken the guarantee".
- **Proposed text:** "A condition is principal when, without it, the promise could be accepted while the user does not receive what was promised. Otherwise, it is detail or hardening."
- This gives architect and reviewer the same question without creating a quota.

### O4. R3 should state how excess detail is normally classified
**Verdict: OPTIONAL · Bucket: m**

- A missing indispensable condition already blocks under the sufficiency rule. The draft does not say what happens with an unnecessary one, so reviewers may differ.
- **Proposal:** excess detail is optional by default, and blocks only when it meets the existing evidence, consequence and closure requirements. This adds no category.

### O5. Remove the architect's transport report from the contract
**Verdict: OPTIONAL · Bucket: h**

- The "Architect role report" at the end of the file is not contract text. Remove it before the approved bytes are pinned, as was done for `021-003` and `021-004` (D6, D9).

## Answers to the six questions

1. **Smallest coherent design:** yes for ownership. It does not fully reach adopting projects until B1 is closed.
2. **Precision and safeguards:** acceptance, R2, R7, the evidence policy and traceability are explicitly preserved, and there is no quota. O3 would make the default easier to apply consistently.
3. **Reviewer authority:** existing classification, approval authority and the approved contract as result baseline are kept. See O4.
4. **Surfaces and agents:** the eight generated agents are exact. The trial regeneration changed only those eight. The named checks are incomplete (O2).
5. **Verification and cadence:**
   - PC-1 and PC-2 have a suitable combined method, with honest limits. PC-3 is insufficient until B1 is closed.
   - Invariants and deferrals are adequate, and the maximum of 2 has a concrete justification.
   - Omitting the full suite follows the epic 021 cadence.
6. **Missing consumers or lost rules:** see O1 for consumers and B1 for the lost guidance. I found no lost mode, gate or role.

## Abstentions

- **Future agent behaviour:** I cannot judge whether models will actually write shorter, sufficient contracts. The draft declares this limit.
- **Final wording:** the R1 and R3 text does not exist yet, so its fidelity belongs to the result review.
- **Author's model:** I did not verify it, so I do not claim model diversity between author and reviewer.

## Role report

**Intake:** Route C, validated manually. I had no file of the received message, so I did not run `intake` on a retyped copy and claim no automated validation. The canonical render matched `PACKET.md` byte for byte, and the rendered identification matched the one received.

**Main commands and results**
- `cdad_packet.py render --project-root . --execution-context <execution.json> --request <REQUEST.json> | cmp - PACKET.md`: `RENDER_OK`. The same command with `--route C` produced the matching identification.
- `sha256sum docs/specs/021-006-minimal-contract/spec.md`: matches the contract.
- `cdad-generate.py --runtime {opencode,claude-code} --stack odoo --out <temp>`, then `diff -r` against `agents/`: no content differences at baseline.
- `pytest -q -p no:cacheprovider tests/test_cdad_generate.py`: 10 passed.
- `pytest -q -p no:cacheprovider tests/test_role_packet_consumers.py`: 5 passed.
- Trial edit in a disposable copy of `HEAD`, followed by `make agents`: only the eight expected agents changed. I then ran 12 test files (the two above, the eight in O2, `test_004_003_t2_reviewfix.py` and `test_cdad_adapters_opencode.py`): 85 passed. The trial used placeholder wording, so it shows compatibility, not acceptance of the change.

**Files modified:** none in the product. The temporary copy was removed. `docs/.cdad-state.json` was already modified before my work and I did not touch it.
**Commit:** none. Reviewed `HEAD`: `31d5cf8e`.
**Full suite:** `suite completa no realizada`. This is a draft review, and only the selection above was run.

**Next step:** B1 needs an architect correction, followed by a focused re-review of the new bytes. That re-review verifies round 1. It opens round 2, the last under the proposed maximum, only if its findings continue the correction loop.