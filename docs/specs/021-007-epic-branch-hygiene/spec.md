# 021-007-epic-branch-hygiene — Especificación propuesta

**Estado:** Aprobada por el orquestador (agent-delegated: HITL concedida por <owner> para epic-021, `docs/epics/epic-021-cycle-efficiency/execution.md` D14) el 2026-12-26. Revisión independiente: `plan-review.md` (ronda draft 1 de 2; F1 cerrado en `plan-review-2.md`, sin hallazgos bloqueantes; G1 y G2 aceptados como opcionales). Máximo de corrección adoptado: 2 por familia.  
**Epic:** `epic-021-cycle-efficiency`.  
**Naturaleza:** cambio de instrucciones metodológicas y declaración de aplicación al repositorio CDAD.  
**Autoridad:** enmienda D14 y delegación HITL vigente. La aprobación corresponde al decisor competente, no al arquitecto.

## 1. Descripción funcional

Al iniciar una epic nueva, el equipo debe contar con una rama propia desde la cual desarrollar e integrar sus features. Cada feature de la epic se integra en esa rama, no directamente en la base de integración del proyecto. La rama de la epic llega a dicha base al cierre de la epic.

Las features independientes conservan su destino de integración actual. Los commits locales conservan el detalle del trabajo y la responsabilidad de cada rol.

Cuando el dueño decida publicar, cada push debe presentar un único commit squash con el cambio aprobado y un árbol saneado. El dueño puede así controlar lo que se publica sin perder la historia local de desarrollo ni reescribir lo ya publicado.

La metodología establece el comportamiento predeterminado. Este repositorio declara su aplicación y conserva su política específica de publicación como autoridad sobre el procedimiento local.

La unidad no ejecuta operaciones de publicación ni modifica la topología Git existente.

## 2. Fuentes y análisis de consumidores

Snapshot de referencia: `f80ad1c4a97e959f26e4db359700de69db441efe`. La autoridad de alcance se completa con el contrato proyectado `021-007-epic-branch-hygiene`, digest `c4b9db074c72597b0d77c7cf17e1a9674fa55d55cae23d23c32694c1b160a81f`.

| Superficie | Situación observada y decisión |
|---|---|
| `skills/cdad-epic/SKILL.md:38-96` | Distingue coordinación de consulta y distribuye el ciclo a sus referencias. Mantener el índice y los modos; no introducir otra definición. |
| `skills/cdad-epic/references/epic-discovery.md:19-27` | La confirmación del inicio de trabajo nuevo es el lugar natural para definir la rama de epic. **Cambiar.** Incorporar las referencias a confirmación de base e higiene de publicación de etapa 5. |
| `skills/cdad-epic/references/epic-planning.md:19-71` | Planifica y descompone trabajo ya iniciado. No es responsable de crear la rama. Sin cambios. |
| `skills/cdad-epic/references/feature-handoff.md:41,79-89` | Exige el retorno de la feature integrada y contempla trabajo paralelo en ramas diferentes. Conservarlo: las ramas auxiliares no sustituyen la rama de integración de la epic. |
| `skills/cdad-epic/references/epic-integration.md:114` | Ya reconoce la rama de la epic como ubicación de la evidencia de integración. Sin cambios. |
| `skills/cdad-epic/references/epic-closure.md:98` | Reconoce la integración de la rama según la convención del proyecto. **Añadir únicamente una referencia al flujo de publicación**, sin convertir el cierre en autorización de push. |
| `skills/cdad-cycle/references/stage-5-merge.md:92-170` | §5.5 indica actualmente integrar en `main` sin distinguir la pertenencia a una epic. §5.6 confirma la base y regula las decisiones y precauciones Git. **Cambiar** para resolver el destino de las features de epic en ambas secciones y definir la higiene de cada push. |
| `skills/cdad-cycle/SKILL.md:179-198,320,467` | Regula materialización y commits por rol y remite a etapa 5. Conservar sin cambios. |
| `skills/cdad-cycle/references/anti-patterns.md:158`, `state-detection.md:52`, `stage-debugging.md:18` | Consumen partes concretas de etapa 5. Conservar sus destinos y semántica. |
| `docs/publication-policy.md:3-36,126-140` | Fija el procedimiento permanente del repositorio, autorización expresa, conservación de historia, base para publicaciones sucesivas, fast-forward, commit único y anonimización del árbol completo. Fuente protegida; no editar ni copiar su receta. |
| `docs/systemPatterns.md:99,1581` | Remite a etapa 5 y a la política de publicación. No crear un tercer propietario. |
| `CDAD_metodologia.md:1609,1705,2890` | El manual describe integración en `main` y recomienda squash en el merge. **Sin cambios en esta unidad:** el contrato delimita el cambio a las instrucciones operativas y la declaración de adopción. Registrar como deuda documental la actualización del diagrama, la explicación y la lista de cierre para distinguir features de epic, features independientes y publicación. El manual no sustituye las instrucciones operativas corregidas. |
| `README.md:167-193` | La sección de mantenimiento es el lugar para declarar la aplicación concreta. **Cambiar.** |
| `scripts/cdad-generate.py:83-88,549-565,635-644` y `sources/roles/implementer.md:69,99` | El cambio no altera las responsabilidades de los roles ni requiere modificar sus fuentes o generar agentes nuevos. |

