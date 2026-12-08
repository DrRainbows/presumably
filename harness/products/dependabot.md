# Dependabot

Part of [GitHub](github.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (security checking), and 6, as a maker of proposed changes.
- **Memory for:** alerts that a repository depends on a package version with a known flaw, and the pull requests it opens to move to a safe or newer version.
- **Engine:** comparing a repository's dependencies with a database of advisories, and writing the change that fixes each.
- **Speak to it:** a configuration file in the repository, GitHub's interface for alerts, and comments on its pull requests.
- **Unlike its family:** it does not stop at reporting. It proposes the fix as a pull request, and a person decides whether to merge it.

## Made because

A small London company built it in 2017 and GitHub bought it in 2019 and made it free. Knowing that a dependency is flawed is useless if nobody gets round to the upgrade, and the upgrade is usually a one-line change that a machine can write.

## What it holds

- **Alert:** the package, the vulnerable range, the advisory, a severity, and a state of open, fixed (set automatically) or dismissed.
- **Dismissal reasons:** fix started, inaccurate, no bandwidth, not used, tolerable risk.
- **Pull requests:** one per upgrade, or grouped by rule.
- **`.github/dependabot.yml`:** which package systems to watch, how often, what to ignore, how many pull requests may be open at once, and how long to wait after a new release before proposing it.

## Exits

The dismissal reasons are the exits and the ways of staying open, in plain words: inaccurate (the report was wrong), not used (wrong for us), tolerable risk (accepted), no bandwidth (put off), fix started.

## Speak to it

`gh api repos/<owner>/<repo>/dependabot/alerts` lists alerts with their state and reason.

## Patterns frozen in

F12 (a person is the author), in a small way: the machine writes the change and a person stands behind merging it.

## Hollow use

- Dozens of its pull requests open for months.
- Merging set to automatic with no tests that would notice a break.
- "No bandwidth" on alerts a year old.

## Without it

All of it, given the advisory database.

## Probes

None beyond those in the GitHub file.
