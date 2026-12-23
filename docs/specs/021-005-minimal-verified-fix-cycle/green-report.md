## Role report — CDAD implementer, substage `green` (`021-005-minimal-verified-fix-cycle-implementer-green-001`)

### Intake validation (Route C, manual)

- Identification block matches `cdad_packet.py render --route C` (metadata: `packet_id`, `contract`, `sha256`, `execution_id`).
- `python3 <home>/.agents/skills/cdad-cycle/scripts/cdad_packet.py validate-request --project-root . --request .cdad-execution/packets/021-005-minimal-verified-fix-cycle-implementer-green-001/REQUEST.json` → **rc=0**
- `... validate-packet ... --packet .../PACKET.md` → **rc=0**
- `... render --request ... | diff - PACKET.md` → **identical** (`PACKET MATCHES RENDER`).
- Limitation: automated `intake` was not run because no verbatim file/stdin copy of the received message was available; manual Route C validation was used.

### Modification

Modified **`README.md` only**. All existing lines are untouched (0 deletions); the excluded defective example was not corrected and remains the sole failing offender (content unchanged, now at line 428). The Stage 5 `docs/systemPatterns.md` pointer was **not** created here — it remains a Stage 5 Memory Bank obligation, not a README pointer artifact.

Exact diff (79 insertions):

```diff
@@ -325,6 +325,85 @@ automatically or grant an implicit exemption.
   [bounded-review-cycles.md](skills/cdad-cycle/references/bounded-review-cycles.md).
   Neither inline execution nor a draft exemption replaces independent result
   verification.
+- **Post-closure findings.** When a defect is reported after a feature closure,
+  the orchestrator first evaluates this focused route. This post-closure
+  shortcut applies only when all six conditions hold: the cause is known and
+  supported by recoverable evidence; the affected consumers and correction
+  scope are identified and bounded; the required observable result is
+  unambiguous; no new design decision is necessary; no sensitive risk is
+  introduced; and a reliable existing test can demonstrate the reported defect
+  and its correction. The exclusions, competent per-use approval and ordinary
+  alternatives above still apply; these six conditions govern only this
+  shortcut. If a condition is false, unknown or becomes invalid, or on
+  uncertainty, changed scope or lost verification, stop the shortcut, record
+  the reason, preserve valid evidence, renew approval when required and
+  continue the existing applicable route at the earliest affected stage. The
+  originating feature stays closed and is recorded as provenance, not as a
+  reopened unit or a new authorization. An active unit may carry the correction
+  only when its approved contract covers it; otherwise open a competently
+  authorized unit through the existing mechanisms before dispatching the
+  correction, and stop the shortcut and escalate if none is available.
+  Eligibility never supplies authorization.
+- **Compact contract and dispatch.** The compact contract is the carrying
+  unit's one approved specification: an active unit uses its existing approved
+  specification when it covers the fix, while a unit opened for the fix uses
+  one compact Trivial specification. The ordinary correction dispatch pins that
+  one specification by path and digest and carries it through the existing
+  packet machinery; it is not a second specification, a replacement for
+  approval or a supplement to an unrelated unit's contract. Without a
+  separate duplicate diagnosis or parallel specification, the dispatch makes
+  the originating finding and evidence, the eligibility decision, the carrying
+  unit and its competent authorization, the exact correction boundary, affected
+  consumers and exclusions, the expected observable result and protected
+  verifier, existing failing evidence or the required pre-fix reproduction, the
+  assigned role, verification obligations and stop conditions recoverable. The
+  approved contract remains available in canonical form; do not alter a
+  rendered packet, insert instructions into an inert preamble, omit required
+  inputs or substitute an informal message for a required packet. Reuse valid
+  investigation and accredited diagnosis and test evidence instead of
+  dispatching another discovery or brainstorm solely to restate them, and
+  retain the applicable specification, draft review, approval and
+  correction-round requirements; missing investigation or evidence follows the
+  existing applicable route.
+- **Verification and implementation.** Verification retains the independent
+  test-writer, AUDIT and RED obligations of
+  [stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md) §"Routing by
+  verification method": map the existing verifier to the promised result and
+  reuse a suitable existing failing test unchanged rather than writing an
+  equivalent test to manufacture RED. Establish that the failure is
+  attributable to the promised defect, reusing an accredited run only under
+  [re-entry.md](skills/cdad-cycle/references/re-entry.md) §"Equivalence of a
+  registered run" and otherwise reproducing it before correction. Dispatch the
+  bounded correction to an isolated implementer who cannot modify the protected
+  oracle, run that same verifier against the correction for focal verification
+  and apply the proportional regression required by the
+  [evidence cadence for this repository](#evidence-cadence-for-this-repository),
+  then obtain independent result review of the product, its evidence and its
+  adherence to the approved boundary. Apply the existing correction and
+  re-review rules of
+  [bounded-review-cycles.md](skills/cdad-cycle/references/bounded-review-cycles.md),
+  then complete competent disposition and ordinary closure. Semantic-only work
+  continues through [stage-3-tdd.md](skills/cdad-cycle/references/stage-3-tdd.md)
+  §"Routing by verification method". A passing baseline, unrelated failure,
+  ambiguous diagnosis, unavailable test or inadequate oracle invalidates the
+  shortcut; do not fabricate failure, weaken the assertion, extend scope
+  silently or treat contextual review as executable evidence.
+- **Native recording and traceability.** For an eligible native child dispatch,
+  use the existing `record --recover-native` procedure from `021-004`
+  ([handoff-prompts.md](skills/cdad-cycle/references/handoff-prompts.md)
+  §"Native child result recovery (021-004)") when applicable: retain its
+  correlation data before dispatch and recover the completed result while its
+  packet is active. Staging is not reception or acceptance; complete ordinary
+  reception and its applicable checks before advancing. Record refusals
+  accurately and use an existing legitimate alternative when available, without
+  claiming automatic recovery or fabricating attribution; the other delivery
+  modes remain available. Keep the finding, authorization, applicable test
+  evidence, implementation revision, independent review, disposition and
+  closure recoverable through the existing normal records, citing existing
+  evidence instead of retranscribing it. No new mandatory artifact, schema, CLI
+  operation, role, mode or exemption is introduced. This repository-specific
+  procedure does not displace any existing focused, standard, complex, light,
+  legacy, packet, documentary, native or external execution option.
```

