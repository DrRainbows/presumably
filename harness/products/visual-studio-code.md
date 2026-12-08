# Visual Studio Code

From Microsoft. Usually "VS Code".

## Status

Checked in part on 2026-11-26. Version 1.108.2 is installed on this machine, and this session ran inside it. The probes below confirm the command-line options named. The rest is recalled.

## At a glance

- **Family:** 5, detailed design and analysis (software design and coding).
- **Memory for:** nothing of its own beyond settings. It edits the files of a folder, which is usually a repository.
- **Engine:** none on the content. Extensions supply everything: language support, debuggers, and assistants.
- **Speak to it:** the `code` command line, and the settings files inside a folder.
- **Unlike its family:** the most used code editor in the world, free, and the base that several assistant-centred editors are copies of. Much non-code work is done in it too: this project's record is written through it.

## Made because

Released in 2015 as a light, free, cross-platform editor, at a time when Microsoft's main development environment ran only on Windows. Its protocol for talking to language tools became a standard that other editors adopted.

## What it holds

- **A workspace:** a folder, with optional settings in `.vscode/` (`settings.json`, `tasks.json`, `launch.json`, recommended extensions).
- **Extensions,** installed per user.
- **User settings and key bindings.**

## The six things

None. Who and when come from the repository.

## Speak to it

`code <file or folder>` opens it. `code --diff <a> <b>` compares two files. `code --goto <file>:<line>` opens at a line. `code --list-extensions` lists what is installed. `code --wait` blocks until the file is closed.

## Same thing elsewhere

A project's `.vscode` folder is a small record of how its people work: which tasks they run, how they debug.

## Without it

All of it. An editor is a convenience for a person.

## Probes

```probes
code --version => 1.
code --help => --list-extensions
code --help => --diff
code --help => --goto
```
