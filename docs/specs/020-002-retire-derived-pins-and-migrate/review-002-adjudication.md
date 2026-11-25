# Adjudication — review-002 (U4a, U4b, U5)

**Round:** result family, round 2/3 adopted. **Reviewer:** `claude-opus-5-5`
(separate session and different model from both implementers). **Reviewed
revisions:** `ee207957..631ddb9c` (U4a), `631ddb9c..0a0ea634` (U4b), U5 record
`c6d6a2ec`.

## Outcome per unit

| Unit | Reviewer | Orchestrator |
|---|---|---|
| U4a (PC-11/PC-12) | accepted, no blocker; F5/F6 minor | **accepted**, F5/F6 corrected under one bounded dispatch |
| U4b (supersession notes) | **not accepted**: F2/F3 state current behaviour wrongly | **accepted after correction**: both notes rewritten by the orchestrator (reserved materialization); additions-only preserved |
| U5 migration half (PC-13) | accepted, checked against the tree | **accepted** |
| U5 idempotency half | not established (F1) | **accepted after re-observation** on a real prepare; the withdrawn claim is kept as evidence of the error |

## Findings

### F1 — BLOCKING (on the claim). Accepted.
The reviewer is right and the code says so: the config and the render record are
written only through `_build_opencode_plan`, called only by
`_publish_generation`, which is reached from `_replace_packet` and the ordinary
`prepare` — never from `_record_dispatch`, whose branch returns before
`prepare()` runs. My observation was therefore vacuous: unchanged bytes were
certain regardless of the renderer.

**Disposition:** the claim is **withdrawn, not reworded**. `u5-migration-record.md`
now records the false attempt as false, and carries the real observation from
the next plain prepare (the review-fix packet), which did traverse
`_publish_generation` and left both artifacts with identical sha256 **and**
identical `mtime_ns`. The record now also carries, as F1 asked: the execution
identity, the accepted policy sha256, and the `path_policy` and
`temporary_roots` **values and** digests, all from the accepted snapshot; and the
installed agents source (`$HOME/.config/opencode/agents`, marker `06e8d770…`
unchanged between the two prepares).

### F2 — BLOCKING for U4b. Accepted and corrected.
The 005-011 amendment kept "(c) names what resolves it" while the status
docstring says `No repair is offered`. **Correction:** the note now says the
"qué lo resuelve" part is **superseded**, that the view names the divergent leg
and its cause from evidence only, and that it offers no repair because the check
knows none.

### F3 — BLOCKING for U4b. Accepted and corrected.
Both the 005-005 and ADR-020 amendments overstated the marker: the checker reads
only `version.txt` (`grep` for `manifest|source_version` returns nothing), and
the feature's own limit is that no marker attests a loaded session.
**Correction:** both notes now say the checker reads `version.txt`;
`source_version` stays installer metadata (D9) and is not read for the verdict;
and neither attests the version a loaded session holds.

### F4 — nit. Accepted and corrected.
005-004's clause (b) is now worded as a **confirmation** of PD-3's existing
resolution order, not as a supersession.

### F5 — minor. Accepted, dispatched.
`project-start.md:246` still says "four verdicts". One bounded implementer
dispatch (packet `…-implementer-green-006`) corrects it to three.

### F6 — minor. Accepted, dispatched.
The DRIFT rows of `orientation.md` and `project-start.md` omit the precondition
and the undersell of `UNKNOWN`. The same dispatch adds "all contributing markers
present" and that conflict lines stay visible under `UNKNOWN`. This is the
finding with the most practical consequence of the two: the guides the
orchestrator actually reads were the only surfaces missing it.

### F7 — minor. Accepted and corrected.
The raw `.cdad-execution/work/020-002-u5-after-1.json` is **annotated, not
rewritten**: the annotation says why `agents_in_config` was null (the record's
shape is `entries`) and why the ownership probe was empty (the hashes live under
`entries`). The record now states where the authoritative argv lives — each
prepare's `REQUEST.json` — and points to both saved stdout files.

### F8 — minor, OPTIONAL. Accepted as a real narrowing; disposed as deferred-hardening.
The B2 guard's manual-comparison scan now covers ±15 lines around the command
instead of the whole file. That narrowing is **deliberate**: re-anchoring the
oracle on the command was this orchestrator's instruction, and the finding it
guards lives in the version section. Spec §3's weakening rule lists other files
and does not include this one, which is why the reviewer himself offered this
disposition.

- **Residue:** an instruction to compare versions by hand outside
  `project-start.md` §10 would no longer fail the guard.
- **Promotion trigger:** if that guide ever gains a version-comparison passage
  elsewhere, the scan widens back to the whole file in the same dispatch.
- **Owed by:** test-writer, at the trigger.

## Other observations recorded, not converted into findings

- **`make validate` F011** (`install.sh --check` reports drift between this
  checkout and the HOME installation) fails before and after this feature, its
  cause is the undeployed changes, and **deployment is outside this mandate**.
  It is not a regression of 020-002 and is not claimed as evidence anywhere.
- **The reviewer disclosed** a `git checkout ee207957` / `git checkout main`
  cycle to establish that F011 was pre-existing. Verified afterwards: `HEAD` at
  `main`, working tree holding only this feature's own edits.
- **The installed CLI is a separate, stale copy.** Every packet of this feature
  before U5 was rendered by `~/.agents/skills/cdad-cycle/…`, which still carries
  the retired verb and re-published derived agents on each prepare. The packets
  were self-consistent (same binary rendered and validated them), so no role
  acted on a false instruction, and the extra copies were exactly what U5's
  migration retired. From U5 on, every prepare in this checkout uses the
  repository's copy. **Deploying the new code to the installed tree is the
  owner's decision and was not performed**; while it remains undone, any other
  project driven by the installed CLI still behaves as before 020-001/020-002.
  This is recorded as the feature's honest limit, not as a debt to fix inside it.

## Gate impact

- U4a: **accepted**; its two minor findings are in a bounded dispatch.
- U4b: **accepted after correction** — the corrected notes still show additions
  only against the closed bodies.
- U5: **accepted in both halves**, the second re-observed as F1 required.
- Nothing in this adjudication authorizes a new correction round beyond the one
  dispatch now in flight; if that dispatch returns a new blocker, it consumes
  round 3 of 3 and the remainder is adjudicated at the ceiling.
