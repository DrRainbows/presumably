# OpenC3 COSMOS

It began as Ball Aerospace COSMOS.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every line of syntax below is a lead.

## At a glance

- **Family:** 10, checking (hardware test), and 13, operating. Open source, with a paid edition.
- **Memory for:** the definition of every command a piece of equipment accepts and every telemetry value it sends, with units, conversions and limits; the scripts that test or operate it; and the stream of everything sent and received.
- **Engine:** decoding and encoding packets; checking every incoming value against its limits continuously; running test and operations scripts.
- **Speak to it:** text definition files, scripts in Ruby or Python, and a web interface for programs.
- **Unlike its family:** the same definitions and the same scripts serve on the bench and in flight. A procedure proven in test is the procedure used in operation.

## Made because

An engineer at Ball Aerospace wrote it in 2006 because every satellite program built its own ground software for test, and then another for operations. Ball released it as open source in 2014 and small satellite companies adopted it widely. Its authors left in 2022 to found OpenC3 and rebuilt it as a web application.

## What it holds

- **Targets,** each with command and telemetry definitions in text:

      TELEMETRY INST HEALTH_STATUS BIG_ENDIAN "Health and status"
        APPEND_ITEM TEMP1 16 UINT "Temperature 1"
          UNITS CELSIUS C
          LIMITS DEFAULT 1 ENABLED -80.0 -70.0 60.0 80.0

  An item has a size, a type, a conversion to engineering units, named states, and limits: red and yellow, low and high. Limits come in sets, so a different set can apply in a different mode.
- **Interfaces:** how each target is reached (network, serial).
- **Scripts:** `cmd("INST COLLECT with TYPE NORMAL")`, `wait_check("INST HEALTH_STATUS TEMP1 > 10", 5)`. A script run produces a log of every line executed and every check.
- **Logs** of all packets, replayable.
- **Limits events:** each change of a value from one colour to another, with the time.

## The six things

A telemetry item with limits is an ask stored beside its report: "this shall stay between these values", checked on every sample. Who set the limits and why is in version control of the definition files, if they are kept there. A script run records when and what, and in the paid edition, who.

## Exits

A value out of limits shows as a colour and an event. What was decided about it is not held: limits can be disabled or changed, and both leave an event, without a reason.

## Speak to it

Read the definition files and the script logs. A running system answers web requests for the current value of any item and accepts commands; sending a command acts on real hardware, so ask first.

## Patterns frozen in

D1 (write down how, and record each time). E1 (the loop), one per telemetry value, run by a machine.

## Hollow use

- Limits disabled to silence an alarm and never enabled again.
- Limits so wide that nothing is ever yellow.
- Scripts run with checks commented out.

## Without it

Definitions, scripts and logs are records. Talking to the hardware has to be done by something.

## Probes

None. Not installed here. It runs in containers and installs without an account.
