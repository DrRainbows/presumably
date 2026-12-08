# Pega

From Pegasystems.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (workflow).
- **Memory for:** cases (a claim, a complaint, an account opening) as they move through stages, with every action taken on each.
- **Engine:** a rules engine that chooses which rule applies for a given case, date and circumstance; and decisioning that picks the next best action for a customer.
- **Speak to it:** a REST interface for cases and assignments.
- **Unlike its family:** every assignment has two clocks, a goal and a deadline, and its urgency rises as each passes. Its statuses are typed by their first word: open, pending or resolved, followed by the particular reason.

## Made because

Founded near Boston in 1983 to automate the back offices of banks. Its customers are banks, insurers, health payers, telephone companies and governments with very large numbers of cases that must each follow rules.

## What it holds

- **Case types** with stages and steps, including alternate stages for exceptions.
- **Assignments,** on a person's work list or a team's queue, each with a goal time and a deadline.
- **Statuses** such as `Pending-Approval`, `Pending-External`, `Resolved-Completed`, `Resolved-Rejected`, `Resolved-Withdrawn`, `Resolved-Duplicate`.
- **Rules** in versioned sets, some specialized to a date range or a kind of customer.
- **History** of every case: who did what, when.

## The six things

The status vocabulary is a small taxonomy of exits and of ways of staying open, built into the product's conventions.

## Exits

Resolved as completed, rejected, withdrawn, duplicate or cancelled. Pending on an approval, on fulfilment, or on someone outside.

## Patterns frozen in

F6 (nested clocks), two on every promise. C6 (which definition, as of when), in how a rule is chosen.

## Hollow use

Deadlines so generous that nothing is ever late. Cases parked in a pending status that pauses the clock.

## Probes

None. Not exercised here.
