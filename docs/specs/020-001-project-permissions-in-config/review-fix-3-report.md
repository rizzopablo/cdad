### Resultado

`tests/test_004_002_t7_w2.py` quedó migrado al bloque de permisos y al registro de render. La comprobación W-2 excluye el reset esperado; los veredictos de lectura y edición se conservan.

- Comando: `PYTHONPATH=tests:. python3 -m unittest tests.test_004_002_t7_w2 -v`
- Resultado: **6/6 OK**
- Commit: `c4e49c9f` — `test: migrate W-2 checks to permission blocks`

### Delta de inventario (propuesta materializada por el orquestador)

Las ocho entradas de 020-001 se entregan con `path`, `assignments` (capability + contract recuperable, `scope: module`), `confidence`, `kind`, `rationale` (procedencia por docstring/PC) y `static_test_nodeids` estáticos del AST:

| path | capability | PC |
|---|---|---|
| tests/test_020_001_activation.py | generation-install-permissions | PC-9, PC-11, PC-13 |
| tests/test_020_001_delegation.py | dispatch-recovery | PC-15/D10 |
| tests/test_020_001_eval.py | generation-install-permissions | PC-4, PC-5 |
| tests/test_020_001_parity.py | generation-install-permissions | PC-4..PC-7 |
| tests/test_020_001_prepare.py | generation-install-permissions | PC-1, PC-2, PC-8, PC-10, PC-12 |
| tests/test_020_001_renderer.py | generation-install-permissions | PC-1, PC-3, PC-8, PC-10, PC-11 |
| tests/test_020_001_republish.py | generation-install-permissions | PC-14, PC-10 |
| tests/test_020_001_source.py | generation-install-permissions | PC-8, PC-16 |

Para `tests/install_backup_oracle.py`, el contrato recuperable es `docs/specs/009-001-installer-agent-overlay/spec.md` §9 (*always-deploy-with-backup*), que reemplaza `VERIFY`; PC-2 reserva esa excepción a `tests/_rf2_open_pause.py`.
