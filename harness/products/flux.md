# Flux

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text). Open source.
- **Memory for:** as [Argo CD](argo-cd.md): which source defines what runs on a Kubernetes cluster, and whether the cluster matches it.
- **Engine:** a set of small controllers, each watching one kind of source or applying one kind of definition at a stated interval.
- **Speak to it:** the `flux` command line and the cluster's own tools. There is no screen of its own by default.
- **Unlike its family:** it is parts, not an application. It is set up from Git, including its own installation, and it is the engine inside several cloud providers' managed offerings.

## Made because

It came from Weaveworks, the company that named the GitOps approach in 2017. The company closed in 2024, and the project continues under the foundation that looks after Kubernetes, kept by its maintainers at other firms.

## What it holds

- **Sources:** a Git repository, a container registry or a chart repository, each fetched at an interval and recorded with the revision last fetched.
- **Kustomization:** "apply the definitions at this path of that source to the cluster, every so often, and delete what is no longer declared".
- **HelmRelease:** the same for a Helm chart with values.
- **Conditions** on each of these: ready or not, the revision last attempted, the revision last applied, and a message. The gap between attempted and applied is where failures show.
- **Alerts** to chat and other systems, and optional automation that writes new image versions back into Git.

## Speak to it

Reading only: `flux get all -A`; `flux get kustomizations`; `flux get helmreleases -A`; `flux get sources git`; `flux events`; `flux logs`. `flux diff kustomization <name> --path <folder>` previews a change.

## Hollow use

As Argo CD, and: definitions "suspended" during an incident and never resumed.

## Without it

As [Terraform](terraform.md).

## Probes

None. Not installed here.
