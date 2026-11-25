## Role report — DRAFT-004

Bounded correction (draft round 4 of ceiling 4, authorized after exhaustion by
the ceiling adjudication for N2). One substantive change: U3's focal command
lists `tests/test_020_001_parity.py` once.

- Changed lines: 3 (Status → DRAFT-004), 60 (U3 focal command), 151 (current
  dispatch paragraph). No other line changed; `spec.md` untouched.
- Structural validators: `_plan_tasks_from_contract`, `_check_plan_tasks`,
  `_check_plan_validation_plan` → `OK`.
- `pytest --collect-only` verification: the corrected selection (without the
  not-yet-existing `tests/test_020_002_retirement.py`) collects **17** tests,
  including all **6** of `tests/test_020_001_parity.py`.
- Files modified by this role: none. Commit: none. `git diff --check` rc=0.
- Suite completa no realizada: this is a draft correction; the closing
  mechanical check is the adjudicated verification.

`plan.md` SHA-256: `01c2f240afae16321e855811d698d4a70a60b66cc96ee6159bedf49628abb6fd`

**Orchestrator verification:** materialized from FINAL TEXT gives exactly that
hash; `diff` against DRAFT-003 shows only lines 3, 60 and 151; the corrected
command collects 6 parity tests (previously 1).
