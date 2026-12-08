# Sentry

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services), and 11, quality.
- **Memory for:** the errors a running program throws: each with its stack trace, the events before it, the release, the user affected and the device.
- **Engine:** a library inside the program that reports each error; grouping of like errors into one issue; and linking of an issue to the release and the code change that probably caused it.
- **Speak to it:** a REST interface with a token, and a command line tool.
- **Unlike its family:** it reports from inside the program and speaks to developers, where most monitoring watches from outside and speaks to operators.

## What it holds

Issues, each a group of events. An issue is unresolved, resolved or archived, and has an assignee. Rules can assign by the owner of the code involved. Releases, with the commits in each.

## Exits

- **Resolved in a release.** If the same error arrives from that release or a later one, the issue reopens by itself, marked as a regression. The claim "fixed" is checked against the product's own later reports.
- **Archived until.** An issue can be set aside until it happens a stated number of times more, or affects a stated number of users. That is an accepted difference with a condition for its return.

Both are rare on the registry.

## Speak to it

A lead: `https://sentry.io/api/0/projects/<organization>/<project>/issues/` lists issues.

Things an agent gets wrong: events carry users' data. And grouping can merge two different faults or split one.

## Hollow use

Thousands of unresolved issues nobody triages. Everything archived in bulk.

## Patterns frozen in

C14 (the product keeps reporting), E2 (four exits), with two of them checked by machine.

## Probes

None. It is a hosted service, and its command line is not installed here.
