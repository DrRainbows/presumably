# Mastercam

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 8, making (machining and process planning).
- **Memory for:** how a part is to be cut: the operations in order, the tools, speeds and feeds, the tool paths, and the program made from them for one machine.
- **Engine:** calculation of tool paths from the part's geometry, and a "post processor" that translates them into the program language of a particular machine and control.
- **Speak to it:** it is a desktop program. Its part files are binary. The machine program it writes is plain text.
- **Unlike its family:** the most widely used program of its kind, above all in small shops and schools. Sold since 1983, and owned since 2021 by a maker of cutting tools.

## What it holds

One part file with the geometry, the stock, the list of operations and the tools. A tool library. Post processors, one per kind of machine. Set-up sheets for the operator.

## The six things

Weak, as with any file. Who and when come from the file system or from the product data system that stores the file. Which revision of the design model the program was written against is recorded only if someone writes it down.

## Same thing elsewhere

The program at the machine is a copy. Operators correct it at the control while proving it on the first part, and those corrections often never return to the part file. The next time the program is posted, they are lost.

## Hollow use

- A program cut from an old revision of the model.
- "Proven" programs nobody may touch although the model has changed.
- Set-up sheets that no longer match the program.

## Patterns frozen in

E4 (the fix moves downstream), in the edits made at the machine. D8 (the first one is special), in proving a program on the first part.

## Probes

None. Not installed here.
