# Vim

## Status

Recalled on 2026-11-26; known in outline. A copy comes with Git for Windows on this machine; it was not exercised.

## At a glance

- **Family:** 5, detailed design and analysis (software design and coding). Open source.
- **Memory for:** nothing but a personal settings file.
- **Engine:** none. Editing by composing short commands on the keyboard.
- **Unlike its family:** it is on nearly every Unix machine, so it is what a person or an agent finds when logged in to a server with nothing else. Its way of editing is offered as a mode in most other editors.

## Things an agent gets wrong

Starting it by accident. A command that opens an editor for a message (a commit, a merge) will sit waiting in Vim for keys that never come. Supply the message on the command line.

## Probes

None. It is not on the path that every shell on this machine uses.
