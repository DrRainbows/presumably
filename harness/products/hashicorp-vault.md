# HashiCorp Vault

Owned by IBM since 2025.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server; it is not installed here. Every command below is a lead.

## At a glance

- **Family:** 14, people and access (identity and access).
- **Memory for:** secrets: passwords, keys and certificates, with versions; the policies that say which identity may read which; and a log of every request.
- **Engine:** it stores secrets encrypted, and it can make them on demand: a database password created for one requester, valid for an hour, and withdrawn when the hour ends.
- **Speak to it:** a command line and an HTTP interface.
- **Unlike its family:** made for programs more than for people. A program proves what it is and receives exactly the secrets its policy allows.

## Speak to it

- `vault status` says whether it is open.
- `vault token lookup` says as whom the caller is acting, under which policies, for how much longer.
- `vault secrets list` and `vault policy read <name>` describe what is there.
- `vault kv get <path>` reads a secret. Do not print one.

## Two things worth noting

- **A secret with a lease.** A credential that exists only for the length of a need cannot be left behind.
- **Opening it takes several people.** The master key is split into parts held by different people, and a set number of them must each give theirs before it will start. Authority is divided by arithmetic.

## Things an agent gets wrong

Its maker changed its licence in 2023, and a fork is now kept by a foundation under another name. Ask which is installed.

## Patterns frozen in

A8 (a wall around what may be known), E12 (a second pair of eyes) for the opening, G5 (nothing erased) in the request log.

## Probes

None. Not installed here.
