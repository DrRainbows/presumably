# Mercurial

The command is `hg`.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (version control). Open source.
- **Memory for:** as Git: every past state of a tree, in full on every copy.
- **Engine:** as Git, plus a query language for picking sets of changes.
- **Speak to it:** the `hg` command line, which can answer in JSON.
- **Unlike its family:** it marks each change as public, draft or secret, and refuses to rewrite public ones. With an extension, a rewritten change leaves a marker saying what replaced it, so history can be tidied without losing what happened.

## Made because

Written in April 2005 for the same reason and in the same month as Git: the Linux kernel's version control tool had been withdrawn. It aimed at a simpler, more consistent set of commands. A few very large companies built their internal tools on it. Most public projects have since moved to Git, and a major hosting service dropped it in 2020.

## What it holds

- **Changeset:** a snapshot with parents, author, date and message, named by a hash and, locally, by a small number.
- **Phase** of each changeset: public, draft or secret.
- **Named branch:** a label written permanently into each changeset. **Bookmark:** a movable pointer, like a Git branch.
- **Obsolescence markers** (with the evolve extension): "this changeset was replaced by that one".

## Speak to it

`hg log -l 10 -T json`, `hg status`, `hg diff -c <rev>`, `hg annotate <file>`, `hg cat -r <rev> <file>`, `hg phase -r <rev>`. Sets of changes are chosen with expressions such as `hg log -r "user('ana') and date('>2026-01-01')"`.

## Patterns frozen in

G5 (nothing erased), enforced by phases for what has been shared, and kept even through rewriting by the markers.

## Without it

As for Git.

## Probes

None. Not installed here. The first probe would be `hg --version`.
