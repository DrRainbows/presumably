# TestRail

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (test management).
- **Memory for:** a library of test cases, and runs of chosen cases with a result for each.
- **Engine:** none beyond reports.
- **Speak to it:** a web interface with simple, well-documented calls, and a command-line tool for uploading automated results.
- **Unlike its family:** a tool of its own, not an add-on, with a plain model that most testers learn in an hour. It points at requirements and defects in other tools by typed-in ids.

## Made because

A small German company released it in 2009 as the test management tool that was pleasant to use, when the incumbents were heavy enterprise suites. Software teams of every size took it up.

## What it holds

- **Project > suites > sections > cases.** A case has id `C123`, a title, steps or free text, a type, a priority, and a **references** field holding ids from other tools.
- **Run** (`R45`): a selection of cases to execute, for a milestone and a configuration. **Plan:** several runs across configurations.
- **Test** (`T678`): one case in one run.
- **Result:** a status, a comment, time taken, the version tested, and a **defects** field of ids. A test can have many results over time.
- **Statuses:** Passed, Blocked, Untested, Retest, Failed, and custom ones. Untested is the starting value of every test.
- **Milestones.**

## The six things

A result has who, when and a version string. What a case answers is the references field, which is text and nothing checks. Basis beyond the version is whatever the tester wrote in the comment.

## Exits

Retest says the last result is doubted. Blocked is staying open. Failed leads to an id in the defects field and nothing more inside this tool.

## Speak to it

Base `https://<site>/index.php?/api/v2/`. `get_cases/<project id>&suite_id=<id>`; `get_runs/<project id>`; `get_tests/<run id>`; `get_results_for_run/<run id>`. Log in with the user's mail address and a key. Long lists come 250 at a time.

## Patterns frozen in

G9 (unknown is a value): Untested is a status, counted and shown, and never mistaken for passed.

## Hollow use

- Runs closed with a large share still Untested.
- Results set to Passed in bulk from the list view.
- A references field that is empty on most cases.

## Without it

All of it.

## Probes

None. Not installed here.
