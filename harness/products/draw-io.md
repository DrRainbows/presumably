# draw.io

Also called diagrams.net. From JGraph.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 4, architecture and system models, as a drawing tool used for modelling. Open source.
- **Memory for:** a diagram as one XML file, stored wherever the user chooses.
- **Engine:** none.
- **Speak to it:** the file, which an agent can read and write directly, and a command line on the desktop program for exporting pictures.
- **Unlike its family:** free, no account, and a picture exported from it can carry its own source inside, so the diagram in a wiki or a repository can be opened and edited again.

## Made because

Its makers wrote a diagramming library for web pages in 2005 and gave away an editor built on it. Their income comes from the paid add-ons that put the editor inside Confluence and Jira. Because nothing is stored on their servers, companies that forbid cloud drawing tools allow it.

## What it holds

A `.drawio` file:

    <mxfile>
      <diagram name="Page-1">
        <mxGraphModel><root>
          <mxCell id="0"/><mxCell id="1" parent="0"/>
          <mxCell id="a" value="Pump" style="rounded=1;" vertex="1" parent="1"><mxGeometry x="40" y="40" width="120" height="60" as="geometry"/></mxCell>
          <mxCell id="e" value="flow" edge="1" source="a" target="b" parent="1"><mxGeometry relative="1" as="geometry"/></mxCell>
        </root></mxGraphModel>
      </diagram>
    </mxfile>

- A shape is a cell with `vertex="1"`. A line is a cell with `edge="1"` and the ids of its `source` and `target`.
- `value` is the label and may hold HTML. `style` is a list of `key=value` pairs.
- Layers are cells whose parent is cell `0`. Grouped shapes have the group as parent.
- Extra data on a shape is stored by wrapping the cell in an `object` element with attributes.
- The content of `diagram` may be compressed and encoded as text. The editor can save it uncompressed.
- A `.drawio.svg` or `.drawio.png` file is a picture with the same XML embedded.

## The six things

None held. Version control supplies who and when if the file is kept there, and the text form compares well.

## Speak to it

- Read and write the XML. Lines with no `source` or `target` were drawn loose and are not connections.
- Export from the desktop program: `drawio -x -f png -o <out.png> <in.drawio>`, with other formats by `-f`.
- It can also build a diagram from a CSV file with a short header describing the layout.

## Hollow use

As [Visio](visio.md).

## Without it

All of it.

## Probes

None. Not installed here. The desktop program installs without an account.
