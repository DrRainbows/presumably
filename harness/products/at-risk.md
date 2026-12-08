# @RISK

From Lumivero; earlier Palisade. The file is named `at-risk.md` because the product's name begins with a sign that cannot start a file name here.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Function names below are leads.

## At a glance

- **Family:** 12, risk, safety, reliability (program risk), and 15, money.
- **Memory for:** a spreadsheet model in which some inputs are ranges with a shape, and the spread of results that follows.
- **Engine:** it recalculates the workbook thousands of times, drawing each uncertain input anew, and collects the outputs.
- **Speak to it:** it is an add-in to [Excel](excel.md).
- **Unlike its family:** the oldest and most used of its kind, sold since the 1980s. It works on any model that can be put in a spreadsheet: a cost estimate, a business case, a mass budget.

## What it holds

Inside ordinary cells, functions that stand for a distribution, such as `=RiskNormal(100,10)` or `=RiskTriang(80,100,150)`; cells marked as outputs; and a table of how inputs move together. After a run: the distribution of each output, its percentiles, and a ranking of which inputs matter most.

## Things an agent gets wrong

- **Opening the workbook without the add-in.** The functions are not Excel's own. The cells show the last values or an error.
- **Leaving inputs independent.** Unless told otherwise it draws each input on its own. Costs that rise together then cancel in the total, and the spread comes out too narrow.
- **Reading the output as a measurement.** It is a property of the model and of the ranges someone chose.

## Same thing elsewhere

[Crystal Ball](crystal-ball.md) does the same.

## Probes

None. Not installed here.
