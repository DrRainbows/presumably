# Windchill

From PTC.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** parts, documents and CAD data with their versions, the product structure, and a full change process.
- **Engine:** configuration specifications, which decide which version of each part a structure shows; effectivity; options and variants; workflow; baselines.
- **Speak to it:** an OData web interface that describes itself, in addition to the browser client.
- **Unlike its family:** the first of the large systems built for the browser. Common in United States defense and in medical devices and industrial equipment.

## Made because

A company founded in 1996 by people from an older CAD vendor wrote a product data system in Java for the web, and PTC bought it in 1998 to go with its Pro/ENGINEER CAD (now Creo). Defense contractors and the armed services adopted it, partly because it handled access marks and data packages for suppliers.

## What it holds

- **Part** (`WTPart`): number, name, and a version written as revision and iteration together (`B.3`). A part also has a view, usually Design or Manufacturing, and each view has its own structure.
- **Document** (`WTDocument`) and **CAD document** (`EPMDocument`), linked to the parts they describe.
- **Structure:** a usage link runs from one iteration of the parent to the child part as such, not to a version of it. Which version of the child appears is decided on opening, by the configuration specification: latest, a baseline, a lifecycle state, or effectivity.
- **Lifecycle state** per version (In Work, Under Review, Released, Obsolete, or the installation's own). A promotion request moves a set of objects to a new state without a full change.
- **Changes:** Problem Report, Variance (a deviation or a waiver), Change Request, Change Notice. A change notice has tasks, each listing affected objects and resulting objects.
- **Contexts:** products and libraries hold the data; projects hold work in progress with outsiders.
- **Baselines, effectivity** (date, serial number, lot), **packages** for sending data out, and **security labels.**

**Ask the tool what it holds:** `GET /Windchill/servlet/odata/<domain>/$metadata` for each domain lists the entity types, properties and navigations as installed.

## The six things

As the family, and strong. A Variance is a named record of the fourth exit, with a quantity or a period. Reviewers and approvers are recorded per workflow task with their role.

## Speak to it

Base `https://<host>/Windchill/servlet/odata/`.

| To do this | Call |
|---|---|
| Find a part | `GET ProdMgmt/Parts?$filter=Number eq '<number>'` |
| Its structure | navigate from the part (`Uses`), or call the structure action in the same domain |
| Documents | `GET DocMgmt/Documents?$filter=...` |
| Change notices and requests | `GET ChangeMgmt/ChangeNotices`, `GET ChangeMgmt/ChangeRequests`, `GET ChangeMgmt/ProblemReports` |
| Contexts | `GET DataAdmin/Containers` |

Reading needs only a login. Anything that writes needs a token fetched first and sent in a header.

Things an agent gets wrong: reading the Design view when the question is about the Manufacturing view; getting only the latest iteration when a released one was wanted; treating the part and its CAD document as one object.

## Hollow use

As the family, and:

- Promotion requests used to release everything, so the change process is bypassed.
- Variances renewed each lot.
- Change tasks whose resulting objects are empty.

## Without it

As the family.

## Probes

None. Not installed here. First reads on a real one: the `$metadata` of `ProdMgmt`, then one part by number.
