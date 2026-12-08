# GitLab issues

Part of [GitLab](gitlab.md), which describes the host and its interface.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** issues, tasks and epics beside the code, with boards, milestones and iterations.
- **Speak to it:** as GitLab: `GET /projects/<id>/issues`, and for history the state and label events of an issue.
- **Unlike its family:** states beyond open and closed are usually labels. Teams use "scoped" labels such as `workflow::in review`, of which an issue can hold only one per scope, as their workflow. An issue can also carry a health status: on track, needs attention, or at risk.

## The six things

Because the workflow lives in labels, the history of an issue's state is the history of its label changes, which the interface returns separately. The health status is a typed, self-reported statement of confidence, which few trackers have.

## Probes

None. Not exercised here.
