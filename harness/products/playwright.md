# Playwright

From Microsoft.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests that drive web applications in the three main browser engines, and for a failed test, a trace of everything that happened.
- **Engine:** one interface to Chromium, Firefox and WebKit; automatic waiting; finding page elements the way a person or a screen reader would, by role and label.
- **Speak to it:** `npx playwright test`, with reporters for JSON and the common XML format. Libraries for TypeScript, Python, .NET and Java.
- **Unlike its family:** the current default for browser testing, and the usual way a software agent operates a web page.

## Made because

Released in 2020 by engineers who had built an earlier browser automation tool at Google and moved to Microsoft. They wanted one tool for every browser, reliable enough that a failure meant the application was wrong.

## What it holds

- **Tests:** `await expect(page.getByRole('button', { name: 'Save' })).toBeVisible()`.
- **Projects:** the same tests run on several browsers or device sizes.
- **Marks:** `test.skip`, `test.fixme` (known to be broken, not run), `test.fail` (expected to fail, and the run fails if it passes).
- **Trace:** a file recording every action with a snapshot of the page before and after, the network traffic and the console. Usually kept only for tests that were retried.
- **Outcomes:** passed, failed, skipped, timed out, and flaky (failed, then passed on retry), reported apart from passed.

## Speak to it

`npx playwright test --list` lists tests without running them. `npx playwright test --reporter=json` gives results as JSON. `npx playwright show-trace <trace.zip>` opens a trace.

## The six things

The trace is basis in full: for a failure, what the page looked like at each step. Few test tools keep as much.

## Used for what it was not made for

Operating websites that offer no interface for programs: copying data out, filling forms, and driving applications for an assistant.

## Hollow use

As [Cypress](cypress.md), and `test.fixme` entries that are never fixed.

## Without it

All of it, given something that can drive a browser.

## Probes

None. Not installed in this project, though Node.js is on this machine.
