# iDempiere 14 Skills

**English** | [Español](README.es.md)

The **15 skills** in this directory target iDempiere 14 projects. Select this set for the matching project source and build configuration.

Model design, technical design and review are copies of shared skills; edit `shared/` and refresh with `codex/sync_design_skills.py`. Do not duplicate them in a project when installed globally.

## Catalog

| Skill | Purpose |
|---|---|
| [idempiere-local-postgres](idempiere-local-postgres/SKILL.md) | Read-only PostgreSQL diagnosis and explicit write controls. |
| [idempiere-migration-review](idempiere-migration-review/SKILL.md) | Audit model, schema, AD and Java/OSGi consistency. |
| [idempiere-model-designer](idempiere-model-designer/SKILL.md) | Specify entities, references, lifecycle and dictionary requirements. |
| [idempiere-pipo-integrity-review](idempiere-pipo-integrity-review/SKILL.md) | Review dictionary/physical types and PackOut dependencies. |
| [idempiere-plugin-compiler](idempiere-plugin-compiler/SKILL.md) | Discover the real target-platform builder and report artifacts. |
| [idempiere-plugin-version-upgrader](idempiere-plugin-version-upgrader/SKILL.md) | Plan and verify existing-plugin upgrades on isolated release branches. |
| [idempiere-plugin-component-developer](idempiere-plugin-component-developer/SKILL.md) | Implement processes, callouts, events and factories with compatible registration. |
| [idempiere-plugin-designer](idempiere-plugin-designer/SKILL.md) | Translate functional requirements into minimal Java/OSGi designs. |
| [idempiere-plugin-manual-generator](idempiere-plugin-manual-generator/SKILL.md) | Derive English functional manuals and test guides from actual code/metadata. |
| [idempiere-plugin-readme](idempiere-plugin-readme/SKILL.md) | Write English plugin README files using repository evidence. |
| [idempiere-plugin-wiki-page](idempiere-plugin-wiki-page/SKILL.md) | Prepare evidence-based MediaWiki pages for iDempiere plugins. |
| [idempiere-plugin-test-developer](idempiere-plugin-test-developer/SKILL.md) | Write regression tests with the existing framework and isolated fixtures. |
| [jenkinsfile-developer](jenkinsfile-developer/SKILL.md) | Maintain release-aware Jenkins builds and documentation pipelines. |
| [skill-architect](skill-architect/SKILL.md) | Design focused reusable skills when an existing workflow cannot cover the task. |
| [skill-reviewer](skill-reviewer/SKILL.md) | Review activation, scope, overlap, structure and instruction quality. |

## Use

Copy the selected skill directories, including their resources, into the project's skill library. Use one version copy per skill name. Add relevant [shared skills](../shared/README.md); use [core guidance](../core/README.md) for core contributions under the target checkout's rules.

Check the actual release APIs, scaffold and build before applying a workflow. See [version selection](../docs/VERSIONING.md) and the [repository catalog](../README.md).

iDempiere 14 targets development sources. Verify the source revision and a compatible builder; do not infer Docker tags from the version number.

## Verification and workflow selection

For a normal change, use the relevant skill from this release and its tests. Changes to permissions, company/organization scope, SQL, REST, credentials, sensitive data or critical transactions also warrant [idempiere-security-review](../shared/idempiere-security-review/SKILL.md) and local checks; that shared skill is not duplicated in the 15-entry set. The [harness](../codex/harness/README.md) is opt-in. For a standalone web app or a portal’s final publication review, use [AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development). Do not mix other release APIs, use production data as tests, or publish just because a review finishes.
