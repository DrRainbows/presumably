# Google Workspace

Gmail, Drive, Docs, Sheets, Slides, Meet, Calendar and Chat, under one organization's account.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 16, speech.
- **Memory for:** as [Microsoft 365](microsoft-365.md): an organization's mail, files, calendars, meetings and chat.
- **Engine:** search, and the vendor's assistant across all of it.
- **Speak to it:** an interface per product, under one sign-in with named scopes of access.
- **Unlike its family:** it was built for the browser from the start. A document is one copy with an address, edited by many people at once. There is nothing to attach and nothing to merge.

## Made because

Google bought a browser word processor and a browser spreadsheet in 2006 and gave them away with its mail. The idea that a document lives at a link and everyone works in the same copy came from here, and the older suites spent a decade adopting it.

## What it holds

- **Files in Drive,** each with a permanent id, an owner, and a list of who may view, comment or edit. A shared drive belongs to the organization, so its files do not leave with a person.
- **Version history** of every file, with named versions.
- **Comments** that can be assigned to a person, which turns a remark into an action with an owner.
- **Suggestions:** proposed edits, each accepted or rejected.
- **Approvals:** a file sent to named approvers with a due date. It is locked while they decide, and their decisions are kept.
- **An audit log** for administrators: who viewed, edited and shared what.

## The six things

As the family. Two gains: an assigned comment names who must answer, and an approval records who agreed to which version, and when.

## Speak to it

- Drive: `files.list` with a query, `files.export`, `revisions.list`, `comments.list`, `permissions.list`.
- Docs: `documents.get` returns the document as structured JSON.
- Sheets: `spreadsheets.values.get` with a range, and an option to return formulas, raw values or displayed values.
- Gmail: `users.messages.list` with a search string, `users.threads.get`.
- Calendar: `events.list`.

Access is granted scope by scope. A service account can be allowed by an administrator to act for any user in the organization.

## Hollow use

As the family. Particular to links: files shared with "anyone who has the link", years ago, and forgotten.

## Without it

As Microsoft 365.

## Probes

None. Not exercised here.
