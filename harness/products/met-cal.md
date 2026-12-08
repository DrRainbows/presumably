# MET/CAL

From Fluke Calibration. Its asset database is MET/TEAM.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 11, quality (calibration).
- **Memory for:** calibration procedures as programs, and for each instrument calibrated, every test point with its reading, its tolerance, the standard it was compared with, and the uncertainty of that comparison.
- **Engine:** it drives the reference instruments, reads the unit being calibrated, and computes the uncertainty of each measurement from the stated accuracy of the standards used.
- **Speak to it:** its own procedure language and its database. Details not known.
- **Unlike its family:** software for the calibration laboratory itself, where the family's other members only schedule and record. Each result states how sure it is.

## Made because

An electrical calibration is hundreds of test points per instrument, each needing a reference value applied and a reading taken. Done by hand it takes a day and invites error. Fluke makes the reference instruments and wrote the software that runs them.

## What it holds

- **Procedures:** for each model of instrument, the test points in order, with ranges, nominal values and tolerances. A library of ready-made ones is sold by subscription.
- **Results:** as found and as left, per test point, with pass or fail, the measurement uncertainty and the ratio of the tolerance to that uncertainty.
- **Standards:** the reference instruments, their accuracy files and their own calibration due dates.
- **Assets, work orders and certificates.**

## The six things

Basis at its most exact. A reading is reported with its uncertainty and with the chain of standards behind it. Pass or fail near a limit is decided by a stated rule about how much doubt is tolerable.

## Patterns frozen in

G4 (who said it, when, on what basis), carried to a number: the doubt in each report is itself computed and written down.

## Without it

The records fit a plain record and the arithmetic is computation. The reference standards, and the chain behind them to a national laboratory, are what stays.

## Probes

None. Not installed here.
