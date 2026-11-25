## Role report — test-writer, POST-AUDIT (packet `020-001-project-permissions-in-config-test-writer-post-audit-012`)

**Result: done.** The suite collects again; the affected 008-001 module passes. Commit `fe35ab40`.

### Baseline (before change)

```
$ python3 -m pytest -q tests --collect-only
ERROR collecting tests/test_008_001_home_xdg_isolation.py
tests/test_008_001_home_xdg_isolation.py:54: in <module>
    from test_005_005_t3_provenance import (
E   ModuleNotFoundError: No module named 'test_005_005_t3_provenance'
2213 tests collected, 1 error in 3.70s          (EXIT=2)
```

### Modified files

- `tests/test_008_001_home_xdg_isolation.py` (+23 / −7, one file only)

Change:

- Carried `AGENTS_SUBDIR`, `POLICY_REL` and `POLICY_DOC` into the module itself, byte-for-byte from `git show 02c6734b^:tests/test_005_005_t3_provenance.py`. They are the three symbols this module actually uses (lines 421, 430, 461, 463, 477, 514, 520).
- Removed the two imports that had **no use** in this module, rather than re-creating them: `make_adopted_root` (imported, never called) and `import test_005_005_t3_provenance as _provenance` (imported, never referenced; no side effects).
- No assertion, class, fixture or test name changed. No PD-12/PD-13/PD-14 test re-created.

### Verification (exact commands, post-commit)

```
$ python3 -m pytest -q tests/test_008_001_home_xdg_isolation.py
........                                                                 [100%]
8 passed in 9.26s                                (EXIT=0)

$ python3 -m pytest -q tests --collect-only
2221 tests collected in 3.33s                    (EXIT=0)
```

2213 → 2221 collected: the delta is exactly the 8 tests of `test_008_001_home_xdg_isolation.py` that collection could not reach before. Zero errors, so no other module imports the deleted file. Confirmed independently:

```
$ grep -rn "test_005_005_t3_provenance" tests/ --include=*.py
tests/test_008_001_home_xdg_isolation.py:61:# tests/test_005_005_t3_provenance.py, deleted when PD-12..PD-14 were retired
```

### Commit

```
fe35ab40 test(020-001): restore 008-001 fixture constants after the U7b1 retirement
 tests/test_008_001_home_xdg_isolation.py | 30 +++++++++++++++++++++++-------
 1 file changed, 23 insertions(+), 7 deletions(-)
```

### Limits

- No implementation code was read; the full suite was not run (collection-only was asked).

**Orchestrator verification:** `--collect-only` → **2221 collected, 0 errors**; the module → **8 passed**. The oracle's unused `hashlib` import is a pre-existing nit, not this fix.
