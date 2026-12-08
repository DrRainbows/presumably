# Puppet

Owned by Perforce since 2022. A community continuation of the open version is called OpenVox.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text).
- **Memory for:** the desired state of each machine, declared in its own language; the facts each machine reports about itself; and a report of every enforcement run.
- **Engine:** an agent on each machine that, every half hour by default, fetches its desired state, compares, corrects what differs and reports what it did.
- **Speak to it:** the `puppet` commands on a machine, and a queryable database of facts and reports on the server.
- **Unlike its family:** the loop runs on a clock without anyone starting it. A setting changed by hand is put back within the half hour and the correction is reported.

## Made because

Written in 2005 by a system administrator who wanted to state what a machine should be and let software keep it so. It was the first widely used tool of its kind and set the vocabulary for the rest.

## What it holds

- **Manifests:** declarations of resources (`package`, `file`, `service`, `user`) with the state each should be in, grouped into classes and modules.
- **Data** kept apart from the declarations, looked up through a hierarchy (per machine, per site, common).
- **Facts:** what each machine reports: system, addresses, hardware, and custom facts.
- **Catalog:** the desired state compiled for one machine.
- **Report** of each run: per resource, unchanged, changed, failed or skipped. The enterprise product separates corrective changes (reality had drifted) from intentional ones (the declaration changed).
- **A certificate** per machine, signed by the server.

## The six things

It keeps the report side better than its relatives: what each machine was at each run, as the machine itself said.

## Speak to it

- On a machine: `facter -j` prints its facts. `puppet resource <type> <name>` prints the current real state of a resource in the declaration language. `puppet agent -t --noop` shows what a run would change and changes nothing.
- On the server: the database answers queries about machines, facts and reports, such as every machine whose last run failed.

## Patterns frozen in

E1 (the loop), run by a machine on a clock (F6). D9 (let a machine make the check that recurs).

## Hollow use

- A steady count of corrective changes on the same resources. People are changing those by hand, and the machine keeps undoing it.
- Agents switched to report-only for years.
- Machines that stopped reporting and were never noticed.

## Without it

As [Terraform](terraform.md): the text is a record, something must act, and someone decides what the state should be.

## Probes

None. Not installed here.
