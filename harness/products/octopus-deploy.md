# Octopus Deploy

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** which release of each application is in which environment, how it got there, and who approved it.
- **Engine:** it runs the deployment steps on the target machines or cloud.
- **Speak to it:** a REST interface with a key in a header, and a command line tool.
- **Unlike its family:** it begins where a build service ends. Its main screen is a grid of applications against environments, each cell a version.

## What it holds

- **Releases:** each a frozen copy of the deployment steps, the package versions and the settings.
- **Environments,** and **lifecycles** that fix the order a release must pass through them.
- **Deployments:** one for each time a release went to an environment, with its log and any step where a person had to approve.
- **Runbooks:** operating procedures (restart this, fail over that) kept as steps that run and are logged like a deployment.

## Patterns frozen in

C5 (freeze it, then change it on purpose), C7 (a gate before each step you cannot undo), D1 (write down how, and record each time) for operating procedures.

## Probes

None. Not installed here.
