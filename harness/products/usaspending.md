# USAspending

USAspending.gov, run by the United States Treasury.

## Status

Checked in part on 2026-11-26: its public interface answered a request for the list of agencies without any account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 19, rules and records between organizations (government buying), and 2, getting the work.
- **Memory for:** all federal spending: contracts, grants, loans and other payments, by agency, recipient, place and time.
- **Speak to it:** a website, bulk downloads, and an open interface for programs at `https://api.usaspending.gov/api/v2/` (seen here).
- **Unlike its family:** required by a transparency law of 2014. It joins what the agencies' accounting systems say was paid to what the award systems say was awarded, so the two can be compared.

## Things an agent gets wrong

Obligated, outlayed and the face value of an award are three different amounts. Say which.

## Probes

```probes
curl -s -A harness-check/1.0 https://api.usaspending.gov/api/v2/references/toptier_agencies/ => agency_name
```
