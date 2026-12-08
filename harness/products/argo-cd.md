# Argo CD

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text). Open source.
- **Memory for:** which Git repository and path defines each application on which Kubernetes cluster, whether the cluster matches it, and whether the application is working.
- **Engine:** a controller that continuously compares what Git says with what runs, shows the difference, and applies Git's version on request or automatically.
- **Speak to it:** the `argocd` command line, the cluster's own tools, and a REST interface.
- **Unlike its family:** it keeps two statuses apart. Sync says whether what runs matches what was declared. Health says whether what runs is working. An application can be perfectly in sync and broken.

## Made because

It came out of the software company Intuit in 2018. Deploying by having a pipeline push changes into a cluster left no standing statement of what the cluster should be, and no alarm when someone changed it by hand. Making Git the statement, and running a controller that watches for any difference, gave both. The approach is called GitOps.

## What it holds

- **Application:** a source (repository, path, revision, or a chart), a destination (cluster and namespace) and a sync policy.
- **Sync status:** Synced or OutOfSync, with the exact difference.
- **Health status:** Healthy, Progressing, Degraded, Missing or Suspended.
- **History:** each sync, with the Git revision applied and when.
- **Project:** a rule about which repositories may be deployed to which clusters and namespaces, by whom.
- **Sync policy options:** automatic or manual; whether to delete what Git no longer declares; whether to undo changes made by hand ("self heal").

## The six things

Git gives who, when and review for the declaration. The project gives authority. The controller gives a continuous report of the real state. What is not held: who pressed sync when it is manual, except in its own event log.

## Exits

OutOfSync can end by syncing (the thing is fixed), by changing Git to match (the ask is changed), or by telling it to ignore a field (the difference is accepted). Left alone it is a standing mismatch on a screen.

## Speak to it

Reading only: `argocd app list -o json`; `argocd app get <name> -o json`; `argocd app diff <name>`; `argocd app history <name>`. Or from the cluster: `kubectl get applications -n argocd -o yaml`.

## Patterns frozen in

E1 (the loop) run by a machine. C4 (the plan to check is not the check), in the split between sync and health: matching the ask is one thing, working is another.

## Hollow use

- Applications OutOfSync for months.
- Self heal off and automatic sync off, so the tool is a dashboard.
- A long list of ignored fields.

## Without it

As [Terraform](terraform.md).

## Probes

None. Not installed here.
