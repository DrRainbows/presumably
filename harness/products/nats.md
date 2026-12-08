# NATS

Open source.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a server.

## At a glance

- **Family:** 18, integration and data (message pipes).
- **Memory for:** by default nothing: messages pass to whoever is listening and are gone. An added layer keeps streams, and small stores of keys and of files.
- **Engine:** one small, fast server program.
- **Speak to it:** a command line tool and libraries. Leads: `nats sub ">"`, `nats stream ls`.
- **Unlike its family:** very light, and made for many small programs and devices talking to each other. A request and its reply are part of the protocol: a message can say where the answer should be sent.

## Things an agent gets wrong

In 2025 its main sponsor tried to take the project back from the foundation that holds it and change its licence, and gave way after a public dispute. It remains open. It is one more case of the question of who controls a tool many depend on.

## Probes

None. Not installed here.
