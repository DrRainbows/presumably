# PAS-X

From Körber; earlier Werum.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 8, making (shop floor).
- **Memory for:** the making of each batch of a drug: every step, weight, material lot, piece of equipment and signature.
- **Engine:** it enforces the approved recipe step by step, and refuses a wrong material or an out-of-range value.
- **Unlike its family:** the most widely used shop floor system in drug manufacture. Its two records are the master batch record, which is the instruction approved in advance, and the batch record, which is what was done.

## Exits

"Review by exception": because the system enforced every step, the people who release a batch read only the deviations. A deviation is investigated and either corrected or justified before release.

## Patterns frozen in

D1 (write down how, and record each time), in the strictest form in use anywhere. D9 (let a machine make the check that recurs), which leaves people the exceptions.

## Probes

None. Not installed here.
