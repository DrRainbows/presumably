# Smartsheet

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (trackers).
- **Memory for:** sheets of rows with typed columns, used as action lists, plans, schedules and registers, with a history of every cell.
- **Engine:** formulas; a bar chart with dependencies built from columns of the sheet; rules that send alerts, reminders and approval requests.
- **Speak to it:** a REST interface. A separate host serves its United States government edition.
- **Unlike its family:** the spreadsheet with the skeleton laid over it. It keeps the grid people already work in and adds people columns, row comments, cell history, and a way to ask someone outside for an update. Its government edition is common in aerospace and defense programme offices.

## Made because

Founded near Seattle in 2005. Managers ran projects in spreadsheets and would not move to a project tool, so the tool was made to look like the spreadsheet.

## What it holds

- **Sheet > rows > cells,** with rows indented under parent rows.
- **Column types:** text, a contact (a person), a date, a list of choices, a tick box, a symbol (a coloured ball, a flag), duration, predecessors, percent complete, an automatic number, and system columns for who created and modified a row and when.
- **Cell history:** every past value of a cell with who set it and when.
- **Comments and attachments** on a row.
- **Update request:** a row mailed to a named person with the fields they are asked to fill in, which they do through a form without an account.
- **Approval request:** approved or declined, written into a column.
- **Reports** that draw rows from many sheets, and dashboards.

## The six things

Who and when for every cell. An update request is a recorded ask for a report, addressed to a person about named fields. An approval is a decision written beside the row it concerns.

## Speak to it

`GET https://api.smartsheet.com/2.0/sheets/<id>` returns columns and rows, each cell with a value, a displayed value and any formula. Cell history and row discussions have their own paths.

## Patterns frozen in

G11 (the loop lands in the nearest form), accepted and built upon, as with [OpenBOM](openbom.md).

## Hollow use

As [Excel](excel.md): a sheet updated the day before the review. A coloured ball set by hand.

## Without it

All of it.

## Probes

None. Not exercised here.
