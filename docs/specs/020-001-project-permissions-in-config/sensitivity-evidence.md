# Sensitivity evidence — PC-5 and PC-6 parity substitutes (2026-11-22)

The Consolidar rule requires a substitute to be green **and** sensitive: it must
fail when the behaviour it protects is absent. The originals
(`test_006_005_u3b_derived_temporary_permission.py`,
`test_006_005_u6fix7b_derived_strips_write.py`) are retired on this evidence.

Method: `git archive HEAD` into a throwaway tree (the product working tree was
not modified), one narrow mutation per test, the single parity test run against
the mutated tree with the same interpreter and fixtures.

## PC-5 — `test_pc5_write_ask_gives_the_edit_verdict`

Mutation: append the installed agent's `write` rules at the end of the built
block, after the D7 deny, so a `write: ask` shadows the `edit` verdict.

```text
/usr/lib/python3.13/unittest/case.py:732: AssertionError: 'ask' != 'deny'
FAILED tests/test_020_001_parity.py::ParityCase::test_pc5_write_ask_gives_the_edit_verdict
1 failed in 1.43s
```

Unmutated tree: the same test passes (it is part of the 30-passed focal run).

## PC-6 — `test_pc6_temporary_roots_policy_parity`

Mutation: pass an empty temporary-roots list to `_derived_maps` when the block
is built, so the declared temporary root stops being an `edit` allow.

```text
/home/<user>/<workspace>/projects/cdad/cdad/.cdad-execution/work/sens/tests/test_020_001_parity.py:80: AssertionError: PC-4/D6: the block of 'cdad-test-writer-odoo' is not the one the approved contract defines (reset -> leading -> derived -> D7 deny).
FAILED tests/test_020_001_parity.py::ParityCase::test_pc6_temporary_roots_policy_parity
1 failed in 1.48s
```

Unmutated tree: passes.

## Conclusion

Both substitutes discriminate their promise: removing the behaviour each one
protects makes it fail. Together with the RED history (both failed before U3,
commit `572f6bcc`), the Consolidar substitution is complete and the originals
may be deleted.
