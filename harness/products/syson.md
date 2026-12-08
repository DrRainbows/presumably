# SysON

An Eclipse project.

## Status

Recalled on 2026-11-26; known in outline. Installed in this project's lab as a container (image `eclipsesyson/syson:v2026.9.0`, served on port 8090). The calls marked (seen here) were run by a script in the lab around 2026-11-01; they were not run again for this file, because the container was not started. The lab is not in the published copy.

## At a glance

- **Family:** 4, architecture and system models. Open source.
- **Memory for:** SysML version 2 models, edited in a browser and stored in a database.
- **Engine:** parsing and checking of the textual notation; diagrams kept in step with the model.
- **Speak to it:** two web interfaces. One is the standard SysML v2 interface, for reading. The other is the tool's own, in GraphQL, for creating projects and uploading files.
- **Unlike its family:** free, runs with one command, and speaks the standard interface, so a script written against it should work against any other tool that implements the standard.

## Made because

Obeo and the French atomic energy commission's software laboratory, the makers of the diagram technology in Capella and of Papyrus, started it in 2023 to have an open tool ready as SysML version 2 became a standard. A new release comes every few weeks and is named by its date.

## What it holds

- **Projects.** Each has an editing context, which is the id to use when uploading.
- **Documents** inside a project: SysML v2 text files that were uploaded or created.
- **Elements,** each with an `@id` and an `@type` (for example `PartDefinition`, `RequirementUsage`, `SatisfyRequirementUsage`, `VerificationCaseUsage`), a `declaredName` and, where given, a `declaredShortName` (seen here).
- **Commits:** the standard interface returns a list of them per project (seen here). How much real history the tool keeps was not looked at.
- **Diagrams** ("views") of several kinds, made in the browser.

**Ask the tool what it holds:** `GET /api/rest/projects`, then the elements of the project's latest commit, counted by `@type` (seen here).

## Speak to it

| To do this | Call |
|---|---|
| List projects | `GET /api/rest/projects` (seen here) |
| Commits of a project | `GET /api/rest/projects/<project id>/commits` (seen here) |
| Every element | `GET /api/rest/projects/<project id>/commits/<commit id>/elements` (seen here) |
| Create a project | GraphQL mutation `createProject` at `/api/graphql`, with a template id such as `blank-project` (seen here) |
| Upload a `.sysml` file | GraphQL mutation `uploadDocument` at `/api/graphql/upload`, as a multipart form (seen here) |

Things an agent gets wrong:

- The upload's `map` field must be a plain string, `{"0":"variables.file"}`. The usual form for GraphQL uploads uses a list there and is rejected (seen here).
- The open build asks for no login (seen here). Anyone who can reach the port can read and change every model, so keep it on a private network.
- The element list returns everything, including the standard library's contents in some versions. Filter by `@type` and by having a `declaredName`.

## Same thing elsewhere

In this project's lab the same design exists as a SysML version 1 model in Papyrus, as a version 2 text file, as the SysON project made from that file, and as requirement documents in StrictDoc.

## Without it

All of it, for reading: the textual notation can be read as text. A checker for the language is still needed, and it can be any conforming one.

## Probes

None yet. The container must be running. Then the first probe is `GET /api/rest/projects`, which needs a tool for web requests on the path.
