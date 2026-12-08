# Studio 5000

Studio 5000 Logix Designer, from Rockwell Automation. Earlier RSLogix 5000.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 8, making (plant control and data).
- **Memory for:** the program of Allen-Bradley controllers: tags, routines, and the configuration of the modules.
- **Engine:** it compiles, loads the controller, and watches and edits the program while it runs.
- **Speak to it:** a desktop program on Windows. The project file is binary (`.ACD`). It exports XML (`.L5X`) and text (`.L5K`), and those can be read and compared.
- **Unlike its family:** the engineering program for the controllers most used in North American factories. Its tags have names and structured types, where older controllers had numbered memory addresses.

## What it holds

Tags, with types the user defines. Programs divided into routines, written as ladder diagrams, function blocks, structured text or sequence charts. Reusable instructions the user defines. The modules and their settings.

## Same thing elsewhere

As [TIA Portal](tia-portal.md): the running program and the saved file drift apart. Rockwell sells a product that keeps versions of the files and, on a schedule, compares what is in each controller with the stored master and reports any difference. That is a loop on the program itself.

## Things an agent gets wrong

Asking for the `.ACD`. Ask for the `.L5X` export. And never load a controller.

## Hollow use

Forces left on. Edits made while running, never saved. Alarms defined and disabled.

## Probes

None. Not installed here.
