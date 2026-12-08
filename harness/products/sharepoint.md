# SharePoint

Part of [Microsoft 365](microsoft-365.md), and still run on their own servers by many organizations.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a site. Every address below is a lead.

## At a glance

- **Family:** 16, speech (wikis and shared files), and 6, as document control.
- **Memory for:** an organization's files in libraries, its lists, and its internal web pages.
- **Engine:** none on the content. Versioning, approval of items, search, and flows that act on changes.
- **Speak to it:** Microsoft Graph, an older REST interface of its own, and a PowerShell module.
- **Unlike its family:** it holds the files behind Teams and OneDrive, so most of an organization's documents are in it whether or not anyone thinks of themselves as using it. Its lists are the bare skeleton of every tool, and have been since 2001.

## Made because

Microsoft released it in 2001 so departments could have a shared place for documents and simple lists without asking the IT department for a database. It became the intranet, the document store and the forms platform of organizations that run on Microsoft's tools.

## What it holds

- **Sites,** each with **document libraries** and **lists.**
- **A file in a library:** versions, optionally major and minor; check-out; and columns of metadata defined per library.
- **A list:** rows with typed columns. Every home-made tracker in a Microsoft shop is one of these or a spreadsheet.
- **Content approval:** an item is pending, approved or rejected, with the approver and a comment.
- **Permissions** that pass down from site to library to folder to item, unless someone breaks the chain. Sharing links add access for anyone holding the link, anyone in the organization, or named people.
- **Retention labels;** an item declared a record cannot be changed.
- **Pages** and news.

**Ask the tool what it holds:** for a site, list its lists and libraries and the columns of each. Columns have a display name and an internal name, and they differ.

## The six things

An item has a creator, a last editor, dates, a version history and, where approval is on, who approved it. A content type and the metadata columns can say what kind of document it is. "Who may read" is exact in principle and tangled in practice.

## Speak to it

- Graph: `/sites/<id>/lists`, `/sites/<id>/lists/<id>/items?expand=fields`, `/sites/<id>/drive/root/children`, and versions of a file under its drive item.
- Its own interface: `<site>/_api/web/lists/getbytitle('<name>')/items`.
- A list view fails above five thousand items unless the query is indexed.

Things an agent gets wrong: using a column's display name in a query; assuming a file's permissions are its library's; reading the latest draft where the latest approved version was meant.

## Used for what it was not made for

A quality system, a product data system and a contract deliverables portal, built from a library, an approval flow and version history. It holds the files. It does not know which revision of a part goes with which, or from when.

## Hollow use

- Deep folder trees inside a library, with the metadata columns empty.
- Approval switched on and every item approved by its author.
- Sharing so loose that an assistant with one employee's access can read salaries. Nobody noticed while finding things was hard.

## Without it

All of it. What stays is the rule about who may read what, which here needs cleaning up before any assistant is let in.

## Probes

None. Not exercised here.
