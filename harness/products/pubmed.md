# PubMed

From the United States National Library of Medicine.

## Status

Checked in part on 2026-11-26: its public interface answered a search with a count, without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 20, finding out (finding what is known).
- **Memory for:** citations and abstracts of the biomedical literature, nearly forty million, each indexed under a controlled vocabulary of subjects; with a companion archive of free full texts.
- **Speak to it:** a set of open interfaces (seen here).
- **Unlike its family:** free, public, and curated by a national library.

## The six things

A paper's record carries its later standing. A correction or a retraction is linked on the record of the paper it concerns, so a reader who finds the paper finds the notice.

## Patterns frozen in

A11 (tell the others what broke), attached to the thing itself. G5 (nothing erased).

## Probes

```probes
curl -s -A harness-check/1.0 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=systems+engineering&retmax=1 => <Count>
```
