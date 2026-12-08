# Cypress

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source, with a paid hosted service.
- **Memory for:** tests that drive a web application through a browser, with a video and screenshots of each run.
- **Engine:** it runs inside the browser beside the application, waits automatically for the page to settle, and can replay the state of the page at each step.
- **Speak to it:** the `cypress` command line; tests are JavaScript.
- **Unlike its family:** built for the developers of the application, not a separate test team. Its hosted service marks a test as flaky when it failed and then passed on an automatic retry.

## Made because

Started in Atlanta in 2014. Browser tests written with the older tools failed at random, mostly from timing, and developers stopped trusting them. Running inside the browser removed most of the timing trouble, and showing each step with a picture of the page made failures quick to understand.

## What it holds

Test files with steps such as `cy.get('[data-cy=submit]').click()`; a configuration with the number of retries; and per run, results, screenshots on failure and a video. The hosted service keeps history per test.

## Speak to it

`npx cypress run --reporter junit` runs without the screen and writes the common report format.

## Exits

A retry that passes is recorded as flaky in the hosted service: the report is doubted, and the doubt is kept.

## Hollow use

- Retries raised until the suite is green.
- A list of flaky tests that nobody owns.

## Without it

All of it, given something that can drive a browser.

## Probes

None. Not installed here.
