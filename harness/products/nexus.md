# Nexus

Sonatype Nexus Repository.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** as [Artifactory](artifactory.md): a company's own builds and its cached copies of public packages, in many formats.
- **Engine:** with the vendor's policy product, blocking a known-bad public package at the moment a build asks for it.
- **Speak to it:** a REST interface.
- **Unlike its family:** from the company that runs Maven Central, the public registry for Java. It has a free edition that many small teams run for years.

## Made because

Sonatype was founded in 2008 by the author of the Maven build tool. Having made a build tool that downloads its dependencies, it sold the cache to put in front of the download, and later the service that says which downloads are safe.

## What it holds

- **Repositories:** hosted, proxy and group (the same three kinds as Artifactory under other names).
- **Components** (a package at a version) made of **assets** (files), each with checksums and the time it was last downloaded.
- **Cleanup policies** that delete what has not been used.
- **Tags and staging,** in the paid edition, for moving a set of components toward release.

It keeps less about the build that made a component than Artifactory does.

## Speak to it

Base `https://<host>/service/rest/v1/`. `repositories`; `components?repository=<name>`; `search?name=<name>&version=<version>`; `search/assets?sha1=<hash>`. Long answers continue with a `continuationToken`.

## Hollow use

As Artifactory.

## Without it

As Artifactory.

## Probes

None. Not installed here.
