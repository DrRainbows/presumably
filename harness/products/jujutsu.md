# Jujutsu

The command is `jj`.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead, and the tool is still changing quickly.

## At a glance

- **Family:** 6, product data, configuration and change (version control). Open source.
- **Memory for:** the same history as Git, stored in a Git repository, plus two things Git lacks: an identity for each change that survives rewriting, and a log of every operation done to the repository.
- **Engine:** automatic rebasing of everything built on a change when that change is edited; conflicts stored in commits, to be resolved later.
- **Speak to it:** the `jj` command line, in a folder that can also be an ordinary Git repository.
- **Unlike its family:** the working folder is always a commit, with no staging step. A change keeps its change id while its content, and so its commit hash, is revised. Any operation can be undone.

## Made because

Started around 2020 by an engineer at Google as a personal project, later his job. The aim was a tool as capable as Git and far easier to reason about, taking the query language from Mercurial and the idea that history can be edited freely as long as the edits themselves are recorded. It works with existing Git hosting, so people adopt it one at a time.

## What it holds

- **Change:** a unit of work with a stable **change id.** Each revision of it is a Git commit with its own **commit id.**
- **Operation log:** every command that altered the repository, with the state before and after.
- **Bookmarks:** names that point at changes, matching Git branches when pushed.
- **Conflicts** as part of a commit's content.

## Speak to it

`jj log`, `jj st`, `jj diff -r <revision>`, `jj show <revision>`, `jj op log`, and to exchange with Git hosting, `jj git fetch` and `jj git push`. `jj undo` reverses the last operation.

## Patterns frozen in

G3 (a name that does not change), applied to a change in progress: the change id plays the part of a part number and the commit id the part of a revision. G5 (nothing erased), applied to the tool's own actions.

## Without it

As for Git.

## Probes

None. Not installed here. The first probe would be `jj --version`.
