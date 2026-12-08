# Artifactory

From JFrog.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** every built thing a company makes or depends on: libraries, installers, container images, each stored once under its checksum, with a record of the build that produced it.
- **Engine:** a query language over everything stored; copying of public packages on first use, so builds do not depend on the outside world; promotion of a build from one repository to the next.
- **Speak to it:** a REST interface and the `jf` command line.
- **Unlike its family:** one store for every packaging format, inside the company. Where a built thing sits says how far it has been approved: the same file moves from a development repository to a release repository as it passes each gate.

## Made because

Founded in Israel in 2008, first for Java builds. A build pulls hundreds of packages from public registries. Companies needed those cached and controlled, needed somewhere to keep their own builds, and needed to answer "what exactly went into the thing we shipped". Source control answered that for source and nothing answered it for binaries.

## What it holds

- **Repositories** of three kinds: local (the company's own builds), remote (a cache of a public registry), and virtual (several presented as one).
- **Artifacts** at paths, each with checksums, who deployed it and when, download counts, and **properties** (named values anyone can attach).
- **Build info:** for a numbered build of a named job, the modules produced, their artifacts, the dependencies used, and the environment. Published by the build system.
- **Promotion** records, and signed **release bundles** that group artifacts for distribution.
- With the vendor's scanner, **vulnerability and licence findings** per artifact, and policies that can block a download.

## The six things

For a built thing it keeps what is usually lost: basis (the build info says what it was made from) and what it answers (properties and build links can name the source commit). Authority is who may deploy to or promote into each repository.

## Speak to it

| To do this | Call |
|---|---|
| Repositories | `GET /artifactory/api/repositories` |
| Facts about one file | `GET /artifactory/api/storage/<repository>/<path>` |
| Find by checksum | `GET /artifactory/api/search/checksum?sha256=<hash>` |
| Query | `POST /artifactory/api/search/aql` with text such as `items.find({"repo":"libs-release","name":{"$match":"*.jar"}})` |
| Builds | `GET /artifactory/api/build`, then `/api/build/<name>/<number>` |

## Hollow use

- Builds that publish artifacts and no build info, so nothing says where a file came from.
- Everything deployed straight to the release repository.
- Scanner policies set to warn, with thousands of standing warnings.
- Remote caches never cleaned, holding versions known to be bad.

## Without it

A store addressed by checksum is simple. What stays is the record of what each build was made from, and someone deciding what is fit to release.

## Probes

None. Not installed here. The first read on a real one: `GET /artifactory/api/system/ping`.
