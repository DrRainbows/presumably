# Power Automate

From Microsoft. Called Flow until 2019.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an environment.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** flows: a trigger and a chain of actions across other tools; the recent runs of each; and approvals.
- **Engine:** it runs the flows. A desktop version records and replays a person's clicks in programs that have no interface for programs.
- **Speak to it:** mostly through its designer. Flows kept in a solution are rows in Dataverse and can be listed there. Administrators have command-line tools.
- **Unlike its family:** its approval is the commonest explicit decision record in offices that run on Microsoft's tools. A request goes to named approvers, each answers approve or reject with a comment, and the outcome is stored.

## Made because

Released in 2016 so that anyone could join the tools they use: when a form is submitted, add a row, ask a manager, post a message. It comes with Microsoft 365, and millions of small automations now carry real work.

## What it holds

- **Flow:** a trigger (an event, a schedule, a button) and actions, as a definition.
- **Run history:** each run's inputs and outputs step by step, kept for about four weeks and then gone.
- **Approvals:** who was asked, who answered what, when, with comments.
- **Owners** of each flow, and the connections it runs under.

## The six things

An approval has a requester, approvers, an outcome and times. A run is a full record of what the automation did, for as long as it is kept.

## Things to know

A flow runs with its maker's connections. When that person leaves and their account is disabled, the flow stops. This is "a person carries it between the tools" (pattern F11) made literal: the person built a machine to do the carrying, and the machine depended on them.

## Hollow use

Approvals approved from a phone notification in two seconds. Flows nobody remembers, still sending mail.

## Without it

A plain record can hold approvals. Something must still do the carrying between tools, and an assistant can.

## Probes

None. Not exercised here.
