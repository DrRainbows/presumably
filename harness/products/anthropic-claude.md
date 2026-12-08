# Claude

From Anthropic. The assistant, its applications, Claude Code, and the interface for programs.

## Status

Checked in part on 2026-11-26. This file was written by Claude (model id `claude-fable-5-2`) running in Claude Code 2.1.322 on this machine. The lines marked (seen here) are from that session. The facts about the interface for programs were read the same day from the reference bundled with Claude Code, which is dated 2026-11-03. Lines about the web and phone applications are recalled.

## At a glance

- **Family:** 16, speech (general assistants).
- **Memory for:** conversations; in Claude Code, a complete transcript of every command run and file changed, plus instruction files and a folder of notes kept between sessions.
- **Engine:** a language model that reads and writes text, code and images, and operates other tools through connections it is given.
- **Speak to it:** the applications; the `claude` command line; and a web interface for programs.
- **Unlike its family:** it is the reader this folder was written for. In this project it is also the tool that typed every file, under an owner who remains the author.

## Made because

Anthropic, founded in 2021, builds it as a general assistant with particular attention to safety. Claude Code, released in 2025, put the assistant in a terminal with permission to read files and run commands, which turned it from something that answers into something that does work and leaves a record of what it did.

## What it holds

In Claude Code (seen here):

- **A transcript** of each session, as a file of JSON lines: every message, every tool call with its input, and every result.
- **Instruction files** named `CLAUDE.md`, for a person and for a project, read at the start of every session.
- **A memory folder** per project: one file per fact, with a short index file that is loaded each time.
- **Skills:** packaged instructions for a kind of task, loaded when needed.
- **Connections** to other tools (mail, calendars, trackers, wikis), each of which the account's owner must authorize.
- **A permission mode,** which decides what it may do without asking.

In the applications (recalled): chats; projects holding files and standing instructions; documents and pages it makes; remembered facts about the person; and the same kind of connections.

## The six things

A message has a role (the person or the assistant) and a time. An answer's basis is whatever it cites, or nothing. In Claude Code the transcript is basis in full: for any file it wrote, the commands it ran and what came back are on record. Commits it makes in this project end with a line naming the model as co-author (seen here), which marks who typed. This project's rule is that the owner is the author all the same.

## Speak to it

- **One prompt, no screen:** `claude -p "<prompt>"`, with `--output-format` and `--model` as options (seen here).
- **The interface for programs:** `POST https://api.anthropic.com/v1/messages` with the headers `x-api-key`, `anthropic-version: 2026-10-21` and `content-type: application/json`, and a body giving `model`, `max_tokens` and `messages`.
- **Model ids** current on 2026-11-03: `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`. `GET /v1/models` lists what an account can use.
- **Connections to other tools** are declared to the interface as servers of the Model Context Protocol, and enabled with a tool entry for each.
- It is also offered through Amazon, Google and Microsoft's cloud platforms, each with its own client and model names.

Two things this assistant got wrong while writing this file (seen here):

- From memory it would have written an older version in the `anthropic-version` header of its own maker's interface. The bundled reference had the current one. Read the reference.
- It first saved this file as `claude.md`. Windows does not tell that name from `CLAUDE.md`, so Claude Code at once loaded the file as standing instructions for the folder. Any file with that name, in any folder, is read as instructions. That is why this file is called `anthropic-claude.md`, and why the Gemini file is `google-gemini.md`.

## Exits

None of its own. It can say that something is unknown, and should.

## Hollow use

- Finished-looking text with no basis behind it.
- A person approving what they did not read.
- Notes kept between sessions that nobody prunes, so that old cautions outlive their reasons.
- One assistant writing and another summarizing, with no person reading either.

## Without it

This is the part that does the reading. What stays is a person behind each statement that enters a record.

## Probes

```probes
claude --version => Claude Code
claude --help => --print
claude --help => --output-format
claude --help => --permission-mode
```
