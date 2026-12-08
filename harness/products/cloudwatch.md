# CloudWatch

Amazon CloudWatch.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account; the provider's command line is not installed here.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** metrics and logs from everything a customer runs in Amazon's cloud, and the alarms over them.
- **Speak to it:** the cloud provider's command line and interfaces. Leads: `aws cloudwatch describe-alarms`, `aws logs filter-log-events`.
- **Unlike its family:** it is there without being installed. Every service of that cloud writes into it by default.

## What it holds

Metrics in namespaces. Logs in groups and streams, with a retention that the customer sets or forgets to set. Alarms in three states: OK, alarm, and insufficient data.

## Things an agent gets wrong

- **Asking for fine detail from long ago.** Metrics are thinned with age: minute by minute for about two weeks, then five-minute, then hourly figures.
- **Reading "insufficient data" as OK.** It is the tool saying it does not know.
- **Forgetting cost.** Storing and querying logs are billed.

## Probes

None. It is a hosted service.
