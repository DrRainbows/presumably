# Claude Code

From Anthropic. The assistant itself is described under [Claude](anthropic-claude.md), which also carries the probes.

## Status

Checked in part on 2026-11-26. Version 2.1.322 is installed on this machine, and every file in this folder was written through it that day and the day before. The lines marked (seen here) are from that work.

## At a glance

- **Family:** 5, detailed design and analysis (software design and coding).
- **Memory for:** the transcript of each session, instruction files in the repository and for the person, and a folder of notes kept between sessions.
- **Engine:** a language model with tools to read and edit files, search, run commands, and start helpers of itself.
- **Speak to it:** in a terminal or an editor, in plain language. `claude -p "<prompt>"` runs one prompt with no screen (seen here).
- **Unlike its family:** it works in the repository directly, on the person's own machine, with the person's own access. What it does is what a person at that keyboard could do, and a permission setting decides how much of that it may do without asking.

## What it holds

As listed in the Claude file. Two points matter for anyone working beside it (seen here):

- A file named `CLAUDE.md`, in the project or in any folder it works in, is read as standing instructions. On Windows the case of the name does not matter.
- A file named `AGENTS.md` in a folder is also read when it works there. This project's rules for agents are in [../AGENTS.md](../AGENTS.md) for that reason.

## The six things

Its commits in this project carry a line naming the model as co-author (seen here). The transcript records every command it ran. By this project's rule the owner is the author of what it types.

## Things an agent gets wrong

Two were caught in this project, both about things it "knew": commands of an installed tool that the installed version did not have, and a statement that a tool was "not installed here" when it was. Run the tool and look.

## Hollow use

A long run of confident output that nobody checks against the files it claims to have changed.

## Probes

See the Claude file.
