# CircleCI

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** as [GitHub Actions](github-actions.md): pipeline definitions, runs, logs and what was built.
- **Speak to it:** a REST interface and a command line tool.
- **Unlike its family:** a hosted service since 2011 that is separate from where the code is kept. Its definition is `.circleci/config.yml`. Shared pieces of configuration can be published and reused. A job of type approval waits for a person.

## Things an agent gets wrong

Forgetting what such a service holds. Early in 2023 it told every customer to replace every secret stored with it, after an intrusion. A build service has the keys to everything it deploys to.

## Probes

None. It is a hosted service.
