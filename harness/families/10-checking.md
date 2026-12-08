# 10. Checking: test, inspection, review

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. One member, Robot Framework, is installed in this project and has probes (see [its file](../products/robot-framework.md)). Nothing else here was checked.

## At a glance

- **Memory for:** reports about the thing. What was observed when it was checked: measurements, verdicts and findings, and the procedures by which the checks were made.
- **Its part of the loop:** the report, and the comparison of the report with the ask. It also holds the plan to check, which is a different thing from the check (pattern C4).
- **Engine:** the richest of any family. Running tests; simulating the surroundings of the thing so it can be exercised; measuring which code or which requirements were exercised; proving that a class of error cannot happen; searching for inputs that break it; analysing signals.
- **Who uses them:** test engineers, verification engineers, developers, inspectors, and independent laboratories, certifiers and auditors.
- **Read this file when:** a test result, a finding, a coverage number, a proof or an inspection record is in play.

## Made because

An ask is not met because the builder says so. Customers wrote acceptance tests into contracts, and regulators wrote verification into law for anything that can kill. The amount of checking demanded rises with what failure would cost (pattern C10), which is why the airborne software rules grade software from level A to level E, and the vehicle rules from ASIL D to A.

The software members come from a second force: a check that recurs should be run by a machine (pattern D9). Unit test frameworks appeared in the 1990s, continuous builds in the 2000s, commercial static analysis around 2002. Formal proof entered chip design after a processor's arithmetic fault in 1994 cost its maker hundreds of millions of dollars, and entered flight control software after a rocket was lost in 1996 to an arithmetic overflow.

## What these tools hold

- **The plan to check:** a test case or procedure with steps, expected results and limits, usually linked to the requirement it verifies.
- **The run:** one execution of a case, on a date, by a person or a machine, against one particular unit or one particular build. It has a result per step, a verdict, logs and attachments.
- **The configuration of the run:** which unit by serial number, which software version, which test equipment and whether it was in calibration, which revision of the procedure, which environment. This is what makes a result evidence.
- **Data:** time series of measured channels, each with a time base, a unit and a calibration. Large, and in formats particular to each trade.
- **Findings:** each with a location (a line of code, a feature of a part), a rule or kind, a severity, and a state.
- **Coverage:** which requirements have passing tests, and which code was executed by the tests.
- **Verdicts with more than two values.** Besides pass and fail there are error (the test itself broke), skipped, blocked, not run, and inconclusive. The members differ in which they have.

**Ask the tool what it holds.** Find its words for case, run, result and finding, and its list of verdicts, before counting anything.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Results are reports. A test case is an ask restated in a form that can be checked. A finding from an analysis tool is a claim that something may be wrong, not yet a fact. |
| Who, and with what authority | The tester, the operator's login, or the build job. Who witnessed, where a customer or an authority must. Who decided what a finding was. For independent checkers, their accreditation is their authority. |
| When | Strong: every run is timed. In test data, check which clock: universal time, local time, or time since the start of the test. |
| Basis | The configuration of the run. Nowhere is "on what basis" more concrete, or more often incomplete. |
| What it answers | The link from test case to requirement, and from result to test case and unit. In code-level tests the link to a requirement is a naming habit at best. |
| Who may read | By project. Test data is often under export control, and security findings are kept close. |

## Exits

This family names all four, in several dialects.

| Exit | Testing | Analysis of code | Security findings |
|---|---|---|---|
| The report was wrong | invalid test, no test, retest, flaky | false positive, not a problem | not applicable, not reproducible, not affected |
| The thing was fixed | defect raised, fixed, retested | fixed | resolved, fixed |
| The ask was changed | limits or expected results revised | rule switched off, model of the code changed | scope changed |
| The difference was accepted | waiver, use as is, expected failure | intentional, justified, won't fix, a suppression comment in the code | accepted risk, tolerable risk, informative |

Staying open: blocked, deferred, quarantined, under investigation, fix in a later release. Several members put a date on an accepted difference, after which it comes back.

## Speak to them

- **Code-level test tools:** a command line each. Results are exchanged as "JUnit XML", a format with no formal definition that everything reads: test suites with counts of tests, failures, errors and skipped, and a record per test case.
- **Analysis tools:** findings are exchanged as SARIF, a standard JSON format with a rule id, a level, a location and any suppression for each result.
- **Test management tools:** a web interface each.
- **Hardware test:** sequence files and report files, and data in the trade's formats (TDMS, MDF, HDF5, the flight test and space packet standards).

Things an agent gets wrong in any member:

- Counting passes without counting what did not run. "200 passed" means little until the number skipped, blocked and never started is known.
- Reading a green build as "tested". Ask what ran.
- Treating a finding as a defect. It is a claim until someone has looked.
- Treating coverage as verification. Code can be executed by a test that checks nothing.
- Comparing a measurement with limits from a different revision of the procedure, or ignoring the unit and the calibration of a channel.
- Mixing time bases when lining up data from two sources.

## Same thing elsewhere

One test result commonly exists as: a report file from the test program; a run in the test management tool; a verification status in the requirements tool; an acceptance record against a serial number in the quality system, or a nonconformance if it failed; a test report delivered to the customer as a PDF; a build status; a slide; and, in aerospace, the paper or electronic procedure as it was run, with a stamp or signature against each step. That as-run procedure is usually the legal record.

