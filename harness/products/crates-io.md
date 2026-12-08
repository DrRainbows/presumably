# crates.io

The registry for Rust packages, called crates.

## Status

Recalled on 2026-11-26; known in outline. The `cargo` tool is installed on this machine (version 1.97.1), and the probes below confirm that the `cargo` commands named here exist. The registry was not queried, `cargo audit` and `cargo vet` are separate installs that were not checked, and everything else is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (built packages).
- **Memory for:** crates by name and version, as source.
- **Engine:** none on the server. The `cargo` tool resolves versions and writes a lock file.
- **Speak to it:** `cargo`, an index with one line of JSON per version, and a web interface.
- **Unlike its family:** a published version can never be changed or deleted, only yanked. And its community has built tools that record who reviewed which version of which third-party crate, so that trust in a stranger's code is written down.

## Made because

Rust shipped its package tool and registry with the language in 2014, having seen what the older ecosystems went through, and wrote the rules in from the start: semantic versions, a lock file by default, no deletion.

## What it holds

- **Crate > versions.** Each version has a checksum, its dependencies with version conditions, optional features, and a yanked flag.
- **Yanked:** new projects will not pick the version; projects that already locked it keep working.
- **Owners** of a crate: users or teams.
- **`Cargo.lock`** in a project: the exact versions and checksums resolved.
- Beside the registry, an **advisory database** of known flaws, and tools that keep **audit records.**

## Speak to it

- `cargo tree` shows what a project resolved. `cargo search <text>` searches. `cargo audit` compares the lock file with the advisory database.
- `https://crates.io/api/v1/crates/<name>` and `/versions` return JSON. The service asks every client to identify itself in the request's user-agent line; use a generic client name.
- `cargo vet` checks that every dependency has been audited by someone the project trusts, and records new audits in a file kept with the project.

## The six things

`cargo vet` adds what registries lack: for a third-party version, who looked at it, against what standard, and when. Those audit files can be shared between organizations.

## Patterns frozen in

G5 (nothing erased). E12 (a second pair of eyes), extended to code written by strangers, with the reviewer's name kept.

## Without it

As [npm](npm.md). The audit record is the part to keep.

## Probes

```probes
cargo --version => cargo 1.
cargo tree --help => --invert
cargo search --help => --limit
```
