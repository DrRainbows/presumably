# AWS IAM

Identity and Access Management in Amazon's cloud.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account; the cloud's command line is not installed here. Every command below is a lead.

## At a glance

- **Family:** 14, people and access (identity and access).
- **Memory for:** who and what may do which action on which resource in an Amazon cloud account: users, roles, and policies written as documents.
- **Engine:** every request to the cloud is checked against the policies. What is not allowed is refused, and an explicit refusal beats any permission.
- **Speak to it:** the cloud's command line and interfaces.
- **Unlike its family:** authority is usually borrowed for a short time. A person or a program takes on a role and receives credentials that last minutes or hours.

## Speak to it

- `aws sts get-caller-identity` answers: as whom am I acting? Run it before anything else.
- `aws iam simulate-principal-policy` answers: would this identity be allowed to do this? It asks, and does nothing.
- `aws iam list-roles` and `aws iam get-policy-version` read what is defined.

## The six things

The cloud's activity log records every request with the identity that made it. When a role was taken on, the log shows who took it, so a chain of "acting as" can be followed back to a person.

## With this theory

Two things worth copying: a way to ask "may I?" before acting, and a record that keeps both the borrowed authority and the one who borrowed it.

## Things an agent gets wrong

Reading a policy as the whole answer. Several layers of policy apply together, and the narrowest wins.

## Patterns frozen in

A8 (a wall around what may be known), C9 (try it early where it is cheap) as the simulation, G4 (who said it, when, on what basis).

## Probes

None. It is a hosted service.
