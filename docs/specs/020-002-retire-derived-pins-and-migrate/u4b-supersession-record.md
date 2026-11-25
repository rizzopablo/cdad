# U4b — supersession record

**Artifact:** `supersession-record` (`020-002-supersession`). **Produced by:** the
orchestrator, under the supersessions the approved spec declares in its §3.
**Unit:** U4b. **Revision:** `0a0ea634` (notes) with the review-002 corrections
committed afterwards.

The form is the one this repository already uses for a closed document: an
**amendment section appended** to it, never a rewrite of its approval body. Two
of the targets already carried an `Amendment — 020-001` section, and the 020-002
note follows it in the same shape.

## Where each note landed, and what it declares

| Document | Section added | What it declares |
|---|---|---|
| `docs/specs/007-006-withdraw-and-republish/spec.md` | `## Enmienda 020-002` | `### Republicar` and its model handling retire with the verb; the second bullet of `### Orientación y versión` retires (no `resolution` for a project divergence); withdraw, its continuity, refusals and invariants stand |
| `docs/specs/005-011-common-entry/spec.md` | `## Enmienda 020-002` | The project leg and its repair are superseded, including the "qué lo resuelve" part of (c); entry-first, next-action, root resolution and the prepared/dispatched routing stand |
| `docs/specs/005-004-claude-code-roles/spec.md` | `## Enmienda 020-002` | PD-3 and the CC boundary stand; four verdicts become three; the registry-then-global resolution is **confirmed**, not superseded |
| `docs/specs/005-005-adoption-coherence/spec.md` | `## Amendment — 020-002` | No command reconstructs a project-side origin and no project record is left to compare; the checker reads `version.txt`; `source_version` is installer metadata (D9) and attests no loaded session |
| `docs/specs/003-006-runtime-adoption/spec.md` | `## Amendment — 020-002` | `prepare` and the checker consult one view (explicit variable, else XDG then HOME, realpath dedup, XDG wins); the adopted root is not an agents source; §2.2 otherwise unchanged |
| `docs/specs/008-001-home-xdg-isolation/spec.md` | `## Enmienda 020-002` | PC-2's lazy-HOME promise stands; only the helper hook moved to `_opencode_agents_sources`; the two precedence clauses are superseded by 020-001 D11 |
| `docs/specs/005-003-orientation-reduction/spec.md` | `## Enmienda 020-002` | PD-4's absence-versus-incoherence distinction stands; only `NO-PROJECT-AGENTS` and the republish remedy retire |
| `docs/specs/006-005-native-path-parity/spec.md` | `## Enmienda 020-002` | **Preservation, not supersession**: PD-24, O-4 and INV-16 untouched; the deny retirement is withdrawn; the symbols its evidence cites are marked as removed with the behaviour intact |
| `docs/specs/020-001-project-permissions-in-config/spec.md` | in §7, after the paragraph that closes the list | The last pending item is **withdrawn** (D8 amendment) with its reason; PC-4/I-2 keeps exactly its PC-7 exception; the list is preserved as history; PC-14 and its republish caller retire |
| `docs/adr/ADR-017-activacion-por-proyecto-raiz-aislada.md` | `## Enmienda 020-002` | The checker obeys 020-001 D11 as well; the adopted root keeps `skills` only; the project leg retires |
| `docs/adr/ADR-020-politica-unica-de-evidencia-y-procedencia-declarada.md` | `## Enmienda 020-002` | Provenance lives in the installation (`version.txt`); `source_dir`/`source_version` are installer metadata; the marker attests no loaded session |
| `docs/adr/ADR-027-entrada-al-proceso-por-la-vista-compacta-en-skills-y-prompt-del-orquestador.md` | `## Enmienda 020-002` | The entry decision stands; the promised resolution narrows to naming the leg and cause; RD-a retires for OpenCode, which no longer holds derived copies |
| `docs/epics/epic-020-project-agents-from-system/plan.md` | `## Amendment — 020-002` | Owned-OpenCode acceptance, the single declared parity exception, and migration of the actual checkout — in place of "the first prepare refreshes it" |

## What was not touched

- Every closed approval body, `Status:` line and historical hash: the notes are
  appended, and the only in-body note (020-001 §7) sits **after** the item it
  qualifies, leaving the item itself verbatim.
- `layout-migration.md`: outside this unit, and its legacy-layout write refusals
  are asserted intact by review-002's check (A).
- Memory Bank: its present-tense entries follow their normal scribe/approval
  route at closure, not this unit.

## Verification

`git diff --numstat` against the pre-U4b baseline `ee207957`, per document:

| Document | Added | Deleted |
|---|---|---|
| `007-006` | 23 | 0 |
| `005-011` | 23 | 0 |
| `005-004` | 19 | 0 |
| `005-005` | 14 | 0 |
| `003-006` | 12 | 0 |
| `008-001` | 20 | 0 |
| `005-003` | 16 | 0 |
| `006-005` | 19 | 0 |
| `020-001` | 12 | 0 |
| `ADR-017` | 13 | 0 |
| `ADR-020` | 15 | 0 |
| `ADR-027` | 21 | 0 |
| epic plan | 27 | 0 |

Zero deletions in all thirteen: an approval body that loses a line is a
different approval, so the record shows none. The 200-test guard selection over
the documents these files belong to (14 files) passed after the notes landed,
and review-002 re-checked each note against its document and against the code.
