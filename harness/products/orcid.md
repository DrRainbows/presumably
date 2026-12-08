# ORCID

A non-profit.

## Status

Checked in part on 2026-11-26: its public interface returned the record of the fictitious researcher it keeps as an example, without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 20, finding out (records of science), and 14, people and access.
- **Memory for:** a permanent sixteen-digit identifier for each researcher, and under it their works, posts, education and funding.
- **Speak to it:** an open interface at `https://pub.orcid.org/` (seen here).
- **Unlike its family:** the identifier belongs to the person and goes with them through changes of name and employer. Publishers and funders ask for it.

## The six things

Every line of a record carries its source: who put it there. It may be the researcher, or an organization the researcher allowed to write (a university confirming a post, a publisher confirming a paper). The reader can tell a claim made by a person about themselves from one made by a body that would know.

## Patterns frozen in

G3 (a name that does not change), for people. G4 (who said it, when, on what basis), line by line.

## Probes

```probes
curl -s -A harness-check/1.0 -H "Accept: application/json" https://pub.orcid.org/v3.0/0000-0002-1825-0097 => orcid-identifier
```
