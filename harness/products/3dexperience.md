# 3DEXPERIENCE (ENOVIA)

From Dassault Systèmes. ENOVIA is the name for its data management and governance applications.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** the product as CAD structure and as engineering items, with maturity states, revisions and change actions, on one platform shared with design, simulation and manufacturing applications.
- **Engine:** configuration by effectivity and options; maturity rules; search across everything.
- **Speak to it:** web services that need a login ticket, a security context and a token. On older installations, a command language called MQL.
- **Unlike its family:** CATIA design happens inside it. The CAD model is not a file checked into a vault; it is data on the platform. Access is decided by the pairing of a role, an organization and a collaborative space.

## Made because

Dassault assembled it from its own CATIA data manager and two acquisitions, then rebuilt the lot as one platform from about 2008. Aircraft makers, car makers and shipyards that design in CATIA are its core. The company's aim is that every discipline works on the same data, with licences sold as roles.

## What it holds

- **Physical product:** the CAD-centred structure of references and instances.
- **Engineering item:** the part as engineering manages it, with its own bill of materials. An installation may use one of the two structures or both, linked.
- **Maturity state:** Private, In Work, Frozen, Released, Obsolete.
- **Revisions,** and configured structures where one structure holds several variants or stages by effectivity.
- **Change Action:** the central change record, listing proposed and realized changes. Change requests and change orders sit above it where used.
- **Issues, documents, bookmarks** (folders of pointers).
- **Collaborative spaces:** containers that decide who sees what.

## The six things

As the family. "Who may read" is the pairing of role, organization and collaborative space, and a query made in the wrong one returns nothing without saying why.

## Speak to it

- Web services under the platform's data server, for engineering items, change actions, documents and issues. Each call needs a session from the platform's login service, a `SecurityContext` header naming role, organization and space, and for writing a token fetched first.
- MQL on installations that still allow it: queries of the form "find business objects of this type, name and revision, and select these fields".

Things an agent gets wrong: the missing or wrong security context; confusing the physical product with the engineering item; quoting a name and revision where the permanent id was needed.

## Hollow use

As the family, and: everything left "In Work" for the life of a program because freezing is inconvenient; change actions created after the change was made, to satisfy the release rule.

## Without it

As the family.

## Probes

None. Not installed here.
