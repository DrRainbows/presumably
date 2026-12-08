# StrictDoc

## Status

Checked on 2026-11-25 against version 0.30.4, the copy installed in this project's lab, by the probes at the end of this file and by reading the installed source. Lines marked (recalled) were not checked.

## At a glance

- **Family:** 3, needs and requirements. Open source.
- **Memory for:** asks, written as numbered requirement statements in plain text files, and the links between them. A second built-in grammar holds test results.
- **Engine:** none beyond a parser and a link checker. Its history comes from Git.
- **Speak to it:** a command line, and the text files themselves. No account and no server are needed.
- **Read this file when:** reading, writing or exporting `.sdoc` files, or moving requirements in or out as ReqIF or Excel.

## Made because

(recalled) Started around 2020 as an open-source answer to the requirements databases, following the earlier tool Doorstop: keep requirements as text files under version control so they can be reviewed and changed the way code is. The buyer it has in mind is a software or embedded team that must show traceability and will not pay for, or cannot script, a database tool.

## What it holds

Read from the installed source (`backend/sdoc/models/document_grammar.py`, `commands/export.py`):

- A project is a folder of `.sdoc` text files. Each file is one `[DOCUMENT]` with a `TITLE` and options such as `PREFIX`.
- Default element types: `SECTION`, `TEXT`, `REQUIREMENT`.
- Default fields of a `REQUIREMENT`: `UID`, `LEVEL`, `STATUS`, `TAGS`, `TITLE`, `STATEMENT`, `RATIONALE`, `COMMENT`, and `MID` when enabled. None is required by default. `STATUS` is free text.
- Default relations: `Parent` and `File`; `Child` when enabled. A relation can carry a role name (seen in the source, not tried).
- A document can declare its own grammar with other element types and fields, or import one from a file (seen in the source, not tried).
- A second built-in grammar, for test reports, has a `TEST_RESULT` element: `UID`, `TEST_PATH`, `TEST_FUNCTION`, `DURATION`, `STATUS` (required), `TITLE` (required), `STATEMENT`.
- Source files point at requirements with `@relation(UID, scope=...)` in a comment. StrictDoc's own source does this.

**Ask the tool what it holds:** `strictdoc export <folder> --formats=json --output-dir <out>` writes every document, node and field as one JSON file (ran on the lab's requirement documents on 2026-11-25).

## The six things

| Thing | In StrictDoc |
|---|---|
| Kind (ask, promise, report) | By element type only. `REQUIREMENT` is an ask and `TEST_RESULT` is a report. There is no promise. A plan to test has no type of its own, so it gets stored as a `REQUIREMENT`: this project's own files do that. |
| Who, and with what authority | Not held. Who comes from the Git commit. Authority comes from nowhere. |
| When | Not held. From the Git commit. |
| Basis | `RATIONALE`, optional. The `Parent` relation. |
| What it answers | `Parent` and `Child` relations between nodes. `File` relations and `@relation` markers to code and tests. |
| Who may read | Not held. Whoever can read the folder. |

## Exits

None are named. `STATUS` is free text, there is no state machine and no approval step. A requirement with no test, or a failing test, shows up in the traceability and coverage pages. Nothing in the tool records what was decided about it. A changed ask is a Git commit.

## Engine

A parser that rejects malformed files, checks that every `UID` is unique and every relation points at something, and builds the traceability pages. It can show what changed between two Git revisions (`--generate-diff-git`). No computation on the content itself.

## Speak to it

Version 0.30.4. Each line is covered by a probe unless marked.

| To do this | Run |
|---|---|
| See the version | `strictdoc version` |
| Build the readable pages | `strictdoc export <folder> --output-dir <out>` |
| Export another form | add `--formats=` with one or more of `html`, `html2pdf`, `markdown`, `rst`, `json`, `excel`, `reqif-sdoc`, `reqifz-sdoc`, `sdoc`, `doxygen`, `spdx` |
| Bring in ReqIF or Excel | `strictdoc convert <input file> <output folder>` (the format is taken from the file's extension) |
| See what changed between two revisions | `strictdoc export <folder> --generate-diff-git "HEAD^..HEAD"` |
| Export only some nodes | `--filter-nodes <query>` (the option exists; its query syntax was not tried) |
| Give ids to nodes that lack one | `strictdoc manage auto-uid <folder>` |
| Browse and edit in a browser | `strictdoc server <folder>` (this project uses port 5111) |

Three things an agent working from memory will get wrong:

- There is no `strictdoc import` and no `strictdoc passthrough` in this version. `convert` and `format` took their places. The assistant remembered the old names when it began this file.
- The help text calls `strictdoc_config.py` the preferred config file and `strictdoc.toml` legacy.
- The tool's own one-line description of `export` reads "Print the version of StrictDoc." That is a slip in the help text. `export` exports. A run tells more than a description.

Documentation: https://strictdoc.readthedocs.io/en/stable/ (the address the tool prints; not read for this file).

## Same thing elsewhere

| The thing | Also held in | What crosses |
|---|---|---|
| A requirement | DOORS, Jama, Polarion, Codebeamer, a SysML model, a spreadsheet | ReqIF (`reqif-sdoc`, `reqifz-sdoc`), Excel |
| Who changed it and when | Git | the commit |
| A baseline | Git | a tag |
| A test result | the test runner's own report | the test-report grammar |
| The code that answers a requirement | the source files | `@relation` markers |

In this project's lab the `.sdoc` files are generated from a Papyrus model by a script, so the model and the text hold the same requirements twice.

## Patterns frozen in

G3 (a name that does not change: the `UID`), C2 and C3 (an ask points up to its parent and across to its check), G8 (point, do not copy), G5 and C5 by way of Git.

The practice it was made to carry: one requirement per statement, each with a stable id, each traced up to what it serves and across to the code and tests that answer it, and every change reviewed as a change to text.

## Hollow use

Signs visible in the files themselves:

- `STATUS: Approved` with no person and no date behind it. This project's files have that, because a script wrote them.
- `RATIONALE` empty on every requirement.
- `Parent` links added until the coverage page reads 100 percent.
- Verification written as free text in `COMMENT`, where no check can read it. This project's files do that too.

## Used for what it was not made for

- Test cases stored as `REQUIREMENT` elements, with "verifies" stored as a `Parent` relation (this project, seen 2026-11-25).
- Any list of numbered statements with links between them: decisions, risks, actions (the assistant's expectation, not seen).

## Skip

The web editor, PDF export and the browser driver it downloads, the desktop launcher, MathJax, and the flags about parallel work. To read or write requirements an agent edits the text files and then runs `export` to check them.

## Without it

Everything StrictDoc does is memory and link checking: numbered statements, their links, a check that ids are unique and links point at something, and pages that show the chains. An assistant holding one plain record does all of that. This project's own ledger tool imported the same seven requirements from the model and reported the same two as open.

What would still be needed with StrictDoc gone: a person behind each requirement and each approval, which StrictDoc does not hold now either; and, where a customer and a supplier must both accept one set of requirements, a copy that both can read, which today is the ReqIF file.

## Probes

```probes
strictdoc version => 0.30
strictdoc --help => convert
strictdoc --help => format
strictdoc --help =!> passthrough
strictdoc --help =!> import
strictdoc export --help => --formats
strictdoc export --help => --generate-diff-git
strictdoc export --help => --filter-nodes
strictdoc convert --help => --reqif-profile
strictdoc manage --help => auto-uid
```
