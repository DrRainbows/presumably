# SpiraTeam

From Inflectra. SpiraTest is the same product with testing only; SpiraPlan adds planning across products.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 3, needs and requirements, and equally 10, checking.
- **Memory for:** requirements, test cases, test runs, incidents, tasks, releases and risks for a product, all in one store.
- **Engine:** the test coverage of each requirement is computed from the latest runs of the test cases linked to it, and rolled up the requirement tree and by release.
- **Speak to it:** a web interface returning JSON or XML, with a user name and a key.
- **Unlike its family:** the report is tied to the ask automatically. A requirement shows how many of its tests passed, failed or have not run, without anyone typing a status.

## Made because

Inflectra, founded near Washington, D.C. in 2006, sold a test management tool to teams that could not afford the large vendors' suites, and added requirements, tasks and planning around it. It is bought by mid-sized software teams and by regulated ones that need signed workflows.

## What it holds

- **Product (project) > artifacts**, each with a prefix and number written in square brackets in text: requirement `[RQ:12]`, test case `[TC:34]`, test set `[TX:5]`, test run `[TR:678]`, incident `[IN:90]`, task `[TK:11]`, release `[RL:2]`, risk `[RK:3]`.
- **Requirements** in an indented tree, with type, status, importance and the release they are planned for.
- **Test cases** with steps; **test runs** recording the result of each step.
- **Incidents** (defects, issues) raised from a failed step and linked back.
- **Associations** between any two artifacts; baselines; a workflow per artifact type, with optional signatures.

## The six things

As the family, with a report held: a test run is a dated result by a named tester against a named release.

## Exits

For a failed test: an incident, which is then fixed and retested, closed as not reproducible, or closed as a duplicate. Changing the requirement is an edit with history. Accepting the failure has no record of its own beyond closing the incident with a comment.

## Speak to it

Web interface under `/Services/v7_0/RestService.svc/` on the server (older servers use `v5_0` or `v6_0`): `projects`, `projects/<id>/requirements`, `projects/<id>/test-cases`, `projects/<id>/test-runs`, `projects/<id>/incidents`. Send the user name and the key with each call. Paths recalled, not certain.

## Hollow use

As the family, and: test runs recorded as passed with every step passed in the same second; requirements whose coverage is one test case that checks nothing specific.

## Without it

All of it. Computing a requirement's standing from its latest test results, and not storing a status someone typed, is the part worth keeping (pattern G7).

## Probes

None. Not installed here.
