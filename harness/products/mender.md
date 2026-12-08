# Mender

Open source, with a hosted form.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a server.

## At a glance

- **Family:** 13, operating and sustaining (updates to fielded products), and 6, product data and change.
- **Memory for:** every device in the field with the software it runs now; and each deployment of an update, with the result on every device.
- **Engine:** an update that cannot leave a device dead. The new system is written to a second partition, the device restarts into it, and if it does not then report itself healthy, it restarts into the old one.
- **Speak to it:** a REST interface on the server; a small client on each device.
- **Unlike its family:** made for devices running Linux, and built into the usual way of making their system images ([Yocto](yocto.md)).

## What it holds

Devices, which must each be accepted before they are trusted. Artifacts: the update files, signed. Deployments to named groups, in phases. For each device in a deployment: pending, downloading, installing, restarting, success, failure.

## Exits

A failed update undoes itself and reports the failure. The act carries its own check and its own way back.

## Patterns frozen in

E1 (the loop), closed by the device. C7 (a gate before each step you cannot undo), answered by making the step undoable. C9 (try it early where it is cheap), in the phases.

## Probes

None. Not installed here.
