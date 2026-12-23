I've finished the checks on the README declaration and am writing up the verdict.

# Result review: 021-001 evidence cadence

**Object:** commit `6636531d` (`README.md`, +77 lines) against spec `9147645b…`
**Round:** 1 of 2, result family
**Dictamen: 1 blocking, 2 optional, 2 abstentions.** The cadence, reuse rules, figures and links are correct. One operating instruction that PC-8 requires is missing.

**Conclusion on D1: respected.** The declaration limits itself to this repository (`README.md:184-187`) and says adopting projects keep the general defaults. The commit changes no skill, role source, packet, policy, runner or test.

## Blocking finding

### B1. The ordinary run has no stated command or temporary-directory setting
**Verdict: BLOCKING | Bucket: h | Severity: Required | Axis: correctness**
**Provenance:** `README.md:213-223`, `README.md:244-256`; PC-8, last sentence of the paragraph after the command; Promise C acceptance criterion ("actionable command and environment").

- **Evidence:** PC-8 says that for the ordinary strategy, maintainers use "the same environment and pytest invocation with each half's explicit file list in place of `tests`". The README omits this. It gives `CDAD_TEST_TMP_BASE=/var/tmp/cdad-suite` only in the single-process command, then says that command is not the ordinary shape. The two-halves paragraph gives no command. Its "equivalent environment" compares the halves with each other, not with that command. The only multi-path form shown is the focused one, `python3 -m pytest -q`, without the variable.
- **Consequence:** a maintainer running the ordinary halves can reasonably leave the variable out, and the suite then uses `/tmp` (`tests/product_staging.py:43-52`). `docs/suite-maintenance.md:253-255` records a closure run that failed with 357 setup errors because `/tmp` was full. The advice to check the "chosen temporary directory" reduces the risk but does not tell the reader to set it for each half.
- **Move:** add one sentence to the strategy paragraph, for example: "Run each half with the command above, including `CDAD_TEST_TMP_BASE`, replacing `tests` with that half's file list."
- **Closure condition:** the README states that each half uses the same environment setting and pytest invocation, with its explicit file list in place of `tests`.

## Optional findings

### O1. The CI route names an inner step, not the gate
**Verdict: OPTIONAL | Bucket: h | Severity: Consider**
**Provenance:** `README.md:254-256`; `docs/ci-gate.md:15,33`; PC-11

The gate is invoked with `scripts/cdad-ci-gate.py --base <ref>`; `cdad-suite.py close --all` is its fifth step. Run alone, `close --all` skips the other gates, and it also requires `--evidence-root`. The text follows PC-11's wording and links to the right document, so it does not block.
**Move:** name `cdad-ci-gate.py` as the entry point and `close --all` as its internal pytest step.

### O2. "Its documented conditions" for `parallel` has no link
**Verdict: OPTIONAL | Bucket: h | Severity: Nit**
**Provenance:** `README.md:253-254`; `docs/systemPatterns.md`, ADR-043 row

The conditions are in `docs/specs/017-001-suite-performance/performance/parallelism.md`, which the declaration does not mention.
**Move:** link it.

## Contract assessment

| Promise | Category | Basis |
|---|---|---|
| A (PC-1 to PC-4) | Supported within declared limits | The table yields all four decisions. They match the approved plan, and authorization differs correctly between standalone feature and epic closure. |
| B (PC-5 to PC-7) | Supported within declared limits | It points to the equivalence owner and requires a named risk or invalidated evidence to repeat. It keeps retry limits and does not permit retrying until green. |
| C (PC-8 to PC-11) | **Failed on PC-8 (B1)** | PC-9, PC-10 and PC-11 are met. |
| D (PC-12 to PC-14) | README part supported; not yet closed | The `systemPatterns.md` pointer is due in Stage 5 and is not counted as a finding. |

**Factual accuracy**
- 73 min 47 s, 21 min 33 s, 52 min 14 s, 255 files, 2,211 passed, 5 skipped and 0 failed match the `020-002` closure.
- The 46–103 minute range matches `docs/ci-gate.md:69`.
- Both 020 closures support the reason given for using two halves.
- All linked files exist, and the cited section names are correct.

**Consumer compatibility (§2.2)**

| Consumer | Result |
|---|---|
| `docs/suite-maintenance.md` | Compatible unchanged. It governs selection and authorization. Its single-process command is explained by the README. |
| `docs/ci-gate.md` | Compatible unchanged. It does not require the gate at every feature closure. |
| `docs/systemPatterns.md` | No contradiction, but it does not yet lead to the local choice. |
| Role sources, common packet text, stage and epic references | Compatible. They say "recommended" at feature closure and allow a recorded omission. |

**Invariants:** no gate, approval or evidence obligation is replaced. Measurements, budget, inventory validation and test execution stay distinct.

**Other axes:** no security or performance issue. The section is long for a "short" declaration, but the contract requires most of its content.

## Abstentions

- **`systemPatterns.md` pointer:** not yet written. It needs its own focused check, including the rerun of `test_014_001` already noted in `execution.md`.
- **Decision table versus `docs/adr/`:** every row points to an existing file, but 12 ADRs have no row. This predates the change. Some of the 12 are still "Proposed"; I did not determine whether each omission is intentional.

## Evidence

- **Intake:** route C, checked manually because I had no verbatim file of the received message; automated intake is not claimed. The identification matched the canonical render. The execution context is schema version 2.
- **Commit reviewed:** `6636531dc0fd1f36a481d1f5156a02f319535063`. HEAD is `800bb91e`; since the reviewed commit only `docs/.cdad-state.json` changed.
- **Modified files by this role:** none. `docs/.cdad-state.json` was already modified when I started.

| Command | Result |
|---|---|
| `cdad_packet.py validate-request` / `validate-packet` | rc 0 / rc 0 |
| `cdad_packet.py render \| cmp - PACKET.md` | identical |
| `python3 scripts/cdad-suite.py validate` | **rc 0**, `status: ok`, 2,216 nodeids, 267 modules (Review-entry measurement) |
| `python3 -m pytest -q -p no:cacheprovider` on the five modules named in spec §5 | 23 passed in 0.51 s |
| Same, on `test_010_002_documentary_role_integration.py` and `test_008_005_ci_gate.py` | 48 passed in 61.66 s |
| Same, on `test_role_packet_consumers.py` (reads the README) | 5 passed in 9.86 s |
| `python3 scripts/cdad-doctrine-check.py --quiet` | rc 0 |
| `git diff --check 6636531d^ 6636531d` | rc 0 |

These tests show no regression in the selected modules. They do not detect B1, which comes from the contextual review.

**Full suite:** `suite completa no realizada`. The assignment limits this review to focused regressions, and the change is documentary. The selection is the eight modules above, so nothing is claimed about the rest.

**Next step:** B1 continues the correction loop and opens round 2 of 2 if accepted. The closing re-review needs only the B1 condition, the resulting README diff and the README regressions.