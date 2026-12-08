# The harness: start here

This folder holds one file for each tool that a company or a person works in. Each file is written so that an agent can operate the tool well without first reading its manual, and so that the same questions get asked of every tool. The owner of this project calls one such file a harness. All of them together, worn by a person through whatever assistant they use, the owner calls a glove.

It is written for a reader with none of the conversation behind it: an agent about to operate a tool, or someone adding a harness.

## Why it exists

The owner's words on 2026-11-25 (spelling tidied):

> If you were to write a harness for each product that included its documentation (versioning) but more so the underlying patterns for that particular tool, ins/outs, systematizations and correlations, compression and connection to command, and interfacing with all other products (general, to be pruned at runtime given the question or particular company state, macro + micro), and then maybe a general treatise on each along the theory side, just whatever would save time by figuring out all the stuff that isn't relevant for a workflow or runtime task [...]

> The next phase will be to treat this massive harness as a sort of glove, that the human, either through Codex, Claude Code, Hermes, some custom thing, even Microsoft Teams, could slip into and operate, which then would understand the systems of the company, as well as its specific emergences, and then the AI begins to move very smoothly and seamlessly between people, priorities, artifacts and tooling, outcomes and plans, ideas and scraps, and all the other spoken and unspoken stuff.

The scope the owner set the same day: the subject is poor use of tools. Poor use shows as a poor match of tool to work, as poor execution, or as a tool that is present without the practice it was made to carry. Deliberate sabotage and the theft of knowledge are real and have their own tools; they are out of scope. So is choosing what a company should make.

The aim is a harness for every product. The owner decided that on 2026-11-25, against the assistant's view that it was out of reach. When a product turns up that has no harness, write one on the spot from the headings below, mark it recalled, and probe it as soon as a copy is at hand.

People stay the authors. Whatever enters a tool counts as written by a person, even when an assistant types it. The assistant reads across the tools and recommends to one person about what that person is writing ("Human authorship" in [../theory/theory.md](../theory/theory.md)). Later, the owner expects a harness this good to let an assistant do the tools' work without the tools, which is why every harness says what would still be needed with the tool gone.

## The theory in ten lines

A harness makes sense only against these. The full record is in [../theory](../theory/).

- Organized work is people, and now software agents, each able to hold only part of it, closing the difference between how things should be and how they are.
- A statement is one of three kinds: an ask ("shall"), a promise ("will"), or a report ("is").
- A loop is: ask, promise, do, report, accept.
- When a report and an ask disagree there are four exits: the report was wrong; the thing gets fixed; the ask gets changed; someone with authority accepts the difference.
- A mismatch can also stay open: handed to someone else, merged into another, or put off.
- Every tool is memory for part of some loop.
- Every tool has the same skeleton: items with an id, an owner, a state, links, a history and permissions. Each adds its own content model. Some add an engine: something the tool computes that a plain record cannot.
- To follow a loop across tools, six things must be known about each statement: its kind; who made it and with what authority; when; on what basis; what it answers; who may read it.
- A tool can remember a loop. It cannot make one close.
- A tool can be filled in while the practice it was made for is absent. That is hollow use.

## What lasts in a harness and what goes stale

| | What it says | How long it holds | How it is kept true |
|---|---|---|---|
| What lasts | what the tool is memory for, which of the six things it keeps, its exits, its engine, the practice it was made to carry, what hollow use looks like, which other tools hold the same things | as long as the product keeps its purpose | by asking the tool what it holds, and by use |
| What goes stale | versions, commands, addresses, formats | until the next release | by probes: read-only commands that are run again whenever the version changes |

The first check showed why the two are kept apart. Writing the StrictDoc harness from memory, the assistant would have listed two commands, `import` and `passthrough`, that the installed version does not have. What the tool is memory for had not changed.

## The headings of a harness

Every file in [products](products/) has these headings in this order.

1. **Status:** checked (date, version, where), or recalled, with how well the assistant knew the product when it wrote the file: well, in outline, or thinly.
2. **At a glance:** five lines, enough to decide whether to read further: the family, what the tool is memory for, its engine, how to speak to it, and how it differs from its family.
3. **Made because:** the origin, who paid, and the force it settled.
4. **What it holds:** record types, ids, states, links, and how to ask the tool itself.
5. **The six things:** for each, the field that holds it, or "not held".
6. **Exits:** the tool's own words for each exit and each way of staying open, and which are missing or merged.
7. **Engine**
8. **Speak to it:** the handful of moves that cover most work, each as an exact command for a stated version.
9. **Same thing elsewhere:** which other tools hold the same real things, and what crosses between them.
10. **Patterns frozen in**, with ids from [../theory/patterns.md](../theory/patterns.md), and the practice the tool was made to carry.
11. **Hollow use:** signs, visible in the tool's own data, that the tool is filled in and the practice is absent.
12. **Used for what it was not made for**
13. **Skip:** what an agent can ignore for most work.
14. **Without it:** what an assistant holding one plain record would still need in order to do this tool's job with the tool gone.
15. **Probes**

