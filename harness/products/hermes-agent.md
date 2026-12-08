# Hermes Agent

Open source, from Nous Research.

## Status

Checked in part on 2026-11-26: version 0.23.3 (dated 2026.9.24) is installed on this machine, and its version line and help were read (seen here). It was not started and no session was run. What is said of its design beyond the help text is recalled and is a lead.

## At a glance

- **Family:** 17, personal (assistants a person runs themselves).
- **Memory for:** sessions that can be resumed, the person's choice of model and provider, skills, and connections to messaging services.
- **Engine:** a language model with tools, from any of several providers, with fallbacks when one fails (seen here).
- **Speak to it:** `hermes chat` for a conversation; `hermes -z "<prompt>"` for one prompt; `hermes send` to post a message to a connected service (seen here in the help).
- **Unlike its family:** it is not tied to one maker's model. It is built to keep running for its owner: reachable through messaging services, and (recalled) keeping memory and writing skills for itself as it works.

## What the help shows (seen here)

Commands to choose a model, to set several models working together, to manage fallback providers, to draw secrets from a password manager, to run a firewall that injects credentials into outgoing requests, to manage git worktrees it has made, to set up messaging gateways, and to migrate from another assistant. Options to resume or continue a session, to load named skills, to work in a separate worktree, to keep checkpoints, to ignore rule files, and to run in a safe mode or with approvals switched off.

## Things an agent gets wrong

- **Starting it** spends the owner's credit with whichever provider is configured. Ask first.
- **`hermes send`** posts to other people. It is an outward act.
- **The option that switches approvals off** removes the gate. Do not use it unasked.

## The six things

As with every assistant here, what it does is done with its owner's access and in its owner's name.

## Probes

```probes
hermes --version => Hermes Agent
```
