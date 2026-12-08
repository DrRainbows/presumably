# NUnit

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests of .NET code, and a report of each run.
- **Speak to it:** `dotnet test`, which also runs the other two .NET test libraries (xUnit.net and MSTest).
- **Unlike its family:** the port of JUnit to .NET. It has an outcome that says "could not tell".

## Made because

Written around 2000 to bring the JUnit practice to Microsoft's new platform. One of its authors later wrote xUnit.net, which is now the more common default; all three coexist and share the same runner.

## What it holds

- **Tests** marked `[Test]`, with `[TestCase(...)]` for variations, `[SetUp]` and `[TearDown]`, and `[Category]` labels.
- **`[Ignore("reason")]`:** switched off, and the reason is required.
- **`[Explicit]`:** runs only when asked for by name.
- **Outcomes:** passed, failed, skipped, warning, and **inconclusive**, which a test sets when its preconditions were not met and it cannot give a verdict.

## Speak to it

`dotnet test --list-tests` lists without running. `dotnet test --logger trx` writes Microsoft's XML result format; a JUnit-format logger can be added. `dotnet test --filter "Category=<name>"` chooses.

## Patterns frozen in

G9 (unknown is a value), as the inconclusive outcome. And an ignored test must give its reason, which most tools leave optional.

## Without it

All of it.

## Probes

None. Not installed here.
