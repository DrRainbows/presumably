# Camunda

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Docker is installed on this machine, so it could be run here. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (workflow).
- **Memory for:** process diagrams in the standard notation BPMN, every running and finished instance of each, the tasks waiting on people, and the incidents where a step failed.
- **Engine:** it executes the diagram. The drawing is the program.
- **Speak to it:** the diagram files, which are XML; and a REST interface for instances, tasks and incidents.
- **Unlike its family:** it runs an open standard. A process drawn in BPMN can be read by other tools and by people who have never seen this product. Decision tables in a sister standard sit beside it.

## Made because

A Berlin consultancy that taught process modelling built an engine in 2013 so that the diagrams its clients drew would run. Developers took it up to coordinate services and people across systems: an order, a payment, an account opening.

## What it holds

- **Process definition:** a BPMN file. Tasks for people, tasks for services, gateways that branch and join, events, and timers attached to a task's edge.
- **Process instance:** a key, its variables, and the history of each step.
- **User task:** waiting in a group's list until a person **claims** it.
- **Incident:** raised when a step has failed and retries are exhausted. It stays on the instance, visible, until someone fixes the cause and retries.
- **Decision tables** and their evaluations.
- **Two generations** of the product with different interfaces. Ask which.

## The six things

A claimed task records who took it. A timer drawn on a task is a clock that anyone reading the diagram can see. An incident is a mismatch at the level of one step, kept open with its error until resolved.

## Speak to it

Read the `.bpmn` file to learn the process. On the newer generation, search calls under `/v2/` for process instances, user tasks and incidents. On the older, `/engine-rest/`.

## Patterns frozen in

D1 (write down how, and record each time), in a notation that is a public standard.

## Hollow use

A diagram of the "happy path" with every exception handled by someone outside the tool.

## Without it

The diagram and the instance history are records. Something must still run the steps.

## Probes

None. Not installed here. It runs in containers and installs without an account.
