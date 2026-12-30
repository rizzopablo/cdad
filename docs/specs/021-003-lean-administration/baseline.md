# Baseline — administration measured on 021-001 and 021-002

Taken by the orchestrator on 2026-12-22, before any change, as an input for the spec.
Source of the session figures: the local OpenCode database (read-only), which is not in
the repository. Source of the rest: this checkout.

## Reads per role session

Tool calls and characters returned by tools. This is not tokens, and one command may
read several files. The first architect session of `021-001` was not measured.

| Unit | Session | Tool calls | Characters returned |
|---|---|---|---|
| `021-001` | plan-review-1 | 16 | 227,885 |
| `021-001` | draft-2 | 5 | 82,738 |
| `021-001` | plan-review-2 | 10 | 155,327 |
| `021-001` | green | 42 | 198,556 |
| `021-001` | review-1 | 10 | 177,310 |
| `021-001` | review-fix | 32 | 177,936 |
| `021-001` | review-2 | 6 | 77,504 |
| `021-001` | scribe | 18 | 179,908 |
| `021-001` | review-3 | 8 | 149,735 |
| `021-002` | draft-1 | 9 | 79,323 |
| `021-002` | plan-review-1 | 10 | 133,277 |
| `021-002` | draft-2 | 6 | 80,212 |
| `021-002` | plan-review-2 | 6 | 132,564 |
| `021-002` | green | 47 | 185,884 |
| `021-002` | review-1 | 11 | 147,578 |
| `021-002` | scribe | 20 | 162,391 |

Totals: `021-001` 9 sessions, 147 calls, 1,426,899 characters; `021-002` 7 sessions, 109 calls, 921,229 characters.

Every one of the 16 sessions ran packet validation or render commands. Reviewers and
architects usually ran `validate-request`, `validate-packet`, a full `render` compared
with `PACKET.md`, and a `render --route C`.

## Size of the living records

| File | Bytes | Note |
|---|---|---|
| `docs/.cdad-state.json` | 2,712,978 | `stage_history` holds about 2,289,000 of them |
| `docs/activeContext.md` | 628,073 | 92 second-level headings |
| `docs/progress.md` | 248,211 | |
| `docs/systemPatterns.md` | 161,391 | |
| `PACKET.md` of a role assignment | 6,714 to 9,868 | 17 packets |

The first three grow with every unit closed. (State and memory sizes taken after the
closure of `021-001`.)

## Records written per unit (021-001)

- 10 packets. For each: request, packet, staged text, receipt, bundle and copied part;
  most also have a continuity update and a materialization authorization.
- 17 `stage_history` entries (10 deliveries, 4 advances, 2 gates, 1 closure).
- 17 commits up to and including the closure.
- The same closing facts (product, gates, evidence, suite omission, debt) written in
  three places: `closure.md`, `activeContext.md` and `progress.md`.

## Failed preparations and re-dispatches

- `021-001`: three `prepare` calls for the first implementer packet were rejected for
  wrong arguments before any dispatch; no session was wasted. Re-dispatches caused by
  findings: one architect, one implementer and their two re-reviews.
- `021-002`: no rejected `prepare`. Re-dispatches caused by findings: one architect and
  its re-review.
