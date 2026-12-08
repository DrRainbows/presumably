# Trivy

From Aqua Security.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (security checking). Open source.
- **Memory for:** nothing between runs, beyond its downloaded database of known flaws. Each run reports the flaws, misconfigurations, secrets and licences found in what it was pointed at.
- **Engine:** listing every package inside a container image, a folder or a repository, and matching them against published flaws; checking infrastructure definitions against rules.
- **Speak to it:** the `trivy` command line, with output as a table, JSON or SARIF.
- **Unlike its family:** one small program that scans almost anything, with no server. It is built into registries and code hosting products. It also reads statements from suppliers that a given flaw does not affect their product.

## Made because

One developer wrote it in 2019 because the existing image scanners were slow and hard to install; a container security company adopted it and widened it. A scanner that is one command gets put into every pipeline.

## What it holds

- **Targets:** an image, a file system, a repository, a running cluster, or a list of components in a standard format.
- **A finding:** the package and installed version, the flaw's public identifier, its severity, and the version that fixes it, if one exists.
- **An ignore file:** flaw identifiers to leave out. In its YAML form each entry can carry a reason and an expiry date.
- **VEX statements:** a supplier's machine-readable declaration, per flaw, that a product is not affected, affected, fixed or under investigation, with a reason chosen from a fixed list such as "the vulnerable code is not in the execution path".

## Exits

The ignore entry with a reason and an expiry is the accepted difference with a clock. A VEX statement of "not affected" is the report being wrong for this product, said by the party who knows, in a form another company's tools can read. "Under investigation" is staying open, declared.

## Speak to it

`trivy image <image> --format json --severity HIGH,CRITICAL`. `trivy fs <folder>`. `trivy config <folder>` for infrastructure definitions. `--ignore-unfixed` leaves out flaws for which no fix exists yet.

## Patterns frozen in

VEX is a standard envelope for the four exits, passed between organizations.

## Hollow use

`--ignore-unfixed` and a severity filter set so the scan always passes; an ignore file with no reasons.

## Without it

The findings fit a plain record. What stays: the database of known flaws, and suppliers standing behind their statements.

## Probes

None. Not installed here.
