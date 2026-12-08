# Terraform

From HashiCorp, part of IBM since 2025.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text).
- **Memory for:** what a set of cloud resources should be, written as text; and a state file recording what was last created and under which real identifiers.
- **Engine:** it compares the text, the state and the real resources, and computes the exact actions needed to make the real ones match the text. Then, on approval, it carries them out.
- **Speak to it:** the `terraform` command line. Several commands only read.
- **Unlike its family:** a complete loop in one tool. The text is the "should be", the provider's answer is the "is", the plan is the difference shown before anything is done, and a person approves it.

## Made because

Released in 2014. Once servers, networks and databases could be created by calls to a cloud provider, the set-up of a whole system was thousands of settings made by hand in a web console, which nobody could review or repeat. Writing it as text put it under version control and review like code. A change of licence in 2023 led part of its community to continue the open version as [OpenTofu](opentofu.md).

## What it holds

- **Configuration:** `.tf` files declaring resources (`resource "aws_instance" "web" { ... }`), read-only lookups, variables, outputs and reusable modules.
- **Providers:** plug-ins for each service that can be managed. There are thousands, well beyond cloud infrastructure.
- **State:** a file mapping each declared resource to the real thing's identifier and last known settings. Kept in shared storage with a lock. It often contains secrets in plain text.
- **Plan:** the list of creations, changes, replacements and deletions the next apply would make.
- **In the hosted and enterprise products, a run:** a plan, policy checks, an approval and an apply, kept as history.

## The six things

The configuration under version control gives who, when and review. The plan is the basis of each change, exact and machine-made. Who approved an apply is recorded only in the hosted products or the pipeline around it.

## Exits

All four are commands or settings:

| Exit | In Terraform |
|---|---|
| The thing gets fixed | `apply`: change the real resource to match the text |
| The ask gets changed | edit the text to match what exists, or `import` the existing thing |
| The difference is accepted | `ignore_changes` on an attribute: a standing waiver, written in the text |
| The report was wrong | refresh the state, or remove a stale entry from it |

## Speak to it

Reading only:

| To do this | Run |
|---|---|
| Version and providers | `terraform version`, `terraform providers` |
| Check the text | `terraform validate` |
| What is in the state | `terraform state list`, `terraform state show <address>` |
| The state as JSON | `terraform show -json` |
| Declared outputs | `terraform output -json` |

`terraform plan` changes nothing real, but it contacts the provider, takes the state lock and may update the state's record of reality. Ask before running it against production.

Things an agent gets wrong: printing state that holds secrets; running `apply` to "see what happens"; treating the text as the truth when the state or the real resources have drifted.

## Hollow use

- Changes made by hand in the provider's console and never brought back into the text, so every plan shows the same unexpected differences.
- `ignore_changes` on everything that ever caused trouble.
- Plans approved unread, or apply set to approve itself.
- State files edited by hand.

## Without it

The text is a plain record already. Computing the difference needs each provider's knowledge of its own service. What stays is a person approving what will be changed.

## Probes

None. Not installed here. The first probe would be `terraform version`.
