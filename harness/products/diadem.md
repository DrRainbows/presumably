# DIAdem

From NI (National Instruments), part of Emerson.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (test data).
- **Memory for:** measurement files from any source, indexed by their descriptive properties so they can be found, and the analyses and reports made from them.
- **Engine:** search across thousands of files by property ("every run on this unit type where peak temperature passed this value"); analysis; report layouts; scripting.
- **Speak to it:** its program and scripts, now in Python. It reads a very wide range of file formats through plug-ins.
- **Unlike its family:** it starts from finding the data. Its data model has three levels (file, group, channel), each of which can carry any named properties, and its index makes those properties searchable across a whole archive.

## Made because

It came from a German company that NI bought. Test departments had decades of measurement files on shared drives, in every format their instruments had ever produced, and nobody could answer a question that spanned more than one test. The tool's premise is that a measurement without its description is lost, and that the description should travel in the file.

## The six things

It is the family's clearest attempt at basis: unit under test, operator, test type, set-up and anything else are properties stored with the data. They are only as good as what the test program wrote into them.

## Hollow use

Files whose properties are all empty or all the same default, so the index finds nothing.

## Probes

None. Not installed here.
