# iDempiere specialists for Codex

This directory contains three independent installation choices. Two optional personal agents (`idempiere-designer`, `idempiere-reviewer`) reuse release-aware shared skills. Start with direct skills for small changes; delegate bounded design or independent review when it adds value. Model and reasoning settings are inherited rather than pinned.

See the [Spanish practical guide](GUIA.es.md) for the transferred context, prompts, token-efficiency guidance, installation, verification and measurement.

With Python 3.11+, from the repository root:

```bash
python3 codex/install.py          # dry run
python3 codex/install.py --apply
```

Skills are symlinked into `~/.agents/skills`; rendered agent TOML files go into `~/.codex/agents`. Existing conflicting files are never overwritten. Keep this checkout at its installed path. Test role discovery in a new Codex chat; parsing TOML alone does not prove client activation. A read-only role instruction does not create separate sandbox permissions.

Use `--uninstall --apply` to remove matching installed entries. Changed templates or personalized installed files require manual comparison before replacement/removal. No global config, model, permission or other project files are changed.

Edit design/review rules in `shared/`, then run `python3 codex/sync_design_skills.py`. Version directories retain standalone copies for distribution. Check with `--check` and run `python3 -m unittest discover -s codex/tests -v`.

Official references: [custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [skill discovery](https://learn.chatgpt.com/docs/build-skills). Subagents can improve independence or elapsed time but increase tokens over comparable single-agent runs; this pilot makes no measured savings claim.

## Local security review

The installer registers four shared skills, including `idempiere-security-review` from `shared/`. Critical changes use its regression and negative-test checklist and optional local Gitleaks/Semgrep checks. The harness remains opt-in. No Jenkins integration or remote monitoring is installed. See the skill references for local Codex Security and CodeQL eligibility.

Merge the [optional coding principles](AGENTS.template.md) into your existing project or global AGENTS.md after comparing them. The installer does not replace it. See [local tool setup](../shared/idempiere-security-review/references/local-tools.md) and the [opt-in project harness](harness/README.md).


## Choose the installation

| Layer | Installer and scope |
|---|---|
| Personal iDempiere specialists | `python3 codex/install.py --apply`: four shared skills and two personal roles |
| [Opt-in project harness](harness/README.md) | `python3 codex/harness/install.py /path/to/worktree --apply`: four project roles and one explicit skill |
| [General development orchestration](my-harness-codex/README.md) | Follow its own installer: seven workflow skills and six personal roles |
| [AI-Skills-Development](https://github.com/Carl0gonzalez/AI-Skills-Development) | Independent six-skill pack for general development, including publication-only web release review |

Install the layers you need; do not copy duplicate skill names. For a separate public website or portal, use the general pack's `web-release-gate` only before publication. No iDempiere release procedure is replaced by that gate.

Run installer tests from the repository root:

```bash
python3 -m unittest discover -s codex/tests -v
python3 -m unittest discover -s codex/harness/tests -v
python3 -m unittest discover -s shared/idempiere-security-review/tests -v
```

The security integration tests require the local Gitleaks and Semgrep tools; consult the linked setup and do not interpret skipped or incomplete checks as passing.
