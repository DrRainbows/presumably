# Airflow

Apache Airflow. Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product; it is not installed here. Every command below is a lead.

## At a glance

- **Family:** 18, integration and data (moving and shaping data).
- **Memory for:** workflows written as Python programs, each a graph of tasks with a schedule; and every run of every task, with its state and log.
- **Engine:** a scheduler that starts tasks when their time and their predecessors allow, and workers that run them.
- **Speak to it:** a web page with a grid of runs against tasks; a command line; a REST interface.
- **Unlike its family:** made at a travel company in 2014 and the usual scheduler of data teams. It runs anything, not only data work.

## What it holds

Task states, among them: scheduled, queued, running, success, failed, waiting to retry, skipped, and "upstream failed", which says a task never ran because one before it failed.

## Speak to it

- `airflow dags list`
- `airflow dags list-runs -d <name>`

Things an agent gets wrong:

- **The date of a run.** A run is labelled with the start of the period of data it covers, not the time it ran. The run "for Monday" runs on Tuesday.
- **Success.** It means the task ended without error. It does not mean the data is right.
- **Clearing or triggering a task.** That runs it again, with whatever it does to other systems.
- **Switching on an old workflow.** It may start a run for every period it missed.

## Probes

None. Not installed here.
