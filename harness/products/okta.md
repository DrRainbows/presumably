# Okta

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. The addresses below are leads.

## At a glance

- **Family:** 14, people and access (identity and access).
- **Memory for:** an organization's users and groups, the applications each may sign in to, the factors each has enrolled, and a log of every event.
- **Engine:** one sign-in for thousands of ready-connected applications; a second factor; and creation and removal of accounts in those applications by rule.
- **Speak to it:** a REST interface. Leads: `/api/v1/users`, `/api/v1/logs`.
- **Unlike its family:** independent of any cloud or office suite, since 2009. Companies choose it so that their identity provider is not also the vendor of everything else.

## What it holds

Accounts can be driven from the personnel system: a new employee there becomes a user here and an account in each application their role calls for, and a departure removes them.

Its log records each event with who did it, to what, from where, and the outcome.

## Things an agent gets wrong

Forgetting what sits here. Attackers reached its customer support system in 2023 and took files containing customers' session tokens. The provider of identity is a single point for everyone who relies on it.

## Probes

None. It is a hosted service.
