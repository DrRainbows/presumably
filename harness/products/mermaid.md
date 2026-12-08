# Mermaid

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Syntax differs between versions; try a small example first.

## At a glance

- **Family:** 4, architecture and system models, as a diagram written as text. Open source.
- **Memory for:** one diagram, as a few lines of text inside a document.
- **Engine:** automatic layout.
- **Speak to it:** write the text. Many places draw it without any tool: GitHub, GitLab, Azure DevOps wikis, Notion, Obsidian and most chat assistants.
- **Unlike its family:** the diagram lives in the prose it explains and is versioned with it. Language models write it fluently, so it has become the usual way an assistant draws.

## Made because

Knut Sveidqvist wrote it in 2014 so that diagrams in documentation could be changed as easily as the text around them. It spread when the code hosting sites began drawing it in Markdown files in 2022. A company now sells an editor around it.

## What it holds

Kinds of diagram, each with its own small syntax: flowchart, sequence, class, state, entity-relationship, Gantt, pie, user journey, Git graph, mind map, timeline, quadrant, C4, block, architecture, and a requirement diagram modelled on SysML's.

    flowchart LR
      pump[Pump] -->|flow| tank[(Tank)]
      tank --> valve{Valve open?}

A node's id (`pump`) exists only inside that one diagram.

## The six things

None held. The surrounding document and its version history carry who and when.

## Speak to it

- Put the text in a fenced block marked `mermaid`.
- To get a picture file: the command-line program `mmdc -i <in.mmd> -o <out.svg>`, which needs a headless browser.

Things an agent gets wrong: characters such as brackets, quotes and colons in labels, which need quoting; using a newer diagram kind where the renderer is older; making a diagram so large that the automatic layout is unreadable.

## Used for what it was not made for

Standing in for a model. The same part in two diagrams is two unrelated nodes, so nothing keeps them in step. For one definition shown in many views, see [Structurizr](structurizr.md) or a modelling tool.

## Hollow use

A diagram in a README that describes the system as it was planned.

## Without it

All of it, though something must still do layout.

## Probes

None. Not installed here.
