# Agent2Agent

"A2A". An open standard begun by Google in April 2025 and given to a foundation that June.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the specification, which is young and changing.

## At a glance

- **Family:** 18, integration and data (protocols between assistants and tools).
- **Memory for:** nothing. It is the agreed form in which one agent offers its services to another, and in which a piece of work passes between them.
- **Engine:** none. Messages over HTTP, with a stream of updates for long work.
- **Unlike its family:** the [Model Context Protocol](model-context-protocol.md) joins an assistant to a tool. This joins an assistant to another assistant, whose insides stay private: neither sees the other's memory or tools.

## What it fixes

- **An agent card:** a document at a known address that says what an agent is called, what it can do, where to reach it and how to sign in.
- **A task:** the unit of work, with an identifier and a state.
- **Messages and artifacts:** what is said along the way, and the results.

## The six things

The states of a task come close to the loop of this theory:

- **submitted:** the ask has been made.
- **working:** it has been taken up. No separate promise is recorded.
- **input-required:** it is the asker's move.
- **completed:** the agent reports it is done.
- **rejected:** the ask is refused.
- **failed** and **canceled.**

Two things are absent. There is no state for the asker accepting the result: "completed" is the doer's claim. And nothing carries the basis of a result.

## Things an agent gets wrong

An agent card is the agent's description of itself. Who is really behind it has to be established by other means.

## Patterns frozen in

E1 (the loop), B7 (a contract is a loop between strangers), G14 (fix the envelope, leave the content).

## Probes

None. It is a specification.
