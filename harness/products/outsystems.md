# OutSystems

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** applications as visual models (data, logic, screens, processes), and their deployments across environments.
- **Engine:** it generates and runs real applications from the models, and checks what a change would break before publishing it.
- **Speak to it:** each application exposes what its builders chose. A separate interface covers applications, environments and deployments.
- **Unlike its family:** the heavy end of low-code, from Lisbon since 2001, used by banks, insurers and governments for substantial systems. Publishing a module shows every other module that depends on it and would break.

## Things an agent gets wrong

Querying its database directly and finding table names with generated prefixes. Go through the application's own interfaces.

## Patterns frozen in

Where-used, for the parts of an application, checked at the gate before a change is released (pattern C7).

## Probes

None. Not exercised here.
