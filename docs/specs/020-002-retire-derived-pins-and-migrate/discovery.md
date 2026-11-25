# Role-report — Discovery de 020-002

**Resultado:** el alcance está identificado. No redacté la spec ni modifiqué archivos. La mayor parte del trabajo pendiente es retirar código muerto y orientación obsoleta; **la migración segura y la procedencia de Claude Code deben conservarse**.

## 1. Validación y límites

Ruta C validada manualmente:

- `REQUEST.json` y `PACKET.md` pasan sus validadores.
- `PACKET.md` coincide byte a byte con el render canónico: **9126/9126 bytes**.
- El contrato tiene el SHA-256 recibido: `662135ac2b4b924f481ce124322c2c6fac9f79f7dade7ea68c2109d148fcc2af`.
- El contexto es **v2** y la identificación recibida coincide con `render --route C`.

**No ejecuté `intake`:** no había captura nativa del mensaje.

Fuentes examinadas: repositorio permitido, revisión `20d845639194e155c7fd4283fdec9c03793d7656`, más los archivos locales indicados por el paquete.

## 2. Decisiones que ya gobiernan el trabajo

- **D4:** 020-001 ya retiró las copias OpenCode propias y su manifiesto dentro de la publicación de permisos.
- **D17:** Claude Code conserva `.claude/agents`, guard y procedencia de raíz adoptada. OpenCode toma sus agentes de la vista global del runtime.
- **Un solo renderer:** 020-002 elimina escritores antiguos, no crea otro.
- **Pendientes expresos de 020-002:** pata `project`, código de modelos/versiones locales, retiro de `republish-agents`, documentación/prompts y deny sobre `.opencode/agents/**`.
- Publicación y despliegue siguen fuera.

## 3. Inventario técnico y disposición propuesta

### A. Constructor antiguo de copias y pins — **retirar**

En `skills/cdad-cycle/scripts/cdad_packet.py`:

- `:4887-4900`: `_derived_source_dir` conserva la precedencia antigua variable → raíz adoptada → HOME.
- `:4903-4975`: cálculo de versión, lectura del `source_dir` anterior y aviso de contradicción.
- `:5294-5398`: reconstrucción y serialización de agentes completos.
- `:5401-5480`: lectura/escritura de `model:` y `_project_models`.
- `:5483-5500`: retiro de nombres obsoletos durante la antigua derivación.
- `:5503-5566`: `_build_derived_payloads` construye copias y manifiesto con `source_dir`, `source_version`, hashes y `project_model`.

**Comprobación estática:** `_build_derived_payloads` tiene **cero referencias de lectura**; el flujo vigente llama `_build_opencode_plan`.

Propuesta: retirar esa cadena y sus constantes/helpers exclusivamente dependientes. **No borrar todo lo llamado `derived`.**

### B. Lectura de agentes instalados y construcción de permisos — **conservar y ajustar nomenclatura**

- `:4978-4983` carga de archivos instalados; `:5053-5155` mapas; `:5199-5291` parsers; `:5602-5637` resolución vigente; `:5640-5655` F6; `:5682-5736` paridad; `:5787-5863` plan vigente.
- Se dejan, salvo comentarios y nombres que describen publicación de copias inexistentes.

### C. Deny de `.opencode/agents/**` — **retirar de los mapas**

`cdad_packet.py:5077` define el patrón; se añade en `:5115`, `:5137` y `:5146`. Debe desaparecer esa protección del artefacto retirado, conservando política, locators, barreras de tests/privados y el deny del nuevo config (`:5734-5735`).

**Consecuencia verificable:** cambia deliberadamente el resultado de ciertos probes de paridad sobre el directorio antiguo. La spec debe declarar esa diferencia precisa.

### D. Migración de copias existentes — **conservar**

- `:5739-5774` `_opencode_retirement` lee el manifiesto para acreditar propiedad, compara hashes y rechaza copias modificadas.
- `:5795-5809` integra el retiro con F7; `:5866-5892` publica y retira con rollback.

Esta lectura del manifiesto es **compatibilidad de migración**, no un pin nuevo. Debe mantenerse la distinción: retirar la generación de modelos/versiones; conservar propiedad y negativa ante modificaciones.

### E. `republish-agents` — **retirar la operación**

El código ya no republica agentes (`:8712-8722`, `:8750`, `:8765-8777`, registro `:10991-10998`, dispatch `:11795-11797`). Su retiro es una retirada de interfaz que todavía funciona. No necesita reemplazo: `prepare` comparte el plan vigente. Debe conservarse `withdraw`.

### F. Chequeo de versión — **recablear**

`cdad-version-check.py`: `:64,189-201` lee `source_version`/`source_dir`; `:219,236-239` obtiene la versión OpenCode; `:241-252` imprime `project` y retorna `NO-PROJECT-AGENTS`; `:259-265` compara las piezas.

**Retirar:** pata `project`, lector del manifiesto, ausencia `NO-PROJECT-AGENTS` asociada y su documentación.
**Recablear:** resolución de instalaciones OpenCode sin manifiesto, coherente con la vista del renderer.
**Conservar:** marcador del árbol CLI y frontera de instalación; CC desde registro/global cuando es detectable; marca faltante como desconocida; read-only.

`--install-root` merece decisión: hoy asigna el mismo marcador a agents y CLI (`:229-234`), sustituyendo la comparación.

### G. Proyección `status` y resolución de DRIFT — **recablear y retirar reparación falsa**

