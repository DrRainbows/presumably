# Azure Repos

The code hosting part of Microsoft's Azure DevOps.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control). Its work tracking is in family 7.
- **Memory for:** Git repositories with pull requests, inside an Azure DevOps project. Older installations also hold Microsoft's earlier central version control (TFVC).
- **Engine:** branch policies.
- **Speak to it:** the Azure DevOps REST interface and the `az repos` commands.
- **Unlike its family:** a branch policy can require that every pull request be linked to a work item. Where that is on, "what does this change answer" always has a value.

## Made because

Microsoft's own development platform, grown from Team Foundation Server. Companies on the Microsoft stack, and regulated ones that wanted work items, code, builds and tests under one audit trail, use it.

## What it holds

As [GitHub](github.md) in outline. Its own points:

- **Branch policies:** a minimum number of reviewers, a required link to a work item, a build that must pass, all comments resolved, and automatic reviewers by path.
- **Pull request threads** with a status each (active, resolved, won't fix, closed).
- **Links to work items,** stored as real links and visible from both sides.

## Speak to it

`https://dev.azure.com/<organization>/<project>/_apis/git/repositories/<repository>/pullrequests?searchCriteria.status=completed&api-version=7.1`, and for one pull request, `/workitems` and `/threads`. From the command line: `az repos pr list`.

## Hollow use

As GitHub, and: one catch-all work item linked to every pull request to satisfy the policy.

## Without it

As GitHub.

## Probes

None. Not installed here.
