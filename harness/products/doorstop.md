# Doorstop

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product, though it is open source and could be installed here and probed. Every command below is a lead.

## At a glance

- **Family:** 3, needs and requirements. Open source.
- **Memory for:** requirements as one small text file each, in folders that are documents, kept under version control.
- **Engine:** a fingerprint of each item's content. A link stores the fingerprint of the parent as it was when the link was last reviewed, so a changed parent shows as a suspect link. A second fingerprint records that the item itself was reviewed.
- **Speak to it:** a command line, and the files themselves (YAML).
- **Unlike its family:** review and suspect links are done with fingerprints inside text files, with no server and no database.

## Made because

Written by Jace Browning around 2013 as university work in Michigan, and published with a paper on keeping requirements under version control. The idea: if requirements are text beside the code, they are reviewed, branched and merged the way code is, and the history is the repository's. StrictDoc and others followed the same line.

## What it holds

- **Document:** a folder with a `.doorstop.yml` file giving its prefix, its parent document, and how ids are numbered.
- **Item:** a file named by its id (`REQ001.yml`) with fields `active`, `derived`, `level` (position in the document), `normative`, `text`, `header`, `links`, `ref` or `references` (to files outside), and `reviewed`.
- **Links** go from child to parent, across documents, each with the parent's fingerprint.
- The tree of documents (system above software above tests, for example) is fixed by each document's `parent`.

## The six things

As StrictDoc: who and when come from the Git commit; kind, authority and who may read are not held. One gain: "reviewed" is recorded as a fingerprint of the exact content reviewed, so a later edit cancels the review automatically. Who reviewed is still only the commit author.

## Speak to it

Recalled, not run:

| To do this | Run |
|---|---|
| Check the whole tree | `doorstop` |
| New document | `doorstop create <PREFIX> <folder> --parent <PREFIX>` |
| New item | `doorstop add <PREFIX>` |
| Link child to parent | `doorstop link <child id> <parent id>` |
| Mark as reviewed | `doorstop review <id or all>` |
| Clear suspect links | `doorstop clear <id or all>` |
| Publish | `doorstop publish all <folder>` |

Reading is simplest by parsing the YAML files directly.

## Hollow use

- `doorstop review all` and `doorstop clear all` run together in one commit, which approves everything and clears every suspect link without anyone reading.
- Items with `links` and empty `text`.

## Without it

All of it. The fingerprint is worth keeping: a review or a link that names the exact content it was made against, so a change undoes it without anyone remembering to.

## Probes

None yet. It installs with `pip install doorstop`; the first probe would be `doorstop --version`.
