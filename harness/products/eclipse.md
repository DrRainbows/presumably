# Eclipse

The Eclipse development environment, from the Eclipse Foundation.

## Status

Recalled on 2026-11-26; known thinly. Papyrus, which is built on Eclipse, is installed in this project; Eclipse as a programming environment was not exercised.

## At a glance

- **Family:** 5, detailed design and analysis (software design and coding). Open source.
- **Memory for:** a workspace of projects, with settings in a hidden `.metadata` folder that is specific to one computer.
- **Engine:** a platform of plug-ins. Its Java tools were the original purpose.
- **Unlike its family:** it matters less now as an editor than as a base. Many engineering tools are Eclipse underneath: [Eclipse Papyrus](eclipse-papyrus.md), [Capella](capella.md), [OSATE](osate.md), and most chip makers' embedded development tools.

## Made because

IBM released it as open source in 2001 and a foundation took it over. Tool vendors built on it because it gave them an editor, a project model and a plug-in system for nothing.

## Things an agent gets wrong

Committing the workspace's `.metadata` folder, or expecting it to work on another machine. This project's ignore file leaves it out for that reason.

## Probes

None of its own.
