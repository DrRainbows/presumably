# GitHub Actions

Part of [GitHub](github.md).

## Status

Checked in part on 2026-11-26 against the `gh` command line installed here: the commands below marked (seen here) exist. No workflow was run. The rest was recalled the same day and is known well.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** what ran on each change to a repository: the workflow definitions, each run with its jobs, steps and logs, what was built, and what was deployed to which named environment.
- **Engine:** it runs jobs on machines, GitHub's or the owner's, when an event happens: a push, a pull request, a time, a person's request.
- **Speak to it:** the `gh` command line and the REST interface.
- **Unlike its family:** it sits in the same product as the code and its review, and most open-source software is now built on it.

## What it holds

- **Workflows:** files in `.github/workflows/`, in the repository, so the definition of the check has the same history as the code.
- **Runs,** each with a `status` (queued, in progress, completed) and, once complete, a `conclusion`: success, failure, cancelled, skipped, timed out, neutral, action required.
- **Jobs and steps** with their logs. Logs are kept for a limited time (90 days by default).
- **Artifacts:** files a run saved.
- **Environments,** with rules (named reviewers must approve; wait a set time) and a history of deployments.
- **Secrets and variables.**

## Speak to it

- `gh run list --json status,conclusion,headSha,workflowName` (seen here).
- `gh run view <id> --log` and `--log-failed` (seen here).
- `gh workflow list`, and `view`, `run`, `enable`, `disable` (seen here). The last three change things.
- `GET /repos/<owner>/<repo>/actions/runs`.

Things an agent gets wrong:

- **Reading a green tick as "tested".** Ask which jobs ran. A skipped job passes a required check. A step marked `continue-on-error` fails silently.
- **Trusting `uses: owner/action@v4`.** The tag can be moved to other code, and in 2025 an attack did exactly that to a popular action. A commit hash is the fixed form.
- **Rerunning until it passes.** Each attempt is kept; look at how many there were.

## The six things

| Thing | In GitHub Actions |
|---|---|
| Kind | A run is a report. A rule on a branch that requires it turns it into a gate. |
| Who, and with what authority | The person or program that triggered it; for an environment, the reviewer who approved. |
| When | Times on every run, job and step. |
| Basis | The commit, and the workflow file as it was at that commit. |
| What it answers | The commit or pull request. |
| Who may read | As the repository. |

## Hollow use

A main branch red for weeks. Tests rerun until green. Required checks that path filters skip. Workflows disabled "temporarily".

## Patterns frozen in

D9 (let a machine make the check that recurs), C7 (a gate before each step you cannot undo), G3 (a name that does not change) in the matter of tags and hashes.

## Probes

```probes
gh run list --help => --json
gh run view --help => --log
gh workflow --help => List workflows
```
