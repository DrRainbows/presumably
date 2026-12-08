# CoLab

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (design review).
- **Memory for:** the feedback given on a design: each comment pinned to a place on a CAD model or drawing, with an owner, a status and a thread of replies.
- **Engine:** viewing CAD in the browser, comparing two revisions side by side, and more recently a model that reads a drawing and raises likely problems, drawing on past reviews.
- **Speak to it:** a browser. It takes files from the product data system or from upload. Feedback can be exported as a table. An interface for programs is not known to the assistant.
- **Unlike its family:** it does not manage the files. It keeps the one thing the vaults never kept: what the reviewers said, and what became of each remark.

## Made because

Founded in 2017 in St. John's, Newfoundland, by two mechanical engineers. Design review in most companies is a meeting with screenshots in slides, and afterwards the remarks live in someone's notes, a spreadsheet and a chain of mail. Remarks get lost, the same mistake comes back on the next program, and nobody can show a customer that a review happened. Large manufacturers and their suppliers use it for reviews across company lines.

## What it holds

- **A file and its revisions,** as brought in for review.
- **A feedback item:** a remark tied to a spot on the geometry or the sheet, with author, assignee, status, due date and replies.
- **A review:** a set of files, invited reviewers, and often a checklist of things to look for.
- **The history** of each item until it is closed.

## The six things

For a remark it keeps what most tools do not: who raised it, when, about exactly what, who must answer, and its state. Whether the person who closed it was entitled to is not held.

## Exits

Each remark ends as resolved by a change to the design, as answered without a change, or as rejected. Remarks left open past the release of the design are standing mismatches, and the tool can list them.

## Patterns frozen in

E12 (a second pair of eyes), given a memory. A11 (tell the others what broke), where past remarks are searched during later reviews. F11 (a person carries it between the tools) is what it replaces: the engineer who copied remarks from slides into a spreadsheet.

## Hollow use

- Reviews opened and closed with no remarks.
- Remarks all raised by one reviewer.
- Remarks closed in bulk on the day of release.

## Without it

A plain record can hold remarks. Tying a remark to a place on a 3D model needs something that can read the geometry.

## Probes

None. Not installed here; it is a hosted service.
