# Skills iDempiere 14

**Español** | [English](README.md)

Las **15 skills** de esta carpeta se orientan a proyectos iDempiere 14. Seleccionar este conjunto según la fuente y configuración de build del proyecto.

Diseño de modelos, diseño técnico y revisión son copias de las skills comunes de `shared/`; editar allí y sincronizar con `codex/sync_design_skills.py`. Si están instaladas globalmente, no duplicarlas en el proyecto.

## Catálogo

| Skill | Propósito |
|---|---|
| [idempiere-local-postgres](idempiere-local-postgres/SKILL.md) | Diagnóstico PostgreSQL de solo lectura y controles explícitos de escritura. |
| [idempiere-migration-review](idempiere-migration-review/SKILL.md) | Auditar coherencia entre modelos, esquema, AD y Java/OSGi. |
| [idempiere-model-designer](idempiere-model-designer/SKILL.md) | Especificar entidades, referencias, ciclo de vida y requisitos del diccionario. |
| [idempiere-pipo-integrity-review](idempiere-pipo-integrity-review/SKILL.md) | Revisar tipos físicos/diccionario y dependencias de PackOut. |
| [idempiere-plugin-compiler](idempiere-plugin-compiler/SKILL.md) | Descubrir el builder real de target platform e informar artefactos. |
| [idempiere-plugin-version-upgrader](idempiere-plugin-version-upgrader/SKILL.md) | Planificar y verificar upgrades de plugins en ramas de versión aisladas. |
| [idempiere-plugin-component-developer](idempiere-plugin-component-developer/SKILL.md) | Implementar procesos, callouts, eventos y factories con registro compatible. |
| [idempiere-plugin-designer](idempiere-plugin-designer/SKILL.md) | Traducir requisitos funcionales a diseños Java/OSGi mínimos. |
| [idempiere-plugin-manual-generator](idempiere-plugin-manual-generator/SKILL.md) | Derivar manuales funcionales en inglés y guías de pruebas desde código/metadatos reales. |
| [idempiere-plugin-readme](idempiere-plugin-readme/SKILL.md) | Redactar README de plugins en inglés con evidencia del repositorio. |
| [idempiere-plugin-wiki-page](idempiere-plugin-wiki-page/SKILL.md) | Preparar páginas MediaWiki de plugins iDempiere basadas en evidencia. |
| [idempiere-plugin-test-developer](idempiere-plugin-test-developer/SKILL.md) | Escribir pruebas de regresión con el framework existente y fixtures aislados. |
| [jenkinsfile-developer](jenkinsfile-developer/SKILL.md) | Mantener builds Jenkins y pipelines de documentación según la release. |
| [skill-architect](skill-architect/SKILL.md) | Diseñar skills focalizadas cuando el catálogo no cubre una tarea reutilizable. |
| [skill-reviewer](skill-reviewer/SKILL.md) | Revisar activación, alcance, duplicación, estructura y calidad de instrucciones. |

## Uso

Copiar las carpetas seleccionadas con todos sus recursos a la biblioteca del proyecto. Usar una sola copia de versión por nombre. Añadir las [skills comunes](../shared/README.es.md) pertinentes; usar [guías core](../core/README.es.md) para contribuciones según las reglas del checkout real.

Revisar APIs, scaffold y build antes de aplicar un workflow. Consultar [selección de versiones](../docs/VERSIONING.es.md) y [catálogo del repo](../README.es.md).

iDempiere 14 se orienta a fuentes de desarrollo. Verificar el commit y un builder compatible; no deducir tags Docker del número de versión.

## Verificación y selección de workflows

Para un cambio normal usa la skill técnica de esta release y sus pruebas correspondientes. Si toca permisos, compañía/organización, SQL, REST, credenciales, datos sensibles o transacciones críticas, añade [idempiere-security-review](../shared/idempiere-security-review/SKILL.md) y controles locales; la skill es compartida y no se duplica en la colección de 15. El [harness](../codex/harness/README.md) se ejecuta sólo bajo solicitud. Para una web independiente o la revisión final de publicación de un portal, usa [AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development). No mezcles reglas de otra release, no uses datos de producción como prueba y no publiques por el solo hecho de terminar una revisión.
