# 1Password

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account; its command line is not installed here.

## At a glance

- **Family:** 14, people and access (identity and access), and 17, personal.
- **Memory for:** a person's or a team's passwords, keys and other secrets, in vaults shared with chosen people, with the history of each item.
- **Speak to it:** applications on every device, a browser extension, and a command line (`op`).
- **Unlike its family:** the vendor cannot read what it stores. The key to a vault is derived from things only the user holds.

## Speak to it

`op run -- <command>` starts a program with the secrets it needs placed in its environment, so they are never written to a file or typed. `op read` prints one secret; do not.

## Things an agent gets wrong

Asking a person to paste a password into a conversation. Ask them to put it where the program will read it.

## Probes

None. Not installed here.
