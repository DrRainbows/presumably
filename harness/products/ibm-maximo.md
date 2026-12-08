# IBM Maximo

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (assets and maintenance).
- **Memory for:** every asset an organization must keep working (pumps, trains, substations, buildings, vehicles), where each is, its condition, and all the work planned and done on it.
- **Engine:** generation of preventive work orders by calendar or meter; scheduling; stock and purchasing for spares; and in newer parts, health scores and predictions from sensor data.
- **Speak to it:** a REST interface with a key in a header.
- **Unlike its family:** sold since 1985 and the usual choice of utilities, railways, airports, oil and gas operators and nuclear plants.

## What it holds

- **Assets and locations,** in trees.
- **Service requests:** someone reports a problem.
- **Work orders,** each with a status in coded words: `WAPPR` (waiting for approval), `APPR`, `INPRG` (in progress), `COMP`, `CLOSE`, `CAN`.
- **Job plans:** the standard steps, labour and parts for a kind of job.
- **Preventive maintenance records:** how often, counted in time or in meter units.
- **Failure codes** in a fixed hierarchy: class, problem, cause, remedy.
- **Meters, stock and purchases.**

## Speak to it

A lead: `/maximo/oslc/os/mxwo?oslc.where=status="INPRG"` lists work orders in progress.

Things an agent gets wrong: every installation renames statuses and adds fields. Read the status list first.

## The six things

The service request is a report and the work order is the ask that answers it, kept as two records with a link. The failure hierarchy asks for the cause as well as the remedy on closing.

## Hollow use

Failure codes that are all "other". Preventive work closed in a batch. Work orders opened after the work, for the hours.

## Patterns frozen in

D6 (ask why until the process changes), asked on every closure by the failure code. F6 (nested clocks).

## Probes

None. Not installed here.
