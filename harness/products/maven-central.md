# Maven Central

The public registry for Java and related languages, run by Sonatype.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the service. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** libraries named by a group, an artifact and a version, each with its description file, checksums and signatures.
- **Engine:** none on the server.
- **Speak to it:** plain web addresses in a fixed layout, a search address, and the `mvn` build tool.
- **Unlike its family:** the strictest. A group name must be proven: to publish under `com.example` you must show you control `example.com`. And nothing published can ever be changed or removed.

## Made because

The Maven build tool (2002 onward) introduced the idea that a build states its dependencies and fetches them. The shared store it fetched from grew into the registry for the whole Java world. Its rules reflect what large companies building long-lived systems wanted: stable names with known owners, and no surprises.

## What it holds

- **Coordinates:** `group:artifact:version`, for example `org.apache.commons:commons-lang3:3.14.0`.
- **For each version:** the library file, a `.pom` file describing it and its dependencies, source and documentation archives, a signature file for each, and checksums.
- **`maven-metadata.xml`** per artifact, listing its versions.
- No snapshot versions. A snapshot is by definition a name whose content changes, and the registry accepts only names that cannot.

## The six things

Who published is firmer than in other registries: the group is tied to a domain someone proved they hold, and every file is signed. Basis is the description file, which must name the source repository and the licence.

## Speak to it

- Files: `https://repo1.maven.org/maven2/<group with slashes>/<artifact>/<version>/<artifact>-<version>.pom`.
- Search: `https://search.maven.org/solrsearch/select?q=g:<group>+AND+a:<artifact>&core=gav&wt=json`.
- In a project: `mvn dependency:tree` shows everything resolved.

## Patterns frozen in

G5 (nothing erased) without exception, and G3 (a name that does not change). The cost showed in 2021, when a serious flaw was found in a logging library: the flawed versions stay available for ever, and builds that name them keep fetching them.

## Without it

As [npm](npm.md). The proof of who owns a name is the part to keep.

## Probes

None. Not installed here.
