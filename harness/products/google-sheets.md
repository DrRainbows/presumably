# Google Sheets

Part of [Google Workspace](google-workspace.md), which describes the account, the sharing and the interface.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 16, speech. In use, every family.
- **Memory for:** as [Excel](excel.md): anything that fits a grid, with the formulas that connect it.
- **Engine:** recalculation, as Excel. Formulas can pull a range from another spreadsheet by its address, and one function queries a range with a small SQL-like language.
- **Speak to it:** `spreadsheets.values.get` with a range. Ask for formulas, raw values or displayed values explicitly.
- **Unlike its family:** one copy that many people edit at once, so it is the shared tracker of small companies and teams. A form can feed it rows, and a script can act on a schedule.

## The six things

As Excel, with a gain: the edit history of a single cell is kept and can be shown, with who changed it and when.

## Things an agent gets wrong

Reading displayed values when raw ones were needed, or the reverse (a date shown as text, a number shown rounded). Missing that a range is imported live from another spreadsheet, whose owner can change it.

## Hollow use

As Excel. Because everyone can edit, also: a column whose meaning has drifted as different people filled it in.

## Patterns frozen in

As Excel.

## Probes

None. Not exercised here.
