# Core contribution skills

**English** | [Español](README.es.md)

Seven workflows for contributions to iDempiere core. Read the target checkout's AGENTS.md, local skills and official documentation first. Core contribution policies do not automatically apply to private plugins.

**Origin and attribution.** These seven core contribution skills are adaptations of the [official iDempiere core repository](https://github.com/idempiere/idempiere) instructions ([AGENTS.md](https://github.com/idempiere/idempiere/blob/75ad26081a1745ab64831567861ad8f9f6f78d36/AGENTS.md) and [.agents/skills](https://github.com/idempiere/idempiere/tree/75ad26081a1745ab64831567861ad8f9f6f78d36/.agents/skills) at reference commit `75ad260`) and the official [contribution guide](https://docs.idempiere.org/docs/basic-development/contributing-to-core/contributing-to-idempiere) and [Using AI Agents](https://docs.idempiere.org/docs/basic-development/contributing-to-core/using-ai-agents) documentation, maintained in the [iDempiere documentation repository](https://github.com/idempiere/idempiere.github.io). Credit belongs to the iDempiere project and its contributors. This independently maintained pack adapts those workflows; it is not an official iDempiere distribution and does not replace the target checkout’s upstream instructions.

| Skill | Purpose |
|---|---|
| [idempiere-contribution-workflow](idempiere-contribution-workflow/SKILL.md) | Prepare Jira-linked branches, focused commits, documentation and PRs. |
| [idempiere-core-coding-standards](idempiere-core-coding-standards/SKILL.md) | Preserve transactions, role access, API compatibility and dual-database behavior. |
| [idempiere-database-changes](idempiere-database-changes/SKILL.md) | Specify UI changes and review developer-generated Centralized-ID migrations. |
| [idempiere-unit-tests](idempiere-unit-tests/SKILL.md) | Write/run core regression tests using declared GardenWorld fixtures. |
| [idempiere-headless-build-run](idempiere-headless-build-run/SKILL.md) | Build core and handle authorized SyncDB/server operations with exact evidence. |
| [idempiere-pr-review](idempiere-pr-review/SKILL.md) | Review in gates and test integration in an isolated worktree. |
| [idempiere-jira-tickets](idempiere-jira-tickets/SKILL.md) | Draft reproducible bug/feature reports and private security reports. |

## Selection and security

Core changes must preserve contribution policies and test environments of the target branch. Use [idempiere-security-review](../shared/idempiere-security-review/SKILL.md) for access and data boundary reviews, and [idempiere-unit-tests](idempiere-unit-tests/SKILL.md) for reproducible regressions. Keep security findings private under the project policy; do not automatically publish PRs or tickets. The [general pack](https://github.com/Carl0gonzalez/AI-Skills-Development) complements projects outside core without replacing these workflows.

## PR review helper

The PR-review skill includes an isolated-worktree helper. It preserves the original checkout and refuses cleanup when the review worktree contains additional work. Requirements: Git 2.31+, Bash 3.2+ and a configured local Git identity; Windows uses Git Bash. Read the skill before running the helper. See [core policy](CORE_POLICY.md).


See the [repository catalog](../README.md) and [version selection](../docs/VERSIONING.md).
