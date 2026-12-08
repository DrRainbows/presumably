# Jama Connect

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead: try it read-only first.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** requirements, tests and risks as items of configurable types, with relationships, versions, baselines and reviews.
- **Engine:** suspect flags on relationships, and rules for which item types may relate to which.
- **Speak to it:** a web interface returning JSON, described by the installation itself.
- **Unlike its family:** the review is a first-class record. People who never edit requirements are invited to read, comment and approve a fixed set of items, and the approvals are kept.

## Made because

Founded in Portland, Oregon in 2007 as a browser tool for teams who found DOORS too heavy. It sold on ease of use and on its reviews, first to medical device and semiconductor makers, then to car makers and aerospace. It is owned by private equity. Its buyers are companies that must show the chain to a regulator and want engineers to use the tool without an administrator standing by.

## What it holds

- **Project > sets and folders > items.** A set holds items of one type. Types and their fields are configured per installation.
- **Three ids per item:** the number used by the interface, the document key people quote (such as `PRJ-REQ-12`), and a global id shared by copies of an item that are kept in step across projects.
- **Relationships** with a type and a direction (upstream, downstream) and a suspect flag. A relationship rule says which types may be linked and what coverage is expected.
- **Versions** of each item. **Baselines** of a chosen set of items.
- **Reviews:** a frozen list of item versions sent to named reviewers and approvers, with comments, votes and optional signatures. A review can be revised, and each revision is kept.
- **Tests:** test cases, plans, cycles and runs with results.
- **Workflow:** a status field per type with allowed moves; items can lock on approval.

**Ask the tool what it holds:** `GET /rest/v1/itemtypes` returns every type and field. `GET /rest/v1/picklists` returns the value lists. `GET /rest/v1/relationshiptypes`. The installation serves its own description of the interface under `/api-docs/`.

## The six things

As the family, with one gain: a review records who approved which version of which item, and when. That is closer to "who, and with what authority" than a status field. Whether the approver is the asker is still not held.

## Exits

Status values are set per installation. The review has its own: approved, rejected, needs more work. A failed test run can raise a defect inside Jama or in a tracker. Accepting a difference has no record of its own.

## Speak to it

Base address `https://<name>.jamacloud.com/rest/v1/` for the hosted product.

| To do this | Call |
|---|---|
| List projects | `GET /projects` |
| Items of a project | `GET /items?project=<id>` |
| One item | `GET /items/<id>` |
| What it traces down to and up to | `GET /items/<id>/downstreamrelationships`, `GET /items/<id>/upstreamrelationships` |
| Its versions | `GET /items/<id>/versions` |
| Search | `GET /abstractitems?contains=<text>` |
| Baselines and what they hold | `GET /baselines?project=<id>`, `GET /baselines/<id>/versioneditems` |
| Test runs | `GET /testruns?testCycle=<id>` |

Things an agent gets wrong:

- Results come 20 at a time and at most 50. Page with `startAt` and `maxResults`.
- Custom fields carry the type's number in their name (`verification_method$89`), so the same field has a different name in each type.
- Pick-list values come back as numbers. Resolve them with `GET /picklistoptions/<id>`.
- Login is basic or by OAuth client credentials (`/rest/oauth/token`).

## Hollow use

As the family, and:

- Reviews approved by every approver within minutes of opening.
- Reviews with dozens of invited reviewers and comments from two.
- "Clear all suspect" used on a whole set.
- Relationship rules loosened until coverage reads full.

## Skip

The activity stream, dashboards and the document export templates.

## Without it

As the family. The review is the part to keep: a named set of statements, at fixed versions, put in front of named people who each say yes or no. That is an acceptance step, and a plain record needs one.

## Probes

None. Not installed here. First reads on a real one: `GET /rest/v1/projects`, `GET /rest/v1/itemtypes`.
