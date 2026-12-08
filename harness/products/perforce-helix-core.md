# Perforce Helix Core

Usually "Perforce" or "P4". The company renamed the product P4 in 2025.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (version control).
- **Memory for:** every version of every file in one central store, including very large files that cannot be merged.
- **Engine:** merging between streams under stated rules; locks; atomic, numbered changes.
- **Speak to it:** the `p4` command line, which can answer in JSON.
- **Unlike its family:** one server holds everything and can say who may see each path, down to a file. Files are read-only on disk until opened for edit, and a file can be locked to one person. That suits game art, chip designs and anything where the files are huge or the rights differ by folder.

## Made because

Written in 1995 in California as a fast central system when the alternatives were slow. When distributed systems won for source code, Perforce kept the work they did badly: repositories of terabytes, binary files, and companies that must wall off parts of the tree from some of their own staff. Nearly every large game studio uses it, and many chip design groups.

## What it holds

- **Depot:** the tree of files on the server. **Workspace** (client): one person's mapping of depot paths to a local folder.
- **Changelist:** a numbered set of file changes with a description. Pending until submitted. The number orders the whole server's history.
- **File revision:** `//depot/path/file#3`. Also addressable by changelist (`@12345`), label or date.
- **File type,** including the flag for exclusive lock.
- **Stream:** a branch with a declared kind (main, development, release) and a parent, which fixes the direction changes should flow.
- **Shelf:** changes parked on the server without being submitted.
- **Job:** a small built-in defect record that can be marked as fixed by a changelist.
- **Protections:** a table of who may do what on which paths.

**Ask the tool what it holds:** `p4 info`, `p4 depots`, `p4 streams`.

## The six things

As the family for version control, with two gains. "What it answers" has a field: a changelist can fix a job. "Who may read" is the finest in the family.

## Speak to it

| To do this | Run |
|---|---|
| Server and user | `p4 info` |
| Recent changes under a path | `p4 changes -m 10 //depot/path/...` |
| What a change contained | `p4 describe -s <changelist>` |
| History of a file | `p4 filelog //depot/path/file` |
| Who has what open | `p4 opened -a //depot/path/...` |
| A file at a revision | `p4 print -q //depot/path/file#<n>` |
| Who wrote each line | `p4 annotate //depot/path/file` |

Add `-Mj -ztag` before the command for JSON. The server, user and workspace come from the settings `P4PORT`, `P4USER` and `P4CLIENT`.

## Hollow use

As the family, and:

- Files held open with an exclusive lock for months.
- One enormous changelist before each milestone.
- Descriptions reading "submit" or a date.
- Shelves that are years old.

## Without it

As for Git, except for scale and locks: where files cannot be merged, something must still say who holds one.

## Probes

None. Not installed here. The first probe would be `p4 -V`.
