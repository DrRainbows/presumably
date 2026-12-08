# Glean

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 16, speech (search across a company).
- **Memory for:** an index of everything in an organization's tools (files, chats, wikis, trackers, customer records, code), with each item's permissions, and a graph of who works with whom on what.
- **Engine:** search that returns only what the asking person could open in the source tool; an assistant that answers from the results with citations; and assistants that carry out tasks.
- **Speak to it:** a web interface for search and chat, an interface for adding one's own content with its permissions, and a connection through which other assistants can use its search.
- **Unlike its family:** the nearest commercial relative of this project's glove. One reader goes through all of a company's tools with the person's own access and answers with sources.

## Made because

Founded in California in 2019 by engineers from a search company, who saw that a growing firm's knowledge was spread over a hundred tools, each with its own search. Finding who knew something, or which of four copies of a document was the real one, took hours a week.

## What it holds

- **Connectors** to over a hundred tools.
- **For each item:** its text, its location, its last change, and who may see it.
- **A graph** of people, teams, documents and activity, used to rank results for the person asking.
- **Curated answers,** each with an owner and an expiry date.
- **A directory** of people and what they work on.
- **Findings for administrators** about content shared more widely than it should be.

## The six things

It keeps "who may read" for everything, and enforces it at the moment of the question. It does not know what kind of statement a document makes or which loop it belongs to. It retrieves text.

Its three hard problems are the ones any reader across tools will meet: permissions (who may read), freshness (as of when), and authority (which of several copies is the one to believe).

## Things to know

In 2025 the maker of a major chat tool restricted how outside products may read and store its customers' messages, which cut into this product's index. A company's records sit inside vendors' tools, and the vendors have a say in which assistant reads them.

## Hollow use

An answer assembled from the most popular document, which is three years old, because popularity was the signal.

## Without it

An assistant with the same access does the same reading. What stays: the organization's decision about what may be read, and someone who can say which copy is true.

## Probes

None. It is a hosted service.
