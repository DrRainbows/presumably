# Veeva Vault

A platform with many applications for drug and device makers. The quality ones are also listed in family 11.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (document control), and 11, quality.
- **Memory for:** the controlled documents and the regulated records of a life sciences company: procedures, trial files, submissions to regulators, promotional material, deviations and corrective actions.
- **Engine:** lifecycles and workflows with electronic signatures; training assigned automatically when a document changes; a query language.
- **Speak to it:** a REST interface with its own query language.
- **Unlike its family:** hosted, one version for every customer, delivered already validated for regulated use three times a year. Its record types follow the industry's regulations closely, so companies configure it and do not design it.

## Made because

Founded in California in 2007 by a former Salesforce executive, first selling a customer system for drug sales forces. Vault followed in 2011. Drug makers had run document systems on their own servers, each validated at great cost and frozen for years. A hosted system that arrived validated and was the same at every company, so that staff and auditors already knew it, displaced them within a decade.

## What it holds

- **Documents** with a type, subtype and classification; a version written as major and minor numbers (0.1 is a first draft, 1.0 the first approved version); a lifecycle state; and a **viewable rendition** with a signature page.
- **Lifecycle states** for a procedure: Draft, In Review, Approved, Effective, Superseded, Obsolete. Approved and Effective are different on purpose: the gap is for training.
- **Objects:** records that are not documents (products, sites, quality events, corrective actions), with their own lifecycles.
- **Signatures** that state their meaning (author, reviewer, approver) and the reason.
- **Training assignments:** who must read which version, and whether they have.
- **Audit trail** on every document and record.

Field names end in `__v` for standard fields and `__c` for a customer's own.

**Ask the tool what it holds:** the metadata addresses list every document type and every object with its fields.

## The six things

The firmest in the family on "who, and with what authority" (a signature with a stated meaning) and on "from when" (an effective date apart from the approval date).

## Speak to it

Base `https://<name>.veevavault.com/api/<version>/`. Log in with `POST /auth` for a session id, sent as the `Authorization` header. Then `GET /query?q=SELECT id, name__v, status__v FROM documents WHERE ...`; `/objects/documents/<id>`; `/objects/documents/<id>/versions`; `/objects/documents/<id>/audittrail`; `/metadata/objects/documents/types`; `/metadata/vobjects`.

## Hollow use

- "Read and understood" completed by the whole staff within minutes of assignment.
- Reviews approved by every signer the same hour.
- Periodic reviews passed with "no changes" year after year, on procedures the floor no longer follows.

## Without it

The records fit a plain record. What stays: signatures a regulator accepts, a system the regulator considers validated, and proof that the people bound by a procedure were told.

## Probes

None. Not installed here; it is a hosted service.
