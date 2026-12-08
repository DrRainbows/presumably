# Planview AgilePlace

Called LeanKit until Planview renamed it.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** kanban boards that model a real process, with lanes that split and nest, limits on each lane, and cards linked from a portfolio board down to team boards.
- **Engine:** flow statistics from the cards' own history: how long things take, how much of that time was waiting, and a forecast of when a set of cards will finish, with a probability.
- **Speak to it:** a web interface for boards, cards and each card's activity.
- **Unlike its family:** it asks for reasons. Marking a card blocked requires saying why, and so does exceeding a lane's limit. How long each block lasted is kept.

## Made because

Built in Tennessee in 2009 by people running IT at a hospital company, who needed a board that matched how their work actually moved. It became the tool of teams that take kanban seriously, in operations and in hardware development as well as software.

## What it holds

Boards with lanes and limits; cards with a type, a size, planned dates, a class of service (expedite, fixed date, standard) and connections to parent and child cards; the reason and duration of each block; and the reason for each override of a limit.

## The six things

A blocked card is a standing mismatch with its basis and its age recorded. A forecast date is computed from evidence and says how sure it is.

## Patterns frozen in

D2 (limit what is in work), with the exceptions written down. C12 (risk is a report about the future), from the board's own history. G7 (computed, not stored).

## Hollow use

Block reasons of "waiting". Limits raised until they are never reached.

## Probes

None. Not exercised here.
