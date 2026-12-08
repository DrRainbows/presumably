# HackerOne

## Status

Recalled on 2026-11-26; known in outline. Not checked against the service. Every address below is a lead.

## At a glance

- **Family:** 10, checking (security checking by outsiders).
- **Memory for:** reports of security flaws sent to an organization by independent researchers, the organization's response to each, and the payment made.
- **Engine:** none. It is a marketplace with rules and a record.
- **Speak to it:** a web interface for programs, with a token.
- **Unlike its family:** the checker is a stranger with no contract of employment, paid only for valid findings. The platform publishes how quickly each organization responds, and scores each researcher on how often their reports turn out to be valid.

## Made because

Founded in 2012. Large software companies had learned that outsiders would find flaws in their systems whether invited or not, and that paying them to report beat hearing about it another way. A company wanting to do the same needed rules, a legal safe harbour, a way to pay people in many countries, and someone to sort good reports from noise.

## What it holds

- **Program:** what may be tested and what may not, the rules, the rewards by severity, and the response times the organization aims for.
- **Report:** a title, the kind of weakness, a severity, the asset, steps to reproduce and the impact.
- **Report state:** new, triaged, needs more information, resolved, informative, not applicable, duplicate, spam.
- **Timeline** of every message and state change on a report.
- **Bounty** paid, and whether the report was later made public.
- **Reputation** of the researcher, which rises with valid reports and falls with invalid ones.

## The six things

A report is a report in the theory's sense, with its basis in the steps to reproduce. The program's scope says who may check what, which is authority granted in advance to strangers.

## Exits

The states are the exits. Resolved: fixed. Not applicable: the report was wrong or out of bounds. Informative: true, and nothing will be done, which is the difference accepted. Duplicate: merged with an earlier report.

## Speak to it

`https://api.hackerone.com/v1/reports?filter[program][]=<handle>` lists an organization's reports; each has its state, severity and timeline.

## Hollow use

- Valid reports closed as informative or not applicable to avoid paying.
- A scope so narrow that nothing important qualifies.
- First responses within the promised hours, and nothing after.

## Without it

The reports fit a plain record. What stays: a neutral party both sides trust to hold the report, the clock and the money.

## Probes

None. It is a hosted service.
