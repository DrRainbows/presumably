# Harbor

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages). Open source.
- **Memory for:** container images and related artifacts on a company's own servers, grouped in projects with members and roles.
- **Engine:** scanning each image for known vulnerabilities; rules that make chosen tags unchangeable; rules for what to keep and what to delete; copying between registries.
- **Speak to it:** the standard registry interface, and a REST interface for projects, scans and rules.
- **Unlike its family:** it adds to a plain registry the controls a company wants: who may push where, proof of scanning, and tags that cannot be moved once set.

## Made because

Engineers at VMware in China started it in 2014 and gave it to the foundation that looks after Kubernetes. Companies running containers on their own hardware needed a registry that was not someone else's public service and that could refuse to serve an image with serious known flaws.

## What it holds

- **Project > repository > artifact** (by digest) **> tags.**
- **Scan results** per artifact: a list of vulnerabilities by severity, with the time of the scan.
- **Signatures** on artifacts.
- **Tag immutability rules** and **retention rules** per project.
- **Robot accounts** for build systems, and an **audit log** of pushes, pulls and deletions.

## Speak to it

Base `https://<host>/api/v2.0/`. `projects`; `projects/<name>/repositories`; `projects/<name>/repositories/<repository>/artifacts?with_scan_overview=true`. The installation documents its own interface.

## Patterns frozen in

C5 (freeze it, then change it on purpose), as a rule that a release tag cannot be moved. C7 (a gate), as a rule that an image above a severity cannot be pulled.

## Hollow use

- The gate set to block nothing, or with a long list of exempted vulnerabilities and no reasons.
- Scans run once, at push, and never again as new flaws become known.

## Without it

As [Docker Hub](docker-hub.md), plus someone deciding what may run.

## Probes

None. Not installed here.
