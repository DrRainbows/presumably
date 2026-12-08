# Egnyte

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (document control), and family 16 as everyday file sharing.
- **Memory for:** a company's shared drive, moved to the cloud and kept in step with local storage, with versions, permissions by folder and a log of access.
- **Engine:** finding sensitive content and unusual behaviour; rules for keeping and deleting.
- **Speak to it:** a REST interface that addresses files by path.
- **Unlike its family:** it keeps the feel of the file server it replaces: a drive letter, a folder tree, permissions on folders. It sells versions fitted to two trades, building design and construction, and young drug companies that need records the regulator will accept.

## Made because

Founded in California in 2007 for businesses that wanted cloud sharing and could not give up their file server: large design files that had to open quickly on the office network, and habits built on paths. It grew by adding governance, which those same businesses turned out to need.

## What it holds

- **Folders and files by path,** under `/Shared` and `/Private`.
- **Versions** of a file. **Links** for sharing.
- **Permissions on folders** (owner, full, editor, viewer), inherited downward unless stopped.
- **Audit reports** of logins, file actions and permission changes.
- **Findings** about sensitive content, with the folders at risk.
- In the life sciences version, **signatures and a controlled-document workflow.**

## Speak to it

Base `https://<domain>.egnyte.com/pubapi/v1/`. `fs/<path>` lists a folder or describes a file; `fs-content/<path>` returns a file; `search` searches; `perms/<path>` shows who may do what. The service allows only a few calls per second.

## The six things

As [Box](box.md). The path is the identity people use, and it changes when a folder is renamed.

## Hollow use

As Box, and the file server's own: deep trees that only their creator can navigate.

## Without it

As Box.

## Probes

None. Not installed here; it is a hosted service.
