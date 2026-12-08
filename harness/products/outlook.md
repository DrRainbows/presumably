# Outlook

From Microsoft. The program for mail and calendars; the service behind it is Exchange.

## Status

Recalled on 2026-11-26; known well. Outlook is installed on this machine and was deliberately not opened for this file, because it holds a person's mail. Every address below is a lead.

## At a glance

- **Family:** 16, speech, and 17, personal.
- **Memory for:** mail and its attachments, calendars and meeting invitations, contacts, and a person's own flags and categories.
- **Engine:** none on the content. Rules that file mail; free and busy times for scheduling.
- **Speak to it:** Microsoft Graph, with the person's own access.
- **Unlike its family:** mail is the one channel that crosses every company boundary, and its record is the one lawyers ask for. Who knew what, and when, is settled from mailboxes.

## Made because

Internal mail and the appointment diary, made electronic in the 1990s. Mail persists through every newer tool because it needs no shared system: any two people with addresses can exchange it.

## What it holds

- **A message:** from, to, copy, blind copy, sent time, subject, body, attachments, and the ids that tie it to the message it answers and to its conversation.
- **"On behalf of":** a message sent by a delegate shows both names.
- **A meeting invitation** and each invitee's response: accepted, tentative, declined, or none.
- **Flags and categories:** a person's own marks on a message, such as "follow up by Friday". Nobody else sees them.
- **Folders, rules, shared mailboxes, distribution lists.**
- **Retention and legal hold,** set by the organization.

## The six things

| Thing | In a mail |
|---|---|
| Kind | Not marked. |
| Who, and with what authority | The sender's account, and "on behalf of". Authority is the sender's position. |
| When | The sent time. |
| Basis | Attachments and quoted text. |
| What it answers | The reply ids in the header, and the quoted text. |
| Who may read | The recipients. |

Five of six, by a header standard older than the product. Software in the 1980s tried to add the sixth by making people label each message as a request or a promise, and people would not. A language model can now read the kind from the body.

An accepted invitation is a small promise with a name and a date (pattern F3). "Tentative" is unknown, stated.

## Exits

None. A flag is private, so my open item and yours are separate lists, and neither of us sees the other's.

## Speak to it

Base `https://graph.microsoft.com/v1.0/` (government tenants use other hosts).

| To do this | Call |
|---|---|
| Recent mail | `GET /me/messages?$select=subject,from,toRecipients,ccRecipients,receivedDateTime,conversationId&$top=25` |
| Search | add `$search="<text>"` |
| One message with attachments | `GET /me/messages/<id>?$expand=attachments` |
| Calendar for a period | `GET /me/calendarView?startDateTime=<t>&endDateTime=<t>` |

Things an agent gets wrong: taking the quoted text at the bottom of a thread as what was originally written; missing a recipient who was blind-copied; reading a calendar time without its zone.

## Hollow use

As the family. Particular to mail: copying a manager on everything as cover; an ask with five recipients and no name on it.

## Without it

A plain record holds messages. What stays is the address that works across every boundary, and the organization's duty to keep what was said.

## Probes

None. Not exercised here, on purpose.
