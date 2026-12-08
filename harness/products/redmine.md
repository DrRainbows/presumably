# Redmine

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers). Open source.
- **Memory for:** issues, versions, time spent, a wiki and a view of the code repository, per project, on a company's own server.
- **Engine:** none on the content. A workflow that says, for each role and each type of issue, which changes of status are allowed.
- **Speak to it:** a REST interface with a key in a header.
- **Unlike its family:** the long-lived free tracker, from 2006, found in universities, governments and engineering suppliers, especially in Germany and Japan. Authority over each change of status is set per role.

## What it holds

- **Projects** with sub-projects and members in roles.
- **Trackers** (its word for issue types), **statuses,** and the **workflow** table joining role, tracker and allowed status changes.
- **Issues** with custom fields, a parent, and relations: relates to, duplicates, blocks, precedes (with a delay, which moves dates).
- **Journals:** the history of every change, with notes.
- **Time entries,** versions, a bar chart, a wiki.
- **Commit keywords:** a commit message containing `refs #123` links to the issue, and `fixes #123` also changes its status.

**Ask the tool what it holds:** `/trackers.json`, `/issue_statuses.json`, and for one project its members and roles.

## The six things

Who may make each change is explicit, by role. A commit that "fixes" an issue is a report tied to the ask by a typed word in a message.

## Speak to it

`GET /issues.json?project_id=<id>&status_id=open&limit=100` and `GET /issues/<id>.json?include=journals,relations,children`, with the header `X-Redmine-API-Key`.

## Without it

All of it.

## Probes

None. Not installed here. It runs in a container and installs without an account.
