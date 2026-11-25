# U5 — migration of this checkout (PC-13), first actual prepare

**Recorded by:** the orchestrator, as the unit's own evidence. **Unit:** U5.
**Revision under test:** `0a0ea634` (U4b committed) with the working tree clean
except this feature's own state.

## What the migration is

PC-13 requires that the delivered code be **used on the product's own project**:
this checkout's own updated `prepare`, run for a legitimate next approved
request, must retire the intact manifest-owned copies and the manifest, publish
permissions without pins, and preserve everything it does not own. The
legitimate request was the next packet of this feature — the independent review
of U4a, U4b and this migration — so the prepare that published that packet is
the migration.

## A finding about how this feature was driven, recorded because it explains the state

Every packet of this feature before this one was rendered by the **installed**
CLI at `~/.agents/skills/cdad-cycle/scripts/cdad_packet.py`, not by this
repository's copy. The installed tree is a separate copy (sha256 `4db190be…`),
not a symlink, and it still carries the retired verb. Two consequences, both
measured:

- The packets were consistent among themselves (they were rendered and validated
  by the same binary), so no dispatch acted on a wrong instruction.
- That binary kept exercising the **old** publication path: it re-created the
  eleven derived copies and their manifest in this checkout, which is why they
  were present, dated the day of this work, with no `.opencode/opencode.jsonc`.

From this unit on, every `prepare` in this checkout uses the repository's own
`skills/cdad-cycle/scripts/cdad_packet.py` (sha256 `8304cef3…` at `0a0ea634`).
Deploying the new code to `~/.agents/skills/` is a separate owner decision and
was not performed.

## Before

Taken from the tree, not from a claim:

| Observation | Value |
|---|---|
| `.opencode/agents/` | 11 derived copies + `.cdad-derived.json` |
| Integrity | **11 of 11 intact**: each file's sha256 equals its `derived_sha256` in the manifest; **none locally edited** |
| Manifest sha256 | `d4147b4e0ac728861fedd9e9da322b4b762ab1222592e6529b3c6b95cea8f22a` |
| Manifest `source_dir` | `/home/<user>/.config/opencode/agents` |
| Manifest `source_version` | `06e8d77077d80de033a5fff26f6796973f82aaa9` |
| `.opencode/opencode.jsonc` | absent |
| Foreign files in `.opencode/` | none (the directory held only owned artifacts) |
| Claude Code artifacts in this checkout | none (`.claude/` has no agent files here) |

The precondition PC-13 names — "edited owned copies block the migration" — does
not apply: no copy was edited.

## The prepare

```text
python3 skills/cdad-cycle/scripts/cdad_packet.py prepare --project-root . \
  --role reviewer --substage review --objective … --input … (the review packet)
```

**rc = 0.** Packet `020-002-retire-derived-pins-and-migrate-reviewer-review-002`.

## After

| Observation | Value |
|---|---|
| `.opencode/agents/` | **gone** (the eleven owned copies and the manifest retired) |
| `.opencode/opencode.jsonc` | present, sha256 `3306d4586cb32707aada82478510eff5d31a0d4554633ca7db45cef014fdabec` |
| Agent entries in the config | 11 (`cdad-*`), each with a `permissions` block |
| Pins in the config | none: no `model`, no version, no `source_dir` (the only `models` hits are `**/models/**` resource globs inside permissions) |
| Operational render record | `.cdad-execution/opencode-agents.json`, sha256 `3888d8c399cb458c8e12316189a31a1c73beca571f0f297d3e9c1a514f7aa2c0` |
| Ownership hashes in the record | `entries`: eleven agent ids, each with its payload digest (identical for the opencode/odoo pairs, which share a body) |
| Foreign files / Claude Code artifacts | nothing existed to preserve; nothing else under `.opencode/` was touched |

The tree now contains exactly one file under `.opencode/`: the config.

## The two prepares' digests (PC-13's equality requirement)

Both resolved from the **accepted execution policy snapshot** in
`execution.json` (base64 of the policy accepted for
`exec-020-002-retire-derived-pins-and-migrate-001`), never from the current
`docs/cdad-policy.json`.

| Field | Value |
|---|---|
| Execution identity | `exec-020-002-retire-derived-pins-and-migrate-001` |
| Accepted policy sha256 | `bfcab391371da9f193ce63710c27edf41f079f4b4fb7786b98db4384025a3f71` |
| `path_policy` digest | `a0f552b9088c1846772b1035b5e954a1976a160e3110c9879ba03214f02e4880` |
| `temporary_roots` digest | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| `temporary_roots` value | `[]` |

