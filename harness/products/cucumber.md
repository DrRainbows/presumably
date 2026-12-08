# Cucumber

Its language for writing scenarios is called Gherkin. Related tools use the same language under other names (SpecFlow and Reqnroll for .NET, behave for Python).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** the expected behaviour of a system, written as examples in ordinary sentences, each tied to code that carries the sentence out.
- **Engine:** matching each sentence to its code and running it.
- **Speak to it:** the feature files, which are plain text, and reports in JSON or the common XML format.
- **Unlike its family:** the test is meant to be written with the customer, in the customer's words, before the code. One text is both the ask and its check.

## Made because

Written in 2008 for a way of working called behaviour-driven development. Its authors saw teams build the wrong thing because requirements and tests were separate documents in separate vocabularies. If the acceptance examples were agreed in plain language and then executed as they stood, nobody could later disagree about what had been asked.

## What it holds

- **Feature file:**

      Feature: Withdraw cash
        Scenario: Not enough money
          Given my balance is 50
          When I ask for 80
          Then I am refused
          And my balance is still 50

  `Given` sets the situation, `When` acts, `Then` states what must be true. A `Scenario Outline` with a table of `Examples` repeats one scenario over many values. Tags such as `@REQ-12` label scenarios.
- **Step definitions:** code that says what each sentence does.
- **Step outcomes:** passed, failed, skipped, pending, ambiguous, and **undefined**, which means a sentence has no code behind it yet.

## The six things

The scenario is an ask and a plan to check at once (pattern C3 in its purest form). Who agreed it with whom is not held; the practice assumes a conversation that the file does not record.

## Hollow use

- Feature files written by developers after the code, which nobody outside the team has read.
- Sentences so technical ("When I click the element with id btn-3") that the customer could not read them.
- Undefined and pending scenarios counted as documentation of what the system does.

## Without it

All of it. The idea to keep: an ask stated as an example precise enough to run.

## Probes

None. Not installed here.
