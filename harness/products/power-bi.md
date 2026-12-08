# Power BI

From Microsoft.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product; it was looked for on this machine and not found. Every name below is a lead.

## At a glance

- **Family:** 1, direction (dashboards and analysis).
- **Memory for:** reports and dashboards, and under them a model: tables, the relationships between them, and measures defined by formulas.
- **Engine:** a query step that fetches and shapes data, and a calculation engine that evaluates each measure for whatever a chart is showing.
- **Speak to it:** a free authoring program for Windows; a hosted service; a REST interface; and a way to run queries against a published model.
- **Unlike its family:** it comes with Microsoft's office licences, which made it the most widely installed dashboard tool.

## What it holds

A report file holds the model and the pages together. A newer project format stores the same as text files, so a model can be put under version control and its changes reviewed. In the service: workspaces, schedules of refresh, and roles that restrict which rows each reader sees.

## Things an agent gets wrong

- **One measure, many values.** A measure is computed for the filters in force where it is shown: the slicers, the page, the reader's role. The same measure rightly shows different numbers in two charts.
- **Totals.** A total row is the measure computed over everything, which is not always the sum of the rows above it.
- **Age.** Imported data is as old as its last refresh. Ask when that was.
- **Relationships.** A wrongly set relationship between tables multiplies or drops rows and still gives a number.

## The six things

A figure on a dashboard has no author and no date on its face. Its basis is the model, which most readers never see.

## Patterns frozen in

C6 (which definition, which unit, as of when), as the standing difficulty. G7 (computed, not stored).

## Probes

None. Not installed here.
