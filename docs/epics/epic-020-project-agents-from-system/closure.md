# Epic epic-020-project-agents-from-system — Closure

**Closed:** 2026-11-22. Approved by the CDAD orchestrator under <owner>'s
delegated HITL for the epic ("eres el dueño del proceso… hasta completar el
epic completo"), the same mandate that approved both specs and closed both
features.

## Summary

The owner reported that every project materialized the CDAD agents and recorded
a **version** there — and a **model** when someone edited them — although nobody
had asked to pin either. The epic removed both the materialization and the pin:
a project now declares only its permission rules in `.opencode/opencode.jsonc`,
the role body, mode and model come from the installation, and the version check
answers about the agents the runtime actually loads instead of about a project
record.

## Features delivered

| Feature | Closed | Contract |
|---|---|---|
| `020-001-project-permissions-in-config` | 2026-11-22 | `spec.md` `754da5eb…b62dd` |
| `020-002-retire-derived-pins-and-migrate` | 2026-11-22 | `spec.md` `73440893…384dee68` |

## Acceptance criteria (from the plan's Scope, the D17 and 020-002 amendments)

**In scope, delivered:**

1. **OpenCode declares only `agents.<id>.permissions`, derived from `docs/cdad-policy.json`; no `.opencode/agents/*.md` and no manifest.** ✅ Verified — 020-001 PC-1/PC-2/PC-3 and the live tree: `.opencode/` holds exactly `opencode.jsonc`, with eleven entries keyed only by `permissions`.
2. **The pin machinery retires: `project_model`, `source_version`, the `project` leg, the hand-modification rules.** ✅ Verified — 020-002 PC-1/PC-2/PC-5: the verb and the dead chain are gone (483 deletions, zero residual references), the checker has three legs and three verdicts, and the project leg, `NO-PROJECT-AGENTS` and `rc=4` no longer exist.
3. **Claude Code keeps its `.claude/agents` copies and its guard (D17).** ✅ Verified — untouched, and 005-004's amendment only adjusts the verdict count from four to three; the CC leg and its boundary stand.
4. **Migration of the product's own project, and the documentation/skill/prompt updates the removal requires.** ✅ Verified — 020-002 PC-11/PC-12/PC-13: thirteen operative surfaces rewritten, generated agents regenerated idempotently, and this checkout migrated by its own `prepare` with before/after and idempotency evidence.

**Out of scope, respected:**

- **Per-role models.** ✅ No model is chosen anywhere; the installed agent's model travels untouched.
- **Redesign of role contracts or permission semantics.** ✅ The `.opencode/agents/**` deny is preserved (D8 amendment), the parity delta stays exactly 020-001 PC-7's exception, and the frozen parity baseline is byte-identical.
- **Legacy-layout projects needing `layout-migration.md` first.** ⏸ Not attempted by design; the named refusal and the guide stay, and the migration guide is the declared path.
- **Publication or deployment.** ❌ **Not done, by decision** — carried as the first item of debt below.

## Brief retrospective

**What worked.** Measuring first: the pin's real cost was only visible after
reading the tree and the manifest, and the same discipline produced the U5
evidence. The audit was worth its cost in a way that is easy to underestimate:
it found that retiring the directory deny would break an approved contract
(006-005 PD-24), which **shrank** the feature instead of shipping a regression
disguised as cleanup. And the independent reviewer earned its keep twice — it
falsified an idempotency claim and caught two supersession notes that asserted
more than the code does.

**What got complicated.** Ceremony, mostly mine. Of U1's thirteen dispatches,
five died on defects in the orchestrator's packets, not on the work; two
dispatches were lost to one misapplied reference until the determination was
written down (D11). And the whole feature was driven by the **stale installed
CLI** until U5 measured it: that binary kept re-publishing the very derived
copies the epic removes, which is why the migration looked pending until the
end.

**Lessons.** One audit dispatch per unit, with every packet self-checked
(contract hash, scopes against the files the objective names, no premise
without a measurement). Never assert a property observed through a command that
cannot exercise it — `--record-dispatch` never reaches the renderer, so the
"pass" it showed was vacuous. And when developing the product, the installed
tree is a *different* copy: driving its own development with it silently
re-creates what the feature removes.

## Technical debt carried forward

- ~~Deployment, owner decision.~~ **Done on 2026-11-22 at the owner's request**:
  `install.sh` rc=0, `--check` PASS (420 artifact groups), `make validate` PASS
  (F011 was exactly the undeployed drift), and the **installed** checker reports
  `COHERENT` on all three legs at `b282a4f2…`. Recorded as v10 in
  `docs/runtime-adopted-version.md`. What remains of it: projects that still own
  derived copies retire them on their own next `prepare` (see below).
- **F8 — one guard's scan narrowed.** The B2 guard checks manual comparison
  around the command window, not the whole file. Promotion trigger recorded: if
  `project-start.md` gains a version-comparison passage elsewhere, the scan
  widens back in the same dispatch.
- **Inherited 020-001 deferred-hardening:** leading rules tied to OpenCode
  v2.3.0; no comparison of the renderer module between checkout and installation
  (D17 forbids a pin); the declared agents directory is trusted, not observed;
  alternate config filenames; runtimes other than the measured one.
- **Not migrated, by design:** external projects, and projects on the legacy
  `.cdad/` layout, which need `layout-migration.md` first.
- **Tooling gap found at this closure:** with the last feature closed, the state
  has no active feature, and `prepare --new-execution` refuses to bootstrap
  ("no active feature in state"). The epic-closure drafts therefore had to be
  produced **inline** by the orchestrator, declared, instead of by a scribe
  packet. The four drafts summarise already-approved evidence and decide nothing
  new, but the separation-of-roles step was lost for this closure and should be
  fixed in the epic tooling.

## Architectural decisions made

- **ADR-017 — activation per project on an isolated root** (amended by 020-001
  and 020-002): the adopted root supplies `skills`; OpenCode agents come from the
  installation; the check obeys the same view.
- **ADR-020 — single evidence policy and declared provenance** (amended by
  020-002): provenance lives in the installation artifact (`version.txt`), the
  project keeps none, and the marker attests no loaded session.
- **ADR-027 — entry through the compact view** (amended by 020-002): the entry
  decision stands; the promised resolution narrows to naming the divergent leg
  and its cause, with no repair offered.
- **No new epic-level ADR.** Every decision this epic made is recorded in the two
  features' `decisions.md` and carried into the three amendments above; adding a
  fourth document would restate them, not decide anything.
