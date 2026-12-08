# Unity Version Control

Formerly Plastic SCM, from Códice Software. Bought by Unity in 2020.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (version control).
- **Memory for:** code and large binary files together, with a branch per task as the normal way of working.
- **Engine:** merging, including merging that understands the structure of code; locks for binary files; queries over its own objects.
- **Speak to it:** the `cm` command line, with a query form that reads like SQL.
- **Unlike its family:** made for game teams, where programmers want branches and merges and artists want to lock a file, change it and send it back without learning either. It gives each group its own client on the same repository.

## Made because

A Spanish company started it in 2005 to give teams easy branching when the central tools made it painful, then found its customers among game studios that needed large files handled as well as Perforce does. Unity bought it to offer version control with its game engine.

## What it holds

- **Changeset:** numbered per repository. **Branch:** named as a path (`/main/task-142`). **Label.**
- **Attributes:** named values that can be put on a branch, changeset or label. Teams use an attribute on a branch as its status (resolved, tested, merged), and a merge robot can act on it.
- **Code reviews** as records of their own. **Locks** on paths, by rule.
- **Links** that pull another repository in at a fixed changeset.

## The six things

As the family for version control, with a state on the branch where attributes are used.

## Speak to it

`cm status`, `cm log`, `cm history <file>`, `cm diff cs:<number>`, `cm lock list`, and queries such as `cm find changeset "where date > '2026/01/01'"` or `cm find branch`.

## Without it

As for Git and Perforce.

## Probes

None. Not installed here.
