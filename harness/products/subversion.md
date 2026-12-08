# Subversion

Also "SVN". An Apache project.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (version control). Open source.
- **Memory for:** every past state of one central tree of files and folders, under a single revision number that counts up for the whole repository.
- **Engine:** comparison and merge of text; locks for files that cannot be merged.
- **Speak to it:** the `svn` command line, which can read a repository by its address without a local copy and can answer in XML.
- **Unlike its family:** central and simple. A person can check out one folder of a huge repository. With a Windows Explorer add-in it is usable by people who are not programmers, which is why it still holds documents, hardware designs and old code in many companies. Polarion uses it as its store.

## Made because

Started in 2000 to replace CVS, the standard of the 1990s, keeping its model and fixing its faults: commits that are atomic, folders that have history, renames that are tracked. Git overtook it for source code. It stayed where a central server, partial checkouts, locks and path-by-path permissions matter.

## What it holds

- **Revision:** `r1234`, one number for the state of the whole tree after a commit, with author, date and message.
- **Branches and tags are copies** of a folder, by habit under `/branches` and `/tags` beside `/trunk`. Nothing stops a commit to a tag.
- **Properties** on files and folders, including `svn:externals` (pull another repository into this folder), `svn:needs-lock` and `svn:mergeinfo`.
- **Locks,** held by a named user.
- **Permissions by path,** in a file on the server.

## The six things

As the family for version control. The author is whoever logged in, so it is more trustworthy than a typed name in Git, on a server with real accounts.

## Speak to it

| To do this | Run |
|---|---|
| What a repository or folder is | `svn info <address>` |
| Recent history with changed paths | `svn log -v -l 10 <address>` |
| List a tree | `svn ls -R <address>` |
| A file at a revision | `svn cat -r <n> <address>` |
| What one revision changed | `svn diff -c <n> <address>` |
| Who wrote each line | `svn blame <address>` |
| Properties | `svn proplist -v <address>` |

Add `--xml` to `log`, `info` and `ls` for output a program can read.

Things an agent gets wrong: assuming a tag was never changed (check its log); expecting a file's revision numbers to be consecutive (they are the repository's); missing content that arrives through `svn:externals`.

## Used for what it was not made for

Controlled documents, CAD files, and as the database behind other products.

## Hollow use

As the family, and: commits to tags; working copies months out of date; locks never released.

## Without it

As for Git.

## Probes

None. Not installed here. The first probe would be `svn --version`.
