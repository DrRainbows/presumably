# OpenFastTrace

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 3, needs and requirements. Open source, written in Java.
- **Memory for:** nothing of its own. It reads specification items from Markdown files and coverage tags from source code, and reports whether the chain is whole.
- **Engine:** the trace: for each item, is it covered by every kind of artifact it says it needs, and is the coverage for the current revision?
- **Speak to it:** a command line, and plug-ins for the usual Java build tools.
- **Unlike its family:** the revision is part of the id. Changing an ask means raising its revision, and everything that covered the old revision is then reported as outdated.

## Made because

Written by a small group of developers (itsallcode.org) who wanted requirement tracing in a software build with no database and no authoring tool: write items in the documentation that already exists, tag the code and tests, and let the build fail when something is not covered.

## What it holds

- **An item id** has three parts: the artifact type, a name and a revision, as in `req~login-timeout~2`. Usual types: `feat`, `req`, `arch`, `dsn` (design), `impl`, `utest`, `itest`.
- **In a Markdown file,** an item is its id on a line, a description, and keywords: `Needs: dsn, utest` (which types must cover it) and `Covers:` followed by the ids it answers.
- **In code,** a comment tag such as `[impl->dsn~login-timeout~2]` says this code covers that design item.
- **The report** lists each item as covered, uncovered, covered at an outdated revision, or pointing at something that does not exist.

## Speak to it

`java -jar openfasttrace-<version>.jar trace <folders>` prints the report and returns a failing exit code when the trace is not clean, so it can stop a build. `convert` writes the items in another format. Recalled, not run.

## Patterns frozen in

G3 (a name that does not change) joined to C5 (freeze it, then change it on purpose): the name carries its revision, so an ask cannot change quietly. C3 (every ask says how it will be answered), as the `Needs:` line. D9 (let a machine make the check that recurs).

## Hollow use

- Tags added to code that does not implement the item.
- Revisions never raised when the text changes, so nothing ever shows as outdated.

## Without it

All of it.

## Probes

None. Not installed here. It needs a Java runtime.
