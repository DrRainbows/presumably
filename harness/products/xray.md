# Xray

A test management add-on for Jira.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (test management).
- **Memory for:** tests, test plans and test executions as Jira issues, the result of each test in each execution, and for every requirement issue, whether its tests have passed.
- **Engine:** the coverage status of a requirement is computed from the latest results of the tests linked to it, per version and per test environment.
- **Speak to it:** Jira's own interface for the issues, and Xray's own for results. The hosted and the self-hosted editions differ in both data and interface.
- **Unlike its family:** testing lives in the tracker the team already uses. A story shows OK, NOK, NOT RUN or UNCOVERED beside its status.

## Made because

A Portuguese company built it from 2013 for teams that kept requirements and defects in Jira and tests somewhere else, joined by copied keys. Putting tests in Jira made the link from requirement to test to defect a set of ordinary issue links.

## What it holds

- **Issue types:** Test, Precondition, Test Set, Test Plan, Test Execution.
- **Test run:** the result of one Test inside one Test Execution. It is not an issue. It has a status (TODO, EXECUTING, PASS, FAIL, ABORTED, or custom), step results, evidence and linked defects.
- **Test environments** on an execution, so the same test can pass on one and fail on another and both are kept.
- **Requirement status:** OK, NOK, NOT RUN, UNCOVERED, UNKNOWN.

## Speak to it

Results from automated tests are imported by posting a report file (the common XML format, Robot Framework output, Cucumber JSON and others) to an import address, which creates a Test Execution. The hosted edition also has a GraphQL interface after a token is fetched. Paths differ by edition and are not recalled reliably.

## The six things

It adds the report to Jira, which otherwise holds asks. Who ran a test and when is on the run. The environment is a label, and the build under test is a field someone must fill.

## Patterns frozen in

G7 (computed, not stored): a requirement's verification status is worked out from results and not typed.

## Hollow use

- Executions imported from the build with every test passing, linked to requirements the tests do not exercise.
- Manual runs set to PASS with no step results and no evidence.

## Without it

All of it.

## Probes

None. Not installed here.
