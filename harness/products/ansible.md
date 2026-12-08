# Ansible

From Red Hat, part of IBM.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text). Open source at its core.
- **Memory for:** how machines should be set up and how operations are carried out on them, written as lists of tasks; and a list of the machines.
- **Engine:** it connects to each machine and makes each task true, changing only what is not already so.
- **Speak to it:** the `ansible` commands. Several only read.
- **Unlike its family:** nothing is installed on the managed machines, and it acts only when someone runs it. It is as much a way to write down and execute a procedure as a statement of desired state. Network equipment is a large part of its use.

## Made because

Written in 2012 by one developer who found the existing tools needed too much set-up: an agent on every machine, a server, a language to learn. His used the remote login every machine already had and a file format anyone could read. Red Hat bought the company in 2015.

## What it holds

- **Inventory:** the machines, in groups, with variables. A file, or a plug-in that asks a cloud provider.
- **Playbook:** a YAML file of plays. A play applies a list of tasks to a group. A task calls a module with arguments, usually stating an end condition ("this package is present").
- **Roles and collections:** reusable bundles.
- **Variables** from many sources with a long order of precedence, and **facts** gathered from each machine.
- **Vault:** variables stored encrypted.
- **In the controller product:** job templates, schedules, credentials, approval steps, and a history of every run with who started it and what each task did on each machine.

## The six things

A playbook under version control has who, when and review. A run's record (who ran what, against what, with what result) exists only in the controller product or in logs someone kept.

## Speak to it

Reading only, with no connection to any machine:

| To do this | Run |
|---|---|
| Version and settings | `ansible --version`, `ansible-config dump --only-changed` |
| The machines and their variables | `ansible-inventory --list` |
| What a playbook would do, to whom | `ansible-playbook <file> --list-tasks --list-hosts` |
| What a module does | `ansible-doc <module>` |

`ansible-playbook <file> --check --diff` is a dry run: it changes nothing but it does log in to every machine.

Things an agent gets wrong: assuming a variable's value without knowing which of many sources won; treating check mode as exact (some tasks cannot predict their effect).

## Patterns frozen in

D1 (write down how, and record each time): the playbook is the "how" and the run is the "each time".

## Hollow use

- Playbooks run once at installation and never again, while the machines are changed by hand.
- Tasks that run a shell command and always report "changed".
- Runs from an engineer's laptop with no record.

## Without it

The text is a plain record. Something must still log in and act. What stays is who may run what against production.

## Probes

None. Not installed here. The first probe would be `ansible --version`.
