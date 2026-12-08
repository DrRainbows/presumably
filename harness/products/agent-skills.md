# Agent skills

An open format begun by Anthropic in October 2025 and since taken up by other makers of assistants.

## Status

Checked in part on 2026-11-26. The assistant that wrote this file runs with skills, and how they reach it was observed. Lines marked (seen here) come from that. The published specification was not read on this date. The rest is recalled and known well.

## At a glance

- **Family:** 18, integration and data (protocols between assistants and tools), and 17, personal.
- **Memory for:** how to do a kind of task. A skill is a folder with a file named `SKILL.md` (a name, a one-line description, then instructions) and, beside it, whatever scripts, templates and reference files the instructions call on.
- **Engine:** none. The assistant's host program shows the assistant every skill's name and description, and brings in a skill's instructions only when the task fits or the person names the skill (seen here).
- **Unlike its family:** it packages know-how, where the [Model Context Protocol](model-context-protocol.md) connects tools. It loads in three steps: the description always, the instructions on demand, the files beside them when the instructions say. Hundreds of skills can be on hand at small cost.

## Seen here

Skills are listed to the assistant as a name and a description each. A skill from a plugin carries the plugin's name in front. The instructions arrive when the skill is called. A person can call one by typing its name after a slash.

## Things an agent gets wrong

- **The description is all the assistant sees at first.** A vague one means the skill is never used, or used for the wrong task.
- **A skill can contain programs.** It is someone's code and someone's instructions. Read one from an unknown source before using it.

## With this harness

The harness has the same shape: a line per product in the index, then the family file, then the product file, each read only as far as the task needs. A product's harness could be published as a skill without changing its content.

## Patterns frozen in

D1 (write down how, and record each time), for the first half. F2 (write it where you will find it). C17 (template and choices).

## Probes

None. It is a format.
