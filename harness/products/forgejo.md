# Forgejo

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control). Open source.
- **Memory for:** as [Gitea](gitea.md), from which it was split.
- **Speak to it:** the same REST interface as Gitea in nearly all respects, at `/api/v1/`.
- **Unlike its family:** the difference is who owns it. It is run by a non-profit association in Germany, under a licence that keeps derived work open, with decisions made in public. The association also runs a free public host, Codeberg.

## Made because

When Gitea's maintainers formed a company in 2022 and took control of the name and the domains, part of the community decided that a tool holding everyone's shared history should not depend on one company's choices. They copied the code and have since let it diverge. Some large open-source projects have chosen it to replace their own hosting for the same reason.

## What it holds

As Gitea. Work in progress aims to let separate installations exchange issues and pull requests with each other, so a contributor need not hold an account on every host.

## Patterns frozen in

A2 (who pays decides what binds), seen from the user's side: the split was over who decides what happens to the tool, not over anything the tool does.

## Without it

As GitHub.

## Probes

None. Not installed here.
