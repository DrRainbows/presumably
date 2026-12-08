# DOI

The digital object identifier, an international standard.

## Status

Checked in part on 2026-11-26: the resolver at doi.org answered one identifier with a redirect, and the open interface of the largest registration agency returned the record of one paper (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 20, finding out (records of science).
- **Memory for:** a permanent name for a paper, a dataset or another object, and with it a record of what the object is.
- **Engine:** a resolver. `https://doi.org/<identifier>` forwards to wherever the object now is (seen here).
- **Speak to it:** the resolver; and the registration agencies' open interfaces, such as `https://api.crossref.org/works/<identifier>` (seen here).
- **Unlike its family:** it is the name the rest of this family uses. A citation with one can always be followed.

## With this theory

The name stays good only because the publisher who registered it promises to update the forwarding address whenever the object moves. The permanence is a promise kept by people, not a property of the technology.

## What the record holds

For a paper: its title, authors (with their [ORCID](orcid.md) identifiers where given), the works it cites, its funders and its licence; and notices of correction or retraction that point at it.

## Patterns frozen in

G3 (a name that does not change), G8 (point, do not copy).

## Probes

```probes
curl -s -I https://doi.org/10.1000/182 => 302
curl -s -A harness-check/1.0 https://api.crossref.org/works/10.1038/nature12373 => "DOI"
```
