# Tulip

From Tulip Interfaces.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 8, making (shop floor and work instructions).
- **Memory for:** what operators did and measured at each station, in small applications that a process engineer builds without programming.
- **Engine:** the logic the engineer puts in each application (if this value is out of range, go to that step), and connections to scales, torque tools, cameras and machines.
- **Speak to it:** a REST interface for its tables.
- **Unlike its family:** it has no fixed model of a factory. The customer composes its own from applications and tables. That makes it quick to start and makes every installation different.

## Made because

Founded in 2014 by people from a university laboratory in Massachusetts. Large shop floor systems took years to install and could only be changed by specialists, so the engineers closest to the work could not improve their own stations.

## What it holds

- **Applications,** each a set of steps shown to an operator, with versions. A version must be published, and can require approval first.
- **Completions:** one record each time an application is run to the end, with the user, the station, the times and the values collected.
- **Tables:** records whose fields the customer defines (units, orders, defects).
- **Stations and devices.**

**Ask the tool what it holds:** list its tables and their fields. Nothing can be assumed.

## Speak to it

`https://<account>.tulip.co/api/v3/tables` lists tables, and `/tables/<id>/records` their records, with a key and secret.

Things an agent gets wrong: expecting a work order or a genealogy record to exist. Each exists only if someone built it.

## Hollow use

Applications that show instructions and collect nothing. Steps passed in a second each.

## Patterns frozen in

D1 (write down how, and record each time), C17 (template and choices) taken far: the tool gives the envelope and the customer supplies the whole content model (G14, fix the envelope, leave the content).

## Probes

None. It is a hosted service.
