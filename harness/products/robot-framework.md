# Robot Framework

## Status

Checked on 2026-11-26 against Robot Framework 7.5, the copy in this project's Python environment (it arrived with another package), by the probes at the end of this file and by running a three-test file in a scratch folder. Lines marked (recalled) were not checked.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** test cases written as tables of keywords in plain text, and a complete record of each run: every keyword called, with its arguments, start time, duration, status and messages.
- **Engine:** running keywords, which come from libraries for browsers, web interfaces, remote logins, databases, instruments and anything a team writes in Python.
- **Speak to it:** the `robot` command line, and `rebot` for working on results afterwards.
- **Unlike its family:** a test case reads as a procedure that people who do not program can follow, and the run record has a time against every step. It is used for acceptance testing of equipment as well as software, and the same tool runs office automation.

## Made because

(recalled) It came out of a 2005 master's thesis done at Nokia Networks, where test engineers who knew telecom equipment and did not write code needed to automate acceptance tests. Nokia opened it in 2008 and a foundation of user companies now funds it.

## What it holds

- **A `.robot` file** with sections. A test case is a name and indented steps; arguments are separated by two or more spaces:

      *** Test Cases ***
      Adds Up
          [Tags]    req-1    smoke
          ${sum}=    Evaluate    2 + 2
          Should Be Equal As Integers    ${sum}    4

- **Tags** on tests. Teams commonly carry requirement ids in them.
- **`output.xml`:** a `robot` root with the generator and time; `suite` elements with a `source`; `test` elements with an `id`, a `name` and the `line` in the source file; `kw` elements with a `name` and an `owner` (the library); `msg` elements with a `time` and a `level`; and a `status` on each with `status`, `start` and `elapsed`.
- **`log.html` and `report.html`,** made from the same data.
- **Statuses seen:** PASS, FAIL, SKIP.

## The six things

Who and when for the test's text come from version control. A run records when, to the millisecond, and what was observed at each step. Who ran it and on what is not recorded unless given as metadata on the command line. What a test answers is in its tags, by habit.

## Exits

A step can call `Skip` with a reason, which the report keeps. A failed test stops at the failing keyword with the message. Nothing in the tool records what was decided about a failure.

## Speak to it

| To do this | Run |
|---|---|
| Run tests into a folder | `robot --outputdir <folder> <file or folder>` |
| Also write the common report format | add `--xunit <file>` |
| Only tests with a tag | `robot --include <tag> <file>` |
| Check syntax and that keywords exist | `robot --dryrun <file>` |
| Combine or re-process results | `rebot --merge <output files>` (the option exists; not run) |

Three things an agent gets wrong:

- **A dry run reports PASS for every test it could parse.** In the check here it showed "3 tests, 3 passed" for a file whose real run gave 1 passed, 1 failed, 1 skipped. It checks the text, not the system.
- The exit code is the number of failed tests (1 here), so any non-zero code is "tests failed", not "the tool broke", up to 250.
- `robot --version` prints the version and exits with a non-zero code. That is normal.

The common report format it writes has `testsuite` with counts of `tests`, `errors`, `failures` and `skipped`, and a `testcase` each with `failure` or `skipped` children carrying the message.

## Same thing elsewhere

The test case is often also a row in a test management tool, to which results are uploaded, and its tags repeat requirement ids held in a requirements tool.

## Patterns frozen in

D1 (write down how, and record each time): the test file is the "how" and `output.xml` is the "each time", step by step. C3 (every ask says how it will be answered), where tags carry the requirement.

## Hollow use

- Keywords so low-level ("click element with this id") that the test no longer reads as a procedure.
- Tests that skip themselves under conditions that are always true.
- Tags naming requirements the test does not exercise.

## Skip

Its many listener and library-writing options, unless extending it.

## Without it

All of it. The idea to keep is a procedure that is readable by the people who own the system and still exact enough to run.

## Probes

```probes
robot --version => Robot Framework
robot --help => --dryrun
robot --help => --xunit
robot --help => --include
robot --help => --outputdir
rebot --help => --merge
```
