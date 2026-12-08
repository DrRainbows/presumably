# SCADE Architect

From Ansys. SCADE came from Esterel Technologies in France.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 4, architecture and system models.
- **Memory for:** the system and software architecture of certified embedded equipment, in a restricted form of SysML.
- **Engine:** consistency checks, generation of interface documents, and a hand-over of each software component to SCADE Suite, where its control logic is designed and its code generated.
- **Speak to it:** a desktop tool with a scripting interface. Details not known.
- **Unlike its family:** it exists to feed a code generator that certification authorities accept for the most critical airborne software, and it comes with set-ups for avionics platforms (ARINC 653, FACE) and vehicle software (AUTOSAR).

## Made because

SCADE grew from French research on synchronous languages and from Airbus's and the nuclear industry's need for control software whose generated code could be trusted without reviewing it line by line. The architecture tool was added so that the breakdown above the control logic, and the interfaces between its parts, were held in the same chain.

## Hollow use

As the family. Because the downstream tool generates the code, an architecture that is out of date shows quickly: the generated interfaces stop matching.

## Probes

None. Not installed here. Read the family file and ask the tool what it holds.
