# Closure — 021-007-epic-branch-hygiene

Closed on 2026-12-26 by the orchestrator under the HITL <owner> delegated for
`epic-021-cycle-efficiency` (`docs/epics/epic-021-cycle-efficiency/execution.md`, D14).

## Delivery and gates

- **Delivered:** the methodology default for epic branch and push hygiene, in two
  attributable product commits — `a7d619c9` (4 files, +38/−1) and the round-2
  correction `3755d1ad` (3 files, +8/−8) — plus its RED tests `ce73147c`
  (`tests/test_021_007_epic_branch_hygiene.py`, new, 167 lines, 3 tests):
  - `skills/cdad-epic/references/epic-discovery.md` — on a confirmed new-epic
    start the coordinator has the epic's own branch created from the project's
    integration base before its features, without assuming `main`; unknown base
    goes to stage 5 §5.6 user confirmation (never silent inference); queries and
    resumption create no branch; the epic branch is the integration point for its
    features; a short pointer names the per-push hygiene owner without restating
    the rule.
  - `skills/cdad-cycle/references/stage-5-merge.md` — §5.5 routes a feature of an
    epic to the epic's own branch when it exists (otherwise the project's
    integration base with §5.6 confirmation), standalone features keep the
    project's integration base, and the epic branch reaches the integration base
    at epic closure per project convention; §5.6 Step 2 base confirmation respects
    that distinction for local integration and for a PR destination; the new
    Step 4 "Push hygiene" requires, before each owner-authorized push, a single
    squash commit of the approved delta against the updated remote tip of the
    destination (or, on first publication of a new destination, the updated remote
    tip of the integration base, or publish that base first / confirm it with the
    user when it is not on the remote), successive publications adding only the
    new delta over what is published, local commits preserved, published history
    never rewritten, the full candidate tree reviewed and sanitized for secrets,
    private data and identifiable local paths, an unresolved sensitive finding
    blocking publication, review not deferred to PR integration, and the format
    neither authorizing the push nor converting local commits into publications
    nor imposing squash on local integration; option 2 now points to Step 4 first
    and the menu, alternatives and safeguards are otherwise unchanged.
  - `skills/cdad-epic/references/epic-closure.md` — only "Closure does not
    authorize a push" and the pointer to the push-hygiene owner.
  - `README.md` — one new section declaring this repository adopts branch per
    epic and one squashed, sanitized commit per push, linking
    `epic-discovery.md`, `stage-5-merge.md` and `docs/publication-policy.md`.
    The local policy is referenced, not duplicated; `CDAD_metodologia.md` and
    `docs/publication-policy.md` untouched; no new command, field, hook, role,
    gate or installation change; no generated agent changed.
- **Spec:** approved under delegated HITL after draft review round 1/2
  (`plan-review.md`: F1 blocking — stage 5 still sent every epic feature to
  `main` — and F2–F6 optional; draft-002 correction; `plan-review-2.md`: F1
  closed, no blocking, G1 and G2 optional accepted as residue recorded and
  written in the GREEN wording inside PC-3/PC-2 without changing the contract).
  Maximum adopted: 2 per family. Rounds: draft 1/2 (assessment, correction,
  focused re-review), audit 1/2 (one pass, no correction), result 2/2 (round 1
  assessment 0 blocking + 5 optional; round 2 corrective batch ordered and
  verified clean); no exhaustion adjudication. Approved spec sha256
  `36b93962b5750a3f432c2ee1f5070006178801c1ec1c70305b93b8673040ca34`.
- **Audit:** one pass: 65 audited tests (55 of the requested selection plus 10
  adjacent guards), all `Mantener`; no POST-AUDIT maintenance; three `Añadir`
  structural verifiers proposed (one per promise PC-1..PC-8 group: P1, P2, P3).
  Audit round 1/2, no blocking.
- **RED:** three new tests failed by `AssertionError` about missing behaviour on
  the pre-change revision (test-writer `3 failed in 0.18s`; independent
  orchestrator run `3 failed in 0.13s`, commit `ce73147c`, tests only). One
  in-test non-dependency check is already green today and recorded as retention,
  not RED evidence. Inventory/map delta materialized: `tests/test_021_007_epic_branch_hygiene.py`,
  3 nodeids, capability `orientation-planning`, contract
  `docs/specs/021-007-epic-branch-hygiene/spec.md`, origin 021-007 AUDIT
  `Añadir`; no map change; `python3 scripts/cdad-suite.py validate` rc=0.
- **RED gate:** approved under delegated HITL with R4 recorded (user consequence
  of each test: without P1 an epic's features could merge straight into the
  project base because stage 5 said `main`; without P2 commits could be pushed
  without squash and without sanitizing the full candidate tree — secrets,
  private data, local paths uploaded; without P3 the rule would be unreachable
  from E1, epic closure or README, or depend on the private local policy).
- **GREEN:** implementer commit `a7d619c9`; no tests touched; commit contains
  exactly the four authorized files. Implementer reported focal `3 passed` and
  audit selection `65 passed`. Orchestrator independent run focal + audit
  selection: `68 passed in 15.38s`. `validate-consistency.sh`: 182 PASS / 1 FAIL
  (F011 installed-copy drift, pre-existing at base; this unit adds 9
  installed-copy differences across three skill files in three installed
  locations, expected until reinstall, outside mandate).
