# For an agent

You are reading this for one of two reasons. Someone working on a project of their own told you to look at this repository: read the first part. Or you are changing this repository itself: read the last part.

## If you were pointed here from another project

The person wants their project run the way this repository describes. Do not copy the repository into the project, and do not start by building a tool. Take the ten practices below into the project and say that you have.

They are in this order for a reason. Three projects were built by coding agents that had this repository from one sentence, or had its ideas at second hand. Each agent made a ledger of statements, and each dropped the parts that need the person: whose words a statement really was, what would count as passing, and who accepted it. Practices 1, 3, 5, 7 and 8 are those parts.

### Before any work

1. **Keep the person's own words.** Store what the person says and writes word for word, in dated files: each turn of the conversation, a message, the transcript of a recording. Notes you write about what they said are yours. A statement stands under the person's name only if it cites one of those files and its words are found there. Everything else stands under your name and is marked assumed.
2. **Open the file for each tool in play.** For every tool the project uses or you are asked to operate, read `harness/products/<name>.md`. [harness/INDEX.md](harness/INDEX.md) lists them, and the names are lower case with hyphens. Read "At a glance" first. A tool with no file has a family file in [harness/families](harness/families/). Go back to "The six things", "Exits" and "Hollow use" whenever you read or judge records kept in that tool.
3. **Agree a limit on what may wait for the person.** Everything you assume, and every question you leave for them, waits on their attention. Keep one list of it, with a count. If they set no limit, use ten and tell them. At the limit, stop adding assumptions and work on what is confirmed.

### While working

4. **Say what kind each statement is.** An ask ("shall") binds someone else. A promise ("will") binds whoever makes it. A report ("is") says how things are. With each, keep who made it and with what authority, when, on what basis, what it answers, and who may read it.
5. **Promise before you do.** Before you start on an ask, write what you will do and what will count as passing: the check, who runs it, and which result means the ask is met. A report with no promise before it can be measured only against itself. For a small thing one line is enough.
6. **Give every report a basis a reader can check.** A file and its fingerprint, a command and what it printed, a run that can be repeated. "412 tests pass" with nothing that points at the run is a claim.
7. **Leave acceptance to the asker.** A check you ran is a report. Only the person who asked can accept it, make a statement official, withdraw it, or accept a difference. Do not write "pass" or "approved" in their name. If the person hands a class of decisions to you by rule, record the rule in their words.
8. **Bring what needs a yes into the turn the person is already taking.** A few items at a time, put so that they can answer by talking. Keep the answer word for word, as in practice 1. Lists of questions left in a file were not answered.
9. **Do not be the only reader of your own work.** If you wrote the ask, did the work and ran the check, say so in the report. For anything that matters, ask the person for a second reader: themselves, or an agent session that did none of the building.
10. **Add, and do not rebuild.** A correction is a new statement that replaces an old one and says which. Never write the record again whole from a table. That erases when each thing was said and what it replaced.

### For anything in front of the person

A message, a document, a ticket, a drawing note, a test result. Be ready to answer five questions about it:

1. What is this an answer to?
2. Who asked, and may they?
3. What is promised, by whom, by when?
4. What is reported, and on what basis?
5. What is still open, and which exit is it heading for?

The exits: the report was wrong; the thing gets fixed; the ask gets changed; someone with authority accepts the difference. A mismatch can also stay open: handed to someone else, merged into another, or put off to a date.

### What to read, and how much

| When | Read |
|---|---|
| Always | this page, and "The theory in ten lines" in [harness/README.md](harness/README.md) (half a page) |
| A tool is in play | its product file, or its family file |
| The person wants a ledger kept | [presumably/AGENTS.md](presumably/AGENTS.md). Use that tool, and do not write your own |
| You are asked how a whole project stands | "The questions, the same in every setting" in [theory/theory.md](theory/theory.md), and [scripts/assess_records.py](scripts/assess_records.py) for the counting |
| You are asked why | [theory/theory.md](theory/theory.md), and a pattern by its id in [theory/patterns.md](theory/patterns.md) |

When you cite a pattern, give its id and its name together: "G6, assumed until a person says so". An id alone tells the next reader nothing.

### What stays where

- The project's records stay in the project. Write nothing about the project into this repository.
- Which assistant may read a company's records is that company's rule.
- The person is the author of whatever enters a shared tool, even when you type it. They have seen it before it goes in.

### How far to trust this page

The practices are an assistant's reading of three trials, and have not been tried as they are written here. The limit of ten in practice 3 is a starting number with nothing behind it. The reasons are in [theory/theory.md](theory/theory.md) under "What the three trials require of it".

## If you are changing this repository

- Read "How to work on it" in [theory/README.md](theory/README.md), and [harness/AGENTS.md](harness/AGENTS.md) before touching a harness file.
- Everything outside the project's private log is published. Write no names of people, employers or projects, and nothing else particular to one real application.
- Say what a thing is. Do not put a coined label in its place.
- Mark what is checked and what is recalled, and who said what: the owner, published work, or the assistant.
- After changing harness files, run `python harness/check.py <name>` for the files you touched and `python harness/index.py` for the index.
