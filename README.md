# A universal theory of systems engineering, and a harness for every tool

Every company, and every person working alone, keeps track of work in some mix of tools: requirements, models, parts lists, plans, tickets, quality records, accounts, documents, mail, a notebook. This repository is a search for what is the same under all of them, and for what an AI assistant needs in order to work across them for a person.

It has three parts.

- **A theory**, in [theory/](theory/README.md). Organized work is people, and now software agents, each able to hold only part of it, closing the difference between how things should be and how they are. Every tool is memory for part of that. There are thirteen claims, nine predictions, and 89 patterns. Each pattern names the forces it settles and what it looks like when it is present in the record and not doing its job.
- **A harness**, in [harness/](harness/README.md). One file for each tool, written for an agent that has to operate the tool or read its records: 1,297 products in 20 families, from requirements databases to accounting systems. Every file asks the same things of its tool: what it is memory for, where it keeps who said what and on what basis, its words for how a mismatch ends, and the signs that it is filled in while the practice it was made for is absent.
- **A first tool**, in [presumably/](presumably/README.md). One Python file that keeps asks, promises and reports in a plain ledger and says what is still open. It is called presumably because whatever an agent writes into it stands as assumed until a person says so.

"A universal theory of systems engineering" is the name its owner gave to whatever the search turns up. The repository is named `presumably`, after its first tool. Nothing here is finished.

## If you are an agent and someone pointed you here

Read [AGENTS.md](AGENTS.md) before you do anything else. It is one page. The four things agents before you left out:

1. Keep the person's own words, word for word, in files. Put a statement under their name only if its words are in one of those files.
2. Before you start on an ask, write down what will count as passing.
3. Count what is waiting for the person's yes, and keep the count small.
4. Before you operate a tool or read its records, open its file in [harness/products](harness/INDEX.md).

## If you are a person

- **To use it with the assistant you already have:** tell it to read AGENTS.md in this repository and to work that way in your project. Nothing has to be installed, and nobody else has to agree to anything.
- **To look up a tool:** [harness/INDEX.md](harness/INDEX.md) lists every product file by family, one line each.
- **To read the argument:** [theory/theory.md](theory/theory.md), then [theory/patterns.md](theory/patterns.md).
- **To keep a ledger of your own work:** [presumably/README.md](presumably/README.md).
- **To count what a record of statements holds:** [scripts/assess_records.py](scripts/assess_records.py).

## The idea in a few lines

- A statement is one of three kinds: an ask ("shall"), a promise ("will"), or a report ("is").
- A loop is: ask, promise, do, report, accept. Work is closing loops, and status is the list of loops still open.
- When a report and an ask disagree there are four exits: the report was wrong; the thing gets fixed; the ask gets changed; someone with authority accepts the difference.
- To follow a loop across tools, six things must be known about each statement: its kind; who made it and with what authority; when; on what basis; what it answers; who may read it.
- A tool can remember a loop. It cannot make one close.
- A tool can be filled in while the practice it was made for is absent. That is hollow use, and each harness file lists its signs.

## How far to trust it

- **Who wrote it.** It was written in conversation between one person, called the owner in these files, and an AI assistant (Claude). The files mark what came from the owner, what from published work and what the assistant arranged, and whether a fact was checked or recalled.
- **The harness is mostly recalled.** Nearly every product file was written from the assistant's memory, and each says so under Status. On 2026-11-26, 106 read-only probes in 46 files passed against tools installed on one machine and against public registers; `python harness/check.py` runs them again. No file was checked against a commercial product.
- **The theory is untested.** None of the predictions has been tested. The evidence is listed in [theory/theory.md](theory/theory.md) and it is thin. Published work is cited from memory.
- **What is not here.** The dated history of the conversation and the small modelling lab the first checks were run in are kept privately. Where a file says "the log" or "the lab", that is what it points at. "Here" and "this machine" in a harness file mean the machine it was written on.

## License

Public domain. Everything published here is dedicated to the public domain under [CC0 1.0](LICENSE). Copy it, change it and use it for anything, without asking and without giving credit.
