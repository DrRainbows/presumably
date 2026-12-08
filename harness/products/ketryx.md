# Ketryx

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements, and 11, quality.
- **Memory for:** the approvals, traces and release documents that a regulator needs, laid over work that stays in Jira, in Git hosting and in build tools.
- **Engine:** it computes whether a release is allowed: every requirement approved, traced to a specification and a test, tests passed, risks controlled, dependencies listed.
- **Speak to it:** mostly through Jira and the code host, where it adds fields, approvals and checks. It has its own web application and an interface for programs; details not known.
- **Unlike its family:** developers do not move. Requirements, tests and risks are Jira issues, code stays in Git, and Ketryx adds who approved, what is traced and whether release is permitted.

## Made because

Founded in 2021 in the Boston area by people from drug and device makers. Medical software teams wanted to work the way other software teams do, in a tracker and a code host with frequent releases, and the rules (IEC 62304, the FDA's design controls, electronic signatures) assumed a separate validated quality system. Ketryx sells the bridge: keep the tools, add the controls.

## What it holds

- **Item types** mapped onto Jira issue types: requirement, software item specification, task, test case, test execution, risk, anomaly, change request, and others.
- **Approvals with electronic signatures** on each item, by rules about who must approve what.
- **Traceability** computed across Jira links, code changes and test results reported from builds.
- **Releases** (versions) with a computed status and generated documents: the trace matrix, test reports, risk file, list of third-party components.
- **Third-party components** found in the code, each to be assessed.

## The six things

It adds to Jira two of the things Jira lacks: authority (who must approve, and that they did, with a signature) and basis (a test result or a commit tied to the item). Kind is still by issue type.

## Patterns frozen in

G14 (fix the envelope, leave the content) and F12 (a person is the author): the work stays where people write it, and the product adds the facts about each statement that a reader outside needs. C7 (a gate before each step you cannot undo), as a computed release check.

## Hollow use

- Approvals given in bulk just before a release, by the same few accounts.
- Tests linked to requirements they do not exercise, to clear the check.
- Third-party components all assessed with one copied sentence.

## Without it

The traces and the release check can be computed by an assistant reading Jira and the code host. What stays is the signature: named people approving, in a form a regulator accepts.

## Probes

None. Not installed here.
