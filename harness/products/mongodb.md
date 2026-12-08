# MongoDB

## Status

Recalled on 2026-11-26; known thinly. Not checked against a server.

## At a glance

- **Family:** 18, integration and data (data platforms).
- **Memory for:** documents shaped like JSON, in collections, for any application.
- **Speak to it:** its own query language and shell. A lead: `db.<collection>.find({status: "open"})`.
- **Unlike its family:** it has no fixed table structure. Two documents in one collection may have different fields.

## Things an agent gets wrong

Asking it what it holds. The structure is in the application's code, not in the database. To learn it, read a sample of documents, or the validation rules if someone wrote them.

## Made because

Its maker changed its licence in 2018 to stop cloud providers from selling it as a service. Several other open-source data products have since done the same.

## Probes

None. Not installed here.
