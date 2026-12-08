# Slack

Part of Salesforce since 2021.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a workspace. Every method name below is a lead, and the limits on reading in bulk have been changing.

## At a glance

- **Family:** 16, speech.
- **Memory for:** an organization's running conversation, in channels, threads and private messages, searchable back to the start on paid plans.
- **Engine:** search; and a machine summary of a channel or thread.
- **Speak to it:** a web interface for programs, with tokens that carry named scopes.
- **Unlike its family:** it made the channel the unit of work. Its users invented a working protocol out of emoji. And its owner now restricts how much an outside program may read, which matters to any assistant that is not the vendor's own.

## Made because

It began in 2013 as the internal chat of a game studio whose game failed. Mail put every conversation in private inboxes, so a newcomer could see none of what came before. Open channels, kept and searchable, let anyone read back. Its name was an acronym for a searchable log of all conversation and knowledge.

## What it holds

- **Workspace > channels** (public, private, or shared with another company), **direct messages** and **group messages.**
- **A message:** the author, the text, and a timestamp that is also its id within the channel. A reply carries the timestamp of the message that started its thread.
- **Reactions,** **mentions,** **pins** and **bookmarks.**
- **Saved items and reminders:** a person's own list, invisible to others.
- **Canvases** (documents) and **lists** (a simple tracker).
- **Workflows:** forms and steps, including approvals.
- **Retention settings** and, on the largest plans, a full export for legal purposes.

## The six things

For a message: who, when, who may read, and the thread it belongs to. Kind is unmarked, and reactions fill the gap by custom: eyes for "I am looking at it", a tick for "done", a thumbs-up for "seen" or "agreed", which nobody can tell apart. Some teams write the custom down ("react with a tick when deployed"). That people built this unasked shows the demand for marking what kind of statement a message is.

## Exits

None. A tick reaction is the nearest thing.

## Speak to it

`conversations.list` lists channels. `conversations.history` returns a channel's messages, and `conversations.replies` a thread. `search.messages` searches as the person. Tokens for an app begin `xoxb-` and for a person `xoxp-`.

In 2025 the company sharply limited how fast unlisted apps may read message history, and barred using data read through the interface to build a lasting outside index or to train models. Its stated reason was its customers' data; the effect was to push outside assistants toward its own search interface. Which assistant may read a company's records is, in practice, also the vendor's rule.

## Hollow use

As the family. Particular to Slack: decisions made in direct messages; a channel with hundreds of members where the same four people talk; on free plans, history that is simply gone.

## Without it

A plain record holds the messages. What stays is people answering each other.

## Probes

None. Not exercised here.
