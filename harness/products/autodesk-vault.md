# Autodesk Vault

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** CAD files from Inventor and AutoCAD, their versions and revisions, the references between them, and in the top edition, items, bills of materials and change orders.
- **Engine:** resolving the references between CAD files so that an assembly opens with the right versions of its parts; copying a whole design with its references intact.
- **Speak to it:** a desktop client and add-ins inside the CAD programs; a programming kit for .NET over SOAP services; a browser client that mostly reads.
- **Unlike its family:** it comes with the CAD. It runs on the company's own server and is run by the design department, often by one designer.

## Made because

Autodesk bought a small vault product in 2003 and bundled it with Inventor. An assembly is hundreds of files that refer to each other by path, and a shared folder cannot stop two people overwriting the same part or keep an old assembly pointing at the old part. Design offices of five to fifty people are its home.

## What it holds

- **Files** in folders, with a **version** for every check-in and a **revision** (A, B) applied when the lifecycle state changes.
- **Lifecycle states:** Work in Progress, For Review, Released, Obsolete, or the installation's own, with rules about who may move a file.
- **Properties** on files, mapped to the properties inside the CAD file so a title block and the vault agree.
- **Uses and where-used,** taken from the CAD references.
- **Items and bills of materials** (top edition), created from the CAD structure.
- **Change orders** (top edition) with a fixed routing: a change administrator, a responsible engineer, reviewers and approvers, and states from Create through Open, Work, Review and Approved to Closed.
- **A job processor** that makes PDFs and other copies when a file is released.

## The six things

As the family, in small. Approval on a change order is recorded per person. For files released by a plain state change, the only record is who changed the state.

## Speak to it

For reading from a program, the .NET kit, or a PowerShell module from a third party that wraps it. Names of calls are not recalled reliably. Never read the file store on the server directly: files there are renamed and meaningless without the database.

## Hollow use

As the family, and:

- Everything in Work in Progress, with "released" meaning a PDF mailed to the shop.
- Files checked out to people who left.
- Working folders on local disks that are newer than the vault.

## Without it

The records fit a plain record. Resolving CAD references needs the CAD program's knowledge of its own files.

## Probes

None. Not installed here.
