# presumably

This project's own tool. The name is the standing of whatever an agent writes into it: assumed, until a person says so. Until 2026-12-07 its files carried a working name.

## Status

Checked in part on 2026-11-26: the tool is in this repository at [presumably/](../../presumably/), and its help and its README were read (seen here). Its tests were run on 2026-12-07, when it was renamed: 18 passed. Read its own [README](../../presumably/README.md) and [AGENTS.md](../../presumably/AGENTS.md) before using it; they are the authority.

## At a glance

- **Family:** 17, personal (assistants a person runs themselves), and 3, needs and requirements.
- **Memory for:** one person's own model of a project, as one ledger of statements of three kinds: `shall` (something is required), `will` (someone promises something), `is` (something is so).
- **Engine:** it works out what is still open: which asks and promises have not been answered, what is overdue, what contradicts what, and what is only assumed.
- **Speak to it:** `python presumably.py <command>`. It is one file and needs nothing but Python (seen here).
- **Unlike its family:** it is the theory of this project made into a tool. Requirements, tasks, test results, time entries, risks and nonconformances are each one of the three kinds.

## What it holds (seen here, from its help)

- **Statements:** `shall`, `will`, `is`; and `did`, which is an `is` about work, usually with minutes.
- **Links:** `link` says that one statement answers another.
- **Decisions:** with `decide`, a person makes lines official, withdraws them, or accepts a contradiction.
- **Attention:** `focus` says what the person is on now, and time runs until the next. `note` records an insight as coming from whatever is in focus.
- **Views:** `status` (open, overdue, contradicted, assumed, stale or broken), `horizon` (time logged and promises due in a day, week, month or year), `day`, `about`, `list`, `show`.
- **Other people's ledgers:** `saw` records having seen statements from another book; `diff` compares two books.
- **Bringing in and sending out:** `import-uml` reads a SysML v1 model; `import-csv` reads a table from a requirements tool; `export` writes what a wider audience may read.

## The six things

It was built to hold them. Kind is the command. A person makes a statement official; until then it is an assumption. What a statement answers is a link, and a `did` can say how much of a promise it fulfils.

## Things an agent gets wrong

- **Writing a guess as a fact.** Its rules have the agent label its own guesses as assumptions and ask the person to confirm those that matter.
- **Filing its own paraphrase under the person's name.** In three projects whose agents kept a ledger of this kind, 14 of 376 statements filed under the person's name could be found in the file of the person's words that they cited. The tool does not check this yet.
- **Keeping an employer's ledger here.** The repository holds the tool only. Its README says where a ledger of real work may live.

## Probes

```probes
python presumably/presumably.py --help => promises something
```
