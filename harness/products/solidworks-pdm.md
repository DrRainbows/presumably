# SolidWorks PDM

From Dassault Systèmes. Two editions, Standard and Professional. Formerly Enterprise PDM, and before that Conisio.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** SolidWorks files and any other files, with versions, revisions, a data card of properties on each, and a workflow state.
- **Engine:** resolving references between CAD files; workflow transitions that can set properties, stamp revisions and start tasks such as making a PDF.
- **Speak to it:** Windows Explorer. The vault appears as a folder on the user's disk. For programs, a COM interface, and the database underneath for reading.
- **Unlike its family:** it has no change order of its own. Companies make one by putting a document for each change into the vault and sending that document through a workflow.

## Made because

A Swedish product bought by SolidWorks in 2006. SolidWorks is the commonest mechanical CAD in small and mid-sized companies, an assembly is many files that refer to each other, and the alternative was a shared drive with "final_v3" in the file names. Presenting the vault as a folder meant designers did not have to learn a new program.

## What it holds

- **Files and folders** in a vault view on each computer, with a local cache copy of each file.
- **Version:** a number for every check-in. **Revision:** a letter or number stamped by a workflow transition, by a scheme set per file type.
- **Data card:** a form of variables per file and per folder, mapped to the properties inside the file.
- **Workflow:** states and transitions with conditions, required permissions and actions.
- **Contains and where-used,** from the CAD references. **Bills of materials** computed from assemblies, or saved as named bills.
- **Templates and serial numbers** for creating new files and folders with consistent names.

## The six things

As the family, in small. The transition history records who moved a file to which state and when, with a comment. That is the only approval record there is.

## Speak to it

The database behind the vault can be read with ordinary queries for reporting; its table names are not recalled reliably. The COM interface starts from a vault object and gives files, folders, variables and history.

Things an agent gets wrong: reading the local cache copy as if it were the latest; confusing version and revision; assuming a file is in the vault because it is in the vault folder (it may be a local file never added).

## Patterns frozen in

G11 (the loop lands in the nearest form): the change order is a file, because a file with a card and a workflow was the form to hand.

## Hollow use

As the family, and:

- Files checked in only when someone else asks for them.
- A workflow with one transition, "release", used by everyone on their own work.
- Change documents created after the files were already released.

## Without it

The records fit a plain record. Resolving CAD references needs the CAD program's knowledge of its files.

## Probes

None. Not installed here.