La delegación y las exclusiones de esta unidad constan en `docs/epics/epic-021-cycle-efficiency/execution.md:109-118`. La cadencia de evidencia aplicable consta en `docs/epics/epic-021-cycle-efficiency/plan.md:53-62`.

## 3. Decisión de diseño

Se propone separar dos responsabilidades que ocurren en momentos distintos:

1. **Rama de desarrollo:** propietario `epic-discovery.md`, al confirmar el inicio de una epic nueva.
2. **Preparación del push:** propietario `stage-5-merge.md`, dentro del flujo Git seguro, aplicable a cada push y no únicamente al cierre de una epic.

Etapa 5 aplica la definición de rama de epic al determinar el destino de integración de una feature. E1 remite a etapa 5 para confirmar una base desconocida y, junto a la definición de rama, incluye una referencia breve a la higiene de publicación. Esta última debe poder encontrarse también antes del cierre.

`epic-closure.md` conecta ambos momentos mediante referencia. `README.md` declara la adopción y enlaza las fuentes metodológicas y la política local.

Una regla exclusivamente en el README resolvería el caso del repositorio, pero no el de los proyectos que adoptan CDAD. Repetirla en cada referencia de la epic crearía definiciones potencialmente divergentes. Centralizar ambas decisiones en cierre llegaría demasiado tarde para crear la rama o preparar una publicación intermedia.

La rama de trabajo y el commit de publicación son conceptos distintos. Esta distinción permite mantener el historial local, las ramas auxiliares, los commits por rol y las estrategias de integración existentes.

## 4. Contrato

### Producto autorizado para GREEN

Exclusivamente:

- `skills/cdad-epic/references/epic-discovery.md`
- `skills/cdad-epic/references/epic-closure.md`
- `skills/cdad-cycle/references/stage-5-merge.md`
- `README.md`

El contenido se redactará en el idioma y estilo de las fuentes existentes.

El contrato aprobado, la política local, las fuentes de responsabilidades, los verificadores y el snapshot de referencia son entradas protegidas. GREEN no modifica sus oráculos. Los eventuales tests pertenecen exclusivamente al rol y alcance autorizados para ellos.

### Comportamiento requerido

**Inicio.** Una vez confirmado el comienzo de una epic nueva, el coordinador dispone la creación de su rama propia desde la base de integración del proyecto, antes de desarrollar sus features. No se presupone que la base se llame `main`. Cuando se desconoce, E1 remite a la regla de confirmación de base de etapa 5 §5.6: confirmar con el usuario, nunca inferirla silenciosamente. La consulta informativa y la reanudación no crean ramas nuevas por ese solo hecho.

Junto a la definición de rama propia, E1 incluye una referencia breve a la regla de higiene de cada push de etapa 5, sin reproducirla.

**Trabajo e integración.** La rama de epic reúne el trabajo coordinado de sus features. En etapa 5 §5.5, el destino de integración de una feature perteneciente a una epic es la rama de esa epic; las features independientes conservan su destino actual. En §5.6, la confirmación de base debe respetar esa distinción, tanto para la integración local como para el destino de una eventual PR. La rama de epic se integra en la base del proyecto al cierre de la epic, conforme a la convención del proyecto.

