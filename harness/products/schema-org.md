# schema.org

## Status

Checked in part on 2026-11-26: the pages for `AskAction`, `ReplyAction`, `InformAction`, `ConfirmAction` and `AcceptAction` at schema.org answered (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 18, integration and data (ontologies).
- **Memory for:** a shared vocabulary for describing things on web pages so that programs can read them: products, events, people, organizations, recipes, reviews. Several hundred types.
- **Speak to it:** each type has a page at `https://schema.org/<Type>`. Pages on the web carry the descriptions as JSON inside the page.
- **Unlike its family:** the most widely used vocabulary in the world, on tens of millions of websites. The large search engines started it in 2011. It is loose on purpose: no strict logic, and anyone may use a part of it.

## What it says about acts

It has a type for an act, with who did it, to what, with what result, and a status: potential, active, completed or failed. Among its subtypes are asking, replying, informing, confirming, accepting, rejecting, authorizing and assigning (the first five seen here). It also has an order, an offer and a demand.

So a second public vocabulary already names the kinds of statement in this theory, and the states an act passes through. Some mail programs read this markup in a message and show a button for the act.

## Probes

```probes
curl -s -I https://schema.org/AskAction => 200
curl -s -I https://schema.org/AcceptAction => 200
```
