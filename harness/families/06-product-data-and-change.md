# 6. Product data, configuration and change, version control

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. One member, Git, was checked against an installed copy (see [its file](../products/git.md)). Nothing else here was checked.

## At a glance

- **Memory for:** what the thing is, exactly. Every part, file and document that defines it, at every version; which versions go together; and each change from one state to the next, with who approved it.
- **Its part of the loop:** the frozen promise ("this is the design"), which on release becomes an ask to everyone downstream ("build to this"). And the loop of change, which this family keeps better than any other keeps anything: someone asks for a change, it is assessed, people entitled to decide do so, it is carried out, and the result is released.
- **Engine:** working out which version of everything goes with which; comparing and merging; names computed from content; finding everywhere a thing is used. In the tools that hold computer systems as text, a machine compares what was declared with what exists and closes the difference.
- **Who uses them:** every engineer and developer, daily, plus configuration managers and document controllers.
- **Read this file when:** a part number, a revision, a drawing, a repository, a package version, a controlled document or a change order is in play.

## Made because

Nobody can build, buy, test or repair a thing unless everyone means the same thing by its name. On paper that was a drawing number, a revision letter, a vault, and a change order signed by a board; the discipline was written down for military programs in the 1950s and 1960s. When drawings became CAD files in the 1980s the vault became software, and in the 1990s it took on the bill of materials and the change process.

Software had the same need and met it differently, because text can be compared and merged: one line of tools from the 1970s to Git in 2005. The hosting services added a form for proposing a change and having it reviewed. Registries of built packages appeared when strangers began to depend on each other's builds. Document control systems serve trades that must prove which procedure or drawing was in force on a given day: drug makers, builders, operators of plants. And when servers became things created by a call to a cloud provider, their configuration became text under version control too.

## What these tools hold

Six kinds of member, one skeleton:

| | The item | Its versions | The change record |
|---|---|---|---|
| Product data | a part or document number | revision letters, and an iteration for each save | problem report, change request, change order |
| Version control | a path in a repository | commits | the commit and its message |
| Hosting | a repository | branches and tags | the pull request or merge request, with its reviews |
| Package registries | a package name | version numbers | the publication of a version |
| Document control | a document number | versions with a status | a review and approval, or a transmittal |
| Systems as text | a declared resource | each applied state | a plan and its application |

Common to all:

- **A lifecycle state** on each version: in work, in review, released, superseded or obsolete, under each tool's own words.
- **Structure:** what is made of what. A bill of materials with quantities, a list of dependencies, a tree of folders. And its reverse, where a thing is used.
- **A named set of exact versions:** baseline, tag, release, lock file. In product data, also the rule for from when or from which unit a change applies (effectivity).
- **Locks** for files that cannot be merged, which is nearly everything except text.
- **History,** which is stronger here than in any other family.

**Ask the tool what it holds.** Before reading any item, learn how many levels of version it has, what its states are, and what "the current one" means here.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Closest to explicit of any family, through the lifecycle state. A change request is an ask. An approval is a decision. A released revision is an ask on everyone downstream. A commit is a report that the files are now so. |
| Who, and with what authority | The best kept: named approvers by role on each change, signatures where the law asks for them, rules about who must review which paths before a merge. |
| When | Every action is dated. This is also the one family that keeps from when a statement applies (an effective date, a serial number, a lot), apart from when it was written. |
| Basis | The reason typed on the change, a link to a problem report or issue, a commit message, the computed difference. Often thin. |
| What it answers | A change points at the items it affects and at the report that prompted it. A revision points at the one it supersedes. A package points at what it depends on. |
| Who may read | By vault, project or repository. Product data systems also carry export-control and ownership marks on single items. |

## Exits

For a requested change: approved, rejected, deferred or on hold, cancelled, duplicate.

For a part that does not match its design, this family or the quality system (family 11) holds three of the four exits by name: rework to the drawing (the thing is fixed), a change order that alters the drawing (the ask is changed), and a deviation before the fact or a waiver after it (the difference is accepted, for a stated quantity or time).

Staying open: change requests on hold, marked-up drawings waiting to be incorporated, proposed changes left unreviewed.

## Speak to them

- **Product data:** a web interface on each (often OData), with the bill of materials exported as CSV or Excel and neutral copies of the files (PDF, STEP) for people outside.
- **Version control and hosting:** a command line, and for hosting a web interface and a command-line client.
- **Registries:** plain web addresses that return JSON.
- **Document control:** a web interface each, and in older systems a query language.
- **Systems as text:** a command line that can show what it would change without changing it.

Things an agent gets wrong in any member:

