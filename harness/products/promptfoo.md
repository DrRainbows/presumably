# promptfoo

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. This is a fast-moving area and the assistant's knowledge of it is less reliable than usual.

## At a glance

- **Family:** 10, checking (checking assistants and models). Open source, with a company behind it.
- **Memory for:** test cases for prompts and for applications built on language models, and a table of which passed for each prompt and each model.
- **Engine:** running every test against every prompt and model, and checking each output against assertions, some of which are judged by another model.
- **Speak to it:** a YAML configuration file and a command line.
- **Unlike its family:** unit testing for prompts, aimed at application developers. A change to a prompt can be compared with the previous version on the same cases before it is merged.

## Made because

Released in 2023. People changed a prompt, tried it on two examples and shipped it. The software habit of a test suite that runs on every change had no equivalent for prompts.

## What it holds

A configuration naming prompts, providers (models) and tests. Each test has input values and assertions: the output equals or contains something, is valid JSON, satisfies a piece of code, or meets a rubric as judged by a model. It also generates adversarial tests for an application and reports which succeeded.

## The six things

Where an assertion is judged by a model, the basis of a pass includes the judging model and the rubric. Change either and the same output may fail.

## Probes

None. Not installed in this project, though Node.js is on this machine.
