# NI TestStand

From NI (National Instruments), part of Emerson since 2023.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Table and command names below are leads.

## At a glance

- **Family:** 10, checking (hardware test).
- **Memory for:** the sequence of steps that tests a unit in production or qualification, and for every unit tested, each step's measurement, its limits and its verdict.
- **Engine:** a test executive: it runs sequences, calls measurement code written in other languages, handles several units at once, and writes reports and database records.
- **Speak to it:** report files (XML, including the instrument industry's standard ATML, or HTML), the results database, and a programming interface.
- **Unlike its family:** the usual executive on factory test stations for electronics, aerospace and medical hardware. Its result record, one row per unit and one per step, is the nearest thing that industry has to a common form.

## Made because

NI released it in 1998. Every test engineer was writing the same outer program: ask for the serial number, run the steps in order, compare with limits, stop or continue on failure, print a report, log to a database. TestStand supplies that outer program and leaves the measurements to code the engineer already has, most often in LabVIEW.

## What it holds

- **Sequence file:** steps of set kinds. A numeric limit test has a measurement, a low and a high limit, a unit and a comparison. Other kinds are pass/fail, string comparison, and plain actions.
- **Process model:** the wrapper that identifies the unit, runs the sequence, and logs. Sequential for one unit, parallel and batch for several.
- **Unit result:** serial number, start time, duration, operator login, station id, and a status of Passed, Failed, Error or Terminated.
- **Step results:** name, status, measured value, limits and unit, in order of execution.
- **Limits** can be loaded from a file or database at run time, so they can change without the sequence changing.
- **Users and privileges:** who may run, who may edit.

**Ask the tool what it holds:** the database schema in use is chosen in its logging options, and the default has a table for unit results and one for step results.

## The six things

A result has who (the operator), when, and what it was (the serial number). The basis is thinner than it looks: the station is named, but the calibration of its instruments and the revision of the sequence and limits are in the record only if someone configured them to be.

## Exits

Passed and Failed are verdicts on the unit. Error means the test itself broke and is the "report was wrong" case. What happened to a failed unit is not here: it is in the quality or factory system. A retest is simply another result for the same serial number.

## Hollow use

- Several results for one serial number, failing then passing, minutes apart. The database shows it directly.
- Limits in the limit file wider than those in the specification.
- Error results treated as failures, or ignored.
- One shared operator login.

## Without it

The sequence is a list and the results are rows. What stays: the measurement made on the real unit by a calibrated instrument.

## Probes

None. Not installed here.
