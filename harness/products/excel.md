# Excel

From Microsoft.

## Status

Recalled on 2026-11-26; known well. Excel 16.0 (build 20326) is installed on this machine. The lines marked (seen here) come from driving a separate, hidden copy of it on a new blank workbook that day, and from reading the saved file with the Python library openpyxl 3.1.5. The probe covers only that library. Everything else is recalled.

## At a glance

- **Family:** 16, speech. In use it belongs to every family.
- **Memory for:** anything that fits a grid: lists, budgets, schedules, bills of materials, registers, models, and the calculations that connect them.
- **Engine:** recalculation. Change one cell and everything computed from it changes. Its formula language is complete enough to compute anything, and it is the most widely used programming language there is.
- **Speak to it:** the file, which open libraries read; Microsoft Graph, for workbooks stored in Microsoft 365; the program's automation interface on Windows.
- **Unlike its family:** it is the one office tool with a real engine, and the engine does not care what it is pointed at. It is the most-used tool in nearly every family of this registry.

## Made because

The first spreadsheet, in 1979, put the accountant's ruled sheet on a screen and made it recalculate. Microsoft's came in 1985. Its lasting advantage is that it asks nothing: no schema, no administrator, no permission. A person with a list and a question can have an answer in ten minutes, and every specialized tool since has had to compete with that.

## What it holds

- **Workbook > sheets > cells.** A sheet has 1,048,576 rows and 16,384 columns (seen here).
- **A cell:** a value or a formula, a number format, and formatting. Fill colour is often used to carry meaning, and is lost in most exports.
- **Tables, named ranges, pivot tables, charts.**
- **Data validation:** a list of allowed values for a cell, the nearest thing to a status field.
- **Queries** that import and reshape data from other sources, as recorded steps.
- **Comments,** threaded, with mentions.
- **Macros** (in files ending `.xlsm`) and scripts.
- **Hidden sheets, rows and columns,** and links to other workbooks.
- **In the file** (a zip archive): `xl/workbook.xml`, a file per sheet under `xl/worksheets/`, `xl/styles.xml`, `xl/calcChain.xml`, and `docProps/core.xml` for the author and dates (seen here).

**Ask the tool what it holds:** list the sheets, including hidden ones; for each, the used range, which cells are formulas and which are typed values, and any validation lists.

## The six things

A cell has none. The file has an author, a last editor and dates. Files kept in Microsoft 365 have a version history, and a recent record of who changed which cell.

Kind is by habit: in financial models, typed inputs are coloured one way and formulas another. A number may be an assumption, a calculation or a pasted actual, and nothing but the builder's discipline says which.

## Exits

None. A status column holds whatever the team types.

## Engine

- Recalculation through the graph of dependencies.
- Stored numbers keep 15 significant digits. A 19-digit number entered here came back as 1234567890123460000 (seen here), so long identifiers are damaged unless stored as text.
- Dates are day counts. Day 1 is 1 January 1900, and day 60 displays as 29 February 1900, a date that did not exist (seen here). The error was kept on purpose for compatibility and shifts every later day count by one against a true calendar.
- Comparisons round: `=0.1+0.2=0.3` gave TRUE (seen here), which most programming languages do not.

## Speak to it

- **From Python:** `openpyxl.load_workbook(path)` shows formulas as text. `load_workbook(path, data_only=True)` shows the values Excel last calculated and saved (seen here).
- **A file written by a program and never opened in Excel has no calculated values.** Read with `data_only=True`, a formula cell in such a file came back as `None` (seen here).
- **Microsoft Graph** reads ranges of a workbook stored in Microsoft 365, returning values, formulas and formats.
- **CSV** keeps one sheet's displayed values and loses formulas, types, colours and every other sheet.

Things an agent gets wrong:

- **Text that looks like a date becomes one, silently.** "MARCH1" entered into a cell was stored as the number 46082 and shown as "1-Mar"; "SEPT2" became 2 September (seen here). The original text is gone from the file. Geneticists renamed human genes in 2020 because of this.
- Reading cached values from a workbook set to manual calculation, which may be stale.
- Missing hidden sheets, filtered-out rows, and merged cells.
- Trusting a total that sums a range someone forgot to extend.

## Same thing elsewhere

Whatever a specialized tool holds, a spreadsheet somewhere holds a copy, and often the copy people trust: the requirements matrix, the bill of materials, the schedule, the risk register, the budget, the list of open actions.

## Patterns frozen in

G11 (the loop lands in the nearest form): this is the nearest form. G13 (an engine does not care what it is pointed at): its engine has been pointed at everything. C8 (budgets for what is conserved), by formula. G7 (computed, not stored), for as long as nobody types over the formula.

## Hollow use

- A tracker only its author updates, opened before the meeting and not between.
- Typed numbers where formulas were, to make a total come out.
- Many copies with names ending in initials and "final".
- A model nobody but its builder can follow. Studies of real spreadsheets find errors in most large ones, and several well-known public mistakes trace to a range that left out rows or a file format that silently dropped them.
- A register (of risks, of actions) edited the day before each review.

## Used for what it was not made for

Nearly everything listed in this registry.

## Skip

Charts, formatting, most functions. An agent needs the sheets, the cells with their formulas and values, and the hidden parts.

## Without it

A grid with formulas is computation any assistant can do, with better checking. What stays is social: a format everyone can open, and that everyone already knows how to read. "Send me the spreadsheet" is how two companies agree on a set of numbers.

## Probes

```probes
python -c "import openpyxl; print(openpyxl.__version__)" => 3.
```
