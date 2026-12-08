# AllSpice

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control).
- **Memory for:** Git repositories of electronics designs, with design reviews in the form of pull requests.
- **Engine:** showing the difference between two versions of a schematic or a board layout as pictures, and comparing bills of materials.
- **Speak to it:** Git; a web interface of the same shape as [Gitea](gitea.md)'s, on which it is built; and a Python package that wraps it.
- **Unlike its family:** it makes binary design files reviewable. An electronics engineer can see what changed between two commits of a schematic and comment on a net or a component, which ordinary hosting cannot show.

## Made because

Founded around 2020 in Boston by two engineers from a university hardware program. Electronics teams watched software teams review every change and could not copy them, because their files were unreadable to the review tools: a change to a schematic showed as "binary file changed". With no way to see a difference, review meant a meeting and a PDF.

## What it holds

As Gitea: repositories, branches, commits, issues, releases. A **design review** is a pull request whose page shows the schematic sheets and layout before and after, with comments pinned to places on them. Automatic jobs can produce a bill of materials on each commit, check component stock and price with distributors, and run the design tool's rule checks.

## Patterns frozen in

E12 (a second pair of eyes). It shows that for a whole trade the missing piece was the ability to compare two versions, and that the review form followed as soon as that existed.

## Hollow use

As [GitHub](github.md): approvals without comments, reviews opened after the board was ordered.

## Without it

The records fit a plain record. Comparing two versions of a schematic needs something that understands the design tool's files.

## Probes

None. Not installed here; it is a hosted service.
