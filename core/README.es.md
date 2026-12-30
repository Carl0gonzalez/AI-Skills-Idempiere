# Skills de contribución al core

**Español** | [English](README.md)

Siete workflows para contribuciones al core de iDempiere. Leer primero AGENTS.md, skills locales y documentación oficial del checkout objetivo. Las políticas core no se aplican automáticamente a plugins privados.

**Origen y atribución.** Estas siete skills de contribución al core son adaptaciones de las instrucciones del [repositorio oficial de iDempiere](https://github.com/idempiere/idempiere) ([AGENTS.md](https://github.com/idempiere/idempiere/blob/75ad26081a1745ab64831567861ad8f9f6f78d36/AGENTS.md) y [.agents/skills](https://github.com/idempiere/idempiere/tree/75ad26081a1745ab64831567861ad8f9f6f78d36/.agents/skills) en el commit de referencia `75ad260`) y de las guías oficiales [Contributing to iDempiere](https://docs.idempiere.org/docs/basic-development/contributing-to-core/contributing-to-idempiere) y [Using AI Agents](https://docs.idempiere.org/docs/basic-development/contributing-to-core/using-ai-agents), mantenidas en el [repositorio de documentación de iDempiere](https://github.com/idempiere/idempiere.github.io). El crédito corresponde al proyecto iDempiere y sus colaboradores. Este pack de mantenimiento independiente adapta esos workflows; no es una distribución oficial de iDempiere ni sustituye las instrucciones oficiales del checkout objetivo.

| Skill | Propósito |
|---|---|
| [idempiere-contribution-workflow](idempiere-contribution-workflow/SKILL.md) | Preparar ramas vinculadas a Jira, commits focalizados, documentación y PR. |
| [idempiere-core-coding-standards](idempiere-core-coding-standards/SKILL.md) | Preservar transacciones, acceso por rol, compatibilidad API y comportamiento en ambos motores. |
| [idempiere-database-changes](idempiere-database-changes/SKILL.md) | Especificar cambios de UI y revisar migraciones generadas por el desarrollador con Centralized IDs. |
| [idempiere-unit-tests](idempiere-unit-tests/SKILL.md) | Escribir/ejecutar regresiones del core con fixtures GardenWorld verificados. |
| [idempiere-headless-build-run](idempiere-headless-build-run/SKILL.md) | Compilar core y realizar SyncDB/servidor autorizados con evidencia precisa. |
| [idempiere-pr-review](idempiere-pr-review/SKILL.md) | Revisar por etapas y probar integración en un worktree aislado. |
| [idempiere-jira-tickets](idempiere-jira-tickets/SKILL.md) | Redactar bugs/features reproducibles y reportes privados de seguridad. |

## Selección y seguridad

Los cambios del core deben conservar las reglas de contribución y los entornos de prueba de la rama objetivo. Usa [idempiere-security-review](../shared/idempiere-security-review/SKILL.md) para revisar límites de acceso y datos, y [idempiere-unit-tests](idempiere-unit-tests/SKILL.md) para regresiones reproducibles. Los hallazgos de seguridad se mantienen privados según la política del proyecto; no publicar una PR o un ticket automáticamente. El [pack general](https://github.com/Carl0gonzalez/AI-Skills-Development) complementa proyectos que no dependen del core, sin reemplazar estos workflows.

## Helper de revisión de PR

La skill de PR incluye un helper de worktrees aislados. Preserva el checkout original y rechaza limpieza cuando hay trabajo adicional en el worktree. Requisitos: Git 2.31+, Bash 3.2+ e identidad Git local configurada; Windows usa Git Bash. Leer la skill antes de ejecutar el helper. Consultar [política core](CORE_POLICY.md).


Consultar [catálogo del repo](../README.es.md) y [selección de versiones](../docs/VERSIONING.es.md).
