# Fusion Manage

From Autodesk. Earlier names: PLM 360, Fusion Lifecycle, Fusion 360 Manage.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** whatever the customer configures. It is a set of workspaces, each a type of record with its own fields, tabs and workflow. Ready-made ones cover items and bills, change orders, new product introduction, quality and suppliers.
- **Engine:** a workflow per workspace, with scripts written in JavaScript that run on the server at each step.
- **Speak to it:** a JSON web interface, with login through Autodesk's platform.
- **Unlike its family:** hosted, and closer to a configurable process tool than to a vault. It does not manage CAD files itself; Vault or Autodesk's cloud does that and passes it the items.

## Made because

Autodesk launched it in 2012 for manufacturers who needed change control and new-product processes and would not undertake a product data project. Because every process is a workspace, customers put much else into it: supplier onboarding, quality, even purchase approvals.

## What it holds

- **Workspace:** a record type. Each record has item details, a grid (rows of sub-data), attachments, a workflow state with its history, a change log, relationships to records in other workspaces, and in the right kinds a bill of materials or a list of managed (affected) items.
- **Workflow:** states and transitions, each transition limited to roles and able to run a script.
- **Revisioning workspaces** release their records through a change order workspace, as in the rest of the family.

**Ask the tool what it holds:** `GET /api/v3/workspaces`, then the fields of each. Workspace and field ids differ in every tenant.

## Speak to it

Base `https://<tenant>.autodeskplm360.net/api/v3/`. `workspaces`, `workspaces/<id>/items`, and for one item its details, its bill of materials, its workflow history and its change log. Paths recalled, not certain.

## Hollow use

As the family, and: workspaces built for a process that then moved to mail, leaving records stuck in mid-workflow states by the hundred.

## Without it

All of it. It is the skeleton with a workflow, configured per customer.

## Probes

None. Not installed here; it is a hosted service.