A harness is a pattern in Alexander's sense, written for one product. The forces are under "Made because", the arrangement under "What it holds" and "Engine", and the hollow form under "Hollow use".

How this covers what the owner asked for:

| The owner asked for | Heading |
|---|---|
| documentation, by version | Status, Speak to it, Probes |
| the underlying patterns for the tool | Made because, Patterns frozen in |
| what goes in and out | What it holds, Speak to it |
| systematizations and correlations | What it holds, Same thing elsewhere |
| compression and connection to command | At a glance, Speak to it |
| interfacing with all other products | Same thing elsewhere |
| a treatise on the theory side | The six things, Exits, Hollow use, Used for what it was not made for |
| whatever saves time | At a glance, Skip |

## Two levels: the family and the product (added 2026-11-26)

Tools of one family hold the same kinds of record, keep the same few of the six things, and are hollow in the same ways. Written into every product file, that would be repeated dozens of times. So it is written once, in a family file in [families](families/), named by the family's number in [REGISTRY.md](REGISTRY.md).

- **A family file** uses the headings above, written for the whole family, and adds two. "Frameworks and standards" covers the family's names that are not products. "A member with no harness" says what to ask a tool of this family that has no file here, so every tool has at least its family's harness.
- **A product file** holds what is particular to the product: where it came from, its own words for its records and its exits, its interface, and whatever an agent would get wrong by assuming it is like the rest of its family. It keeps the headings in the order above and leaves one out only when it would add nothing to the family file. A missing heading means: read the family file.
- **The length of a product file follows what is known.** A product the assistant knows only in outline gets a short file that says so. Filling its headings from the general case would be hollow use of this form.

[INDEX.md](INDEX.md) lists every product file by family with one line each. [index.py](index.py) writes it, and `index.py family 3` shows which of the registry's names for a family still have no file.

## Rules for writing one

1. A line earns its place only if an agent without it would get something wrong or spend time finding it. Language models already know most manuals in outline. Leave out what they know and what the tool says when asked.
2. Ask the tool what it holds before writing it down. Most tools describe themselves with a help command, a schema or a list of fields. Point at that and do not copy it.
3. Every command line is either covered by a probe or marked (recalled).
4. Probes only read. Never write one that changes, sends or deletes anything.
5. Say what was read and when. Quote the tool's own words where they matter.
6. Use public sources or a copy installed here. Nothing from an employer's installation goes in this folder.
7. Never fill a heading with what is not known. Write "not known", or leave the heading out. An address or a command the assistant is unsure of is described in words and not spelled out as if it were exact.
8. Never name a product file `claude.md`, `gemini.md` or `agents.md`. Assistants read files with those names as standing instructions for the folder, and Windows ignores the case of a file name. This happened here on 2026-11-26.

## Probes

A probe is one line in a fenced block marked `probes` at the end of a harness:

    strictdoc --help => convert          this text must appear in the output
    strictdoc --help =!> passthrough     this text must not appear

Run them from the top folder of the repository, with Python 3.8 or newer and nothing else:

    python harness/check.py
    python harness/check.py strictdoc git

[check.py](check.py) runs each command without a shell, looks only at the text that comes back, and exits with 1 if any probe failed. "Checked" in a harness means its probes passed on the date and version given. The script runs whatever commands the harness files contain, so run it only on harness files you trust.

## From harness to glove

The glove is layers, and only the layers a question needs are loaded.

| Layer | Size | Loaded when | Where it lives |
|---|---|---|---|
| The theory in ten lines | half a page | always | this file |
| One registry line per tool | a line | always | [REGISTRY.md](REGISTRY.md) |
| A family file | one file | a tool of the family is in play, or a tool has no harness of its own | [families](families/) |
| A harness | one file | the tool is in play | [products](products/) |
| The company, standing: which tools and versions, how each is set up, local words, who decides what, the calendar of reviews | per company | at that company | read from that company's tools when there; not kept in this folder |
| The company, live: what is open now | | read from the tools when asked, never stored | |
| The person's own book | per person | always, for that person | theirs alone |

Nothing has to be written in advance for a company. The assistant reads the company's tools directly, without their screens, by whatever route works with the access of the person it is helping. Each harness has a heading "Ask the tool what it holds", and those commands, run against the company's installation, return its fields, states and workflows as set up there. What no tool can tell (who really decides, which reviews matter, what a local word means) is learned in use. Which assistant may read a company's records is that company's rule. What it reads there is not written into this folder.

The front end is whatever assistant the person already talks to. Nothing here depends on one of them: the files are plain text and the checker is one script. An assistant that reads `AGENTS.md` picks up the rules in [AGENTS.md](AGENTS.md); any other can be pointed at this file. An agent working in some other project starts from [../AGENTS.md](../AGENTS.md), which says when to come here.

For anything in front of the person (a message, a document, a ticket, a drawing note, a test result) the glove should be able to answer five questions:

