# Figma

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 16, speech (drawing), and 5, as the design tool for software screens.
- **Memory for:** the design of a product's screens: frames, the components they are built from, the values (colours, spacing) those components use, and the comments on all of it.
- **Engine:** components. A master component is defined once and used many times, and a change to the master reaches every use. Libraries of components are published to other files, which are told when an update is available.
- **Speak to it:** a REST interface that returns a file as a tree of nodes; and a connection made for coding assistants that hands them the structure of a selected screen.
- **Unlike its family:** it runs in a browser, and many people work in a file at once. Two-thirds of its users are not designers. A frame can be marked "ready for development", which is the moment a design stops being a proposal.

## Made because

Founded in 2012 by two students. Design files had been single-user documents mailed between designers and thrown over a wall to developers as pictures. A design that lives at a link, which developers can inspect and comment on, removed the hand-off file. An attempt by Adobe to buy the company was abandoned in 2023, and it became a public company in 2025.

## What it holds

- **File > pages > frames > nodes.** A node has an id, a type, a name, a position and its visual properties.
- **Component** and **instance.** An instance follows its component except where it has been overridden, and can be detached, which makes it a plain copy.
- **Variables:** named values with modes, such as a colour that differs between light and dark themes.
- **Library:** components and variables published from one file to others. A file using an old version is offered the update.
- **Comments** pinned to a spot, resolved or not.
- **Version history,** and on larger plans, branches that are reviewed and merged.
- **Status for developers:** a frame marked ready, with a view of what changed since it was marked.

## The six things

A file has its history: who changed what, when. A comment has an author, a place and a state. An instance answers to its component. The "ready" mark is a designer's statement that this is now the ask, and the view of changes since then is a suspect flag on that ask.

## Speak to it

`https://api.figma.com/v1/files/<key>` returns the document tree. `/files/<key>/nodes?ids=<id>` returns part of it, `/images/<key>?ids=<id>` a picture, `/files/<key>/comments` the comments. Send a token in the `X-Figma-Token` header.

## Patterns frozen in

C17 (template and choices), as component and instance. C5 (freeze it, then change it on purpose), as the ready mark. The hand-off from design to code is a promise ("it will look like this") turning into an ask on someone else.

## Hollow use

- Instances detached throughout, so the design system no longer governs anything.
- Everything marked ready.
- Comments unresolved at release.
- Many files named "final".

## Without it

The records fit a plain record. People agreeing on how a thing should look, by looking, is what stays.

## Probes

None. Not exercised here.
