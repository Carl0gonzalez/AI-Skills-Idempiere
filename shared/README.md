# Shared skills

**English** | [Español](README.es.md)

Fifteen workflows for architecture, quality, security, environments, task management and specialized components. Inspect the target release and supported APIs before using them.

| Skill | Purpose |
|---|---|
| [idempiere-migration-review](idempiere-migration-review/SKILL.md) | Audit model, schema, AD and Java/OSGi consistency. |
| [idempiere-model-designer](idempiere-model-designer/SKILL.md) | Specify entities, references, lifecycle and dictionary requirements. |
| [idempiere-plugin-designer](idempiere-plugin-designer/SKILL.md) | Translate functional requirements into minimal Java/OSGi designs. |
| [idempiere-architecture-patterns](idempiere-architecture-patterns/SKILL.md) | Choose the smallest compatible mechanism and distinguish core, plugin and environment. |
| [idempiere-plugin-quality-gate](idempiere-plugin-quality-gate/SKILL.md) | Coordinate test execution, coverage and honest quality evidence. |
| [idempiere-security-review](idempiere-security-review/SKILL.md) | Audit tenant isolation, permissions, credentials, SQL, REST, 2Packs and transactions using local checks. |
| [crear-entornos-idempiere-envrc](crear-entornos-idempiere-envrc/SKILL.md) | Create and review isolated direnv environments with static checks. |
| [documentar-entornos-idempiere-envrc](documentar-entornos-idempiere-envrc/SKILL.md) | Document the operational contract of an actual .envrc. |
| [gestionar-tareas](gestionar-tareas/SKILL.md) | Maintain an existing task registry when explicitly requested. |
| [idempiere-event-annotation](idempiere-event-annotation/SKILL.md) | Implement focused annotated delegates using target-version APIs. |
| [idempiere-rest-resource](idempiere-rest-resource/SKILL.md) | Define REST contracts, access checks and ResourceExtension registration. |
| [idempiere-window-validator](idempiere-window-validator/SKILL.md) | Intercept window actions with complete callback paths. |
| [idempiere-zul-form](idempiere-zul-form/SKILL.md) | Build ZUL forms, controllers, wiring and packaged resources. |
| [idempiere-grouped-listbox](idempiere-grouped-listbox/SKILL.md) | Implement grouped list models, renderers and bounded data access. |
| [idempiere-wlistbox-custom-editor](idempiere-wlistbox-custom-editor/SKILL.md) | Customize existing WListbox column editors/display behavior. |

See the [repository catalog](../README.md) and [version selection](../docs/VERSIONING.md).

## Combined use

These skills are not a mandatory pipeline. Select architecture, model, quality and security according to the change; use [local security controls](idempiere-security-review/references/local-tools.md) without Jenkins, hooks, report uploads or automatic deployments. For language-agnostic development and final web publication reviews, see [AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development). iDempiere verification takes precedence over general guidance for AD, OSGi and ERP permissions.
