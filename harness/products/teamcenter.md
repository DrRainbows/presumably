# Teamcenter

From Siemens.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every name below is a lead, and every installation renames and extends the data model.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** every part and document of a product, their revisions, the files attached to each, the product structure, and the changes, for very large manufacturers.
- **Engine:** revision rules, which decide which revision of every part appears when a structure is opened; effectivity by date and unit; variant configuration; workflow.
- **Speak to it:** a web client (Active Workspace), an older desktop client, service calls over HTTP, and command-line utilities on the server.
- **Unlike its family:** the largest installed base, especially among car makers, aircraft and engine makers and machinery builders. Heavily customized everywhere, so no two installations have the same types.

## Made because

It joins two older systems, one from the maker of Unigraphics CAD and one from SDRC, merged under UGS in the early 2000s. Siemens bought UGS in 2007. Its buyers have products with hundreds of thousands of parts, many plants, and decades of service life, and they pay for a system that can say exactly what each vehicle or engine is made of.

## What it holds

- **Item** (a number that stays) > **Item Revision** (A, B, or 001, 002) > **Datasets** (the attached files: CAD models, drawings, PDFs), each joined by a named relation.
- **Structure:** a bill of materials view on an item revision. A line can point at an exact revision of a child ("precise") or at the child item, leaving the revision to be chosen by rule ("imprecise").
- **Revision rule:** a named rule such as "Latest Working" or "Latest Released". The same assembly opened under two rules shows different parts. Always find out which rule produced what you are looking at.
- **Release status:** an object attached to a revision by a workflow. It can carry effectivity.
- **Changes:** Problem Report, Change Request, Change Notice. Each has folders of problem items, impacted items, solution items and reference items.
- **Workflow:** tasks with named reviewers and sign-offs, kept with the object.
- **Classification, schedules, requirements and manufacturing plans** in further modules.
- **Access:** by group and role, by project, and by a rule tree; export-control licences can be attached.

**Ask the tool what it holds:** the installation's own type and property definitions, which are readable through the services and in the client's object properties. Custom types usually carry a short prefix.

## The six things

As the family, and strong: sign-offs name the person and the role, release status is dated, and effectivity says from which unit a change applies. Basis is the weak one: a free-text reason.

## Speak to it

- **Services over HTTP:** log in, then call named operations for queries, properties, structures and changes. The exact operation names depend on the version and are not recalled reliably.
- **Saved queries** are the usual way to search: each is a named form with fields.
- **Server utilities** export data as XML for exchange and migration.
- A dedicated connector passes items, bills and changes to SAP.

Things an agent gets wrong: reading a structure without knowing the revision rule; confusing item, item revision and dataset; taking the owning user for the person who made the last change.

## Hollow use

As the family, and:

- Workflows with a dozen sign-off steps completed in one afternoon.
- Structures left "imprecise" where the build needed exact revisions, so nobody can say what was actually specified on a date.
- Datasets attached to released revisions and replaced afterwards.

## Without it

As the family. At this scale the working-out of configurations is heavy computation, and the installation's custom types are themselves a record of how the company thinks about its product.

## Probes

None. Not installed here.
