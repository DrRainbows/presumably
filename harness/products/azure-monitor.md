# Azure Monitor

From Microsoft.

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account; the provider's command line is not installed here.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** as [CloudWatch](cloudwatch.md), for Microsoft's cloud: metrics, logs gathered into workspaces, traces of applications, and alerts.
- **Speak to it:** a query language of its own for logs, and the provider's command line. A lead: `AppRequests | where ResultCode >= 500 | summarize count() by bin(TimeGenerated, 5m)`.

## Probes

None. It is a hosted service.
