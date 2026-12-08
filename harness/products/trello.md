# Trello

Part of Atlassian since 2017.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers), and 17, personal.
- **Memory for:** boards of lists of cards.
- **Engine:** none on the content. Simple rules.
- **Speak to it:** a REST interface. A whole board can also be fetched as one JSON document.
- **Unlike its family:** the board anyone understands at first sight. A card's state is the list it sits in, and moving it is the report.

## Made because

Released in 2011 by a small software company in New York. It put the wall of index cards on a screen and nothing else, and was used for everything from software sprints to weddings. Its owner has lately repositioned it as a personal tool for capturing tasks.

## What it holds

- **Board > lists > cards.**
- **Card:** a title, a description, members, labels, a due date with a "complete" tick, checklists, attachments, comments.
- **Actions:** every event on the board, including each move of a card from one list to another, with who and when.

## The six things

Who and when for every move. Kind, basis and what a card answers are whatever people type. A card's members are its assignees by habit.

## Speak to it

`https://api.trello.com/1/boards/<id>/cards` and `/lists`. `cards/<id>/actions?filter=updateCard:idList` returns the card's moves between lists, from which the time it spent in each can be worked out.

## Patterns frozen in

F5 (one picture everyone can see). D2 (limit what is in work), by eye: a long list is visible to everyone.

## Hollow use

A "doing" list with forty cards. A board nobody has moved a card on in a month.

## Without it

All of it.

## Probes

None. Not exercised here.