### Commands and outputs

Baseline before edit:

```text
$ python3 -B -m pytest -p no:cacheprovider -q tests/test_005_006_t6_owner_reviewfix.py tests/test_005_006_t4_readme.py
1 failed, 6 passed in 0.28s
FAILED ...::test_hallazgo_a2_cli_invocations_derived_from_skill_dir
AssertionError: ... README.md:349: orientation (`cdad_packet.py status`; see
```

After edit (focal + spec §6 proportional selection):

```text
$ python3 -B -m pytest -p no:cacheprovider -q tests/test_005_006_t6_owner_reviewfix.py \
  tests/test_005_006_t4_readme.py tests/test_014_001_suite_evidence_defaults.py \
  tests/test_013_001_criterion_coherence.py tests/test_013_002_live_inventory.py \
  tests/test_021_004_native_result_recovery.py
1 failed, 32 passed in 68.20s (0:01:08)
FAILED ...::test_hallazgo_a2_cli_invocations_derived_from_skill_dir
AssertionError: ... README.md:428: orientation (`cdad_packet.py status`; see
```

The offender list contains exactly one element — the original defective invocation. No new offender was introduced by the added text; the only failure remains the expected pre-correction defect.

```text
$ git diff --check                    → rc=0
$ git diff --numstat -- README.md     → 79  0  README.md
$ git diff HEAD^ HEAD --check         → rc=0
$ git diff --name-only HEAD^ HEAD     → README.md
$ git diff -- README.md | grep -E '^\+.*(cdad_[a-z_]+\.py|CDAD_INSTALL_ROOT)'
no cdad_*.py / CDAD_INSTALL_ROOT additions
```

Protected verifier unchanged: `tests/test_005_006_t6_owner_reviewfix.py` sha256 `f7f6b4a7595302599a1e686fedd0147b582a4e9802d013c99420901d08e6eb48`.

### Commit

```text
$ git add README.md && git commit -m "feat: document minimal verified fix cycle for post-closure findings" -- README.md
[main dcb99508] feat: document minimal verified fix cycle for post-closure findings
 1 file changed, 79 insertions(+)
```

- **Commit:** `dcb99508b1877918f44e1105aa08e4d7cb9b9f20`
- **Modified files:** `README.md` only. `docs/.cdad-state.json` was already modified before this task and remains unstaged.
- **No installation, push, reinstall or epic closure** was performed.
- **`suite completa no realizada`:** feature inside epic 021; the executed selection is the six modules above. No claim extends to the rest of the suite.