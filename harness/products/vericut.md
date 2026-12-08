# Vericut

From CGTech.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 8, making (machining and process planning), and 10, checking.
- **Memory for:** the proof that a machine program is safe and cuts the right shape: a simulation of that program on a model of that machine, and the list of what it found.
- **Engine:** it removes material from a model of the stock, line by line of the program, moving a model of the machine with its real axes and limits. It reports collisions, gouges and material left over, and compares the result with the design model. A further module adjusts feed rates from the cutting force.
- **Speak to it:** a desktop program, with a batch mode and reports.
- **Unlike its family:** it reads the program the machine will actually run, after the post processor, and it is independent of the program that wrote it. The check a CAM program makes on its own tool paths happens before that translation and cannot see an error in it.

## Made because

A crash on a five-axis machine costs a spindle and weeks, and a gouge in a part that has months of work in it cannot be undone. Since 1988.

## Hollow use

- A machine model or tool lengths in the simulation that do not match the real set-up.
- A program simulated, then edited at the machine.
- A report filed for the record and not read.

## Patterns frozen in

E12 (a second pair of eyes), by a different maker than the first. C9 (try it early where it is cheap). C7 (a gate before each step you cannot undo).

## Probes

None. Not installed here.
