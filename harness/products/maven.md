# Maven

Apache Maven. Open source.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** what a Java project is: its name and version, its dependencies and how it is packaged.
- **Engine:** a fixed sequence of phases (compile, test, package, verify, install, deploy), with plugins doing the work of each.
- **Speak to it:** its command line.
- **Unlike its family:** the file, `pom.xml`, describes the project and does not program the build. It is easy for a tool to read. Every published thing has three coordinates: group, artifact and version. See [Maven Central](maven-central.md) for where they are published.

## Speak to it

- `mvn help:effective-pom` prints the project file with everything inherited filled in.
- `mvn dependency:tree` prints the dependencies, with the reason each is there.

Things an agent gets wrong:

- **A version ending in `-SNAPSHOT` is a moving name.** It may be published again with different content. Any other version, once on the central repository, is fixed for good. A build with a snapshot among its dependencies is not repeatable.
- **`settings.xml` in the user's folder holds passwords.** Do not print it.

## Patterns frozen in

G3 (a name that does not change), stated as a rule of the repository, with the snapshot as the marked exception.

## Probes

None. Not installed here.
