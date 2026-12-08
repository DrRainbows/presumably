# Gitea

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control). Open source.
- **Memory for:** as [GitHub](github.md) in small: repositories, pull requests, issues, releases, packages, and automatic jobs.
- **Engine:** a job runner that accepts the same workflow files as GitHub's.
- **Speak to it:** a REST interface that describes itself, and a command line called `tea`.
- **Unlike its family:** one small program that a single person can run on a spare machine. It is what a team reaches for when it wants its own hosting with no vendor and almost no upkeep. Other products are built on it.

## Made because

A community of developers split it in 2016 from an earlier one-person project, so that more than one person could decide its direction. In 2022 some of its maintainers formed a company to sell a hosted and a paid edition, and part of the community left to make [Forgejo](forgejo.md).

## What it holds

As GitHub in outline: repositories under users and organizations, teams with permissions, pull requests with reviews and required approvals, protected branches, issues with labels and milestones, releases, a package registry, webhooks.

**Ask the tool what it holds:** the installation serves a full description of its interface at `/api/swagger`.

## Speak to it

Base `https://<host>/api/v1/`. `repos/<owner>/<repo>/pulls?state=all`, `repos/<owner>/<repo>/issues`, `repos/<owner>/<repo>/pulls/<n>/reviews`. Send `Authorization: token <token>`.

## Without it

As GitHub.

## Probes

None. Not installed here. It installs without an account; the first read on a running one is `GET /api/v1/version`.