- **Mixing the levels of version.** A part number names the thing for good. A revision is a released change. An iteration or commit is one save. Ask which is meant.
- **Taking "latest" for "current".** The latest save, the latest released revision, and the revision in force for a given unit or date are three different answers.
- **Trusting a name with a version in it.** A file called `bracket_revC.pdf`, a tag called `latest`, a branch called `release`: each is a name that can be moved. Use the identifier the tool computes or locks.
- **Reading one bill of materials as the bill of materials.** Design, manufacturing and service each keep their own breakdown of the same product (pattern B3).

## Same thing elsewhere

One part commonly exists as: an item here; a material record in the resource planning system, with its own revision level; a CAD file; a PDF of the drawing in a supplier's mailbox; a line on a purchase order; a serial-numbered record of what was actually built; a spare in the maintenance system; and a row in someone's spreadsheet, which is very often the copy people trust.

What crosses: a transfer of items and bills to the planning system on release, often nightly and often by hand; packages of PDFs and neutral CAD files to suppliers; change notices by mail; lock files and checksums between build systems.

## Patterns frozen in

C5 (freeze it, then change it on purpose), G3 (a name that does not change), G5 (nothing erased), C6 (which definition, which unit, as of when), C15 (everything is a version of something older), C7 (a gate before each step you cannot undo: release), E12 (a second pair of eyes: review and approval), B5 (one who answers: the owner of an item, the chair of the board), G8 (point, do not copy: a bill of materials line), C17 (template and choices: options and variants), D9 (let a machine make the check that recurs), and in the tools for systems as text, E1 (the loop) run by a machine.

The practice the family was made to carry: name every item so it cannot be confused; freeze what others depend on; change it only by a recorded decision of people entitled to make it, after looking at everything the change touches; give a new number, not a new revision, when the changed part can no longer stand in for the old one; make sure everyone downstream gets the new state; be able to say at any moment what any one unit is made of; and check now and then that the record and the thing agree.

## Hollow use

Signs visible in the data:

- Change orders approved by every approver within minutes. One person approving on behalf of several. The fast route used for everything.
- Reasons that say "updated per engineering" or "see markup".
- Revisions released in bulk at each milestone and hardly at all between, so the vault trails the designers' own disks.
- A part changed in a way that breaks interchangeability with no change of number.
- The same waiver or deviation granted again and again for one characteristic, in place of a change to the drawing (patterns D7 and E9).
- Files checked out and locked for weeks.
- The spreadsheet bill of materials edited first and the system updated after the build.
- Proposed code changes approved in seconds; a required check that never fails; administrators merging past the rules.
- Systems changed by hand in a console and never brought back into the text, and plans applied unread.
- Dependencies pinned years ago and never looked at again.
- Procedures marked effective that nobody was trained on, or acknowledged by everyone in one batch.

## Used for what it was not made for

Product data systems as task trackers and dumping grounds for documents. Version control for documents, requirements, data sets and laws. Shared folders as product data management. Registries as file servers. The tools for systems as text pointed at anything with an interface: user accounts, repositories, dashboards.

## Frameworks and standards

- **EIA-649:** configuration management as five functions: planning, identification, change management, status accounting, and verification and audit. The reference in United States defense work. **ISO 10007** says the same in fewer pages.
- **CMII:** a commercial school of configuration management with courses and certificates. Its marks on the tools are the "closed-loop" change process and the split between fast-track and full-track changes.
- **STEP (ISO 10303):** neutral exchange of product data. Part AP242 carries 3D geometry, its tolerances and notes, and the product structure.
- **The interchangeability rule** (form, fit, function): if the changed part cannot replace the old one everywhere, it gets a new number. **Semantic versioning** is the same rule for software: a change that breaks users raises the first number.
- **For software supply:** lists of what a build contains (SPDX, CycloneDX) and signed statements of how it was built (SLSA, Sigstore).
- **For records that the law reads:** 21 CFR Part 11 on electronic records and signatures; ISO 19650 for construction information, with its states work in progress, shared, published and archived.

## Skip

Viewers, visual workflow designers, dashboards. For most work an agent needs items, versions, states, structure, where-used, change records and history.

## Without it

The memory fits a plain record that keeps every version; Git shows that. Comparing, merging and working out which versions go together are computation.

What would still be needed: the decision on each change, by people entitled to make it, who stand behind it; one copy that customer, supplier and regulator all accept as the released design; an audit that the built thing matches the record, which only looking at the thing can give; and locks, for as long as some content cannot be merged.

## A member with no harness

Ask it, reading only:

1. How does it name an item and its versions, and how many levels of version are there?
2. What are the lifecycle states, and who may move an item between them?
3. What does "current" mean here: latest, latest released, or in force for a date or a unit?
4. What does a change record contain, and who approved one recent change?
5. The structure of one item, and where that item is used.
6. The history of one item.
