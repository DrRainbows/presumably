# Space-Track

The public site of the United States Space Force for data on objects in orbit.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the site, which needs an account and an agreement. Every address below is a lead.

## At a glance

- **Family:** 12, risk, safety, reliability (space specific), and 13, operating and sustaining.
- **Memory for:** the catalogue of tracked objects in orbit, the current orbit of each, predictions of decay, and for satellite operators, warnings of close approaches to their own spacecraft.
- **Engine:** the military's tracking network and its screening of every active satellite against the catalogue.
- **Speak to it:** a REST interface after signing in. Queries are limited in rate.
- **Unlike its family:** the source nearly everyone starts from, free, and provided by one government's military. A civil agency has been building a successor for commercial operators; check where that stands.

## What it holds

- **The catalogue:** each object's number, international designator, name, owner, launch and decay.
- **Orbits,** as sets of mean elements with an epoch.
- **Conjunction messages:** two objects, the time of closest approach, the miss distance, and the uncertainty of each orbit.

## Speak to it

A lead: `https://www.space-track.org/basicspacedata/query/class/gp/NORAD_CAT_ID/25544/format/json` returns the latest elements for one object.

Things an agent gets wrong:

- **Using an element set with the wrong arithmetic.** These are mean elements made for one particular propagation model and are wrong with any other.
- **Using an old one.** Accuracy is of the order of a kilometre at the epoch and worsens within days.
- **Trusting the label.** After a launch of many satellites, objects are sometimes assigned to the wrong names for weeks.
- **Passing the data on.** The agreement forbids redistribution without permission.
- **Querying in a loop.** Accounts are suspended for it.

## The six things

Reports, with the time of observation. A warning carries its own doubt, as the uncertainty of each orbit.

## Patterns frozen in

G9 (unknown is a value), C6 (which definition, which unit, as of when).

## Probes

None. It is a hosted service.
