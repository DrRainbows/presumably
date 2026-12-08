# Primavera Risk Analysis

From Oracle. Earlier Pertmaster.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 12, risk, safety, reliability (program risk), and 7, planning and tracking work.
- **Memory for:** a copy of a project's schedule in which each task's duration is a range, with a register of risk events tied to tasks, and the results of simulating it.
- **Engine:** thousands of trial runs of the schedule, each with durations drawn from the ranges and risks happening or not.
- **Speak to it:** a desktop program on Windows that imports from [Primavera P6](primavera-p6.md) and other scheduling tools.
- **Unlike its family:** for two decades the usual tool for this analysis in defense, aerospace and oil and gas. Oracle no longer develops it, and it is still in wide use.

## What it holds

- For each task: least, most likely and greatest duration.
- A register in which each risk has a probability and an impact, before and after mitigation, and the tasks it would delay.
- Results: for the finish date and the cost, the chance of meeting each value; for each task, how often it was on the longest path; and which risks and tasks drive the spread.

## The six things

A date "at 80 per cent" is a report about the future with its doubt stated. It is the only form of schedule date on the registry that carries one.

## Things an agent gets wrong

- Treating the ranges as data. They are people's judgments, and people give ranges that are too narrow.
- Ignoring that tasks tend to run late together. If that is not modelled, the spread of the total comes out too small.
- Analysing a schedule whose logic is broken.

## Patterns frozen in

C12 (risk is a report about the future), G9 (unknown is a value).

## Probes

None. Not installed here.
