# Azure Test Plans

The test management part of Microsoft's Azure DevOps.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (test management).
- **Memory for:** test plans, suites and cases as Azure DevOps work items, and the outcome of each case for each configuration and tester.
- **Engine:** none beyond progress reports. Automated test results from pipelines are kept beside the manual ones, with history per test.
- **Speak to it:** the Azure DevOps REST interface.
- **Unlike its family:** a test case is a work item like any other, linked to the requirement work item it tests by a typed link, with the same history, permissions and queries. A suite can be bound to a requirement so that its tests inherit the link.

## Made because

Microsoft's own, descended from its desktop test manager. Teams that keep work items, code and builds in Azure DevOps get manual testing in the same place and under the same audit trail.

## What it holds

- **Test plan > test suites > test cases.** A suite is static, built from a query, or tied to a requirement.
- **Test case:** a work item with steps, expected results, shared steps and parameters.
- **Test point:** one case for one configuration and one tester. Its outcome is what progress counts: active, passed, failed, blocked, or **not applicable.**
- **Test run and results,** with attachments, and bugs created from a failing step with the steps already filled in.
- **Automated results** per pipeline run, with a per-test history and a mark for tests that pass and fail without a change.

## Speak to it

`https://dev.azure.com/<organization>/<project>/_apis/testplan/plans?api-version=7.1`, then `/Plans/<id>/suites` and `/Plans/<id>/Suites/<id>/TestPoint`. Runs and results are under `/_apis/test/runs`.

## Exits

"Not applicable" is a named outcome: this check does not apply to this configuration. Most tools force that into skipped or passed.

## Hollow use

As the family, and test points set to passed in bulk from the grid.

## Without it

All of it.

## Probes

None. Not installed here.
