# Renovate

From Mend. Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (security checking), and 6, as a maker of proposed changes.
- **Memory for:** as [Dependabot](dependabot.md): proposed upgrades of everything a repository depends on.
- **Engine:** finding version references in some ninety kinds of file and writing the change for each new release, under rules.
- **Speak to it:** a configuration file in the repository (`renovate.json`), and an issue it keeps in the repository as a dashboard.
- **Unlike its family:** it works on every major code host and is far more configurable. An organization can publish its policy once as a shared preset. Each proposal can show how old the release is and how often other projects' tests passed after taking it.

## Made because

Written in 2017 by one developer for teams with hundreds of repositories, where upgrade proposals had to be grouped, scheduled and merged by rule or they drowned everyone.

## What it holds

- **Configuration:** rules matched by package, kind of file or size of update, each setting grouping, schedule, labels, reviewers, automatic merging, and a minimum age for a release before it is proposed.
- **Pull requests** per update or group.
- **The dependency dashboard:** one issue listing every update that is open, waiting for its schedule, held back by a limit, or ignored, with a box to tick to release each.
- **Merge confidence:** for a given upgrade, the release's age, how many projects have adopted it, and how often their tests passed afterwards.

## The six things

Merge confidence is basis drawn from strangers: a report of what happened when others made the same change.

## Patterns frozen in

F5 (one picture everyone can see), as the dashboard issue.

## Hollow use

As Dependabot.

## Without it

All of it.

## Probes

None. Not installed here.
