# Tekton

Open source, begun at Google.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a cluster.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** tasks and pipelines, and each run of them, all as objects in a [Kubernetes](kubernetes.md) cluster.
- **Speak to it:** `tkn pipelinerun list`, `tkn pipelinerun logs`; or `kubectl`.
- **Unlike its family:** building blocks, not a finished product. Other products are built on it. A companion signs a statement of how each thing was built: from which source, by which steps, on which builder. That statement travels with the thing built.

## Patterns frozen in

G4 (who said it, when, on what basis), for a built thing.

## Probes

None. No cluster is configured here.
