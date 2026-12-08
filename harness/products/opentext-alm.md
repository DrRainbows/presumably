# OpenText ALM

Known for most of its life as Quality Center, and before that TestDirector. Owned in turn by Mercury, HP, Micro Focus and OpenText.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (test management).
- **Memory for:** requirements, test plans, test sets with their runs, and defects, for large regulated organizations, with versioning, baselines, audit and signatures.
- **Engine:** workflow rules the customer scripts; coverage of requirements by tests.
- **Speak to it:** a REST interface and an older COM interface. Reports are often made by querying its database.
- **Unlike its family:** the enterprise standard of the 2000s, still running in banks, drug makers, telecoms and governments. In drug making it is the usual home of the evidence that a computer system was validated.

## Made because

An Israeli company built the first widely used test management tool in the 1990s, beside its test automation tools. Large organizations with separate test departments standardized on it, and regulated ones kept it because its records had already passed audits.

## What it holds

- **Releases and cycles.** **Requirements** in a tree, with coverage by tests.
- **Test plan:** the tree of tests with design steps and parameters.
- **Test lab:** test sets, test instances, and runs with run steps. Run statuses: Passed, Failed, Blocked, N/A, No Run, Not Completed.
- **Defects** with a workflow, linked to runs, steps and requirements.
- **Versioning** of each entity, **baselines** of libraries, and **audit and signatures.**

## The six things

In validated use, each executed step has the tester, the time, the actual result and an attached screenshot as evidence, and the run is reviewed and signed by a second person. That is a complete report in the theory's sense, kept because a regulator inspects it.

## Speak to it

`https://<host>/qcbin/rest/domains/<domain>/projects/<project>/` followed by `tests`, `test-sets`, `test-instances`, `runs`, `defects` or `requirements`, with filters such as `?query={status[Failed]}`. Sign in first at the authentication address. Answers are XML unless JSON is asked for.

## Hollow use

- Screenshots attached to every step because the procedure says so, showing nothing relevant.
- Steps executed and reviewed by the same pair for every script, in minutes.
- Failed steps "passed with deviation" where the deviation form says only "known issue".

## Without it

The records fit a plain record. What stays: a signed record the regulator accepts.

## Probes

None. Not installed here.
