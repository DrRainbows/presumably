# Helix ALM

From Perforce. Earlier TestTrack, from Seapine Software. Its three parts are sold as Helix RM (requirements), Helix IM (issues) and Helix TCM (test cases).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 3, needs and requirements, and equally 10, checking.
- **Memory for:** requirements, issues, test cases and test runs in one project database, each with its own workflow, linked to each other.
- **Engine:** workflow per item type; suspect flags; an audit trail with signatures.
- **Speak to it:** a web interface returning JSON, an older SOAP interface, a desktop client and a web client.
- **Unlike its family:** it started from the defect and grew toward the requirement, so the test result and the defect are held as firmly as the ask.

## Made because

Seapine Software of Cincinnati shipped a defect tracker in 1996 and added test cases, then requirements. Medical device makers took it up because every change is logged and can require a signature, which the FDA's rule on electronic records (21 CFR Part 11) asks for. Perforce bought Seapine in 2016. Game studios that use Perforce for version control are its other home.

## What it holds

- **Requirements** in **requirement documents**, with versions and snapshots of a document.
- **Issues**, **test cases**, and **test runs** generated from test cases for a given build or configuration.
- **Links** between any of them, with a definition per link type saying whether a change to one end marks the other as suspect.
- **Workflow** per item type: states, events that move between them, who may fire each event, and whether a signature is needed.
- **Audit trail:** every change, with the signature and reason where required.

**Ask the tool what it holds:** the project's configuration of fields, workflows and link definitions is readable through the interface and the administration screens.

## The six things

As the family, with gains on two. "Who, and with what authority" is firmer: an event in a workflow can be limited to a security group and can demand a signature and a stated reason. And a report is held: a test run has a result and can raise an issue linked back to the requirement.

## Speak to it

A JSON interface under `/helix-alm/api/v0/` on the server, with the project given in the address (recalled; the exact paths are not certain). Log in for a token, then list issues, requirements, test cases and test runs.

## Hollow use

As the family, and: signatures applied in batches by one account; test runs passed in bulk on the day of a release; the reason for a change filled with the same phrase every time.

## Without it

As the family. The signature with a reason attached to a change of state is worth keeping: it is a person standing behind a statement.

## Probes

None. Not installed here.
