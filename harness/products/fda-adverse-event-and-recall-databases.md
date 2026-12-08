# FDA adverse event and recall databases

Public records of the United States Food and Drug Administration.

## Status

Checked in part on 2026-11-26: the agency's open interface returned a record of a medical device recall without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 19, rules and records between organizations (shared records of failure), and 11, quality.
- **Memory for:** reports of harm from drugs and medical devices, sent in by makers, clinicians and patients; and recalls, with the reason and the class of seriousness.
- **Speak to it:** an open interface at `https://api.fda.gov/` with a part for each kind of record (seen here).
- **Unlike its family:** makers are required by law to report what they learn. Anyone else may.

## Things an agent gets wrong

A report says that harm followed use. It does not say the product caused it. Reports are unverified, duplicated and incomplete, and their number cannot be turned into a rate.

## Exits

A recall is tracked to its end: how many units were reached and corrected, and when the agency considers it terminated.

## Probes

```probes
curl -s -A harness-check/1.0 https://api.fda.gov/device/recall.json?limit=1 => results
```
