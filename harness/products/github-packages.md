# GitHub Packages

Part of [GitHub](github.md). Its container registry is at `ghcr.io`.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** packages and container images published from a GitHub repository, in the common formats.
- **Engine:** signed statements of where a package was built and from which commit.
- **Speak to it:** each format's own tools pointed at GitHub, and the `gh` command line for listing and verifying.
- **Unlike its family:** the package sits next to its source, under the same permissions, and can carry proof that it was built from that source by that workflow.

## Made because

GitHub added it in 2019 so that a project's code, its build and its built output could share one place and one set of permissions, and so teams would not need a separate registry.

## What it holds

A package belongs to a user or an organization and is usually linked to a repository. It has versions, each with files, and for images, tags and digests. An **attestation** is a signed statement, made during a build, that this file was produced by that workflow from that commit.

## Speak to it

`gh api /orgs/<org>/packages?package_type=container` lists packages; `/orgs/<org>/packages/<type>/<name>/versions` lists versions. `gh attestation verify <file> --repo <owner>/<repo>` checks an attestation.

## The six things

Basis is the gain: an attestation ties a built thing to its source and its build, signed, so "on what basis is this the release?" has an answer that can be checked by anyone.

## Without it

As [Artifactory](artifactory.md).

## Probes

None beyond those in the GitHub file.