Los roles con permiso de escritura mantienen sus commits locales dentro de sus alcances; el orquestador mantiene sus responsabilidades de materialización e integración. Las ramas auxiliares de features siguen siendo compatibles.

**Publicación.** Antes de cada push autorizado, se prepara por separado un único commit squash correspondiente al delta aprobado respecto de la base de publicación:

- Si el destino remoto ya existe, la base es su punta remota actualizada.
- En la primera publicación de un destino remoto nuevo, la base es la base de integración correspondiente.

Cada publicación sucesiva incorpora únicamente el delta nuevo sobre lo ya publicado. La preparación conserva los commits locales de desarrollo y nunca reescribe la historia publicada.

Se revisa y sanea el árbol completo candidato para excluir secretos, datos privados y rutas locales identificables. Un hallazgo sensible no resuelto impide publicar. No basta con revisar el último diff ni con postergar el squash hasta la integración de un PR.

El formato de publicación no autoriza el push, no convierte los commits locales en publicaciones y no impone squash a toda integración local.

**Aplicación local.** README declara la adopción del comportamiento predeterminado para este repositorio y remite a los propietarios metodológicos y a `docs/publication-policy.md` para su procedimiento específico. No reproduce instrucciones locales de publicación en los archivos distribuidos de la metodología.

## 5. Promesas observables y verificación

### P1. Una epic nueva tiene un lugar de desarrollo e integración inequívoco

**Propiedad:** el coordinador puede determinar cuándo crear la rama, desde dónde, cómo participa el equipo y dónde se integra cada feature.

- **PC-1.** El inicio confirmado de una epic nueva establece por defecto una rama propia creada desde la base de integración antes del trabajo de features, sin extender ese efecto a consultas o reanudaciones. Ante una base desconocida, E1 remite a la confirmación con el usuario de §5.6, sin inferencia silenciosa.
- **PC-2.** La instrucción identifica la rama de epic como punto de integración de sus features, preservando los commits locales de los roles autorizados y la posibilidad de ramas auxiliares. Etapa 5 §5.5 y la confirmación de base de §5.6 aplican ese destino a las features de epic y conservan el destino actual de las independientes. La rama de epic llega a la base del proyecto al cierre de la epic.

**Método:** combinado.

**Aceptación:** la definición operativa se encuentra en E1 y resulta compatible con los modos del coordinador, el handoff paralelo y la integración ya documentada. El recorrido desde E1 hasta §5.5 y §5.6 permite identificar sin contradicciones la base de creación, el destino de una feature de epic, el de una independiente y el de la epic completa. No queda una instrucción operativa que envíe incondicionalmente cada feature de epic a `main`.

**Evidencia:** comprobación focal de ubicación y referencias; revisión independiente del texto frente a `cdad-epic/SKILL.md`, `feature-handoff.md`, `epic-integration.md`, `epic-closure.md` y la regla de commits de `cdad-cycle/SKILL.md`. Contrastar expresamente §5.5 y el paso de confirmación de base de §5.6 con el snapshot, incluyendo el caso de base desconocida. Registrar ubicaciones, destinos resultantes, resultado y cualquier contradicción encontrada.

**Límites:** acredita las instrucciones entregadas, no la creación efectiva de ramas ni el comportamiento de todos los agentes. La discrepancia del manual general se identifica separadamente en §2; no se presenta como corregida.

### P2. Cada push autorizado presenta un único cambio controlable y saneado

**Propiedad:** quien decide publicar puede revisar una única unidad de cambio y el árbol que efectivamente se propone subir.

- **PC-3.** Etapa 5 establece que cada push requiere previamente un único commit squash del delta aprobado, preparado por separado sobre la punta remota actualizada del destino o, para la primera publicación de un destino nuevo, sobre la base de integración correspondiente. Conserva los commits locales y nunca reescribe lo publicado. No basta con un squash posterior al push ni se prescribe condensar toda la historia publicada.
- **PC-4.** La preparación exige revisar el árbol candidato completo y excluir secretos, datos privados y rutas locales identificables; un hallazgo sensible sin resolver impide publicar.
- **PC-5.** La instrucción conserva la decisión explícita del dueño, la distinción entre publicación y commits locales, y las alternativas y precauciones de cierre existentes.

