# Ignition

From Inductive Automation.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every function name and address below is a lead.

## At a glance

- **Family:** 8, making (plant control and data), and 18, integration and data.
- **Memory for:** a plant's tags with their present values, its alarms, its history, and the screens operators use.
- **Engine:** it reads devices through drivers and the industry's standard interface, evaluates alarms, writes history to a database, and runs scripts.
- **Speak to it:** the gateway's web page (port 8088 by default), its scripting functions, the database it logs to, and its standard interface for tags.
- **Unlike its family:** licensed per server with no limit on tags, screens or users, which changed the pricing of the whole trade after 2003. It runs on Windows, Linux and macOS. History goes into an ordinary database that the customer owns, so anything can read it.

## What it holds

- **Tags** in folders. Each has a value, a quality and a time. Types defined by the user serve as templates for equipment.
- **Alarms** in four states: active or cleared, each acknowledged or not. A journal of alarm events.
- **History,** in tables of the customer's database.
- **An audit log** of who wrote which value to which tag, if it is switched on.
- **Projects:** the screens and scripts, kept as files, so version control works.

**Ask the tool what it holds:** browse the tag tree.

## Speak to it

In its scripting (a form of Python):

- `system.tag.browse("[default]")` lists tags.
- `system.tag.readBlocking(["[default]Line1/Speed"])` returns value, quality and time.
- `system.tag.queryTagHistory(paths=[...], startDate=..., endDate=...)` reads history.
- `system.alarm.queryStatus()` and `system.alarm.queryJournal()` read alarms.
- `system.tag.writeBlocking(...)` writes. It moves the plant. Ask first.

Things an agent gets wrong: ignoring quality. A value with bad quality is the last one seen before the connection failed, and is not a report of the present.

## The six things

| Thing | In Ignition |
|---|---|
| Kind | A tag is a report. A set point is another tag, and nothing marks which is which except its name. |
| Who | The device for values; the user for writes, in the audit log. |
| When | A time on every value. |
| Basis | Not held. |
| What it answers | Not held. |
| Who may read | Roles and zones. |

## Hollow use

Alarm lists with hundreds standing. Alarms shelved or disabled for months. Screens showing values whose quality is bad.

## Patterns frozen in

C14 (the product keeps reporting), G9 (unknown is a value) in the quality carried by every value.

## Probes

None. Not installed here.
