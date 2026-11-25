Retomé el packet y completé la verificación y el commit. El caso nuevo está en **RED por la razón esperada**; los otros tres casos de delegación pasan. La regresión de 007-006 también pasa.

### 1. Delegación

```text
$ python3 -m pytest -q -p no:cacheprovider tests/test_020_001_delegation.py
F...                                                                     [100%]
=================================== FAILURES ===================================
________ DelegationCase.test_pc15_entry_without_installed_body_refuses _________

        self.remove_project_copies()
        self.assertTrue(block_entries(load_config(self.root), "cdad-test-writer"),
                        "fixture: the owned entry must exist")
        empty_source = Path(self._tmp) / "entry-without-body"
        empty_source.mkdir()
        self.set_agents_env(empty_source)
        empty_home = self.empty_user_home()
        fake = self.fake_runtime("pc15-entry-no-body", variant="succeeded")
        proc = self.run_opencode(fake, user_home=empty_home)
        out = self.envelope(proc, "PC-15 entry without body")
>       self.assertEqual(out["termination"], "blocked")
E       AssertionError: 'completed' != 'blocked'
E       - completed
E       + blocked

tests/test_020_001_delegation.py:92: AssertionError
=========================== short test summary info ============================
FAILED tests/test_020_001_delegation.py::DelegationCase::test_pc15_entry_without_installed_body_refuses
1 failed, 3 passed in 11.35s
```

Código de salida: `1`.

### 2. Regresión 007-006

```text
$ python3 -m pytest -q -p no:cacheprovider tests/test_007_006_withdraw_and_republish.py
.............................................................            [100%]
61 passed in 106.12s (0:01:46)
```

### 3. Commit

```text
[main 07c87126] test: require installed agent body for delegation
 2 files changed, 31 insertions(+), 14 deletions(-)
```

No se ejecutó la suite completa.