`cdad_packet.py`: `:9826-9843` lista y parser de patas; `:9846-9858` divergencias; `:9861-9921` proyección; `:9894-9911` “next prepare republishes” y `republish-agents`. Retirar la pata y esa resolución; mantener divergencias reales, ausencia/incoherencia y `verdict`/`verified`/`cause`. El fallback por mayoría de `_divergent_legs` (`:9854-9856`) no debe convertirse en una inferencia nueva.

### H. Activación — **dejar su comportamiento vigente**

`scripts/cdad-activate.py`: `:146-149,179-184` OpenCode aporta `$schema`/`skills`; `:340-413` merge por claves administradas; `:186-225` copias CC y hook; `:430-450` registro; `:546-591` poda. **Dejar** registro, hashes, adopted root y mecanismos CC/Codex.

### I. Instalador — **dejar metadatos; corregir comentario**

`install.sh`: `:630-643` `version.txt` se queda, el comentario `:631-633` debe actualizarse; `:1138-1149` `source_version` del manifiesto de instalación se queda; `:1226-1231` despliega agentes; `:1687-1732,1814…` DRIFT de archivos instalados. No corresponde un borrado global.

## 4. Superficies documentales

### Actualizar texto operativo

- `references/project-execution.md:169-172,285-295,324-338`.
- `references/orientation.md:99,141-160,168-175,207`.
- `references/project-start.md:203-245`.
- `references/runtime-adoption.md:23-25,41-54` (la enmienda `:83-90` ya declara lo nuevo).
- `references/capabilities.md:67-75`.
- `README.md:143-147`.
- `sources/roles/orchestrator.md:272-283` y sus derivados `agents/cdad-orchestrator.md:269`, `agents/claude-code/cdad-orchestrator.md:270`, `build/staging/agents/*`: modificar la fuente y regenerar por el entrypoint (`Makefile:1-18`).

### Registrar supersesión, sin borrar historia

- **007-006:** retiro permanece; republicación y resolución de DRIFT quedan supersedidas.
- **005-011:** permanecen entrada compacta y siguiente acción; se retiran pata `project` y reparación.
- **005-004:** conservar pata CC; precisar la compatibilidad de cuatro veredictos.
- **005-005:** su enmienda ya retira PD-12/13/14 para OpenCode.
- **ADR-020:** nota acotada; **ADR-027:** registrar resolución.
- `docs/runtime-adopted-version.md:23,54-76`.
- Memory Bank: actualizar estado presente; restos en `systemPatterns.md:253-257,1418-1421`.
- Plan del epic `:93-94`: “first prepare refreshes” quedó obsoleta.

### Pruebas afectadas (inventario para AUDIT)

- `test_005_004_t3_version_check_cc.py` (fixtures con manifiesto).
- `test_005_011_t3_view_action.py:317-411` (premisas con manifiesto y `NO-PROJECT-AGENTS`).
- `test_007_006_withdraw_and_republish.py` (separar `withdraw` de la operación retirada; `:1318,1409`).
- `test_020_001_republish.py` y `_020_001_support.py` (cobertura exclusiva del verbo).
- `test_020_001_parity.py`, `_opencode_eval.py` y fixture congelado (declarar el cambio del deny antiguo sin alterar retrospectivamente el baseline).
- Mantener migración de 020-001 y activación/instalación.

**Hallazgo local:** este checkout todavía tiene `.opencode/agents/.cdad-derived.json` y no tiene `.opencode/opencode.jsonc` ni render record. La entrega de 020-001 y la migración efectiva de este entorno no son el mismo hecho.

## 5. Decisiones abiertas antes de la spec

1. **Qué instalaciones OpenCode comparar con XDG+HOME.** Propuesta: misma resolución efectiva, comparar las raíces que aportan agentes, no escoger una carpeta por comodidad.
2. **Contrato de salida y `--install-root`.** Propuesta: retirar `project`/rc=4 y mantener coherencia, divergencia y desconocido con causas; decidir si el override sigue sustituyendo ambas patas.
3. **Forma de retirar el verbo.** ¿Eliminarlo del parser o conservar un rechazo explícito de operación retirada? Ninguna variante debe escribir ni reparar.
4. **Disparador de migración metodológica sin pin.** Conservar la obligación de consultar `layout-migration.md` ante un cambio observado y sus rechazos, sin prometer detección histórica.
5. **Precisar “ningún proyecto”.** Aceptación sobre artefactos **OpenCode propios**; dejar ajenos y copias CC; copias modificadas conservan el rechazo D4.

Ninguna reabre D4 ni D17.

## 6. Frontera propuesta

**Dentro:** retirar la cadena muerta y el verbo `republish-agents`; recablear versión y proyección; quitar solo el deny del directorio retirado; conservar migración segura; alinear instrucciones vigentes y registrar supersesiones; AUDIT proporcional.

**Fuera:** cambiar copias/guard/adopted-root de CC; eliminar marcadores/manifiestos de instalación; rediseñar permisos o crear otro renderer; barrer proyectos externos ni desplegar/publicar; reabrir límites aceptados de paridad.

## 7. Evidencia de ejecución

- Validadores rc=0; render completo y hash coincidentes.
- Análisis AST read-only: constructor antiguo sin referencias; plan vigente referenciado desde `prepare` y `republish_agents`.
- **Archivos modificados: ninguno. Commit: ninguno.**
- Suite completa no realizada (discovery de solo lectura).