1. What is this an answer to?
2. Who asked, and may they?
3. What is promised, by whom, by when?
4. What is reported, and on what basis?
5. What is still open, and which exit is it heading for?

Moving smoothly between people, priorities, artifacts and tools comes down to carrying one loop across them, and those five questions are how a loop is recognized wherever it turns up.

## What each party gains

- **Anyone reading a message:** which loop it belongs to, what is asked of them and by whom, and what would count as an answer. A reply that states its kind, its basis and its date.
- **Anyone opening a document or a model:** what changed since the version they knew, and which of their own promises it touches.
- **Anyone writing a report:** the facts drawn from the records with their sources, in the form their discipline uses. The person supplies the judgment.
- **A lead:** open loops by age and by the exit each is heading for, so a review is spent choosing exits and not collecting status.
- **Design and supply:** what can be had (stock, lead time, alternates) reaches a requirement while it is still cheap to change. What a customer chose from a template reaches the factory as a short list of differences.
- **The circle that sets direction:** the "is" arrives sooner, with its basis, and bent less on the way up.
- **A newcomer:** the local words, who knows what, and why each ask exists, in the first week.
- **Each person:** their own book, which only they read.

## What stays out

- This folder describes public products from public sources and from copies installed on the machine it was written on ("here" and "this machine" in the files). It has been public since 2026-12-07.
- It never holds an employer's data, configuration, names or work. Which assistant may read a company's records is that company's rule. The vendor of each tool also has a say: since 2025 several limit how much an outside assistant may read through their interfaces (see the Slack and Glean files).
- A harness does not replace a vendor's own connector for assistants. Where one exists, "Speak to it" should point at it.

## Where things stand on 2026-12-07

- **An arriving agent is now told when to open a harness file.** [../AGENTS.md](../AGENTS.md), at the top of the repository, says it in one page. It has not been tried yet.
- **Published.** Everything here is public from this date.

## Where things stood on 2026-12-04

- **One harness file has been used on real records.** [Git](products/git.md) was read against three repositories whose commits were written by coding agents. Its table of the six things said what mattered. Its signs of hollow use came from people's habits and none of them showed; the file now lists what did.
- **Agents pointed at this repository did not open a harness file.** Two projects were started with one sentence pointing here. Their agents took up the theory and used no product or family file. Nothing in the repository's first file said when to open one.
- **The signs of hollow use need writing again for records that agents write.** The other product files have the same origin as Git's had.
- How the harness serves an assessment of a whole setting is in [../theory/theory.md](../theory/theory.md) under "Assessing a situation and contributing to it".

## Where things stood on 2026-11-26

The owner gave the word on 2026-11-26 to write a harness for every product in the registry. The run is complete for twenty of the twenty-one families. Family 21 (against opponents) is out of scope until the owner says otherwise.

- **1,297 product files and 20 family files.** [INDEX.md](INDEX.md) lists them by family and says how well each product was known: 46 checked at least in part, 49 known well, 300 in outline, 902 thinly.
- **Nearly all of it is recalled,** and each file says so under Status. A thin file is short on purpose: what kind of tool it is, how it differs from its family, and nothing invented.
- **106 probes in 46 files, all passing on this date.** They cover the tools installed on this machine and public registers that answer without an account. `check.py` runs them. `index.py` rebuilds the index and lists links to files that do not exist.
- **Names that are not products** (standards, frameworks, bodies, forms, makeshift tools) are covered in the family files.
- **What the run found** is gathered in [REGISTRY.md](REGISTRY.md) under "What few tools on this list keep". The project's dated log, which is kept privately, has one paragraph for each family.
- **Not done:** no file was checked against a commercial product; no vendor's documentation was read; the owner has not reviewed any of it; and no agent has yet used a harness file on real work.

## Where things stood on 2026-11-25

- Three harnesses. [StrictDoc](products/strictdoc.md) and [Git](products/git.md) were checked against the copies installed on this machine: 18 probes, all passing. [Jira](products/jira.md) was written from memory and says so.
- The first run of the checker failed one probe. The command was right and the probe had the wrong text. The tool's usage line settled it.
- [REGISTRY.md](REGISTRY.md) lists about 1,600 names (products, frameworks, standards) in 21 families, all recalled, with a first list of engines, the exchange standards, forms that outlast tools, the same loop in ten other trades, and eight things no tool on the list keeps.
- The aim is every product in the registry and beyond. Written from memory, a harness is about 1,500 tokens, so the products now in the registry come to about 2 million tokens of writing. The owner decides when to spend that.
- Next, cheapest first: harnesses for the other tools installed in this project (SysON and the SysML v2 interface, Papyrus, the project's own tool in [../presumably](../presumably/)). Then open-source tools that install without an account. Commercial tools need their real documentation or an installation. Reading public pages is costly (29 pages cost about 313,000 tokens on 2026-11-23), so ask the owner before a pass like that.
