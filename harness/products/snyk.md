# Snyk

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (static analysis and security checking).
- **Memory for:** the known vulnerabilities in everything a project depends on, plus findings in its own code, its container images and its infrastructure definitions.
- **Engine:** matching a project's exact dependencies against a database of known flaws, and proposing the smallest upgrade that removes each.
- **Speak to it:** the `snyk` command line and a web interface for programs.
- **Unlike its family:** aimed at developers, not a security department. Its ignore file gives each accepted finding a reason and an expiry date.

## Made because

Founded in 2015. Most of a modern program is other people's packages, and a flaw disclosed in one of them makes every program that uses it vulnerable overnight, with no change to its own code. Security teams could not chase every project, so the check had to live where developers already worked and come with the fix.

## What it holds

- **Projects:** a snapshot of one manifest or image, with its resolved dependency tree.
- **Issues:** a vulnerability or licence problem in a package at a version, with a severity, the path by which the project depends on it, and whether an upgrade fixes it.
- **Monitoring:** the snapshot is rechecked as new flaws are published. The report changes although the code did not.
- **`.snyk` policy file** in the repository: ignore entries with a reason and an expiry date, and patches.

## Exits

An ignore entry is the accepted difference, with its reason and an end date written beside it:

    ignore:
      SNYK-JS-EXAMPLE-12345:
        - '*':
            reason: not reachable from our code
            expires: 2027-03-31T00:00:00.000Z

When the date passes, the finding returns. That is a put-off with a clock, kept in version control where a reviewer sees it.

## Speak to it

`snyk test --json` checks dependencies now. `snyk monitor` sends a snapshot for continuous checking. `snyk code test --sarif` analyses the project's own code. `snyk container test <image>` checks an image.

## Hollow use

- Expiry dates pushed forward each time they come due.
- Automatic upgrade requests left open by the hundred.

## Without it

Findings and ignores fit a plain record. What stays is the database of known flaws, which someone has to keep.

## Probes

None. Not installed here.