**Método:** combinado.

**Aceptación:** el flujo cubre tanto la primera publicación como las siguientes. En una segunda publicación sobre el mismo destino, el nuevo commit parte de lo ya publicado, sin sustituirlo. Se conserva el historial local, sin imponer squash a todo merge local ni modificar las decisiones disponibles en §5.6.

**Evidencia:** comprobación focal de la referencia de etapa 5 y sus destinos; contraste independiente del diff con el snapshot de §5.5–5.6 y `docs/publication-policy.md:3-36,126-140`. La revisión debe explicar cómo quedan protegidos el trabajo local, la autorización, la historia remota y el árbol candidato, identificando la base de publicación inicial y sucesiva.

**Límites:** no se ejecuta un push, no se certifica ausencia de secretos en un árbol real y no se implementa un mecanismo automático de bloqueo.

### P3. La metodología y el repositorio tienen fuentes de autoridad consistentes

**Propiedad:** el lector llega desde el inicio o cierre de la epic, o desde el README, a la regla aplicable sin tener que resolver definiciones operativas competidoras.

- **PC-6.** E1, junto a la definición de rama, y el cierre de epic remiten al propietario de la higiene de publicación sin duplicar la regla ni ordenar un push automático.
- **PC-7.** El README declara la aplicación al repositorio de la rama por epic y de la higiene de publicación, con referencias resolubles a E1, etapa 5 y la política local vigente.
- **PC-8.** Las referencias distribuidas no dependen de la existencia de documentos privados de este repositorio para explicar el comportamiento general; la política local conserva su autoridad y contenido.

**Método:** combinado.

**Aceptación:** los destinos existen y respaldan las afirmaciones que los citan. La regla de publicación es accesible desde la apertura de la epic, incluso si se considera un push antes del cierre. No hay una segunda definición normativa del mismo comportamiento en las superficies operativas modificadas ni una dependencia nueva de la instalación respecto del README o de la política local.

**Evidencia:** comprobación ejecutable de enlaces o referencias relativas y del conjunto de archivos modificados; revisión contextual independiente de los cuatro archivos del producto y de los consumidores identificados, incluida la disposición explícita de la discrepancia del manual.

**Límites:** la resolución de una referencia no demuestra por sí sola su pertinencia semántica. No se acredita una instalación nueva ni se ejecutan pruebas sobre proyectos externos. La actualización integral del manual no forma parte del producto autorizado.

## 6. Invariantes verificables

- **I-1.** Permanecen los modos de consulta y coordinación, las etapas, gates, aprobaciones, delegaciones y separaciones de roles existentes.
- **I-2.** El menú de cierre conserva merge local, push con PR, conservación y descarte según el entorno, incluida la confirmación de base y las salvaguardas de descarte, worktree y resultado integrado.
- **I-3.** Se mantienen las responsabilidades de commits locales y materialización; ningún rol de lectura adquiere permiso de escritura.
- **I-4.** El procedimiento permanente de publicación local permanece intacto y no se copia en la metodología.
- **I-5.** No se añaden campos de estado, comandos, hooks, roles, etapas, gates ni dependencias de instalación.
- **I-6.** Esta unidad no crea ramas reales, no realiza push, despliegue, reinstalación ni cierre de epic.

Verificación de I-1 a I-5 mediante contraste del diff y revisión de consumidores contra el snapshot. I-6 mediante evidencia de operaciones declaradas y revisión de alcance, sin presentar esa evidencia como una garantía de aislamiento del entorno.

## 7. Controles de aceptación por superficie

