# OpenTAP

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (hardware test). Open source.
- **Memory for:** test plans as files, the bench of instruments and devices they run against, and results sent to whichever stores are plugged in.
- **Engine:** a test sequencer.
- **Speak to it:** the `tap` command line. A test plan is an XML file.
- **Unlike its family:** the open alternative to TestStand, released by an instrument maker. It has six verdicts, not two.

## Made because

Keysight, the largest maker of electronic test instruments, opened the core of its own test automation product in 2019. Its customers in wireless device testing wanted a sequencer they could run on build servers and extend freely, and Keysight sells instruments and the paid tools around the core.

## What it holds

- **Test plan** (`.TapPlan`): a tree of steps, each a plug-in with settings.
- **Bench settings:** the instruments and devices under test available to a plan, kept apart from the plan so the same plan runs on different benches.
- **Result listeners:** plug-ins that receive results. Text log, CSV and SQLite come with it; others add databases.
- **Verdict** on each step and on the run: NotSet, Pass, Inconclusive, Fail, Aborted, Error.
- **Packages:** plug-ins installed by name and version.

## The six things

As the family. Keeping the bench apart from the plan makes the equipment used an explicit part of each run.

## Speak to it

`tap run <plan>.TapPlan` runs a plan. `tap package list` shows what is installed. Reading a plan needs no tool: it is XML.

## Patterns frozen in

G9 (unknown is a value): Inconclusive and NotSet are verdicts in their own right, and a step that never set a verdict does not count as a pass.

## Without it

As [NI TestStand](ni-teststand.md).

## Probes

None. Not installed here.
