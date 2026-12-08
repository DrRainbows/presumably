# Wiz

## Status

Recalled on 2026-11-26; known in outline. Not checked against the service. In 2025 Google agreed to buy the company; where that stands is not known to the assistant.

## At a glance

- **Family:** 10, checking (security checking), for cloud environments.
- **Memory for:** everything in an organization's cloud accounts (machines, storage, identities, network paths, software, secrets) as one connected graph, and the dangerous combinations found in it.
- **Engine:** it reads the cloud accounts through read-only access, with nothing installed on the machines, builds the graph, and looks for paths an attacker could follow.
- **Speak to it:** a GraphQL web interface with a token.
- **Unlike its family:** it reports few things. Where a scanner lists thousands of weaknesses, it reports an issue only where several coincide: a machine open to the internet, with a serious flaw, holding a key to sensitive data.

## Made because

Founded in 2020 by a team that had built a cloud security product before. Companies moving to the cloud had a scanner for each kind of problem and a flood of findings nobody could rank. Reading everything through the provider's own interfaces, with no agents to deploy, meant a customer saw results the first day, and it grew faster than any software company before it.

## What it holds

- **The graph:** resources and the relations among them.
- **Issue:** a combination matched by a control, with a severity, a status (open, in progress, resolved, rejected) and a due date set by policy. A rejection carries a reason: false positive, exception, or won't fix.
- **Projects:** a mapping of resources to the teams that own them, so each issue has someone who answers for it.
- **Findings** of single weaknesses, kept beneath the issues.

## The six things

It works out who must act (the owning team) from tags and projects, which most checkers leave to a person. An issue's basis is the path through the graph.

## Patterns frozen in

B5 (one who answers), derived from data. And it is an existing case of one reader going through many systems with read-only access and telling each owner what matters, which is what this project's glove is meant to do for a person.

## Hollow use

Issues rejected as exceptions with no end date; projects that map everything to one catch-all team.

## Without it

The graph is a record. Building it needs read access to the real cloud accounts.

## Probes

None. It is a hosted service.
