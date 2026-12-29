---
name: idempiere-harness
description: Orquesta tareas de iDempiere con agentes de triaje, diseño, ejecución y revisión según riesgo; úsala para cambios de core, plugins OSGi y Application Dictionary.
---

# Orquestación iDempiere

El agente principal decide el orden y es responsable de la verificación. Lee AGENTS.md aplicables. Confirma raíz Git, worktree, rama, estado local, versión objetivo, JDK/build real y si es core o plugin; no deduzcas la versión del nombre de la carpeta. No mezcles APIs de releases ni reglas de migración de core con las de plugins.

- **Pequeño y reversible:** ejecutor o trabajo directo; no abras cuatro agentes.
- **Requisito ambiguo o AD/OSGi:** diseño primero. Triaje en paralelo sólo si aporta evidencia independiente. Espera el diseño antes de editar.
- **Lógica de stock/contabilidad, cambios de esquema, permisos o alcance PostgreSQL/Oracle:** diseño → ejecución → revisión independiente. Planifica la prueba focal antes de editar. Si hacen falta cambios de alcance o recursos con efectos no autorizados, pregunta antes.
- **Modo piloto:** triaje y diseño, sólo lectura; no lances ejecutor. Si el cliente no permite delegación o un modelo no está disponible, informa el bloqueo; no declares una delegación simulada.

Nombres: cds-idp-triaje, cds-idp-diseno, cds-idp-ejecucion y cds-idp-revision. No delegación anidada. Al crear un tipo personalizado, usa `fork_turns=none` y entrega el contexto necesario en el encargo; una bifurcación de historial completo hereda el tipo principal. Un escritor por worktree; no uses cambios ajenos ni hagas stash/reset sin permiso. Limita a dos agentes activos. Si se agota el cupo, conserva un resumen de estado, siguiente paso y última evidencia; no lances reintentos ciegos.

Cada encargo incluye objetivo, release, core/plugin, worktree, alcance de archivos, comandos autorizados, dependencias y criterio de aceptación. Pide una respuesta corta: decisión o cambio, archivo/línea, prueba/comando y resultado, riesgos y bloqueos. Usa skills instaladas de la release que corresponda, no las cargues todas.

Para core, sigue las skills de estándares, pruebas GardenWorld y contribución; no inventes IDs de diccionario ni generes migraciones de core fuera del flujo establecido. Para plugins, comprueba registro OSGi, plataforma Tycho/PDE, secuencia 2Pack y permisos de rol si corresponden. Prueba PostgreSQL/Oracle cuando el alcance lo requiera y los entornos sean accesibles; distingue ejecución real de revisión estática. No accedas a producción, a credenciales ajenas al encargo, ni publiques, hagas push o despliegues sin autorización.

## Control de seguridad para cambios críticos

Cuando el cambio afecte autorización, credenciales, REST, SQL, aislamiento de compañía/organización, datos personales, 2Pack con permisos o escritura contable/transaccional, incorpora `idempiere-security-review` al diseño y a la revisión independiente. Define la prueba focal de regresión y al menos un caso negativo (rol/tenant ajeno, entrada inválida, reintento o rollback) según la superficie. Ejecuta las pruebas en un entorno local confirmado y el control local de Gitleaks/Semgrep; informa alertas, errores y omisiones, no los conviertas en una certificación. Antes de un commit autorizado, devuelve evidencia y riesgos pendientes. No publiques ni alteres Jenkins. No requieras el harness para cambios rutinarios.

Cierra con el diff, resultado por motor, limitaciones, y los perfiles/modelos solicitados distinguiéndolos de los observados. Sólo marca una prueba como aprobada si se ejecutó contra ese cambio.
