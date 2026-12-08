# Microsoft 365

The suite and the service behind it: Word, Excel, PowerPoint, Outlook, OneNote, Teams, SharePoint, OneDrive and more, under one organization's directory.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a tenant. Every address below is a lead.

## At a glance

- **Family:** 16, speech.
- **Memory for:** nearly everything an organization says: its mail, files, chats, meetings, calendars and notebooks, for hundreds of millions of people.
- **Engine:** an index over all of it for search, and since 2023 for the vendor's assistant; compliance functions that label, retain, hold and audit.
- **Speak to it:** Microsoft Graph, one interface and one permission model over the whole store.
- **Unlike its family:** it is the largest single store of statements most organizations have. Whoever may read it, person or program, reads most of what the organization knows.

## Made because

Microsoft moved its office programs and the servers behind them into a subscription service from 2011. For a customer it replaced several servers and their administrators. For Microsoft it joined products that had been sold separately into one body of data.

## What it holds

The contents of its members (see [Outlook](outlook.md), [Word](word.md), [Excel](excel.md), [PowerPoint](powerpoint.md), [OneNote](onenote.md), and Teams and SharePoint), plus:

- **A directory** of people, groups and devices.
- **Sensitivity labels** and **retention labels** on files and mail.
- **An audit log** across every product: who opened, changed, shared or deleted what.
- **Holds and searches** for legal cases.

## The six things

As each member. "Who may read" is the part that matters most at this level, and it is set in two ways: the sharing of each file and mailbox, and the permissions granted to each program.

## Speak to it

Microsoft Graph, at `https://graph.microsoft.com/v1.0/`. Separate hosts serve United States government tenants, and what is offered there lags the commercial service.

A program reads in one of two ways. With **delegated** permission it acts as one signed-in person and sees what that person may see. With **application** permission it acts as itself and sees whatever an administrator granted, across everyone. An administrator must consent to the broader permissions.

One call searches across mail, files and chats that the person may see: `POST /search/query`.

## Patterns frozen in

The delegated permission is the arrangement this project's glove assumes: an assistant reading with one person's access, on that person's behalf. Whether a given assistant is allowed to do so is the organization's decision, made by its administrator.

## Hollow use

Sharing set wider than anyone meant, unnoticed for years because nobody could search everything. The arrival of an assistant that can is what exposed it in many organizations.

## Without it

A plain record with permissions. What stays: the organization's rule about who and what may read.

## Probes

None. Not exercised here.
