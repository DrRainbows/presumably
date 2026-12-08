# Kiwi TCMS

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (test management). Open source, with paid hosting and extras.
- **Memory for:** test plans, test cases, test runs and the execution of each case in each run.
- **Engine:** none beyond reports.
- **Speak to it:** a remote-call interface (JSON-RPC) with a Python client, and plug-ins that upload results from the common test tools.
- **Unlike its family:** the maintained open-source choice. Two details of its statuses are worth knowing: a test case must be confirmed before it can be run, and an execution can be waived.

## Made because

It continues a test case system written at Red Hat around 2009, taken up in 2017 by a small Bulgarian company that develops it in the open.

## What it holds

- **Test case** with a status: PROPOSED, CONFIRMED, DISABLED, NEED_UPDATE.
- **Test plan** and **test run.**
- **Test execution** with a status: IDLE, RUNNING, PAUSED, PASSED, FAILED, BLOCKED, ERROR, WAIVED.

## Exits

WAIVED is the accepted difference as a status of a result, in so many words. ERROR is the check breaking. NEED_UPDATE says the plan to check no longer matches the thing.

## Probes

None. Not installed here. It runs in a container and installs without an account.
