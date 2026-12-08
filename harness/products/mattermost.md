# Mattermost

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server. Every address below is a lead.

## At a glance

- **Family:** 16, speech. Open source, with paid editions.
- **Memory for:** as [Slack](slack.md): channels, threads and private messages, on servers the organization runs itself.
- **Engine:** playbooks: checklists for a recurring situation such as an incident, each run with owners, tasks and timed reminders to post a status update.
- **Speak to it:** a REST interface with a personal token, and a command-line tool.
- **Unlike its family:** the organization holds the data. It runs on networks with no connection to the internet, which is why defense organizations and governments use it, including for chat among tens of thousands of service members.

## Made because

It was the internal chat of a game studio whose earlier chat vendor would not let it take its own history out. The studio wrote a replacement and opened it in 2015. Its customers are those who cannot, or will not, put their conversation on someone else's servers.

## What it holds

Teams, channels, posts and threads; playbooks and their runs, with a retrospective at the end; banners that mark the classification of what may be said in a channel; retention policies and compliance exports.

## The six things

As Slack. A playbook run adds something chat lacks: a named owner, tasks with assignees, and a clock on reports. During an incident the tool itself asks, at a set interval, for the next status update.

## Speak to it

`GET /api/v4/channels/<id>/posts`, `GET /api/v4/posts/<id>/thread`, `GET /api/v4/teams/<id>/channels`, with a bearer token.

## Patterns frozen in

A12 (the internal tool becomes the product). F6 (nested clocks), in the timed status update.

## Hollow use

As Slack.

## Without it

As Slack. What stays here in particular: the rule about where the record may physically be.

## Probes

None. Not installed here. It runs in a container and installs without an account.
