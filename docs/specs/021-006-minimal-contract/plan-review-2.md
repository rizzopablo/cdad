# Focused re-review: 021-006-minimal-contract

**Object reviewed:** `docs/specs/021-006-minimal-contract/spec.md`, `draft-2`, form `spec`, sha256 `7f503ea7e72722e9a3905d5ea82e8ff6dbb682072cf71c5ef94c53c0a7dfb329` (recomputed, matches).

**Verdict: no blocking findings and no new optional ones.** B1 is closed, and O1–O5 are incorporated. This is a review, not an approval: the spec remains an unapproved draft until the competent approver decides under D14.

**Round:** draft family, round 1 of a provisional maximum of 2. Nothing here continues the correction loop, so this verification closes round 1 and **does not open round 2**.

## B1: closed

| Closure condition | Evidence in the corrected spec |
|---|---|
| The shipped template keeps an operative instruction usable without `sources/` or a generated agent | The template keeps a short application of R1 (`spec.md:25`), with its text given at `:97-99`. Manual drafting may not depend on a generated agent or the source checkout (`:101`). |
| Acceptance checks the shipped skill files | PC-1 requires the template to work without either (`:111`). PC-3 requires that no route depend solely on an undeployed `sources/` path for the new criterion (`:131`), with inspection using only the guidance each route has (`:132`). |
| Pointers name the rule and where it is carried | They identify R1 or R3 and the generated architect or reviewer instructions, "not solely by a `sources/` path" (`:95`). |
| Skills-only use is within declared limits | Skills-only drafting is included. Reproducing the full agent environment or autonomous role execution is not (`:133`). |

The proposed template text keeps what the first draft would have lost: equivalent scenarios, distinct committed outcomes and reasoned deferral. The manual Draft prompt already pastes that template (`handoff-prompts.md`, "Draft"), so the route works in practice.

## Optional findings: all incorporated

- **O1, missing consumers:** the Draft prompt and both re-entry checklists are in the analysis and the editable surfaces (`:27-29`, `:48-49`). A verdict silent on minimality no longer satisfies the checklist (`:121`). The manual `plan-review` template needs no separate change, because it refers to the packet instruction that will carry the R3 pointer.
- **O2, existing guards:** all the tests I named are in the protection map (`:141-151`) and the regression selection (`:174-183`), and all ten files exist. The spec also requires a separate comparison of the tracked agents with fresh generation (`:185`).
- **O3, decision test:** present at `:73`. It is not circular and creates no quota.
- **O4, excess detail:** optional by default, and blocking only on the existing grounds (`:85`). Omissions still block under the sufficiency rule.
- **O5, architect report:** removed from the contract text.

## Consistency and invariants

- **Ownership:** R1 and R3 remain the only normative owners (`:93`, `:159`). The template sentence is explicitly an application, and PC-3 checks for competing definitions.
- **Protected rules:** R2, R7, R4, the evidence policy and test-to-postcondition traceability are unchanged (`:32-33`, `:150`, `:155-161`). Independent review, its exemption rules and approval authority are also kept.
- **Result review:** the approved contract stays the baseline, so minimality cannot be used to drop approved obligations (`:89`).
- **Sufficiency of verification:** each promise declares its property, method, acceptance, evidence and limits. The combined method fits all three, because structural checks alone could not establish the meaning of the instructions.
- **Deferrals and ceiling:** no deferral postpones a promise. The maximum of 2 has a concrete justification and is marked provisional (`:200-204`).
- **Suite cadence:** omitting the full suite follows the epic 021 policy and is declared with its limits (`:187`).

## Abstentions

- **Final wording:** the edits to R1, R3 and their consumers do not exist yet. Their fidelity, and the template's usability in practice, belong to the result review.
- **Future agent behaviour:** I cannot judge whether models will write shorter, sufficient contracts. The spec declares this limit.
- **Model diversity:** I did not verify the author's model and make no claim about it.

## Role report

**Intake:** Route C, validated manually. I had no file of the received message, so I did not run `intake` on a retyped copy and claim no automated validation. The canonical render matched `PACKET.md` byte for byte, and the rendered identification matched the one received.

**Main commands and results** (from the product root)
- `cdad_packet.py render --project-root . --execution-context <execution.json> --request <REQUEST.json> | cmp - PACKET.md`: identical. The same command with `--route C` and without the context option produced the matching identification.
- `sha256sum docs/specs/021-006-minimal-contract/*`: the spec matches the contract.
- `diff` of the draft at `e0b1d16e` (`0f615ba1…`, the digest reviewed in round 1) against the current file: I inspected every change.
- `python3 -m pytest -q -p no:cacheprovider` on the ten files listed in spec §6: **80 passed in 48.37s**. This is the baseline before implementation, not evidence that the change works.

**Files modified:** none in the product. I wrote one temporary copy of the earlier draft, `/tmp/opencode/d1.md`. `docs/.cdad-state.json` appears as modified; I did not touch it.
**Commit:** none created. Reviewed `HEAD`: `c919ffa66c440e7c15f7180396f52ff1fcbb13e9`.
**Full suite:** `suite completa no realizada`. This is a focused draft re-review, and only the selection above was run.

**Next step:** record this verdict as the closing of draft round 1, then submit these exact bytes for approval. Any later edit changes the digest this verdict covers.