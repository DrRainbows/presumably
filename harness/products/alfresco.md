# Alfresco

Owned by Hyland since 2020.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (document control). Open source in its community edition.
- **Memory for:** documents as nodes in a repository, with types, properties, versions, rules and workflows.
- **Engine:** rules on folders that act when content arrives; workflow; full-text search; records management.
- **Speak to it:** a REST interface, and CMIS, the standard interface for content repositories, of which it was the reference implementation.
- **Unlike its family:** the open-source alternative to Documentum, started by one of Documentum's founders. It is often the repository hidden inside another product or a government system.

## Made because

Founded in England in 2005 to do for document management what open source had done for operating systems and databases: the same capability, with the source open and no licence fee for the basic edition. Public bodies in Europe and universities adopted it for that reason.

## What it holds

- **Node:** a file or folder with a permanent id.
- **Type** (content, folder, or a custom type) and **aspects.** An aspect is a bundle of properties and behaviour that can be attached to any node: versionable, titled, classifiable, or a company's own.
- **Associations** between nodes.
- **Versions** numbered major and minor.
- **Rules** on a folder: when something arrives or changes, check conditions and run actions.
- **Sites** for teams, with roles. **Records** with a file plan and retention schedules.

**Ask the tool what it holds:** the content model (types, aspects and properties) is readable through the interface.

## Speak to it

Base `https://<host>/alfresco/api/-default-/public/alfresco/versions/1/`. `nodes/-root-/children`; `nodes/<id>`; `nodes/<id>/versions`; `nodes/<id>/content`; `queries/nodes?term=<text>`. Search with a query document posted to the search address.

## Patterns frozen in

The aspect is a small case of G14 (fix the envelope, leave the content): a set of facts that can be attached to any item whatever its type.

## Without it

As the family.

## Probes

None. Not installed here. The community edition installs without an account.
