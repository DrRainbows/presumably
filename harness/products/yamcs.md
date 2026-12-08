# Yamcs

From Space Applications Services, Belgium.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (mission control), and 10, checking. Open source.
- **Memory for:** the definitions of a spacecraft's telemetry and commands; an archive of every value received; and the history of every command sent, with each stage of its acceptance.
- **Engine:** decoding the space packet standards; alarms; verification of each command against the telemetry that should confirm it.
- **Speak to it:** a REST interface and a Python client.
- **Unlike its family:** it tracks a command through its whole life (queued, released, sent, acknowledged on board, executed) and records who acknowledged each alarm. Used for payloads on the International Space Station and for many small satellites.

## Made because

Built by a Belgian company that operates payloads for the European Space Agency. Mission control software was either an agency's heavy system or something each mission wrote. This one is light, follows the space data standards, and was opened so missions could share it.

## What it holds

- **Mission database:** parameters, containers (packets) and commands, in the XML standard for telemetry and command definitions or in spreadsheets.
- **Parameter archive:** every value with its generation time and reception time.
- **Command history:** each command with its arguments, who issued it, and a list of verification stages, each passed, failed or timed out.
- **Command queues,** by significance. A critical command can require a second person.
- **Alarms** with a severity, and for each occurrence who acknowledged it and when. An alarm can be shelved for a stated time.
- **Events** and a timeline.

## The six things

For a command, close to all six: it is an ask, by a named operator, with authority checked by the queue, at a time, and its reports (the verification stages) are attached to it.

## Exits

An alarm is acknowledged (seen, accepted for now), cleared (the value returned), or shelved (put off, with a clock). A command verifies, fails or times out.

## Speak to it

`GET /api/mdb/<instance>/parameters` lists definitions. `GET /api/archive/<instance>/parameters/<name>` returns history. `GET /api/archive/<instance>/commands` and `/alarms` return those histories. Sending a command acts on a real spacecraft.

## Patterns frozen in

F3 and F4 (a promise has a name and a date; say it back): a command is not done until the spacecraft has said so. E3 (the standing mismatch), handled by acknowledgement and shelving with a named person.

## Hollow use

- Alarms acknowledged in bulk at the start of every shift.
- Shelving renewed indefinitely.

## Without it

The records fit a plain record. The link to the spacecraft does not.

## Probes

None. Not installed here.
