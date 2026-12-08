# OpenText Documentum

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Names below are leads.

## At a glance

- **Family:** 6, product data, configuration and change (document control).
- **Memory for:** controlled documents in very large numbers, each with typed properties, versions, a lifecycle, permissions and copies in other formats.
- **Engine:** lifecycles and workflows; a query language; retention rules.
- **Speak to it:** a query language close to SQL, a REST interface, and the content standard CMIS.
- **Unlike its family:** the original of its kind, built for the heaviest regulated paperwork: drug approval submissions, aircraft manuals, the documents of a power plant. Installations are decades old and hold records that must be kept for decades more.

## Made because

Founded in 1990 with backing from Xerox, by people from a database company. Its first customers were a drug maker assembling a new drug application, which runs to hundreds of thousands of pages that must agree with each other, and an aircraft maker managing manuals. Ownership passed through EMC and Dell to OpenText in 2017. Many drug makers have since moved their quality documents to Veeva; engineering and energy companies and governments still run it.

## What it holds

- **Repository** of objects. A document is an object of type `dm_document` or a custom type derived from it; folders and cabinets hold them.
- **Two ids:** `r_object_id` names one version; `i_chronicle_id` is shared by every version of the same document.
- **Version labels:** numbers (`1.0`, `1.1`, `2.0`) and words (`CURRENT`, and labels a company adds such as `APPROVED` or `EFFECTIVE`).
- **Lifecycle:** states such as draft, in review, approved, effective, superseded, with rules for each move.
- **Renditions:** the same content in another format, typically a PDF made from a Word file.
- **Virtual documents:** a document made of other documents, used for submissions and manuals.
- **Permission sets** with seven levels from none to delete.
- **Audit trail** and, for signatures, a signed copy of the content.

## The six things

Strong on who, when and state, as a system built for regulators. Effective date is commonly a property, separate from approval.

## Speak to it

The query language: `select r_object_id, object_name, r_version_label from dm_document where folder('/Cabinet/Folder', descend)`. Add `(all)` after the type to see every version and not only the current one. Queries can be sent through the REST interface.

Things an agent gets wrong: reading only current versions when the question is about what was in force on a date; taking the Word source for the approved copy when the signed rendition is the record.

## Hollow use

As the family, and: documents that are "effective" with a review date years past; folders used as the only classification, with the typed properties empty.

## Without it

The records fit a plain record. What stays: signatures a regulator accepts, and keeping records unaltered for as long as the law says.

## Probes

None. Not installed here.
