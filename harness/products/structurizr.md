# Structurizr

By Simon Brown, who also defined the C4 model it implements.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models. The core tools are open source.
- **Memory for:** a model of a software system (people, systems, containers, components and the relations among them) written as text, and the views drawn from it.
- **Engine:** rendering several views from one model.
- **Speak to it:** a text file in its own small language, and a command-line program that checks it and exports it.
- **Unlike its family:** it is a real model in a text file. An element is defined once and shown in as many diagrams as needed, which the other text diagram tools cannot do.

## Made because

Brown taught software teams to draw their architecture at four levels (context, containers, components, code) and found that drawing tools let the diagrams drift apart. He built a tool where the diagrams could not disagree, because they were views of one definition, and where that definition sat in the code repository.

## What it holds

A workspace:

    workspace {
      model {
        user = person "Operator"
        plant = softwareSystem "Plant Control" {
          web = container "Web App"
          db  = container "Database"
        }
        user -> web "Uses"
        web -> db "Reads and writes"
      }
      views {
        systemContext plant { include * }
        container plant { include * }
      }
    }

- **Model:** people, software systems, containers (things that run or store data), components, deployment nodes, and relations with a description and a technology.
- **Views:** system landscape, system context, container, component, dynamic (a numbered sequence), deployment.
- **Documentation and decision records** can be attached from folders of Markdown files, so the reasons sit with the model (pattern C13).
- The whole workspace also exists as a JSON file in an open format.

## The six things

Who and when come from version control. Basis is better served than in most of the family, through the attached decision records.

## Speak to it

- Edit the text file.
- The command-line program validates a workspace and exports it to other forms, including PlantUML, Mermaid and JSON.
- A free local version runs in a container and shows the diagrams in a browser. A paid service and a server for companies add shared workspaces and a web interface.

## Without it

All of it. The idea to keep is the one the heavy tools share: define once, view many times.

## Probes

None. Not installed here.
