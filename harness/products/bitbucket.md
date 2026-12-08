# Bitbucket

From Atlassian. Two different products share the name: Bitbucket Cloud, and Bitbucket Data Center for a company's own servers.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control).
- **Memory for:** Git repositories with pull requests, in companies that use Jira.
- **Engine:** merge checks; a built-in pipeline runner in the cloud product.
- **Speak to it:** a REST interface. The two products have different ones.
- **Unlike its family:** its reason to exist is the tie to Jira. An issue key typed in a branch name, a commit message or a pull request title shows up on the Jira issue, and the Jira issue shows the code.

## Made because

It started in 2008 as hosting for Mercurial; Atlassian bought it in 2010 and added Git. Atlassian also had a separate server product. Companies standardized on Jira and Confluence took the code hosting from the same vendor.

## What it holds

As [GitHub](github.md) in outline: repositories, pull requests with reviewers and approvals, branch permissions and merge checks (a minimum number of approvals, passing builds, no open tasks). Two things of its own:

- **Tasks on a pull request:** small checklist items a reviewer adds, which can be required to be resolved before merging.
- **Workspaces and projects** (cloud) or **projects with keys** (server) as the containers of repositories.

## The six things

As GitHub, with "what it answers" carried by the Jira key. The link is made by a string match, so a typo breaks it.

## Speak to it

- Cloud: `https://api.bitbucket.org/2.0/repositories/<workspace>/<repository>/pullrequests?state=MERGED`, and under one pull request, `/activity` for everything that happened to it.
- Data Center: `https://<host>/rest/api/1.0/projects/<key>/repos/<slug>/pull-requests`.

## Same thing elsewhere

The Jira issue (the ask) and the pull request (the change). Status is kept in both and moved in one by automation rules, where they are set up.

## Hollow use

As GitHub, and: commits with a Jira key that has nothing to do with the change, typed to get past a rule that demands one.

## Without it

As GitHub.

## Probes

None. Not installed here.
