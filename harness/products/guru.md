# Guru

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 16, speech (wikis and shared notes).
- **Memory for:** an organization's answers as short cards, each with a person or group responsible for it and a date by which it must be confirmed again.
- **Engine:** the verification cycle; detection of duplicates; an assistant that answers from the cards and from connected tools, with citations.
- **Speak to it:** a REST interface; and it shows cards inside chat, the browser and support tools.
- **Unlike its family:** every card says whether it can be trusted right now. "Verified by this person on this date" shows in green. When the interval runs out it turns to "needs review" and its verifier gets a task.

## Made because

Founded in Philadelphia in 2013 for sales and support teams, who answer customers from what the company's knowledge base says and are embarrassed when it is wrong. A wiki gives no sign of which pages are current. This one makes each piece of knowledge small enough for one expert to own and puts a clock on their ownership.

## What it holds

- **Card:** a question or topic and its answer, in a collection.
- **Verifier:** the person or group who vouches for the card. **Interval:** how long the vouching lasts.
- **Trust state:** verified, with who and when; or unverified.
- **Questions put to experts:** an unanswered question is routed to someone who knows, and the answer becomes a card.
- **Usage:** how often each card was seen and copied.

## The six things

For each statement: who stands behind it, since when, and until when. That is authority and time in a form most tools lack. The route from an unanswered question to an expert to a recorded answer is a small loop, kept whole.

## Speak to it

`https://api.getguru.com/api/v1/` followed by `search/query` or `cards/<id>`, with a user and a token.

## Patterns frozen in

B5 (one who answers) and F6 (nested clocks), for knowledge. F7 (know who knows).

## Hollow use

- Verifiers who confirm every card on the day it expires without opening it.
- A trust score kept high by setting every interval to a year.

## Without it

A plain record can hold the cards. What stays: a named person vouching for each, and being asked again.

## Probes

None. It is a hosted service.
