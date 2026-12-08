# Gradle

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** how a Java, Kotlin or Android project is built: its modules, their dependencies and the tasks that build them.
- **Engine:** a graph of tasks, run only where inputs changed, with results kept for reuse.
- **Speak to it:** its command line, through the wrapper script in the project.
- **Unlike its family:** the build file is a program, in Groovy or Kotlin, which makes it flexible and hard for a tool to read. It is the standard for Android.

## What it holds

`settings.gradle` and `build.gradle` files (or the same with `.kts`). A wrapper (`gradlew` and a properties file) that fixes the version of Gradle itself for this project. A catalogue of dependency versions. Optional lock files and checksums for dependencies.

## Speak to it

- `./gradlew tasks` lists what can be run.
- `./gradlew dependencies` prints the tree of dependencies.

Things an agent gets wrong:

- **Running `gradle` and not `./gradlew`.** The wrapper is the project saying which version builds it.
- **Reading is running.** Listing tasks executes the build files.
- **`--scan` publishes** details of the build to an outside service. Ask first.
- **A version written `1.+`** is a moving name.

## Probes

None. Not installed here.
