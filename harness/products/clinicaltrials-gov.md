# ClinicalTrials.gov

From the United States National Library of Medicine.

## Status

Checked in part on 2026-11-26: its public interface returned study records without an account (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 20, finding out (records of science), and 19, rules and records between organizations.
- **Memory for:** clinical studies, more than half a million: each with its sponsor, its design, what is given to whom, the outcomes it will measure and when, its status, and afterwards its results.
- **Speak to it:** an open interface at `https://clinicaltrials.gov/api/v2/studies` (seen here).
- **Unlike its family:** registration is required by law before the first patient is enrolled, and results must be posted within a set time after the study ends.

## The six things

The outcomes a study will be judged by are declared in advance, in public. Every change to a study's record is kept, and any two versions can be compared. If the measure of success was changed after the study began, the record shows it.

## With this theory

It is the fullest institutional answer to E5 (the goal slides): the ask is fixed beforehand, by rule, where everyone can see it move.

## Things an agent gets wrong

A listed study is not an endorsed study. The register records what sponsors declare.

## Patterns frozen in

C3 (every ask says how it will be answered), G5 (nothing erased), A7 (a rule from outside).

## Probes

```probes
curl -s -A harness-check/1.0 https://clinicaltrials.gov/api/v2/studies?pageSize=1 => "studies"
```
