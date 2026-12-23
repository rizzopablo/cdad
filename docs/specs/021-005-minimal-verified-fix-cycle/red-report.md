# 021-005: independent pre-fix report (test-writer, after the README extension)

## Verdict
- **PC-8 is met.** On the revision that has the README procedural extension but not the example fix, the unchanged focal test fails with an `AssertionError` for the reported defect. Its only offender is the orientation example, now at `README.md:428`.
- **No new offender.** Within what this test can detect, the added procedural text introduces none.
- **The unchanged verifier is fit to check the later correction**, with the PC-10 limits listed below, which contextual review must cover.

## Intake
- **Route:** C, with a v2 execution context.
- **Manual validation:**
  - `validate-request` and `validate-packet` both returned rc=0.
  - A fresh render from `REQUEST.json` is byte-identical to `PACKET.md`.
  - The route C identification matches the dispatched JSON values.
- **Limitation:** automated `intake` was **not** run. I had no verbatim copy of the received message to pass to it, and I did not retype one.

## Identity
| Item | Value |
|---|---|
| Commit tested (HEAD) | `beaabbdaf90e4247e14ac2d3f6c2ed67691691fa` |
| Extension commit | `dcb99508b1877918f44e1105aa08e4d7cb9b9f20` (`README.md` only, 79 insertions, 0 deletions) |
| README blob (working tree, HEAD and `dcb99508`) | `894e2dc23cc69a990c21da6c47f6f1a79c796a4f` |
| Protected test sha256 | `f7f6b4a7595302599a1e686fedd0147b582a4e9802d013c99420901d08e6eb48` (same as in the audit) |
| Protected test blob (same at `20b52bc4`, HEAD and working tree) | `e60d6b2180adc8342b951f4e5807d5824d209e5d` |
| Spec sha256 | `e130bf87469cd7a231a437d9b502a2f86d2c215ef6066778eca2a61c747b8d1b` (matches the contract) |

## Commands and results
All runs used `PYTHONDONTWRITEBYTECODE=1`, from the product root.

**1. Focal test:** rc=1, `1 failed in 0.10s`
```
python3 -m pytest -p no:cacheprovider -q "tests/test_005_006_t6_owner_reviewfix.py::test_hallazgo_a2_cli_invocations_derived_from_skill_dir"
```
```
E  AssertionError: HALLAZGO A2 violado: invocaciones del CLI en el cableado sin la ruta derivada del directorio de la skill cargada (oráculo `<skill-dir>`): README.md:428: orientation (`cdad_packet.py status`; see. Cada invocación debe escribirse con el marcador explícito `<skill-dir>/scripts/cdad_*.py` (...)
E  assert not ['README.md:428: orientation (`cdad_packet.py status`; see']
tests/test_005_006_t6_owner_reviewfix.py:157: AssertionError
```

**2. Surrounding module:** rc=1, `1 failed, 4 passed in 0.14s`
```
python3 -m pytest -p no:cacheprovider -q tests/test_005_006_t6_owner_reviewfix.py
```
The only failure is the focal test, with the same assertion. The check that the wiring names no install-root variable is among the four that pass.

**3. README regression:** rc=0, `2 passed in 0.10s`
```
python3 -m pytest -p no:cacheprovider -q tests/test_005_006_t4_readme.py
```

`git diff --check` returned 0.

## Why it is the same defect
- The test collects every offender in the wiring files before asserting, and the list has exactly one entry.
- The quoted text is the same as in the initial baseline, where it was at line 349.
- The only README change since `20b52bc4` is one block of 79 lines inserted after line 327, and 349 + 79 = 428.

## Mapping
- **PC-8:** the evidence above gives the revision, offending line, assertion and command. This run is separate from the initial baseline and does not reuse it.
- **PC-10:** the same unchanged test must pass after the correction. A pass does not by itself show that:
  - the `status` operation is kept (deleting the invocation would also pass);
  - the example agrees with `skills/cdad-cycle/references/orientation.md:25`, which I did not read;
  - the `scripts/` segment is exactly right;
  - no second bare invocation sits on the same line as a correct `<skill-dir>` path, because the check works line by line.

## Scope and limits
- **Modified files:** none. No tests were added, edited or deleted.
- **Commit:** none, since this was a read-only run.
- **Working tree:** ` M docs/.cdad-state.json` is the only entry in `git status`. I did not touch it.
- **Isolation:** I did not open `README.md` or any implementation file. I saw only the line quoted in the test output, plus hashes, line counts and hunk positions from Git.
- **Suite completa no realizada** (feature-level cadence). I ran only the selections above, so this says nothing about the rest of the suite.