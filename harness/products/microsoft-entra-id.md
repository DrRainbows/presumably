# Microsoft Entra ID

Called Azure Active Directory until 2023.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a tenant. Every address below is a lead.

## At a glance

- **Family:** 14, people and access (identity and access).
- **Memory for:** an organization's identities in Microsoft's cloud: users, groups, devices, and the applications and programs that sign in; what each may reach; the rules for signing in; and a log of every sign-in and every change.
- **Engine:** proving who is signing in, deciding by rule whether to allow it, and issuing a signed token to the application.
- **Speak to it:** Microsoft's Graph interface, a command line, and PowerShell.
- **Unlike its family:** it comes with Microsoft's office products, so most large organizations have one whether they chose it or not.

## What it holds

- **Users, groups and devices.**
- **Applications and service identities:** what each program is allowed to do, as granted by an administrator or by a user's consent.
- **Rules for access:** if this user, this application, this place or this state of device, then require a second factor, or refuse.
- **Roles that are switched on only when needed:** a person asks to use an administrator's role, gives a reason, may need an approver, and holds it for hours.
- **Access packages and reviews:** bundles of access with an approver and an expiry, and periodic reviews of who holds what.
- **Logs** of sign-ins and of changes.

## Speak to it

- `https://graph.microsoft.com/v1.0/me` answers the first question: as whom am I signed in.
- `/users`, `/groups` and `/auditLogs/signIns` read the rest, for those allowed.

## The six things

Access to a powerful role is an ask with a reason and a time limit, recorded. That is rare: most access is a standing permission with no stated reason.

## With this theory

In 2025 the vendor announced identities for AI agents, separate from the identity of the person who runs them. If an agent has its own identity, the log can say that the agent acted, and for whom.

## Things an agent gets wrong

A consent screen that asks a user to let an application read their mail or files is a grant of authority. Do not walk a person through one without saying what it grants.

## Patterns frozen in

A8 (a wall around what may be known), C7 (a gate before each step you cannot undo), D7 (accepting a difference spends margin) as time-limited elevation.

## Probes

None. It is a hosted service.
