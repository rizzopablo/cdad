# Closure — 021-004-native-result-record

Closed on 2026-12-22 by the orchestrator under the HITL <owner> delegated for
`epic-021-cycle-efficiency` (`docs/epics/epic-021-cycle-efficiency/execution.md`, D8).

## Delivery and gates

- **Delivered:** native OpenCode result recovery without retranscribing FINAL TEXT.
  `cdad_dispatch.py record --recover-native` reads the finished child's final text from
  the configured session store (`session_part` text parts of the last assistant message,
  `ordinal` order, no normalization), binds it to the unique attempt line, packet, child,
  parent, agent and instant, requires a successfully terminated child, and stages it
  through the existing attempt/registration and reception path. It refuses ambiguous,
  incomplete, stale, failed or contradictory captures with no effects. The explicit
  `--native-result` mechanism, attempt-only mode, absent-config recording, external
  dispatch, server/standalone and both packet routes remain available. Commits:
  `acf108c5` (feat, 4 files), `c833b6ab` (fix after review, 3 files); tests:
  `7010984b` and `e9027d78` (`tests/test_021_004_native_result_recovery.py`, 10 tests).
  Guidance: `skills/cdad-cycle/references/cli-delegation.md` and `handoff-prompts.md`.
- **Spec:** approved after draft review round 1/3 (`plan-review.md` B1 closed in
  `plan-review-2.md`), sha256 `a15a2fd0e42f001b18bd7ea4941584234ac0bf7067e2f770d67cd7871db64b5f`.
- **Audit:** one pass, 377 existing tests Mantener, no POST-AUDIT; 8 Añadir for RED
  (`test-audit.md`); B1/O1 correction added 2 tests.
- **Result:** Stage 4 review round 1/3 (`review.md`) found B1 blocking (a later turn was
  accepted); corrected and closed in `review-2.md` (0 blocking). O1, O3, O6 applied;
  O2 recorded as accepted behaviour, O4 and O5 carried below. All PC-1..PC-7 supported
  within declared limits.
- **Memory Bank:** `docs/activeContext.md` and `docs/progress.md` entries materialized
  following the lean closing evidence convention; ADR-047 accepted (delegated HITL D11)
  and indexed in `docs/systemPatterns.md`.

## Verification

- **Focused:** `tests/test_021_004_native_result_recovery.py` — **10 passed** (orchestrator
  rerun 45.02 s; reviewer 52.52 s; commit `c833b6ab`).
- **Proportional regression:** audit selection **126 passed, 2 skipped**; native/dispatch
  selection **110 passed** (reviewer reproduced 10 + 100).
- **Structural:** `cdad-suite.py validate` rc=0 (2226 nodeids, 268 modules, inventory
  updated with 10 nodeids); `cdad-doctrine-check.py` OK (reviewer); `git diff --check` rc=0.
- **Semantic:** independent contextual review of PC-7 guidance and observed store
  representation in `store-observation.md` (one OpenCode 2.6.7 server-mode host, facts 1–6).
- **`suite completa no realizada`:** feature inside an epic. Motive: epic 021 cadence
  (focused + proportional per feature, one ordinary full run at epic closure). Selection:
  the focused module and proportional selections above. Limits: no full-suite green and
  no live-runtime compatibility claim (`session_part` fixture shape is the observed one).

## Debt and optional dispositions

- **O2 (same child under two attempts):** accepted behaviour; the recovered attempt is
  the correctly bound one, and the guidance deliberately uses a fresh attempt id when
  recovery is impossible. No change.
- **O4 (traceback instead of diagnosis for text that cannot be encoded):**
  deferred-hardening; no durable effects, rare case, diagnosis quality only.
- **O5 (several reads without a shared transaction):** deferred-hardening; no harmful
  interleaving found, later turns are refused by the message checks.
- **Spec §6 deferred-hardening carried:** automatic child/store discovery (excluded);
  other runtime adapters, older inline assistant content and undocumented formats
  (deferred); live compatibility/performance/crash campaign (deferred); new transactional
  ledger or cryptographic provenance (excluded). No accumulation unit residue admitted.
- **Limits:** Route A recovery is exercised by fixtures only; live end-to-end recovery on
  a real store was not run; the observation is one host/version.

## Next

Feature closed under epic `epic-021-cycle-efficiency`. The epic stays open; its closure
(integration review and one ordinary full-suite run) awaits <owner>'s order. Nothing
published, deployed or installed.
