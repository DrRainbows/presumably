# SystemLink

From NI (National Instruments), part of Emerson.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (test data and test stations).
- **Memory for:** every test station a company has, the software on each, the instruments in each with their calibration dates, and the results of every test those stations ran.
- **Engine:** rolling results up into yield and the most frequent failing steps; deploying software to stations; tracking calibration and use of instruments.
- **Speak to it:** a web interface and a Python client.
- **Unlike its family:** it joins the result to the station and the station's instruments. "Was the equipment in calibration when this unit was tested?" can be answered from one place.

## Made because

A company with fifty test stations in three countries could not say which stations ran which version of the test software, or pull one product's results from all of them. NI built the server above its own test executive and hardware to answer that.

## What it holds

- **Systems:** each station, its installed software and its state.
- **Assets:** each instrument, with model, serial number, location, calibration due date and use.
- **Products, results and steps:** fed from [NI TestStand](ni-teststand.md) or by direct calls. A result has a part number, serial number, status, operator, station and time; steps have measurements and limits.
- **Files and tags** (live values), **notebooks** for analysis, and work orders in newer versions.

## The six things

The fullest basis in the hardware test group: result, station, instruments and calibration are linked records.

## Speak to it

Web addresses under the server for test results (query by product, serial number, status or time), for steps, for systems and for assets. The Python package wraps them. Exact paths are not recalled reliably.

## Hollow use

- Assets past their calibration date still in use, with results logged against them.
- Stations that stopped reporting.

## Without it

The records fit a plain record. What stays is the calibration itself, done by a laboratory.

## Probes

None. Not installed here.
