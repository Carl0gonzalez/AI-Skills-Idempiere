# Contributing

Thank you for helping improve AI-Skills-Idempiere, an independent collection of reusable skills for iDempiere development. Contributions and constructive feedback are welcome.

## Before opening an issue

- Search the existing [issues](https://github.com/Carl0gonzalez/AI-Skills-Idempiere/issues) and read the [catalog](README.md) and [version selection guide](docs/VERSIONING.md).
- Identify the affected skill and target iDempiere version. Report issues with this pack here; report upstream core bugs through the [official iDempiere contribution process](https://docs.idempiere.org/docs/basic-development/contributing-to-core/contributing-to-idempiere).
- Report security concerns using [SECURITY.md](SECURITY.md), not public issues containing sensitive details.

## Proposing changes

1. Fork the repository and use a focused branch based on `main`.
2. Keep the change scoped to one issue or improvement. Reuse existing skills rather than duplicating workflows.
3. Match the target release's actual APIs, Application Dictionary, build system and documentation. The target checkout's instructions and upstream policies take precedence for core work.
4. Keep skill entry points and supporting resources together. Preserve useful activation criteria and explain version-specific differences. Update applicable version copies, shared instructions, and both English and Spanish catalogs when their descriptions or scope change.
5. Credit original authors and link verified sources in [docs/SOURCES.md](docs/SOURCES.md) when adapting external work. Only submit material you have the right to share under the repository's [MIT license](LICENSE). Do not include proprietary internal skills, customer data, secrets, or deployment credentials.
6. Validate the change and open a pull request using the template. Describe what was tested, the environment, and what remains unverified. AI-assisted contributions are welcome; the submitting contributor remains responsible for correctness, license compliance, and the evidence provided.

## Local checks

Run from the root of your clone using Python 3.11+ for changes to the relevant tooling:

```bash
python3 -m unittest discover -s codex/tests -v
python3 -m unittest discover -s codex/harness/tests -v
python3 -m unittest discover -s codex/my-harness-codex/tests -v
python3 -m unittest discover -s shared/idempiere-security-review/tests -v
git diff --check
```

For skill-only changes, also verify the frontmatter, references, and representative task examples in the intended release. Test changes to core or plugin guidance against real target APIs and isolated test environments when applicable. You do not need to run unrelated database or deployment workflows to change documentation. Do not claim a test or platform was verified unless you actually ran it.

## Review

Maintainers review scope, technical evidence, source attribution, privacy and usability. A pull request may be accepted, revised, or declined. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).
