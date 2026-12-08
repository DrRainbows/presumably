# MediaWiki

The software behind Wikipedia, and behind many organizations' internal wikis.

## Status

Recalled on 2026-11-26; known well. Not checked against an installation. Every address below is a lead.

## At a glance

- **Family:** 16, speech (wikis). Open source.
- **Memory for:** pages of text, every past version of each, and beside each page a second page for discussing it.
- **Engine:** none on the content. Templates, categories, and a full comparison of any two versions.
- **Speak to it:** a web interface that returns JSON.
- **Unlike its family:** nothing is ever lost and every edit is attributed. Each page has a talk page, where disagreements about what the page should say are argued and kept. It is the largest working example of people writing together with a complete record.

## Made because

Written in 2002 for an encyclopedia that anyone could edit. Open editing only works if every change can be seen, attributed and undone, so the history, the talk page, the watchlist and the patrol of recent changes are what the software is. Engineering organizations and intelligence agencies adopted the same software for internal wikis.

## What it holds

- **Page** in a **namespace** (main, talk, user, template, category, file).
- **Revision:** the full text at one moment, with who saved it, when, and a one-line summary of why.
- **Talk page** for every page.
- **Templates:** text included in many pages from one source.
- **Maintenance marks** placed on a page or a sentence: "citation needed", "disputed", "out of date".
- **References:** footnotes citing sources.
- **Categories,** watchlists, protection levels.
- **Its sister software for structured data** stores a fact as a statement with a value, qualifiers such as the date it held, references to sources with the date retrieved, and a rank of preferred, normal or deprecated. A deprecated statement stays, marked wrong, with the reason.

## The six things

For any sentence: who wrote it and when can be found from the history. Basis is a footnote, and its absence can be flagged by anyone with a "citation needed" mark, which is a public statement that the basis is missing. The talk page holds the dispute. Kind is not marked. The structured-data form goes further: a claim, its qualifiers, its sources and its standing are separate fields.

## Exits

A disputed statement is corrected, sourced, removed, or left standing with its mark. The marks are standing mismatches, visible to every reader.

## Speak to it

`<site>/w/api.php?action=query&prop=revisions&titles=<title>&rvprop=timestamp|user|comment|content&rvslots=main&format=json` returns a page's revisions. `list=recentchanges` and `list=search` are the other common reads.

## Patterns frozen in

G5 (nothing erased), G4 (who said it, when, on what basis), E12 (a second pair of eyes), all as culture carried by tooling. F12 (a person is the author), at the scale of millions of authors.

## Hollow use

In an organization's wiki: pages nobody watches, so the many-eyes check that the software assumes is absent. The history is perfect and nobody reads it.

## Without it

A plain record that keeps every version. What stays: people who watch pages and care whether they are true.

## Probes

None. Not installed here. Any public wiki answers the query above without an account.
