# Chef

Owned by Progress since 2020. Its compliance tool, InSpec, is described here too.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text).
- **Memory for:** the desired state of machines as "recipes" written in Ruby; the machines registered with a server; and, with InSpec, checks written as code with their results.
- **Engine:** an agent that applies the recipes; a separate program that runs checks and reports pass or fail for each.
- **Speak to it:** the `knife` command for the server's data, and `inspec` for checks.
- **Unlike its family:** it keeps the check apart from the enforcement. A rule such as "remote login as administrator shall be disabled" is written as a runnable test with an id, and run by a different tool from the one that sets the machine up.

## Made because

Released in 2009 in Seattle by people who ran large websites and wanted the full power of a programming language for configuration. It was the tool of choice for a generation of large web operations and gave the field the phrase "infrastructure as code". InSpec followed in 2015, when customers under audit needed evidence and not only configuration.

## What it holds

- **Cookbooks** of **recipes;** **attributes** with levels of precedence; **roles** and **environments;** a **run-list** per machine.
- **Nodes** on the server, each with the facts it last reported, searchable.
- **Policy files** that lock a machine's set-up to exact cookbook versions.
- **InSpec profiles:** sets of **controls,** each with an id, a title, an impact level and tests in near-plain language (`describe port(22) { it { should be_listening } }`). Published profiles exist for the common security baselines.
- **InSpec results:** per control, per machine, passed, failed or skipped, as JSON.

## The six things

An InSpec control joins an ask to its check: the id traces to the rule it implements, and each result is a dated report from a named machine. That is pattern C3 in executable form.

## Speak to it

- `knife node list`, `knife node show <name>`, `knife search node '<query>'`, `knife cookbook list`.
- `inspec exec <profile> -t ssh://<host> --reporter json` runs checks and only reads.

## Used for what it was not made for

InSpec is used by United States defense programs to turn security checklists into runnable tests, with tools that convert results into the checklist files auditors expect.

## Hollow use

- Controls marked "not applicable" or skipped by the hundred.
- A profile run once for the audit.
- Recipes that shell out to scripts, so the tool cannot tell whether anything changed.

## Without it

As [Terraform](terraform.md). The control with an id, a test and a dated result is the part to keep.

## Probes

None. Not installed here.
