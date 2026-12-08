# Helm

The package tool for Kubernetes. (The language model benchmark called HELM is a different thing.)

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text). Open source.
- **Memory for:** how an application is installed on a Kubernetes cluster, as a chart (templates with default values), and every installed instance of it with its history of revisions.
- **Engine:** filling the templates with values; upgrading and rolling back an installed instance.
- **Speak to it:** the `helm` command line. Many commands only read.
- **Unlike its family:** it is template and choices in the plainest form. The chart is the template, the values are the choices, and each revision of a release records which choices were in force.

## Made because

Started in 2015. Installing one application on Kubernetes takes a dozen or more configuration documents that differ slightly for every environment. People were copying and editing them. A chart keeps one set with the differences pulled out as values, and can be shared, so installing someone else's software became one command.

## What it holds

- **Chart:** a folder or archive with `Chart.yaml` (name, version, the application's version, dependencies), `values.yaml` (defaults), and templates.
- **Release:** a named installation of a chart in a namespace of a cluster.
- **Revision:** each install, upgrade or rollback of a release, numbered, with the chart version, the values supplied and the documents produced. Stored inside the cluster.
- **Repositories** of charts, including ordinary container registries.

## The six things

For a release: when each revision was made and with what values. Who did it is not held by Helm; it is whoever ran the command, known only to the pipeline or the cluster's audit log.

## Speak to it

Reading only:

| To do this | Run |
|---|---|
| Every release on the cluster | `helm list -A -o json` |
| State of one | `helm status <release> -n <namespace>` |
| Its revisions | `helm history <release> -n <namespace>` |
| The values supplied | `helm get values <release> -n <namespace>` (add `-a` for all values, with defaults) |
| What it actually applied | `helm get manifest <release> -n <namespace>` |
| What a chart would produce | `helm template <chart> -f <values file>` |

## Hollow use

- Values given on the command line and kept nowhere but the cluster.
- Objects edited directly on the cluster after Helm installed them, so the release no longer describes what runs.
- Charts copied and altered where a value would have done.

## Without it

The text is a plain record and filling a template is simple computation.

## Probes

None. Not installed here. The first probe would be `helm version`.
