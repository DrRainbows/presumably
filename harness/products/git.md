# Git

## Status

Checked on 2026-11-25 against git 2.53.0 for Windows on this machine, by the probes at the end of this file and by a throwaway repository made for the purpose. Lines marked (recalled) were not checked.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** every past state of a folder of files, who recorded each state and when, and how the states descend from one another.
- **Engine:** names computed from content, so a name can never come to mean different content; merging of two lines of work; search through history.
- **Speak to it:** a command line. Everything is local and works offline.
- **Read this file when:** asked what changed, who changed it, when, or which change introduced something.

## Made because

(recalled) Written in 2005 for the Linux kernel, when the tool that project had been using was withdrawn. The work was thousands of contributors with no shared employer, each holding a full copy, and a maintainer who decides what is accepted. So it is memory for a loop between strangers (pattern B7): offer a change, have it reviewed, see it accepted or not.

## What it holds

Seen by printing the stored objects of a throwaway repository:

- **Commit:** a snapshot of all files, its parent commits, an author with name, mail address and time, a committer with the same, and a free-text message.
- **Annotated tag:** a name for one commit, with who tagged it, when, and a message. This is a baseline.
- **Note:** free text attached to a commit afterwards, without changing the commit.
- **Branch:** a movable name for a line of work. Nothing shared records who moved it or when (recalled).

**Ask the tool what it holds:** `git cat-file -p <commit or tag>` prints any object exactly as stored.

## The six things

| Thing | In Git |
|---|---|
| Kind (ask, promise, report) | Not held. A commit says "the files are now this". Whether that is an ask, a promise or a report is in the message, by habit. |
| Who, and with what authority | Author and committer, as typed into the settings. Anyone can type any name; proof needs a signature (recalled). Who may accept a change into a shared branch is not in Git. Hosting services add it (recalled). |
| When | Author time and commit time, from the writer's own clock. |
| Basis | The parent commits and the message. A line such as `Refs: ...` in a message is stored as plain text (seen). |
| What it answers | Its parents, which it replaces. A link to an issue or a requirement is text, by habit. |
| Who may read | The whole repository or nothing. |

## Exits

For a proposed change: merged, which is acceptance; not merged, about which Git records nothing; reverted, which adds a new commit that undoes an earlier one and leaves the earlier one in the history. The states "open", "merged" and "closed" belong to hosting services (recalled).

Nothing is erased by default, and that is a habit, not a guarantee: history can be rewritten and forced onto a shared copy, and commits that nothing points at are deleted in time (recalled). Pattern G5 holds on a shared branch only where rewriting is forbidden.

## Engine

- Content addressing: the name of every object is computed from its content.
- Merge of two lines of work that share an ancestor.
- Search through history: which change last touched each line (`blame`), when a piece of text entered or left (`log -S`), and a halving search for the change that introduced a fault (`bisect`). `bisect` is pattern D6, asking why, done by a machine.

## Speak to it

Git 2.53. "Ran" means run on the throwaway repository; the rest are covered by probes or marked.

| To do this | Run |
|---|---|
| What changed, by whom, when | `git log --format="%h %an %ad %s" --date=short -- <path>` (ran) |
| The stored form of anything | `git cat-file -p <commit, tag or tree>` (ran) |
| Who last changed each line | `git blame <file>` |
| Which change introduced a fault | `git bisect start`, `git bisect bad`, `git bisect good <commit>`, then mark each step, or `git bisect run <test command>` |
| When a piece of text entered or left | `git log -S "<text>"` |
| Name a baseline | `git tag -a <name> -m "<why>"` (ran) |
| Add a remark later | `git notes add -m "<text>" <commit>` (ran) |
| Undo without erasing | `git revert --no-edit <commit>` (ran) |
| Short usage of a command | `git <command> -h` (ran; it exits with code 129, which is normal) |

One thing an agent will get wrong on Windows: `git <command> --help` opens a page in the web browser and prints nothing useful to the terminal (recalled, not run here). Use `-h`.

## Same thing elsewhere

| The thing | Also held in | What crosses |
|---|---|---|
| A version of a file | a revision in a product data tool; a version in a document store | nothing standard; files are copied |
| A baseline | a release in a requirements or product data tool | the tag name, by habit |
| A proposed change with its review | an engineering change request; a pull request on a hosting service | nothing standard |
| Who and when, for tools that keep their records as text | StrictDoc, Doorstop, documentation and infrastructure kept as code | the commit |
| The reason for a change | an issue in a tracker | the issue's key typed into the message |

## Patterns frozen in

G5 (nothing erased), G3 (a name that does not change), G4 in part (who and when, not the basis), C5 (freeze it, then change it on purpose), B7 (a loop between strangers), D6 through `bisect`. E12 (a second pair of eyes) is added by hosting services.

The practice it was made to carry: small changes, each with a stated reason, each read by someone else before it joins the shared line, and a shared line that always works.

## Hollow use

Signs visible in the history:

- Messages that say "update" or "fix" and nothing else.
- One very large commit a week.
- Reviews approved within seconds of being asked for.
- History rewritten so that it reads cleanly and no longer says what happened.
- A repository used as a backup folder.

Those signs come from people's habits. In three repositories whose commits were written by coding agents (read 2026-12-04 with `git log`) none of them showed: no subject had fewer than three words, and the median was 18. What showed instead:

- Every commit carries one person's name, because the agent commits with that person's settings. The author field says whose settings were used. It does not say who wrote the change.
- Subjects that state a counted result (a number of passing tests, of findings resolved) with no line that points at the run. In one repository this was 117 of 355 subjects. In a repository whose rules ask for a `Refs:` line, all 4 subjects that state a count have one.
- More than a hundred commits in a day from one author, about one every twelve minutes.

## Used for what it was not made for

(recalled) Documents, requirements, definitions of servers and networks, a city's published laws, data sets, wikis, password stores. It does badly with large files that cannot be compared as text, such as design models: it stores them and can neither merge them nor show what changed.

## Skip

Nearly all of its commands. To read history an agent needs `log`, `show`, `diff`, `blame`, `cat-file` and `bisect`.

## Without it

The memory (every past state, who recorded it, when) fits in one plain record. The engine is small and fully described in public, so an assistant could write it again. Nothing about it needs the product.

What would still be needed with Git gone: a history that people who do not trust each other can each verify for themselves, which is what names computed from content give; and a person who decides what is accepted into the shared line.

## Probes

```probes
git --version => git version 2.
git help -a => bisect
git help -a => notes
git help -a => worktree
git bisect -h => bisect
git log -h => usage
git cat-file -h => usage
git revert -h => edit
```
