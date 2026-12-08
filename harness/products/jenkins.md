# Jenkins

Open source.

## Status

Recalled on 2026-11-26; known well. Not checked against a server. Every address below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** jobs and every numbered build of each: its result, its log, what it produced.
- **Engine:** a server that hands work to agent machines.
- **Speak to it:** add `/api/json` to almost any page address.
- **Unlike its family:** the oldest in wide use (2004, under an earlier name), free, and run on the owner's own servers. Nearly every function is one of some eighteen hundred plugins, so no two installations are alike and keeping one healthy is real work.

## What it holds

- **Jobs,** defined either in a `Jenkinsfile` in the repository or through the web page. A job set up through the web page has no history of its definition unless a plugin keeps one.
- **Builds,** numbered, each with a result: SUCCESS, UNSTABLE, FAILURE, NOT_BUILT or ABORTED.
- **Fingerprints:** checksums of files, so it can say which build made a file and which later builds used it.
- **Its own configuration** as XML files on the server's disk.
- **Credentials** for everything it deploys to.

## Speak to it

- `<server>/job/<name>/lastBuild/api/json`
- `<server>/job/<name>/<number>/consoleText`

Things an agent gets wrong: UNSTABLE is its own state. The build worked and tests failed. It is neither success nor failure, and teams differ on whether it blocks.

## Hollow use

Red jobs nobody opens. A build that works only on one old server, whose set-up nobody wrote down.

## Probes

None. Not installed here.
