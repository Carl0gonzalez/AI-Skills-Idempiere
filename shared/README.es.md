# Skills comunes

**Español** | [English](README.md)

Quince workflows para arquitectura, calidad, seguridad, entornos, tareas y componentes especializados. Revisar la release objetivo y APIs disponibles antes de utilizarlos.

| Skill | Propósito |
|---|---|
| [idempiere-migration-review](idempiere-migration-review/SKILL.md) | Auditar coherencia entre modelos, esquema, AD y Java/OSGi. |
| [idempiere-model-designer](idempiere-model-designer/SKILL.md) | Especificar entidades, referencias, ciclo de vida y requisitos del diccionario. |
| [idempiere-plugin-designer](idempiere-plugin-designer/SKILL.md) | Traducir requisitos funcionales a diseños Java/OSGi mínimos. |
| [idempiere-architecture-patterns](idempiere-architecture-patterns/SKILL.md) | Elegir el mecanismo compatible más simple y distinguir core, plugin y entorno. |
| [idempiere-plugin-quality-gate](idempiere-plugin-quality-gate/SKILL.md) | Coordinar ejecución de pruebas, cobertura y evidencia de calidad. |
| [idempiere-security-review](idempiere-security-review/SKILL.md) | Auditar aislamiento, permisos, credenciales, SQL, REST, 2Packs y transacciones con controles locales. |
| [crear-entornos-idempiere-envrc](crear-entornos-idempiere-envrc/SKILL.md) | Crear y revisar entornos direnv aislados con comprobaciones estáticas. |
| [documentar-entornos-idempiere-envrc](documentar-entornos-idempiere-envrc/SKILL.md) | Documentar el contrato operativo del .envrc real. |
| [gestionar-tareas](gestionar-tareas/SKILL.md) | Mantener un registro de tareas existente cuando se solicita explícitamente. |
| [idempiere-event-annotation](idempiere-event-annotation/SKILL.md) | Implementar delegates anotados con APIs de la versión objetivo. |
| [idempiere-rest-resource](idempiere-rest-resource/SKILL.md) | Definir contratos REST, controles de acceso y registro ResourceExtension. |
| [idempiere-window-validator](idempiere-window-validator/SKILL.md) | Interceptar acciones de ventana resolviendo todos los callbacks. |
| [idempiere-zul-form](idempiere-zul-form/SKILL.md) | Crear formularios ZUL, controllers, wiring y recursos empaquetados. |
| [idempiere-grouped-listbox](idempiere-grouped-listbox/SKILL.md) | Implementar modelos agrupados, renderers y acceso limitado a datos. |
| [idempiere-wlistbox-custom-editor](idempiere-wlistbox-custom-editor/SKILL.md) | Personalizar editores y presentación de columnas WListbox existentes. |

Consultar [catálogo del repo](../README.es.md) y [selección de versiones](../docs/VERSIONING.es.md).

## Uso combinado

Estas skills no son un pipeline obligatorio. Selecciona arquitectura, modelo, calidad y seguridad sólo según el cambio; usa los controles locales de [seguridad](idempiere-security-review/references/local-tools.md) sin Jenkins, hooks, publicación de informes o despliegues automáticos. Para paquetes agnósticos de lenguaje y revisión final de publicaciones web, consulta [AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development). La verificación de iDempiere prevalece sobre la general para AD, OSGi y permisos del ERP.