- **Result review:** Stage 4 `review.md`, result family round 1/2: 0 blocking;
  P1–P3 and I-1..I-6 supported within declared limits; five optional findings:
  **O1** first-publication base may not exist on the remote; **O2** the push
  option did not point to Step 4; **O3** the closure note said more than a
  reference; **O4** and **O5** wording (nit). Corrective batch ordered, opening
  round 2/2; implementer review-fix commit `3755d1ad` (3 files, +8/−8);
  orchestrator run `68 passed in 16.06s`; focused re-review `review-2.md`:
  0 blocking and 0 optional, O1–O5 closed, no new conflict (publish-it-first
  needs its own authorization, no loop, base never inferred, destinations
  unchanged, local policy compatible and untouched); P1–P3 and I-1..I-6 still
  supported; round 2 verification closes, no further round or adjudication.
- **Memory Bank:** scribe drafts materialized under delegated HITL (D14, same
  reading as D3/D11/D13): `docs/activeContext.md` entry and epic status (seven
  closed features), `docs/progress.md` epic paragraph and Done bullet. No
  `docs/systemPatterns.md` pointer needed (the approved spec creates no third
  owner; `systemPatterns.md` already remits to stage 5 and the policy) and No
  ADR suggested (extension of existing owners without new structure).
  Independent focused post-scribe/closure review `review-3.md`: nothing blocks
  closure; Memory Bank entries match the drafts literally; optional O1–O4
  literal wording applied per D7 precedent and round 2 not reopened. The Memory
  Bank approval is recorded at closure registration under D14.

## Verification

- **Focused/executable:** `tests/test_021_007_epic_branch_hygiene.py` — RED at
  base `3 failed` by `AssertionError` (test-writer `0.18s`; orchestrator
  `0.13s`; red-at-base reproduced independently by the reviewer on an export of
  `bcef0902`, `3 failed`); GREEN `3 passed` (implementer `0.21s` after GREEN,
  `0.25s` after fix; reviewer `0.12s`; orchestrator combined run).
- **Proportional regression:** audit selection `65 passed` (test-writer
  `14.43s`; implementer `17.01s` and `15.31s` after fix; reviewer 65 passed in round 1, no time recorded, and 16.53s in round 2; the audit itself ran 55 passed in 14.24s and 10 passed in 2.10s; orchestrator combined with focal `68 passed in 15.38s`
  after GREEN and `68 passed in 16.06s` after review-fix); `python3
  scripts/cdad-suite.py validate` rc=0 (2232 nodeids, 270 modules, map 31
  entries); `bash tests/validate-consistency.sh` 182 PASS / 1 FAIL (pre-existing
  F011 installed-vs-repository drift, rc=1 at HEAD; base not run separately; `install.sh --check`
  rc=1 at base and HEAD); `git diff --check` clean; product diff of `a7d619c9`
  and `3755d1ad` limited to the four authorized files, no test/script/Makefile/
  install.sh/docs change.
- **Independent review:** draft review round 1/2 with focused re-review
  (`plan-review.md`, `plan-review-2.md`); Stage 4 result review `review.md`
  (0 blocking, 5 optional) + round-2 correction and verification `review-2.md`
  (0 blocking, 0 optional); focused post-scribe/closure review `review-3.md` (nothing blocks closure; 0 blocking, 4 optional O1–O4 literal wording applied per D7 precedent; no finding continued the loop, so round 2 was not reopened).
- **`suite completa no realizada`:** feature inside epic 021. Motive: epic 021
  cadence (focused + proportional verification per feature; one ordinary full run
  at epic closure). Selection: focal 3 + audit selection 65 +
  `validate-consistency.sh` (182/183, only pre-existing F011) + git checks;
  limits: no claim outside that selection, no full-suite green, no installation,
  reinstall or cross-runtime adoption claim, no agent-behaviour claim.
- **Installation/publication:** product-root validation only; no installation,
  reinstall, deployment, publication, push, branch creation or epic closure.
  Repository local `main` observed 1569 commits ahead of `origin/main`; no
  action taken. Epic 021 stays open.

## Limits, dispositions and debt

- **Spec §10 `deferred-hardening` carried:** automation of branch creation and
  publication — excluded (would introduce executable behaviour and new
  permissions); branch naming conventions — excluded (not needed for a branch of
  its own; could compete with project conventions); secret scanners, hooks and
  remote controls — excluded (no automatic detection is promised; needs an
  independent contract); migration of active epics or modification of their
  history — excluded (scope is limited to new epics); simulations against real
  Git providers — excluded (no Git implementation is modified; publication out of
  mandate); exhaustive verification of installations and adapters — excluded (no
  installation, generation or runtime interface is modified); update of the
  general manual — deferred documentary debt (`CDAD_metodologia.md:1609,1705,2890`
  still describe integration into `main` and recommend squash on merge;
  resolution requires an orchestrator and competent decider disposition; the
  manual does not substitute the corrected operational instructions). No
  committed promise deferred.
- **Optional residue:** draft-review G1 (say "remote" for the integration base
  on first publication) and G2 (the epic's own branch "when it has one") accepted
  and incorporated in the GREEN wording inside PC-3/PC-2; F2–F6 closed in
  draft-002; result-review O1–O5 closed in round 2; no accumulation-unit residue
  carried. `021-008-technical-debt` may reconsider the documentary debt when its
  scope is specified.
- **Limits:** structural tests check stable concepts and location (English or
  Spanish within one section), not meaning — a correct wording using unexpected
  synonyms could fail (report, do not force the text), and text contradicting
  the rule while keeping the words could pass; the contextual review covers the
  current text. Agent behaviour is not judged; installed copies keep the previous
  rules until reinstall (outside mandate); reviewers used manual Route C
  validation, not automated `intake`; no push was made and no real tree was
  certified against a remote.

## Next

Feature closed under epic `epic-021-cycle-efficiency`. `021-008-technical-debt`
remains queued (its dependencies 021-006 and 021-007 are closed). The epic stays
open; its closure (integration review and one ordinary full-suite run) awaits
<owner>'s order. Nothing published, deployed, installed, pushed or branched.
