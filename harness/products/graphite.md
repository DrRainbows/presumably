# Graphite

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. Its ownership may have changed since the assistant's knowledge ends.

## At a glance

- **Family:** 10, checking (review), built on [GitHub](github.md).
- **Memory for:** stacks of small pull requests that build on one another, and how long each waited for review.
- **Engine:** keeping a stack in order as its lower parts change, and merging a stack in sequence.
- **Speak to it:** a command line (`gt`) beside Git, and a web inbox of reviews. The pull requests themselves are GitHub's.
- **Unlike its family:** it exists to make changes small. A reviewer reads two hundred lines properly and waves through two thousand, so the tool lets an author split work into a chain of small changes without waiting for each to be approved before starting the next.

## Made because

Founded around 2020 by engineers who had worked at a company whose internal review tool handled such chains and who missed it on GitHub, where each pull request stands alone.

## Patterns frozen in

D2 (limit what is in work), applied to what a reviewer is asked to hold at once. E12 (a second pair of eyes), protected from its usual hollow form.

## Hollow use

Stacks of ten approved in one sitting by one reviewer, which restores the large change in ten pieces.

## Without it

All of it.

## Probes

None. Not installed here.