| Superficie | Control focal propuesto | Regresión proporcional |
|---|---|---|
| `epic-discovery.md` | Ubicación de la definición en inicio confirmado, alcance de rama propia y resolución de las referencias a confirmación de base e higiene de publicación de etapa 5. | Contraste con modos de coordinación, reanudación, base desconocida y handoff paralelo. |
| `stage-5-merge.md` | Comprobar el destino de integración en §5.5 y la confirmación de base en §5.6 para features de epic e independientes. Verificar la preparación previa a cada push, con base inicial y sucesiva explícitas. | Comparar el menú, precondiciones y salvaguardas Git con el snapshot. Contrastar el destino con E1 y cierre de epic, y la publicación con `docs/publication-policy.md:3-36,126-140`. |
| `epic-closure.md` | Resolución de la referencia al propietario de publicación. | Compatibilidad con la integración de la rama de epic en la base del proyecto al cierre y ausencia de autorización implícita. |
| `README.md` | Resolución de las tres referencias de adopción. | Contraste con la política local inalterada y ausencia de recetas competidoras. |
| Conjunto del producto | Comprobación del alcance del diff y `git diff --check`. | Revisión de fuentes de roles, consumidores, disposición de la discrepancia del manual e inexistencia de cambios de instalación o generación. |

Estos controles son requisitos de verificación, **no nombres inventados de tests existentes**. El test-writer determinará la reutilización o creación de verificadores focales dentro de su mandato. Los controles estructurales deben comprobar propiedades recuperables sin congelar una redacción literal equivalente.

## 8. Criterio de aceptación de la unidad

La unidad es aceptable cuando:

1. PC-1 a PC-8 e I-1 a I-6 están acreditadas, sin contradicciones relevantes abiertas en el comportamiento comprometido.
2. Los controles ejecutables focales y la regresión proporcional presentan resultados reproducibles, con comandos, salidas y alcance.
3. Existe revisión semántica independiente de las promesas, con fuentes, hallazgos, disposición y límites, separada del resultado estructural.
4. El producto está limitado a las cuatro superficies autorizadas, distinguiendo los tests y registros ordinarios del ciclo de los cambios del producto. La discrepancia del manual tiene disposición documental registrada, sin presentarla como corregida.
5. Se registra **suite completa no realizada** durante la feature, por la cadencia aprobada de epic 021, indicando selección ejecutada y sus límites. Esto no sustituye la obligación que corresponda al cierre de la epic.
6. El decisor competente registra la aceptación conforme a la autoridad vigente.

## 9. Máximo de rondas de corrección

**Máximo propuesto: 2 rondas por familia. Estado: provisional hasta adopción.**

Las cuatro superficies tienen un alcance textual reducido, pero existe acoplamiento entre la apertura de la epic, las ramas auxiliares, los destinos de integración de etapa 5, las alternativas de cierre y el procedimiento local de publicación. Una formulación incorrecta podría inducir integración prematura en la base del proyecto, publicación sin autorización o pérdida de historial local o remoto.

Una primera ronda permite corregir estas interacciones; una segunda permite verificar y resolver defectos residuales de referencias y compatibilidad. No se justifica un presupuesto superior por adelantado porque no se introduce lógica ejecutable, migración ni estado persistente.

El máximo se aplica independientemente a borrador, auditoría y resultado, conforme a `skills/cdad-cycle/references/bounded-review-cycles.md`. Especificación y eventual plan comparten el presupuesto de borrador.

## 10. deferred-hardening

- **Automatización de creación de ramas y publicación:** fuera del cambio metodológico solicitado; introduciría comportamiento ejecutable y permisos nuevos.
- **Convenciones de nombres de ramas:** no son necesarias para garantizar una rama propia y podrían competir con las convenciones del proyecto.
- **Escáneres de secretos, hooks y controles remotos:** no se promete detección automática; requieren un contrato independiente.
- **Migración de epics activas o modificación de su historial:** el alcance se limita a nuevas epics.
- **Simulaciones de publicación contra proveedores Git reales:** no se modifica una implementación Git y el mandato excluye publicar.
- **Comprobación exhaustiva de todas las instalaciones y adaptadores:** no se modifican instalación, generación ni interfaces de runtime.
- **Actualización del manual general:** queda identificada como deuda documental fuera de las cuatro superficies autorizadas. Su resolución requiere alinear `CDAD_metodologia.md:1609,1705,2890` con la distinción entre destino de integración y preparación de publicación. La disposición de esta deuda corresponde al orquestador y al decisor competente.

Ningún aplazamiento exime de comprobar el significado de las instrucciones, la integridad del menú de cierre ni la consistencia de las referencias comprometidas.

