# Box

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (document control), and family 16 as everyday file sharing.
- **Memory for:** files in folders in the vendor's cloud, with versions, sharing, named data attached to files, retention rules and a log of every access.
- **Engine:** sharing rules; retention and legal holds; classification labels with policies; questions answered over file contents by a language model.
- **Speak to it:** a REST interface and a command-line client.
- **Unlike its family:** it started with companies, not consumers, and built the controls a compliance officer asks for on top of simple file sharing. It is approved for United States government work at a high level.

## Made because

Started in 2005 by two students. Sharing a file with someone outside the company meant mail attachments or a transfer site. Box made a folder that outsiders could be invited into, then spent a decade adding what large and regulated customers required before they would allow that.

## What it holds

- **Files and folders,** each with a numeric id. The root folder's id is `0`.
- **Versions** of a file.
- **Collaborations:** an invitation of a person or group to a folder, with a role. Access to a folder gives access to everything under it.
- **Shared links** with their own settings.
- **Metadata:** instances of a template (a set of named fields) attached to a file.
- **Retention policies, legal holds and classification labels.**
- **Events:** who did what to which file and when, for the whole company.

## The six things

Who and when are complete through the event log. "Who may read" is exact and can be listed per file. Kind, basis and what a file answers are not held, unless a company uses metadata templates for them.

## Speak to it

Base `https://api.box.com/2.0/`. `folders/0/items`; `files/<id>`; `files/<id>/versions`; `files/<id>/metadata`; `files/<id>/collaborations`; `search?query=<text>`; `events?stream_type=admin_logs` for the company's log. Send `Authorization: Bearer <token>`.

## Hollow use

- Thousands of folders shared with outside people who left the project years ago.
- Open shared links to sensitive files.
- "Final" in file names, and several of them.

## Without it

The records fit a plain record. What stays is a place that both a company and its outside partners will accept as holding the shared copy, and the rules about who may see what.

## Probes

None. Not installed here; it is a hosted service.
