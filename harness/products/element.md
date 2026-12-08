# Element

A chat program for the Matrix network. Matrix is the open standard; Element is the best-known program and company for it.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server. Every address below is a lead.

## At a glance

- **Family:** 16, speech. Open source.
- **Memory for:** conversations in rooms that no single server owns. Each participating server keeps a full, signed copy of each room it takes part in.
- **Engine:** replication of a room's history between servers, and end-to-end encryption.
- **Speak to it:** the Matrix interface between a program and its server.
- **Unlike its family:** it works like mail: an address has a name and a server, and people on different servers talk without sharing a provider. Several European governments and armed forces have built their official messengers on it.

## Made because

Started in 2014 to do for chat what the mail standards did for mail: let anyone run a server and still reach everyone. Governments took it up because it let them run their own servers, encrypt everything, and still talk to partners on other servers.

## What it holds

- **Room:** a history of events, linked so that each refers to those before it, with hashes and signatures. A server can verify a history it received from another.
- **Event:** an id, a sender, a time, a type (such as a message, a membership change, a reaction) and content. An event can state that it relates to another: as a reply, an edit, a reaction, or part of a thread.
- **Room state:** name, members, and **power levels,** which are numbers saying who may do what: send, invite, remove, change settings.
- **Encryption** between the participants' devices, so servers, and any program without the keys, cannot read the content.

## The six things

An event has a type, a sender, a time, a signature and a stated relation to what it answers, and the room's power levels state authority. The type field is open to extension. Of the tools in this family it comes nearest to carrying all six in its envelope, and nothing in it yet marks an event as an ask, a promise or a report.

## Speak to it

`GET /_matrix/client/v3/rooms/<room id>/messages?dir=b&limit=50` reads back through a room, for an account that is a member and holds the keys.

## Patterns frozen in

G5 (nothing erased) and a history that parties who do not trust each other can each verify, as [Git](git.md) has for files.

## Without it

A plain record holds messages. What stays is a history that several organizations each hold and can each check.

## Probes

None. Not installed here.
