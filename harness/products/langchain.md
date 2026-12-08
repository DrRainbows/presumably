# LangChain

Open source, with the companion library LangGraph and the hosted service LangSmith.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the software.

## At a glance

- **Family:** 18, integration and data (stores for an assistant's memory and lookup), and 17, personal.
- **Memory for:** in the libraries, nothing of their own. In LangGraph, the saved state of each running agent. In LangSmith, a record of every run.
- **Engine:** building blocks for programs around language models: calls to models of any vendor, tools, retrieval, and agents as graphs of steps.
- **Unlike its family:** the most used framework of its kind since late 2022. Its parts changed often in the first years.

## What it holds

- **LangGraph:** a checkpoint of an agent's state after every step, per conversation. A run can stop at a marked step and wait for a person, then continue. An earlier state can be reopened and the run taken a different way.
- **LangSmith:** each run as a tree of steps, with what went into and came out of each model call and each tool call, and the time and cost.

## The six things

The trace is the record of what an assistant did: every act, in order, with its inputs. The stop before a marked step is a gate at which a person decides.

## Things an agent gets wrong

Traces hold everything that passed through the model, including personal data and secrets, and by default they are sent to a hosted service.

## Patterns frozen in

C7 (a gate before each step you cannot undo), G5 (nothing erased) for an agent's steps, F12 (a person is the author) where the gate is used.

## Probes

None. Not installed here.
