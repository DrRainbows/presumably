# ProjectWise

From Bentley Systems.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (document control), for infrastructure design.
- **Memory for:** the drawings, models and documents of roads, railways, bridges, plants and utilities, with attributes, versions, workflow states, and the references between design files.
- **Engine:** keeping references between CAD files intact when files move or are checked out; sending only the changed part of a large file between offices.
- **Speak to it:** a Windows client, add-ins inside the design programs, a web interface, and scripting through PowerShell.
- **Unlike its family:** the owner chooses it. Most transport departments of the United States' states, and many rail and utility owners, require their consultants to deliver in it, with the owner's folder structure, attributes and naming rules.

## Made because

Bentley, maker of the MicroStation CAD program, built it in the late 1990s for projects whose drawings refer to each other by the hundred and are worked on by several firms in several cities. A road design is a web of reference files; break a path and sheets go blank. Owners then found it could also hold their standards and receive deliverables.

## What it holds

- **Datasource > folders (often called projects) > documents.**
- **Environment:** the set of attributes that documents in a folder carry, defined by the owner. Title blocks on drawings are filled from them.
- **Versions,** **states** in a workflow, and **check-out** with a local working copy.
- **Reference relationships** between design files.
- **Deliverables:** transmittals, submittals and requests for information exchanged with contractors, each with a due date and a response.
- Naming rules, often following the construction information standard ISO 19650: a file name built from fixed fields, and states of work in progress, shared, published and archived.

## The six things

As the family. The owner's attribute set is where status, suitability and revision are held, and their meaning is the owner's.

## Same thing elsewhere

The contractor's own document system, the owner's asset register, and the PDF set issued for construction. A sheet in this system and the stamped PDF on site are the two copies that matter.

## Patterns frozen in

A2 (who pays decides what binds): the paying owner fixes the tool, the structure and the names for everyone downstream.

## Hollow use

- Attributes filled with defaults to pass the check on upload.
- Work done in a local copy for weeks and checked in on the due date.
- The state "shared" used as a dumping ground.

## Without it

The records fit a plain record. Resolving CAD references needs knowledge of the CAD files. What stays is the owner's acceptance of each deliverable.

## Probes

None. Not installed here.