Digest rule as PC-13 states it: sha256 of the UTF-8 JSON value serialized with
sorted keys, compact separators and no trailing newline. The equality of the
second prepare's digests is compared below, when the second prepare exists.

## Idempotency — the claim I first recorded was wrong, and this is the real observation

**Withdrawn claim.** This record first stated that idempotency had been observed
by `prepare --record-dispatch … --attempt-id attempt-074`. Review-002's F1
falsified it, and the code confirms the falsification: the config and the render
record are written only through `_build_opencode_plan`, whose only caller is
`_publish_generation`, which is reached from `_replace_packet` and from the
ordinary `prepare` — never from `_record_dispatch`, which returns in its own
mode before `prepare()` runs. Unchanged bytes after that command proved nothing.
The claim is withdrawn, not reworded.

**The real observation.** The next ordinary prepare — the review-fix packet that
follows review-002, run with the same accepted policy and the same installed
agents view — did go through `_publish_generation`, and it left both artifacts
untouched, down to the mtime:

| Artifact | Before | After | Equal |
|---|---|---|---|
| `.opencode/opencode.jsonc` sha256 | `3306d458…dabec` | `3306d458…dabec` | yes |
| `.opencode/opencode.jsonc` `mtime_ns` | `1795369976401414670` | `1795369976401414670` | yes |
| `.cdad-execution/opencode-agents.json` sha256 | `3888d8c3…aa2c0` | `3888d8c3…aa2c0` | yes |
| `.cdad-execution/opencode-agents.json` `mtime_ns` | `1795369976401414670` | `1795369976401414670` | yes |

**The render inputs, so the equality is inspectable** — everything below comes
from the accepted execution policy snapshot, not from the current
`docs/cdad-policy.json`:

| Field | Value |
|---|---|
| Execution identity | `exec-020-002-retire-derived-pins-and-migrate-001` (both prepares) |
| Accepted policy sha256 | `bfcab391371da9f193ce63710c27edf41f079f4b4fb7786b98db4384025a3f71` |
| `path_policy` | `documentation_roots ["docs"]`; `implementation_files ["install.sh"]`; `implementation_roots ["agents","skills","scripts","sources","build"]`; `test_roots ["tests"]`; `private_paths ["tests/.sensitive-patterns.local"]`; `documentation_files ["README.md","CDAD_metodologia.md"]` |
| `path_policy` digest | `a0f552b9088c1846772b1035b5e954a1976a160e3110c9879ba03214f02e4880` |
| `temporary_roots` | `[]` |
| `temporary_roots` digest | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` |
| Installed agents source | `$HOME/.config/opencode/agents` (the manifest of the retired copies recorded that directory, with `source_version 06e8d770…`); the checker still reports the agents marker `06e8d770…`, so it did not change between the two prepares |

Digest rule as PC-13 states it: sha256 of the UTF-8 JSON value serialized with
sorted keys, compact separators and no trailing newline. Both prepares' digests
are equal field by field; the values above are recorded so the equality can be
recomputed rather than trusted.

Raw observations: `.cdad-execution/work/020-002-u5-idempotency.json` (the
withdrawn one, kept as evidence of the error),
`…-u5-idem2-pre.json` and `…-u5-idem2.json` (the real pair),
`…-u5-policy-digests-1.json` and `…-u5-policy-digests-2.json`.

**Exact commands.** Both prepares' authoritative argv is their `REQUEST.json`
(role, substage, objective, inputs and scopes are exactly the arguments), with
the invocation form `python3 skills/cdad-cycle/scripts/cdad_packet.py prepare
--project-root . …`. The render stdout of the first is saved at
`.cdad-execution/work/020-002-review2-prepare.out` and of the second at
`.cdad-execution/work/020-002-fix2-prepare.out`. The migration prepare published
`020-002-retire-derived-pins-and-migrate-reviewer-review-002`; the idempotency
prepare published `…-implementer-green-006`.

## What this record does not claim

- It does not claim the installation (`~/.agents/skills/`) was updated: it was
  not.
- It does not migrate any other project: only this checkout.
- The CLI leg of the version check on this tree reports `UNKNOWN` (no
  `version.txt`), which PC-13 itself calls honest for an unmarked development
  tree and does not invalidate the migration.
