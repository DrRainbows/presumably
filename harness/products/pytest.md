# pytest

## Status

Recalled on 2026-11-26; known well. Not checked against the product: it is not installed in this project's Python environment. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests of Python code written as plain functions, and the outcome of each on each run.
- **Engine:** finding tests, supplying what each needs through fixtures, and explaining a failed assertion in detail.
- **Speak to it:** the `pytest` command line.
- **Unlike its family:** the least ceremony of any test tool: a function whose name starts with `test_` and a bare `assert`. It is used far beyond unit tests, for hardware rigs, data checks and whole systems.

## Made because

It grew from 2004 out of a Python implementation project whose authors found the standard test library too heavy. Making a test as easy to write as a function is what got tests written, and a plug-in system let every trade adapt it.

## What it holds

- **Test id:** `tests/test_x.py::TestClass::test_name[param]`. This is the stable name of a test.
- **Fixtures:** named set-up values a test asks for by listing them as arguments.
- **Marks:** `skip` (with a reason), `skipif`, `xfail` (expected to fail, with a reason), `parametrize`, and a project's own.
- **Outcomes:** passed, failed, error, skipped, xfailed (failed as expected), xpassed (passed though expected to fail).
- **Exit codes:** 0 all passed; 1 some failed; 2 interrupted; 3 internal error; 4 wrong usage; 5 no tests were collected.

## Speak to it

| To do this | Run |
|---|---|
| List tests without running any | `pytest --collect-only -q` |
| Run and write the common report | `pytest --junitxml=report.xml` |
| Run a subset | `pytest -k "<expression>"` or `pytest -m "<mark>"` |
| Show every outcome with its reason | `pytest -rA` |
| Only what failed last time | `pytest --lf` |

## Exits

`xfail` is the fourth exit written beside the check: this difference is known and accepted, for this reason. With `strict=True`, an expected failure that starts passing fails the run, so the waiver ends by itself when reality changes. `skip` is staying open. Error against failed separates a broken check from a broken thing.

## Patterns frozen in

G9 (unknown is a value): exit code 5 says that nothing ran, and it is not success.

## Hollow use

As the family, and: `xfail` and `skip` with no reason; build scripts that treat exit code 5 as a pass.

## Without it

All of it.

## Probes

None. It installs with `pip install pytest`; the first probe would be `pytest --version`.
