# Focused re-review: 021-007-epic-branch-hygiene

**Dictamen: no BLOCKING findings. F1 to F6 are closed, with 2 new OPTIONAL findings.** This is a review, not an approval, and it does not authorize implementation.

- **Object reviewed:** `docs/specs/021-007-epic-branch-hygiene/spec.md`, draft-2, form `spec`. Its sha256 is `b6f2a3756994dc007e60a792a1b2924eeb42cd484bdb3da3cbaf985b7c004cfe`, recomputed and matching the contract.
- **Round:** this verifies draft round 1 of 2. The maximum is still provisional, and spec and plan share it.
- **Loop:** nothing here requires another correction, so **draft round 2 does not open** if G1 and G2 are accepted as optional. If the orchestrator orders a new corrective batch for them, that opens round 2, the last one ordinarily allowed.

## Closure of round 1

| Finding | Status | Evidence in the corrected spec |
|---|---|---|
| **F1** (blocking) | **Closed** | Both closure conditions are met; see below. |
| **F2** | Closed | Lines 83-88 and PC-3 define the initial and successive bases. The squash is prepared separately, local commits are kept and published history is never rewritten. G1 covers a remaining ambiguity. |
| **F3** | Closed | Lines 50 and 77, plus PC-6, require a short pointer beside the branch definition in E1, without restating the rule. |
| **F4** | Closed | Line 75 and PC-1 send an unknown base to the §5.6 confirmation, never silent inference. |
| **F5** | Closed | Lines 35, 125 and 161 cite `3-36,126-140`. Those ranges cover fast-forward, the next-publication base and permanent anonymization. |
| **F6** | Closed | Line 37 lists the manual, and I confirmed its three cited locations. Lines 111, 143, 174 and 197 treat the mismatch as debt, not as corrected. |

**F1 in detail**
- **Destination:** line 79 and PC-2 make the epic branch the destination in §5.5 and in the §5.6 base confirmation, including for a PR. Standalone features keep today's destination, and the epic branch reaches the integration base at closure.
- **Verification:** P1's acceptance forbids any remaining instruction that sends every epic feature to `main`. Its evidence and the stage 5 row in §7 now cover both sections.
- **Other consumers:** a search of `skills/` and `sources/` found no other instruction that sends an individual epic feature to `main`. `epic-closure.md:98` merges the epic branch itself, which is compatible.

## New findings

### G1. The first-publication base does not say "remote"
**Severity:** Consider · `Verdict: OPTIONAL` · `Bucket: m`

- **Evidence:** for an existing destination, `spec.md:85` requires the updated remote tip. For a new one, `spec.md:86` and PC-3 (line 117) say only "la base de integración correspondiente". That could be read as the local branch.
- **Consequence:** if local is ahead of remote, a squash built on the local base also uploads its unpublished commits. This repository is in that state, with local `main` 1569 commits ahead of `origin/main`.
- **Why it does not block:** the single-commit rule (lines 14 and 117) and line 92 already exclude that result. Here, the local policy also requires starting from the updated remote `main` (`publication-policy.md:13`).
- **Suggested move:** have stage 5 say "the updated remote tip of the integration base". GREEN can write this within PC-3 without changing the contract.

### G2. Epics already in progress without their own branch have no stated destination
**Severity:** Consider · `Verdict: OPTIONAL` · `Bucket: m`

- **Evidence:** line 79 sends every feature "perteneciente a una epic" to that epic's branch. However, resuming an epic creates no branch (line 75), and migrating active epics is excluded (line 194).
- **Consequence:** an epic opened before this rule may have no branch to receive its features. Epic 021 appears to be such a case: I found no evident development branch for it, and `021-008` is still pending.
- **Why it does not block:** the scope is explicitly limited to new epics, and §5.6 already requires confirming an unrecorded base with the user.
- **Suggested move:** in §5.5, refer to "the epic's own branch, when it has one". Otherwise, today's destination and the base confirmation apply. The orchestrator can also simply record the destination for `021-008`.

## Overall consistency

- **Two-owner design:** preserved. E1 owns the branch and stage 5 owns push preparation. Stage 5 applies the branch definition without creating a competing one.
- **README and local policy:** the adoption declaration remains in P3, and the policy stays protected and uncopied (I-4).
- **Authorized surfaces:** the four files are enough for all the corrections.
- **Verification:** the combined method, acceptance, evidence and limits are sufficient for P1 to P3. The controls in §7 are described as requirements, not as existing tests.
- **Authority and safeguards:** I found no implicit push permission and no loss of modes, gates, roles or closure options.
- **Minimality:** some repetition remains between §4 and the PCs, but not enough for a finding.
- **Maximum rounds:** it has a concrete justification and a declared status.
- **Current decisions:** I found no conflict in the rows of the decisions table that I read. In particular, agents still execute git and the user still approves (ADR-006).

## Abstentions

- **Contract projection digest:** I did not verify `c4b9db07…` (`spec.md:22`). Within `docs/`, it appears only in this spec and its earlier review.
- **Existing tests:** four test files mention stage 5 or epic discovery. I did not run them or judge whether they would accept the new wording; that belongs to the audit.
- **Agent behaviour:** the text cannot show whether agents will follow the instructions.
- **Full ADR comparison:** I read part of the decisions table, not every ADR.

## Role report

- **Modified files:** none in the repository. I wrote one temporary render to `/tmp/opencode/r2.md`.
- **Commit:** none created. The reviewed tree is at `445cec78`, and `docs/.cdad-state.json` was already modified.
- **Intake:** I validated Route C manually. I did not run `intake` because I had no verbatim file of the received message, so I do not claim automated validation of the dispatch.

In the commands below, `…` stands for the project root, execution context and packet paths named in the dispatch.

| Command | Result |
|---|---|
| `cdad_packet.py validate-request …` | rc=0 |
| `cdad_packet.py validate-packet …` | rc=0 |
| `cdad_packet.py render …`, then `cmp` with `PACKET.md` | both rc=0, byte-identical |
| `cdad_packet.py render … --route C` | rc=0; matches the received identification, compared by reading |
| `sha256sum docs/specs/021-007-epic-branch-hygiene/spec.md` | matches the contract |
| `git diff --stat f80ad1c4 HEAD` | only the state file, this spec and its review changed |
| `git rev-list --left-right --count origin/main...main` | `20 1569`, using the local remote reference without a fetch |

I also used read-only `cat`, `sed`, `rg` and `git` queries on the declared inputs and their consumers. **Suite completa no realizada:** this was a contextual draft review, and no tests were run.

**Next step:** the orchestrator records how G1 and G2 are handled, and the competent approver decides on the spec. I require no further draft verification for these bytes.