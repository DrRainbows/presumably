# Elastic

Elasticsearch, with Kibana for display and agents for collection.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services), and 16, speech.
- **Memory for:** documents of any kind, as JSON, indexed so that any word or field can be searched: logs above all, and also security events, product catalogues and text.
- **Engine:** a search engine spread over many machines, with aggregation.
- **Speak to it:** a REST interface that takes queries as JSON, and query languages in its display program.
- **Unlike its family:** it is a search engine that became the common store for logs. Its maker changed the licence in 2021 to stop cloud providers selling it, and the largest cloud provider then kept the earlier code going under another name. There are now two lines; ask which is installed.

## What it holds

Indexes of documents. A mapping per index says the type of each field, fixed when the field is first seen. Policies move old data to cheaper storage and then delete it.

## Speak to it

- `GET /_cat/indices` lists indexes; `GET /<index>/_mapping` shows the fields.
- `GET /<index>/_search` with a JSON body runs a query.

Things an agent gets wrong: a field seen first as a number cannot later hold text, and documents that try are dropped or rejected. Old data may be gone.

## Probes

None. Not installed here.