What crosses: JUnit XML and SARIF between software tools; requirement ids typed into test names; screenshots of plots; and people (pattern F11).

## Patterns frozen in

C3 (every ask says how it will be answered), C4 (the plan to check is not the check), E12 (a second pair of eyes), C10 (rigor in proportion to consequence), D9 (let a machine make the check that recurs), C9 (try it early where it is cheap: simulation, rigs that stand in for the real surroundings), D8 (the first one is special: qualifying a design against accepting each unit), G9 (unknown is a value: inconclusive, not run), G4 (who said it, when, on what basis), C7 (a gate before each step you cannot undo), A7 (a rule from outside).

The practice the family was made to carry: decide how each ask will be checked when the ask is written; have it checked by something or someone independent of the builder; record what was checked on exactly which thing in exactly which state; treat a failure as news about the thing or about the ask until shown otherwise; keep recurring checks running by machine; and send each result back to whoever asked.

## Hollow use

Signs visible in the data:

- Tests that cannot fail: no assertions, expected values regenerated from the output whenever they differ, limits set wide.
- A coverage target met by tests that run code and check nothing.
- Failing tests skipped, disabled or marked as expected failures with no reason, no linked issue and no date. A quarantine list that only grows. Automatic reruns until green.
- Thousands of findings suppressed or filed as "legacy". Every new finding called a false positive by the same person. A gate that has never failed.
- Every step of a procedure marked passed in the same minute, or results entered a day after the test. A passed test with no data file.
- Results with no recorded configuration, or taken on a different unit or software version from the one delivered.
- Several runs against one serial number with only the last one passing, and no record of what changed between them.
- Witnessing that consists of signing.
- A requirement "verified" by a linked test that does not exercise it.
- Scans that run every night and are never read.

## Used for what it was not made for

Test frameworks as general automation and data validation. Browser test tools for copying data out of websites and for driving applications that have no interface for programs. Build servers as schedulers. Test management tools for audit checklists. Analysis tools for enforcing style. Proof assistants for mathematics.

## Frameworks and standards

- **The four methods of verification:** test, analysis, inspection, demonstration. Each requirement is assigned one or more.
- **DO-178C** (airborne software): objectives by software level, including testing based on requirements, structural coverage up to modified condition/decision coverage at level A, and independence of the checker. **DO-254** does the same for airborne electronics.
- **Environmental test standards:** DO-160 (airborne equipment), MIL-STD-810 (military equipment: temperature, vibration, shock, humidity and more, tailored to the item's life), MIL-STD-461 (electromagnetic emissions and susceptibility), ECSS-E-ST-10-02 and 10-03 (verification and testing for European space), GEVS (NASA Goddard's general environmental verification standard).
- **NASA-STD-7009:** how to judge and report the credibility of a result that comes from a model or a simulation. It is a standard for basis.
- **ISO/IEC 17025:** competence of testing and calibration laboratories. Accreditation under it is what gives a laboratory's report its authority, and it requires each measurement to be traceable through calibrations to national standards.
- **Coding rule sets** that analysis tools enforce: MISRA C and C++, CERT C, AUTOSAR C++. MISRA's own compliance guide requires a written deviation, with a reason and an approval, for each rule knowingly broken: the fourth exit prescribed by the standard itself.
- **Names for security weaknesses:** CVE (one known flaw), CWE (a kind of flaw), CVSS (a severity score). **VEX:** a standard statement from a supplier that a product is not affected, is affected, is fixed or is under investigation for a given flaw, with a reason from a fixed list.
- **Independent checkers,** which are organizations and not products: certification bodies, accredited test laboratories, engineers designated by an aviation authority to approve on its behalf, customer and government inspectors at the factory, and auditors. A report is believed because of who made it.
- **Inspection methods with their own equipment and software:** ultrasonic, X-ray and computed tomography, coordinate measuring, machine vision. Each produces images or point data, an inspector's call, and a technique sheet. Inspectors are themselves qualified to levels (NAS 410).
- **Design reviews held on slides:** the formal reviews of a program (requirements, preliminary design, critical design, test readiness, flight readiness) are gates. Their record is a slide set and a list of action items, usually in a spreadsheet.

## Skip

Dashboards and trend charts. For most work an agent needs the latest results with their configuration, the history of one test, and the open findings by state.

## Without it

More stays here than in any other family, because this is where reports come from the world.

- A measurement has to be made on the real thing, by an instrument whose calibration can be traced. No record substitutes for it.
- A check needs someone other than the builder, with standing to say yes or no, who stands behind the verdict.
- The as-run record, witnessed and signed, is what customer and supplier both accept.
- A proof needs a small checker that everyone trusts.

The engines themselves are computation: running tests, analysing code, searching for breaking inputs. An assistant can write and run those, and the open-source members already do most of it.

## A member with no harness

Ask it, reading only:

1. What does it call a test, a run, a result and a finding, and what verdicts does it have?
2. For the latest run: what ran, on exactly what, when, by whom?
3. The counts by verdict, including not run, skipped and error.
4. The history of one failing test.
5. The open findings by state, and who decided the state of the closed ones.
6. Where the raw data is, in which units and on which clock.
7. The link from a test to the requirement it verifies.
