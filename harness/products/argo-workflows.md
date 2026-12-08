# Argo Workflows

Open source. A sister of [Argo CD](argo-cd.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against a cluster.

## At a glance

- **Family:** 8, making (the software factory), and 18, integration and data.
- **Memory for:** workflows of many steps and every run of them, with each step's state, inputs, outputs and logs.
- **Engine:** it runs each step as a container on [Kubernetes](kubernetes.md), in the order a graph of dependencies allows.
- **Speak to it:** `argo list`, `argo get <name>`, `argo logs <name>`; or `kubectl get workflows`.
- **Unlike its family:** a workflow is itself an object in the cluster, with what is wanted and what has happened in one record. It is used for data and machine-learning pipelines as much as for building software.

## Things an agent gets wrong

Finished workflows are deleted after a set time unless an archive is configured. Ask before concluding that something never ran.

## Probes

None. No cluster is configured here.
