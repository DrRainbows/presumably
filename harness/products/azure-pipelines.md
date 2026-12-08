# Azure Pipelines

Part of Microsoft's Azure DevOps, with [Azure Repos](azure-repos.md) and [Azure DevOps Boards](azure-devops-boards.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** as [GitHub Actions](github-actions.md): pipeline definitions, runs, logs, what was built and what was deployed.
- **Speak to it:** `az pipelines runs list` and a REST interface.
- **Unlike its family:** two generations live side by side. The current form is a file, `azure-pipelines.yml`, with stages, jobs and steps, and environments that carry approvals and checks. The older form is a release pipeline drawn in the web page, with gates before and after each stage. Many companies still deploy with the older form, and it has no file to read.

## Things an agent gets wrong

Looking only in the repository for how something is deployed. Ask whether a release pipeline of the older form exists.

## Probes

None. It is a hosted service.
