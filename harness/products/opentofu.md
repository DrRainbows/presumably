# OpenTofu

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text). Open source.
- **Memory for:** as [Terraform](terraform.md), from which it was copied in 2023.
- **Engine:** the same.
- **Speak to it:** the `tofu` command line, which takes the same commands and reads the same files.
- **Unlike its family:** it exists because of a licence. It is held by a foundation, and it has since added things Terraform's open version did not have, such as encrypting the state file on the user's side.

## Made because

In August 2023 HashiCorp moved Terraform from an open-source licence to one that restricts competitors. Companies that had built services on Terraform, and users who wanted the tool that holds the definition of their systems to stay open, copied the last open version and placed it under the Linux Foundation.

## What it holds

As Terraform. Configurations and state written for the version at the split work in both. Each has since added features the other lacks, so check which one a project uses before assuming a feature exists: look for `tofu` or `terraform` in its build scripts and for a required-version line in the configuration.

## Patterns frozen in

As Terraform. The split itself is pattern A2 (who pays decides what binds) from the user's side, as with [Forgejo](forgejo.md).

## Without it

As Terraform.

## Probes

None. Not installed here. The first probe would be `tofu version`.
