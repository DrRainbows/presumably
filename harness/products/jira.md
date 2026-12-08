# Jira

## Status

Recalled on 2026-11-25 from the assistant's memory of Jira Cloud; known well. Not checked against a live installation or against the current documentation. Treat every address and command below as a lead, and try it read-only first.

## At a glance

- **Family:** 7, planning and tracking work. Sold to every department.
- **Memory for:** one item per piece of work. Each item mixes three acts in one record: someone's ask (the reporter), someone's assignment (the assignee), and the current claim about progress (the status).
- **Engine:** a state machine that each installation configures per item type; a query language (JQL).
- **Speak to it:** a web interface that returns JSON, and JQL. Many companies also reach it through a connector made for assistants.
- **Read this file when:** asked what is open, who has it, how long it has been there, or to file or move an item.

## Made because

Began in 2002 as a bug tracker for software teams, sold cheaply and straight to the team. It spread sideways into every kind of work because an issue is the skeleton common to all tools and little else: an item with an id, a type, an owner, a state and links. On 2026-11-23 the vendor's own page said it is for "design, marketing, HR, operations, and engineering".

## What it holds

- **Issue:** key (such as ABC-123, never reused), type, summary, description, reporter, assignee, status, resolution, priority, labels, components, versions, due date, times of creation, last update and resolution, parent, links with a named type and a direction, comments, attachments, logged hours, and custom fields whose ids differ in every installation.
- **History of each issue:** who changed which field, from what to what, and when.
- **Workflow per issue type:** statuses and the allowed moves between them. A move can require fields, check conditions and trigger actions.

**Ask the tool what it holds** (all read-only):

| What | Address |
|---|---|
| Every field, with the ids of the custom ones | `GET /rest/api/3/field` |
| Issue types | `GET /rest/api/3/issuetype` |
| Statuses | `GET /rest/api/3/status` |
| Resolutions, which are its exits | `GET /rest/api/3/resolution` |
| Link types | `GET /rest/api/3/issueLinkType` |
| Moves allowed for one issue now | `GET /rest/api/3/issue/{key}/transitions` |

## The six things

| Thing | In Jira |
|---|---|
| Kind (ask, promise, report) | Not a field. Issue type (bug, task, story) is a different thing. One issue is an ask when it is created, looks like a promise once it has an assignee, and acts as a report when its status moves. An assignee is someone named. Nothing records that person saying yes. |
| Who, and with what authority | Reporter, assignee, and the author of every change. Project roles and permission schemes say who may move, edit or close. |
| When | Creation, last update, resolution, and a time on every change. |
| Basis | Free text, attachments and links. No field says on what evidence a status was set. |
| What it answers | The parent, and typed links. What a link type means is a local habit. |
| Who may read | A permission scheme per project, and a security level per issue. |

## Exits

Default resolutions. Installations change them.

| Jira's word | Exit, or way of staying open |
|---|---|
| Done, Fixed | the thing was fixed |
| Cannot Reproduce | the report was wrong |
| Won't Do, Won't Fix | one code for three things: the difference was accepted, the ask was withdrawn, or nobody cared |
| Duplicate | merged into another issue, where it may stay open |
| reassigned | handed over |
| moved to a later sprint or version | put off |

Two things are missing by default. No code says "the ask was wrong and was changed": the text is edited, and only the history shows it. And there is no acceptance: "Done" is set by whoever moves the issue, usually the person who did the work.

## Engine

The workflow state machine and JQL. How long an issue has been open, and in which state it waited, is stored nowhere. It has to be computed from the history.

## Speak to it

Jira Cloud, version 3 of its web interface. All recalled. Installations that a company hosts itself use `/rest/api/2` and differ.

| To do this | Call |
|---|---|
| Find issues | `POST /rest/api/3/search/jql` with a JQL string and the fields wanted. This replaced `/rest/api/3/search` in 2025. |
| Read one issue with its history | `GET /rest/api/3/issue/{key}?expand=changelog` |
| Create | `POST /rest/api/3/issue` |
| Change fields | `PUT /rest/api/3/issue/{key}` |
| Move it to another state | `POST /rest/api/3/issue/{key}/transitions` with an id taken from the `GET` on the same address |
| Comment | `POST /rest/api/3/issue/{key}/comment` (version 3 wants the text as a JSON tree; version 2 takes plain text) |
| Link two issues | `POST /rest/api/3/issueLink` |

JQL that answers the usual questions:

- Everything open in a project, oldest first: `project = ABC AND statusCategory != Done ORDER BY created ASC`
- What one person has open: `assignee = currentUser() AND resolution = Unresolved`
- What was closed this week: `status CHANGED TO "Done" AFTER -7d`
- What an issue is linked to: `issue in linkedIssues("ABC-1")`

## Same thing elsewhere

An issue is very often a second or third copy of something:

| The thing | Also held in |
|---|---|
| The ask | the mail or chat message where it was first made; a requirement in a requirements tool |
| The promised date | an activity in the schedule, usually with a different date |
| The change | a change request in the product data tool; a pull request and its commits, tied by the key typed into a branch name or message |
| A defect | a nonconformance or corrective action in the quality system |
| A test and its run | an add-on, or a test tool |
| An outage | the incident in the operations tool |
| Status | a row in somebody's spreadsheet and a slide in the weekly review |

## Patterns frozen in

G3 (the key), F3 in a weak form (a name and a date, by assignment and with no promise), E2 in part (the resolutions), D2 and F5 (boards that limit and show the work in hand), G5 in part (field history is kept; comments can be edited and deleted).

The practice it was made to carry: a team that looks at its open items together on a short clock, limits how many are in work at once, and closes each one with a stated reason.

## Hollow use

Signs visible in the data:

- Statuses that move with no commit, document or test result near them in time.
- Many items closed together on the last day of a sprint or the day before a review.
- "Won't Do" with no comment.
- Items reassigned many times.
- Due dates moved more often than met.
- Items open for hundreds of days whose "updated" time is recent.
- Nothing is ever reopened.

## Used for what it was not made for

Requirements, risk registers, test management, change control, corrective actions, purchase requests, hiring and onboarding.

## Skip

Boards, sprints, dashboards, the add-on marketplace, and the schemes for screens and notifications. None is needed to read or move issues.

## Without it

Jira is the common skeleton with a state machine and a query language, so all of it fits in one plain record read by an assistant. It has no engine that would have to be written again.

What would still be needed with Jira gone is what Jira holds weakly or not at all today: a person saying yes to each piece of work, a person accepting it when it is done, and a record of who may decide.

## Probes

None. No installation was used. The first calls to try on a real one, all read-only: `GET /rest/api/3/myself`, `GET /rest/api/3/field`, `GET /rest/api/3/resolution`.
