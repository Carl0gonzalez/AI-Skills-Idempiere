# Sources

- [Hengsin's iDempiere component skills](https://github.com/hengsin/idempiere-skills): annotation-based processes, callouts, model factories, events, REST and ZK patterns.
- [iDempiere core contribution skills](https://github.com/idempiere/idempiere/tree/75ad26081a1745ab64831567861ad8f9f6f78d36/.agents/skills): contribution workflow, coding, database changes, tests, builds, PR review and Jira guidance.
- [Official iDempiere development documentation](https://docs.idempiere.org/): project conventions and development requirements. In particular, [Contributing to iDempiere](https://docs.idempiere.org/docs/basic-development/contributing-to-core/contributing-to-idempiere) and [Using AI Agents](https://docs.idempiere.org/docs/basic-development/contributing-to-core/using-ai-agents) document the seven upstream core skills and their usage. The [official documentation repository](https://github.com/idempiere/idempiere.github.io) maintains these pages.

The catalog contains adapted workflows. The target project's instructions, APIs and licenses apply when implementing code.

## Local security tooling

- [Gitleaks](https://github.com/gitleaks/gitleaks): default secret-detection rules and local Git/directory scans.
- [Semgrep CLI](https://semgrep.dev/docs/cli-reference): local rule engine and CLI options; the repository includes its own focused Java rules.
- [GitHub CodeQL CLI](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-cli): standalone analysis; use only for eligible repositories under the applicable terms.
- [Codex configuration](https://developers.openai.com/codex/concepts/customization) and [Codex Security workflows](https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security): instructions, skills and local security review guidance.

No third-party binaries, proprietary rulesets, actual secret values, customer data or audit reports are included.
