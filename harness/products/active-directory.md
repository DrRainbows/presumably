# Active Directory

From Microsoft. The directory that runs on an organization's own servers.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a domain.

## At a glance

- **Family:** 14, people and access (identity and access).
- **Memory for:** the users, computers and groups of an organization's own network, and the settings pushed to its computers.
- **Engine:** it proves identity to every Windows computer and server in the network and hands out tickets that say who the user is and what groups they belong to.
- **Speak to it:** directory queries, PowerShell (`Get-ADUser`, `Get-ADGroupMember`), and on any computer `whoami /groups` for the current session.
- **Unlike its family:** since 2000 the root of trust inside most large organizations. Whoever controls it controls everything joined to it.

## What it holds

Every account and group has an identifier that never changes, behind a name that can. Groups can contain groups. Settings for computers and users are applied by where an object sits in a tree of organizational units.

## Things an agent gets wrong

- **Counting only direct members.** Membership through nested groups counts the same.
- **Trusting names.** Read what the group is actually granted, on the resource.
- **Overlooking accounts for programs.** They often have wide rights, passwords that never change, and no owner.

## Same thing elsewhere

Most organizations copy it into [Microsoft Entra ID](microsoft-entra-id.md) continuously, so the cloud and the office network share accounts.

## Patterns frozen in

G3 (a name that does not change), B6 (authority runs down, work runs across).

## Probes

None. No domain was looked for here.
