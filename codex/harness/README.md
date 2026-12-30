# Harness iDempiere para Codex v0.1

Capa de orquestación sobre AI-Skills-Idempiere. No sustituye las skills técnicas, no cambia la configuración global y no requiere una integración API aparte.

## Inicio en Pop!_OS

El destino es la raíz **Git del worktree piloto**, no el directorio padre que agrupa varios checkouts. Usa un worktree limpio de desarrollo, nunca producción. Requiere Python 3.11+, Git y un cliente Codex que admita agentes de proyecto.

```bash
cd /ruta/al/AI-Skills-Idempiere
python3 codex/harness/install.py /ruta/al/worktree   # vista previa
python3 codex/harness/install.py /ruta/al/worktree --apply
```

Para validar desde la CLI sin depender del descubrimiento automático de perfiles:

```bash
python3 codex/harness/run.py /ruta/al/worktree 'Valida triaje y diseño sobre el diff. No edites ni compiles.'
```

El lanzador no cambia la configuración global; declara los roles por invocación y usa sólo lectura por defecto. Para implementación autorizada en un worktree de desarrollo, agrega `--write`. En un chat nuevo de Codex puedes usar la skill directamente si el cliente descubre los tipos personalizados. En esta instalación CLI, copiar los perfiles sin declararlos devolvió `unknown agent_type`.

La vista previa es el modo por defecto. Se detiene si encuentra una ruta incompatible y no sobrescribe cambios. No modifica AGENTS.md, config.toml, ~/.codex, ni instala dependencias. Los archivos instalados son locales al checkout: no los incluyas por accidente en una contribución al core.

## Uso

**Sólo bajo solicitud.** El flujo habitual es un agente con las skills técnicas. El harness no se selecciona automáticamente; para activarlo escribe `Usa $idempiere-harness` o ejecuta `run.py` expresamente.

Prueba de descubrimiento sin modificar el proyecto:

> Usa $idempiere-harness en modo piloto: delega una lectura a idp-triaje y otra a idp-diseno. Identifica release, Java y qué pruebas usarías. No edites ni compiles. Devuelve el estado observado de ambos agentes.

Después prueba una tarea pequeña y real:

> Usa $idempiere-harness para añadir una regresión focalizada para [ticket]. Es core iDempiere 14; trabaja en este worktree. No cambies el comportamiento productivo, no publiques y no escribas fuera de la base local de pruebas. Devuelve diff y evidencia.

## Roles y modelos

- **Orquestación:** el agente principal. Selecciona GPT-5.6 Sol, esfuerzo medio, en el chat; la skill no puede cambiar el modelo de un turno ya iniciado.
- **Triaje:** GPT-5.6 Luna, bajo; mapas de archivos, clasificación y diagnóstico acotado.
- **Diseño:** GPT-5.6 Sol, alto; arquitectura, transacciones, AD/2Pack y compatibilidad.
- **Ejecución:** GPT-5.6 Sol, medio; un único escritor desarrolla, compila y ejecuta los checks acordados.
- **Revisión:** GPT-5.6 Sol, alto; revisión independiente del diff y la evidencia. Para un problema realmente transversal, elige Astra en una sesión de diseño dedicada si tu cuenta lo admite. No hay cambios automáticos de modelo si el cliente rechaza un modelo.

Los TOML fijan el modelo y esfuerzo solicitados. Si el cliente no muestra el modelo efectivo, registra “no verificado” en vez de inferirlo del TOML. Los perfiles no crean límites de permisos separados: mantén el sandbox de la sesión y el entorno del piloto aislado. [Referencia oficial de agentes y modelos](https://learn.chatgpt.com/docs/agent-configuration/subagents).


La ejecución del piloto por Codex CLI rechazó GPT-6.2 Sol con `model_not_in_accessible_catalog`; eso no determina lo que está habilitado en el selector de otros clientes. Ambos identificadores GPT-5.6 se comprobaron con una llamada CLI mínima antes de ejecutar el piloto. Para probar otro catálogo desde la CLI, usa `--sol-model gpt-6.2-sol` (y, si corresponde, `--luna-model`). Los overrides son por corrida; no alteran los perfiles instalados ni aplican una sustitución silenciosa.

### Criterio de éxito para el piloto

1. Se descubren los roles y la skill en un chat nuevo.
2. El log de agentes muestra qué roles se ejecutaron, con su modelo visible cuando el cliente lo expone.
3. La tarea real entrega diff acotado y al menos una prueba focalizada reproducible. Registra duración, uso si el cliente lo expone y qué no se probó. Compara con un intento de agente único antes de ampliar el uso.

## Control local de seguridad

Para cambios críticos se integra la skill compartida `idempiere-security-review`: validaciones de aislamiento, SQL, roles, REST, 2Packs y transacciones; controles positivos y negativos antes de un commit autorizado. El control Gitleaks/Semgrep es local y se ejecuta explícitamente; no instala hooks, no modifica Jenkins ni despliega. La activación del harness sigue siendo bajo solicitud. Para auditorías profundas, la skill documenta Codex Security local y CodeQL condicionado a disponibilidad/licencia.

Registrar las cuatro skills personales, incluida la de seguridad, desde la raíz del repositorio (el instalador comprueba colisiones y no sobrescribe registros):

```bash
python3 codex/install.py --apply
```

Los worktrees que conservan un harness anterior no se sobrescriben automáticamente. Los perfiles actuales tienen nombres neutrales `idp-*`; para actualizar una instalación existente, revisa los perfiles y la skill instalados, conserva cualquier personalización, retira las copias de la versión anterior únicamente si son idénticas a sus fuentes y ejecuta de nuevo la vista previa del instalador. No mezcles el lanzador de una versión con los perfiles de otra.


## Límites y uso con el pack general

El harness sigue siendo exclusivo de tareas iDempiere que justifican coordinación explícita; no se carga para un cambio pequeño ni se ejecuta junto a toda la metodología Superpowers de forma redundante. Si el proyecto es agnóstico de iDempiere, utiliza el [pack AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development). Si se va a publicar una web o portal, su `web-release-gate` consume la evidencia de pruebas y seguridad de este harness; no lo sustituye ni activa despliegues.

Desde la raíz de este repositorio, verifica el instalador con `python3 -m unittest discover -s codex/harness/tests -v`. La inspección de perfiles no certifica que el cliente pueda ejecutar cada modelo; comprobar descubrimiento y ejecución real en el proyecto objetivo.
