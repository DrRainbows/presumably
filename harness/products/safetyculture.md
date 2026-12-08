# SafetyCulture

Its app was called iAuditor until 2021.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 11, quality (audits and inspections).
- **Memory for:** checklists, and every inspection done with one: each answer, with photos, notes, a signature, the time and the place, plus the actions raised from failed items.
- **Engine:** a checklist on a phone that works with no signal, scores itself, and can demand a photo and create an action when an item fails.
- **Speak to it:** a REST interface, and an open-source exporter that writes everything to files or a database.
- **Unlike its family:** made for the person on the site, kitchen or shop floor, and free to start. It spread from supervisors upward, one team at a time, and is used for any repeated check, from scaffolding to store openings.

## Made because

An Australian who had investigated workplace injury claims started it in 2004, having seen that the paper safety checklist either was not done or was filed and never read. A checklist on the phone everyone carries, which produces a finished report with pictures the moment it is completed, got used.

## What it holds

- **Templates:** questions with answer types, scoring and rules ("if this fails, require a photo and raise an action").
- **Inspections:** who, when, where, each answer and its evidence, a score, a signature.
- **Actions:** a task with an assignee, a due date and a status, tied to the item that raised it.
- **Issues** reported by anyone, often by scanning a code on the wall.
- Assets, sensors and short training lessons.

## The six things

For each check done: who, when, where and a photograph. The photograph is basis that paper never had.

## Speak to it

`https://api.safetyculture.io/audits/search?modified_after=<time>` lists inspections; `/audits/<id>` returns one in full; feeds exist for inspections and actions. Send a bearer token.

## Patterns frozen in

D1 (write down how, and record each time), for front-line work. F14 (one person at a time), as the way it spreads.

## Hollow use

- An inspection of sixty items completed in under a minute, every answer "pass".
- The same photograph on successive days.
- Inspections whose recorded place is the office and not the site.
- Actions raised and never closed.

## Without it

All of it. The photograph still has to be taken by someone standing there.

## Probes

None. It is a hosted service.
