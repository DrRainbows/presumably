# Confluence

From Atlassian.

## Status

Recalled on 2026-11-26; known well. Not checked against a site. A connection to an Atlassian account exists in this session and was deliberately not used. Every address below is a lead.

## At a glance

- **Family:** 16, speech (wikis).
- **Memory for:** an organization's written knowledge as pages in spaces: how things are done, what was decided, what was said in meetings, what a product should do.
- **Engine:** none on the content. Search, and small live elements that pull data from elsewhere.
- **Speak to it:** a REST interface and a query language of its own.
- **Unlike its family:** it sits beside Jira in most companies that use either, so a page can show a live list of issues and an issue can point at its page. Requirements, decisions and meeting notes for software teams very often live here.

## Made because

Atlassian released it in 2004 as a wiki that a company's administrators could accept: spaces with permissions, pages with history, and a rich editor. It replaced shared drives full of documents for teams that wanted to link pages to each other and to their tracker.

## What it holds

- **Space > page tree.** A page has a title, a body, a creator, a last editor, a version number, labels, and restrictions on who may view or edit.
- **Version history** of each page, with comparison.
- **Comments,** on the page and inline, each resolved or not.
- **Tasks:** a line with a tick box, a mentioned person and a date, written anywhere in a page. A report can gather every task for a person or a space.
- **Templates** that give a page a kind: meeting notes, a decision (with a status of not started, in progress or decided, and the people who drive, approve, contribute and are informed), product requirements, a retrospective.
- **Live elements:** a list of Jira issues from a query; a table of values gathered from a set of pages; an excerpt of another page shown in place.
- **Status marks:** a coloured word that an author types.
- **Page views,** on some plans: how many people opened a page.

**Ask the tool what it holds:** list the spaces, then the labels and templates in use in one of them.

## The six things

| Thing | In Confluence |
|---|---|
| Kind | By template, where one was used. A decision page and a meeting-notes page are told apart by their form. |
| Who, and with what authority | Creator and each editor. A decision template names an approver. Nothing records that the approver approved, beyond a typed status. |
| When | Every version is dated. |
| Basis | Links, by habit. |
| What it answers | Links, and the page's place in the tree. An inline task belongs to the page it was written in. |
| Who may read | Space permissions and page restrictions. |

## Exits

None. A decision page has a status someone types. A task has a tick box.

## Speak to it

For the hosted product, base `https://<site>.atlassian.net/wiki/`.

| To do this | Call |
|---|---|
| Pages of a space | `GET api/v2/pages?space-id=<id>` |
| One page with its body | `GET api/v2/pages/<id>?body-format=storage` |
| Its versions | `GET api/v2/pages/<id>/versions` |
| Search | `GET rest/api/content/search?cql=<query>` |
| Tasks | `GET api/v2/tasks` |

The query language: `space = ENG and type = page and lastmodified > now("-7d")`.

Things an agent gets wrong: reading the top search result without its last-modified date; missing that a table on the page is live and shows today's data, not the data when the page was written; ignoring restrictions and assuming everyone can see what it can.

## Same thing elsewhere

A requirement here is also an epic in Jira. A decision here was made in a meeting or a chat and written up afterwards, or not. Each team's "how we deploy" exists once per team.

## Patterns frozen in

C13 (decide once, write why), as a template. F2 (write it where you will find it). The inline task is the action list of minutes (pattern F3), by assignment and without a promise.

## Hollow use

- The first search result was last edited three years ago.
- Decision pages that stay "in progress".
- Meeting notes whose tasks are never ticked.
- A status mark typed green.
- Spaces that are dumping grounds, and several pages with the same title.

## Skip

Macros for layout, themes, blog posts.

## Without it

All of it. What stays: someone who answers for a page being true.

## Probes

None. Not exercised here, on purpose.
