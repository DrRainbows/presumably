# ClearCase

IBM Rational ClearCase. HCL sells the same product as VersionVault.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (version control).
- **Memory for:** every version of every file, each file with its own tree of branches, plus a record of exactly which versions went into each build.
- **Engine:** a view, which shows each person a tree of files chosen by a list of rules; and build auditing, which records the versions of every input to every built file.
- **Speak to it:** the `cleartool` command line.
- **Unlike its family:** what you see at a path depends on your view's rules. Two people looking at the same path can see different contents and both be right. It is found in long-running defense, aerospace, telecom and banking systems, kept because decades of history live in it.

## Made because

It came in 1992 from engineers who had built a similar system at a workstation maker in the 1980s. Large programs needed many releases maintained in parallel and needed to prove what a delivered binary was made from. It did both before anything else could, at the price of heavy administration. Rational bought it in 1997 and IBM bought Rational in 2003.

## What it holds

- **VOB:** a versioned object base, the repository.
- **Element:** a file or folder with a version tree. A version is addressed as `file@@/main/rel2/5`.
- **View:** a workspace defined by a **config spec**, an ordered list of rules such as "my checkouts first, then the latest on my branch, then whatever carries this label, then the latest on main".
- **Label:** a name attached to particular versions. A release is the set of versions with one label.
- **Checkout,** reserved or unreserved.
- **In the layer called UCM:** activities (a named set of changes), streams, components and baselines, with "deliver" and "rebase" between streams.
- **Configuration records:** for each built object, which versions of which elements and which options produced it.

## The six things

As the family for version control. Basis is strong for built things: the configuration record is the basis of a binary.

## Speak to it

`cleartool catcs` prints the config spec of the current view, which is the first thing to read. `cleartool lsvtree <file>` shows a file's versions. `cleartool lshistory <file>`, `cleartool describe <file>@@<version>`, `cleartool lsvob`, `cleartool lsview`, and in UCM `cleartool lsactivity` and `cleartool lsbl`.

Things an agent gets wrong: reading files without reading the config spec; assuming a change was atomic (in the base product each file is checked in separately).

## Patterns frozen in

C6 (which definition, as of when), made into a mechanism: nothing is seen except through a stated rule. G4 (who said it, when, on what basis) for builds.

## Without it

As for Git. The record of what went into a build is the part to keep, and newer tools have rediscovered it as signed build provenance.

## Probes

None. Not installed here.
