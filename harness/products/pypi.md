# PyPI

The Python Package Index, run by the Python Software Foundation.

## Status

Recalled on 2026-11-26; known well. Not checked against the service. The `pip` tool that reads it is installed in this project's Python environment, and the probe below covers only that. Every address is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** Python packages by name and version, as source archives and as files built for particular systems.
- **Engine:** none on the server. The installing tool works out which versions fit together.
- **Speak to it:** plain web addresses that return JSON, and `pip`.
- **Unlike its family:** names are flat and first come, first served, with no proof of who you are, so look-alike names are a standing hazard. A file, once uploaded, can never be replaced by another with the same name.

## Made because

Started in 2003 as a list of Python software and became the place the installer fetches from. It is run by a foundation on donated infrastructure, with a small staff, for the whole Python world including nearly all scientific and machine learning work.

## What it holds

- **Project > release (a version) > files.** A file is a source archive or a "wheel" whose name states the Python version and system it was built for.
- **Checksums** and upload time for every file.
- **Yanked** releases: hidden from tools choosing a version, still installable by anyone who names the exact version. Nothing is deleted in normal use.
- **Metadata:** dependencies with version conditions, licence, links to the source.
- **Statements of origin,** where a project publishes through its build system without a stored password, and signed attestations of that.

## Speak to it

- `https://pypi.org/pypi/<name>/json` returns the project's description, every release, and each file with its checksum, upload time and whether it was yanked.
- `https://pypi.org/pypi/<name>/<version>/json` for one release.
- `pip index versions <name>` lists versions. `pip download --no-deps <name>==<version>` fetches a file without installing it.
- To install only exact, checked files: a requirements file with hashes and `pip install --require-hashes`.

Things an agent gets wrong: installing a package to inspect it, which can run its code; trusting a name that differs by one character from a well-known one; reading a requirements file with ranges as a record of what is installed (`pip freeze` reports that).

## Hollow use

- Requirements with no versions at all.
- A pinned list years old.

## Without it

As [npm](npm.md).

## Probes

```probes
pip --version => pip
pip index --help => versions
pip download --help => --no-deps
pip install --help => --require-hashes
```
