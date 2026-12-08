# GitLab

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control). It also covers planning (family 7) and checking (family 10).
- **Memory for:** Git repositories with merge requests, issues, epics, pipelines of automatic jobs, package and container registries, and security findings, all in one application.
- **Engine:** pipelines; security scanners whose findings attach to the merge request; approval rules.
- **Speak to it:** a REST interface, a GraphQL interface, and the `glab` command line.
- **Unlike its family:** it sets out to be the whole chain in one product, and it can be installed on a company's own servers, including networks with no connection to the internet. Governments and defense contractors run it that way.

## Made because

It began in 2011 as an open-source project by a Ukrainian developer and became a company in 2014. GitHub was a hosted service; many companies wanted the same thing behind their own firewall. GitLab then added the build system, the registries and the scanners so that a buyer needed one product and not seven.

## What it holds

- **Groups** nested in groups, holding **projects.** A project has one repository.
- **Merge request** (`!12`): the same thing as a pull request, with approvals counted against **approval rules.**
- **Issue** (`#34`), **epic** (`&5`) at group level, milestones, iterations, labels.
- **Pipeline:** defined by `.gitlab-ci.yml` in the repository. Stages contain jobs; jobs produce logs and artifacts; a pipeline belongs to a commit and usually to a merge request.
- **Environments and deployments:** what was put where, by which pipeline.
- **Vulnerability findings** per project, each with a state (detected, confirmed, dismissed, resolved).
- **Protected branches, code owners, push rules, audit events.**

Two numbers for most things: `iid`, which counts within the project and is what people quote, and `id`, which is unique on the server.

## The six things

As GitHub, with one gain: approval rules can require a named group for a named kind of change and can forbid authors approving their own work, and the audit events record changes to the rules themselves.

## Exits

Merge request: merged, closed, or open as a draft. Vulnerability: resolved (fixed), dismissed with a reason (false positive, acceptable risk, used in tests, mitigating control). The dismissal reasons are the four exits almost word for word.

## Speak to it

Base `https://<host>/api/v4/`. A project is addressed by its number or by its path with the slash written as `%2F`.

| To do this | Call |
|---|---|
| Merge requests | `GET /projects/<id>/merge_requests?state=merged` |
| Approvals on one | `GET /projects/<id>/merge_requests/<iid>/approvals` |
| Its discussion | `GET /projects/<id>/merge_requests/<iid>/notes` |
| Pipelines | `GET /projects/<id>/pipelines` |
| Issues | `GET /projects/<id>/issues` |
| Security findings | `GET /projects/<id>/vulnerability_findings` |

Send a token in the `PRIVATE-TOKEN` header.

## Hollow use

As GitHub, and:

- Pipelines with jobs marked "allowed to fail" that always fail.
- Vulnerabilities dismissed in bulk as acceptable risk with no comment.
- Approval rules satisfied by the same two people on every merge request.

## Without it

As GitHub.

## Probes

None. Not installed here. The first read on a real one: `GET /api/v4/version`.
