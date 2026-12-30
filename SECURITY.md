# Security policy

## Scope and supported versions

This policy covers the instructions, scripts, templates, and installation and review tooling in AI-Skills-Idempiere. The current `main` branch is the maintained version of this pack. Versioned directories refer to target iDempiere releases, not guaranteed security support for those ERP releases. This independent project is not responsible for fixing vulnerabilities in iDempiere core, third-party plugins, or individual deployments.

## Reporting a vulnerability

Please disclose suspected vulnerabilities privately and avoid publishing evidence that would put users at risk.

- If the repository's [private vulnerability reporting form](https://github.com/Carl0gonzalez/AI-Skills-Idempiere/security/advisories/new) is enabled, submit your report there.
- If the form is unavailable, open a public issue requesting a private security contact **without** describing the vulnerability or exposing sensitive information.
- For vulnerabilities in upstream software, use that project's own verified security reporting process.

A useful report includes the affected skill or script, repository commit, affected versions, a minimal reproducible example using synthetic data, expected and actual behavior, possible impact, and mitigation suggestions where known. Redact credentials, tokens, personal data, customer identifiers, and private URLs. Do not test against systems without authorization.

The maintainer will assess reports as availability permits and coordinate remediation and disclosure with the reporter. No fixed response time or bounty is promised.

## Safe use

Review instructions and scripts before executing them, use the least privilege needed, isolate testing from production, and verify the target checkout and release. Never supply secrets to agents, commits, issue reports, or logs. Treat generated output as requiring human review; do not use a skill as a substitute for a project's review, access control, or deployment approval.
