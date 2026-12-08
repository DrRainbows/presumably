# NASA Technical Reports Server

"NTRS".

## Status

Checked in part on 2026-11-26: its public search interface answered a query without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 19, rules and records between organizations (government buying), and 20, finding out.
- **Memory for:** NASA's public technical output and that of its predecessor, back to 1915: reports, conference papers, journal articles, standards, images and videos.
- **Speak to it:** a website, and an open interface for programs at `https://ntrs.nasa.gov/api/` (seen here).
- **Unlike its family:** everything in it is cleared for the public, and most can be downloaded in full.

## Things an agent gets wrong

Reading a report here as NASA's present position. Each is a document of its date and its authors.

## Probes

```probes
curl -s -A harness-check/1.0 https://ntrs.nasa.gov/api/citations/search?q=systems%20engineering&page.size=1 => stats
```
