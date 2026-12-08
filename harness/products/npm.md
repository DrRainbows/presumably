# npm

The registry and the command-line tool for JavaScript packages. Owned by GitHub.

## Status

Recalled on 2026-11-26; known well. The `npm` command line is installed on this machine (version 11.5.1), and the probes below confirm that the commands and options named here exist. The registry itself was not queried, and everything else is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** several million packages by name and version, each version an archive with a description of what it depends on.
- **Engine:** working out, from ranges of acceptable versions, one exact set of versions that satisfies everything a project depends on.
- **Speak to it:** the `npm` command line and plain web addresses that return JSON.
- **Unlike its family:** the largest registry anywhere, with the smallest packages and the deepest chains of dependency. A project of modest size depends on over a thousand packages written by strangers.

## Made because

Written in 2010 with Node.js, which shipped almost no standard library, so everything was a package. A culture of very small packages followed. That made the registry a single point on which most of the world's websites depend, and its history is a series of lessons in what that means.

## What it holds

- **Package:** a name, sometimes under a scope (`@org/name`). **Version:** three numbers under semantic versioning. A published version can never be replaced.
- **`package.json`:** the package's description, including dependencies as ranges (`^1.2.3` accepts any 1.x at or above 1.2.3) and scripts, some of which run on installation.
- **Tags:** movable names for versions. `latest` is the one installed by default.
- **`package-lock.json`** in a project: the exact version and checksum of every package actually resolved. This is the baseline.
- **Deprecation notices** on versions. Removal is restricted, since 2016, to very recent publications.
- **Provenance statements** tying a published version to the source commit and build that made it, where the publisher set that up.
- **Security advisories** against version ranges.

## The six things

A version range is a promise taken on trust: the author is assumed to keep the rule that only a change of the first number breaks users. Who published is an account. Basis exists only where provenance was attached.

## Speak to it

| To do this | Run |
|---|---|
| Versions of a package | `npm view <package> versions --json` |
| Facts about one version | `npm view <package>@<version> --json` |
| The whole resolved tree | `npm ls --all --json` |
| Known flaws in the tree | `npm audit --json` |
| What is behind | `npm outdated --json` |

`https://registry.npmjs.org/<package>` returns everything about a package, including the time each version was published.

Things an agent gets wrong: reading `package.json` to learn what is installed (read the lock file); running an install to look at a package, which executes its scripts.

## Hollow use

- No lock file, or a lock file not used by the build.
- Audit reports with hundreds of findings that nobody reads.
- Dependencies pinned once and never revisited.

## Without it

The store is simple. What stays is trust in strangers: who published this, and will they keep their promise about versions.

## Probes

```probes
npm view --help => View registry info
npm ls --help => --all
npm audit --help => --json
npm outdated --help => --json
```
