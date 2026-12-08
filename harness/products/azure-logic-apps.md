# Azure Logic Apps

From Microsoft.

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 18, integration and data (between business systems).
- **Memory for:** workflows of a trigger and actions across more than a thousand connected services, and for each run, the inputs and outputs of every step.
- **Speak to it:** a workflow is a JSON document. The cloud provider's command line and interfaces list workflows and runs.
- **Unlike its family:** it is the same engine as [Power Automate](power-automate.md), offered to developers inside Microsoft's cloud and billed by the action.

## Things an agent gets wrong

The run history keeps the data that passed through each step. It can hold personal data and secrets, and anyone who may read the history may read them.

## Probes

None. It is a hosted service.
