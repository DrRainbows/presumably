# JUnit

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests of Java code, written as code beside it, and a report of each run.
- **Engine:** finding and running the tests.
- **Speak to it:** through the build tool. Results are written as XML report files.
- **Unlike its family:** the original. Its style of writing tests was copied into every language, and the XML report that grew up around it became the format in which all tools exchange test results.

## Made because

Kent Beck and Erich Gamma wrote the first version in 1997. Their point was that a programmer should write a test with each piece of code and run all of them, automatically, many times a day, so that a mistake shows within minutes. The whole practice of automated builds rests on that.

## What it holds

- **Test method:** marked `@Test`, containing assertions such as `assertEquals(expected, actual)`.
- **Lifecycle methods** that set up and clear away, and **parameterized tests.**
- **`@Disabled("reason")`:** a test switched off, with a reason if someone wrote one.
- **`@Tag`:** labels for choosing which tests run.
- **Outcomes:** passed, failed (an assertion did not hold), error (something broke unexpectedly), skipped.

## Speak to it

- With Maven: `mvn test` writes `target/surefire-reports/TEST-*.xml`.
- With Gradle: `gradle test` writes `build/test-results/test/*.xml`.
- The report: a `testsuite` element with counts of `tests`, `failures`, `errors` and `skipped` and a time, containing a `testcase` per test with its class name, name and time, and a `failure`, `error` or `skipped` child where that applies.

## The six things

A test has an author and history through version control. What requirement it checks is a naming habit or a tag. A report says what ran and when, and nothing about what it ran on beyond what the build system adds.

## Exits

Failed against error is the split between "the thing is wrong" and "the check broke". `@Disabled` is the standing accepted difference, written in the code.

## Hollow use

As the family: tests without assertions, a growing list of disabled tests, reports nobody opens.

## Without it

All of it.

## Probes

None. Not exercised here, though Java is installed on this machine.
