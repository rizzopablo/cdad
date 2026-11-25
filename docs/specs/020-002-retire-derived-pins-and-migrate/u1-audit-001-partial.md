# test-audit.md — U1, parcial (ronda 1 de la familia audit)

**Estado: bloqueado; no autoriza RED ni el retiro de tests.** La validación manual de ruta C confirmó que `REQUEST.json` y `PACKET.md` coinciden con el render canónico y que la identificación recibida coincide con el render de ruta C. No pude alimentar al comando `intake` una captura nativa y literal del mensaje recibido; por tanto, **no afirmo validación automatizada del dispatch recibido**.

## Alcance y límite

El objetivo exige aplicar `docs/suite-maintenance.md` y ejecutar `python3 scripts/cdad-suite.py validate`, pero ni ese documento ni `scripts/` están en el read scope declarado. Detuve esa parte sin buscar sustitutos ni ejecutar el script. También queda pendiente completar el mapa individual de todos los tests y helpers solicitados.

El contrato propone un máximo de tres rondas de auditoría por unidad, sujeto a adopción; el paquete no identifica el número de ronda ni acredita ese techo como adoptado. El orquestador debe aclararlos. Tras completar la auditoría se requiere revisión independiente y aprobación; al techo corresponde adjudicación, no una ronda adicional automática.

## Hallazgos y disposiciones preliminares

Las disposiciones siguientes **no constituyen todavía un mapa completo aprobado**. PC se refiere a 020-002 salvo indicación contraria.

### Republicación 020-001

- `tests/test_020_001_republish.py:51`, `:82`, `:101`: **Retirar, condicionado**. Las tres pruebas dependen de la interfaz de republicación retirada por PC-1. La idempotencia de prepare sobre bytes y mtimes permanece en `tests/test_020_001_renderer.py:318`; la conservación de claves y agentes ajenos en `:360`, y el retiro/rechazo de huérfanos en `:257`. La actualización de permisos ante cambio de fuente en `:101` necesita aún una referencia recuperable equivalente para prepare, o reubicación antes del retiro. No se ha demostrado que pueda retirarse íntegra sin pérdida.
- `tests/_020_001_support.py:143` `run_republish`: **Retirar, condicionado** a verificar todos sus consumidores autorizados. Los helpers compartidos de prepare, configuración y fuentes no se retiran por asociación; por ejemplo `append_agent_rule` en `:254` también se importa en `tests/test_007_006_withdraw_and_republish.py:91`.

### Withdraw y pruebas mixtas 007-006

- `tests/test_007_006_withdraw_and_republish.py:798`, `:888`, `:927`, `:954`, `:1192`, `:1211`, `:1249`, `:1583`, `:1621`: **Mantener**. Protegen respectivamente retiro y nueva preparación, elegibilidad, señales de efectos, continuidad y evidencia, continuidad ausente/ajena/inválida, replay, flags ajenos, rollback y suspensión por unidad. Son promesas de withdraw que PC-1 conserva.
- `:1272`, `:1325`, `:1362`: **Retirar, condicionado**. Sus operaciones de republicación y reparación del pin están supersedidas. La conservación de archivos ajenos tiene cobertura en `tests/test_020_001_prepare.py:129` y `tests/test_020_001_renderer.py:360`; la idempotencia de prepare, en `tests/test_020_001_renderer.py:318`. La equivalencia de **cada** guarda y variante transaccional de `:1362` aún no está acreditada: reubicar cualquier obligación vigente única antes de retirarla.
- `:1391`: **Extender/modificar**. Conservar situación `packet-prepared`, `validate-packet` y ruta tras withdraw; sustituir la premisa `NO-PROJECT-AGENTS` por evidencia vigente. La coherencia de instalación corresponde también a U2; coordinar sin anticipar su implementación.
- `:1440`: **Extender/modificar**. Conservar rechazo y replay de withdraw en unidad suspendida, registro y proyección; retirar solo las aserciones de republicación.
- `:1496`: **Sustituir, condicionado**. La composición de dos órdenes con republicación ya no existe; conservar explícitamente retiro durante una discrepancia de instalación, continuidad, integridad del paquete y prepare posterior. El sustituto de comportamiento vigente requiere ejecución verde y sensibilidad antes de retirar el original. La construcción exacta del drift queda abierta hasta acreditar el contrato e interacción con U2.
- Helpers exclusivos `_assert_republish_surface` (`:189`) y `_republish` (`:216`): **Retirar solo después** de resolver todos los tests mixtos. La clasificación individual de los demás helpers sigue abierta.

### Lazy HOME y regresiones protegidas

- `tests/test_008_001_home_xdg_isolation.py:468` y la sonda `:415`: **Sustituir la sonda**, no la promesa. Según la spec §3, usar `_opencode_agents_sources` para demostrar que la fuente sigue el HOME vigente al momento de la llamada; preservar las demás obligaciones de aislamiento. El destino debe demostrar verde y sensibilidad antes de retirar el original.
- `tests/test_020_001_renderer.py:387`, junto con la comprobación de tokens en `:106`: **Mantener**. Protegen que el registro operacional no contenga modelo ni metadatos de versión; retirar esa negativa debilitaría PC-2.
- `tests/test_020_001_prepare.py`, `test_020_001_source.py`, `test_020_001_renderer.py` y `test_005_005_t4_integration.py`: **Mantener provisionalmente**, sin presumir que una disposición de módulo sustituya el mapeo individual requerido. Falta revisar cada test y sus helpers en detalle.

## Cobertura nueva propuesta — pendiente de aprobación

1. `tests/test_020_002_retirement.py::test_republish_interface_is_rejected_without_writes` — **PC-1**. Sobre un proyecto aislado, verificar ayuda sin el verbo, invocación con rechazo de parser `rc=2` y árbol/bytes/mtimes sin cambios. Fallaría mediante aserción si el verbo siguiera disponible o escribiera. Sin esta protección el usuario podría seguir invocando la interfaz retirada.
2. `tests/test_020_002_retirement.py::test_prepare_writes_permissions_without_project_agent_pins` — **PC-2**. Prepare válido con fuente aislada; verificar permisos y registro hash-only, sin copias o manifiesto generado ni metadatos de modelo/versión prohibidos. La contribución exacta frente a `test_020_001_prepare.py:94` y `test_020_001_renderer.py:65,387` **todavía debe establecerse**: si ya protegen toda la promesa, reutilizar o extender, no añadir un duplicado.

La eliminación de la cadena interna y la conservación de lectores de migración requieren la revisión independiente de referencias indicada por la spec; estos tests públicos no prueban por sí solos esa eliminación.

## Inventario y evidencia pendiente

**Delta de altas: abierto**, no materializable con seguridad hasta resolver si el segundo test aporta protección nueva y consultar la convención de inventario fuera del scope. No se ejecutó el comando de integridad; no se afirma suite verde ni completa.

**Cambios y commit:** ninguno. No se leyó código de implementación.

**Comandos ejecutados:** `cdad_packet.py --help`, las ayudas de `validate-request`, `validate-packet` y `render`; `validate-packet` y `render --route C` para el paquete identificado; búsquedas `rg` limitadas a los tests declarados. `validate-packet` terminó con éxito y el render de ruta C coincidió con la identificación recibida.
