# GitLab CI

Part of [GitLab](gitlab.md).

## Status

Recalled on 2026-11-26; known well. Not checked against a system. Every command and address below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** as [GitHub Actions](github-actions.md): pipeline definitions, each pipeline with its jobs and logs, what was built, and what is deployed where.
- **Engine:** runners, GitLab's or the owner's, that execute jobs in stages.
- **Speak to it:** the `glab` command line and the REST interface.
- **Unlike its family:** it keeps a record of deployments as a first-class thing. Each environment shows which commit is on it now and what was there before, and offers to go back.

## What it holds

- **The definition:** one file, `.gitlab-ci.yml`, at the root of the repository.
- **Pipelines,** made of stages, made of jobs. A job is created, pending, running, then success, failed, canceled, skipped or manual.
- **Artifacts** with an expiry.
- **Environments and deployments.** A protected environment needs named approvers.

## Speak to it

- `glab ci list`, `glab ci status`, `glab ci view`.
- `GET /api/v4/projects/<id>/pipelines`, `/pipelines/<id>/jobs`, `/environments`, `/deployments`.

Things an agent gets wrong: "passed with warnings" means a job that is allowed to fail did fail. A manual job that nobody started leaves a pipeline waiting, and whether that blocks depends on the file.

## Probes

None. Not installed here.
