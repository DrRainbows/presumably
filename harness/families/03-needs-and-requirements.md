# 3. Needs and requirements

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. One member, StrictDoc, was checked against an installed copy (see [its file](../products/strictdoc.md)). Nothing else here was checked.

## At a glance

- **Memory for:** asks. What a thing must do or be, stated one at a time, each with an id, with the chain from each ask up to the want it serves and across to the check that answers it.
- **Its part of the loop:** the ask, and the links between steps. The promise (who said they would meet it), the report (the result of the check) and the acceptance (the asker agreeing it was met) are held weakly or in other tools.
- **Engine:** very little. A flag on a link when one end changes, frozen versions and their comparison, and counts of what is linked. A few members compute more and their files say so.
- **Who uses them:** systems engineers and requirements managers in contract and regulated work: aerospace, defense, rail, road vehicles, medical devices. Everyone else keeps requirements in documents, spreadsheets or a tracker.
- **Read this file when:** a tool of this family is in play, or a requirement turns up in any other form.

## Made because

A customer and a supplier need a list that each can point at, sentence by sentence, when they argue about whether the thing delivered is the thing asked for (pattern B7). Documents did that until they grew too long to check by reading: thousands of "shall" sentences, each needing a place in the design and a test. The first databases came out of defense and aerospace programs around 1990.

Regulators later did for the safety trades what customers did for contracts. The rules for airborne software (DO-178C), road vehicles (ISO 26262), rail (EN 50128) and medical devices (IEC 62304, the FDA's design controls) each demand that the chain from requirement to test be shown, and each created buyers. So most of the family is bought because someone outside the team demands proof of the chain (pattern A7). The record is kept for a reader who is not doing the work, which is where hollow use is most common.

## What these tools hold

- **A requirement**, also called object, item, work item or artifact: an id, a text, and attributes such as type, status, priority, owner, verification method and the part it is allocated to. The text is often rich, with tables and pictures, because the tools grew out of documents.
- **A container that keeps reading order:** module, specification, document, set. Readers need the order and the heading numbers; links need the ids. Whether a tool treats the document or the single row as the primary thing is the main difference between members.
- **Links with a type and a direction:** down the levels (satisfies, derives from, refines) and across to checks (verified by). Most tools let an administrator define more.
- **A flag on a link** when one of its ends has changed since the link was last looked at ("suspect"). This is the family's one piece of machinery of its own.
- **A baseline:** a frozen, named version of a container, signed in some tools.
- **History per item:** who changed which attribute, from what to what, and when.
- Often also test cases and results, risks, change requests and reviews with signatures. The members sold as "application lifecycle management" hold all of these in one store.

**Ask the tool what it holds.** Item types, attributes and link types are set up differently in every installation. Read those definitions before reading any requirement.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Asks, almost only. A test case is a plan to check, and a test result (a report) is present only where test management shares the store. A promise is not held: an allocation says who should meet the requirement, not that anyone said yes. A need and a requirement are told apart by level or type, by habit. |
| Who, and with what authority | Author and last editor come from the login. Authority to approve is a role in a workflow, or a right to make a baseline. Whether the asker agreed is usually outside the tool, in a signed document or the minutes of a review. |
| When | Every change has a time. The date by which the requirement must be met is in the schedule, not here. |
| Basis | A rationale attribute, mostly empty. A link to the parent. A reference to a source document. |
| What it answers | The parent link. This is what the family is best at. |
| Who may read | By project or container, sometimes by item or attribute. Work under export control is commonly kept in a separate database. |

## Exits

These tools hold the ask, so their words for states are about the ask: proposed, in review, approved, rejected, deferred, obsolete, deleted. Where they hold verification, it reads not run, passed, failed.

When a check fails, the four exits land in four places:

| Exit | Where it is recorded |
|---|---|
| The report was wrong | the test tool, as a retest |
| The thing was fixed | the design and build tools, then a new result |
| The ask was changed | here, and held well: a change request, a new version, a comparison of baselines |
| The difference was accepted | usually another system (quality or configuration), as a waiver, deviation or concession; here at most an attribute |

Staying open has a convention and no field: "TBD" and "TBR" written in the text, sometimes with a list of them kept by hand (pattern G9). Deferral is a status or a move to a later release.

## Engine

- The suspect flag: a change at one end of a link marks the link, one step away. It does not travel further by itself.
- Baselines, and the comparison of two of them.
- Coverage: the share of requirements that have a child, or a test.
- In some members: reuse of one requirement in several product variants, and scoring of the wording against rules.

No member checks the content. That budgets add up, or that two requirements do not contradict each other, takes a model (family 4) or an analysis (family 5).

## Speak to them

- **Kinds of interface:** a web interface returning JSON or RDF (Jama, Polarion, Codebeamer, DOORS Next), a scripting language inside the client (DOORS), plain text files (StrictDoc, Doorstop, Sphinx-Needs), and exports as ReqIF, Word, Excel, CSV and PDF.
- **Two ids are usual.** One is permanent. The other is for people and can change: a heading number, or a position in the document. Quote the permanent one.
- **Text comes back as rich text** in XHTML or the tool's own format. Ask for plain text where it is offered, and expect tables and embedded pictures in old data.
- **Deleted is often a flag.** Several members keep deleted items until someone purges them. Check whether a query returns them.
- **ReqIF is what crosses a company boundary.** It carries items, attributes, types and links. It does not carry history, and a round trip works only if both sides keep the ids.

## Same thing elsewhere

One requirement commonly exists in all of these at once:

| Where | As what |
|---|---|
| the customer's specification and the contract | a sentence in a PDF or Word file, with a paragraph number |
| the requirements tool | an item |
| the system model | a requirement element with satisfy and verify relations |
| the test tool | the thing a test case covers |
| the tracker | an epic or a story |
| the compliance matrix sent to the customer | a row in a spreadsheet |
| the review | a line on a slide |

What crosses between them: ReqIF between requirements tools; links by address under OSLC, which point and do not copy (pattern G8); products that copy items both ways between tools (family 18); and, most used of all, an Excel export typed back in by a person (pattern F11).

## Patterns frozen in

C2 (a promise makes asks one level down: the levels and the links between them), C3 (every ask says how it will be answered: the verification method and the link to a test), G2 (one fact, one sentence), G3 (a name that does not change), C5 (freeze it, then change it on purpose: baselines and change requests), F8 (line of sight to the want: the trace upward), C1 (say what it is for: the rationale), G1 (shall, will, is) in the wording only, and G9 (unknown is a value) by the TBD convention only.

The practice the family was made to carry: each ask stated once, singly, in a form that can be checked, with its reason; agreed with whoever asked; frozen; changed only on purpose, after looking at what the change does to the asks below it and the checks beside it; and answered by a check whose result goes back to the asker.

## Hollow use

Signs visible in the data:

- Full trace coverage reached shortly before a review. Many links made in one sitting by one person; links whose two ends share no words; one parent with a hundred children.
- Rationale empty, or the statement said again.
- One verification method for nearly everything.
- Suspect flags cleared by the hundred within a minute, or never cleared and standing in thousands.
- Child requirements that are the parent's text with the subject swapped.
- "Approved" with no baseline and no review behind it. Baselines made only on the eve of a milestone.
- TBDs with no owner and no date, and a count of them that does not fall.
- The database trails the document: the real edits happen in a Word export passed round by mail, and someone imports the result.
- Requirements untouched for years beside a design that changed. The chain is intact and nobody is asking any more.

## Used for what it was not made for

Risk registers, interface documents, test procedures, compliance matrices with one row per clause of a standard, hazard logs, lists of contract deliverables, lessons learned. A module is a table with ids, history and links, and that is the nearest form to hand (pattern G11).

## Frameworks and standards

- **ISO/IEC/IEEE 29148:** what one requirement and a set of requirements should have (necessary, unambiguous, singular, verifiable, complete, consistent) and what a specification should contain.
- **The INCOSE Guide to Writing Requirements:** rules for wording. The wording checkers are built on it.
- **EARS**, the Easy Approach to Requirements Syntax (Mavin and others at Rolls-Royce, 2009): five sentence shapes. Always: "The system shall". Event: "When ..., the system shall". State: "While ...". Unwanted behaviour: "If ..., then ...". Optional feature: "Where ...".
- **ReqIF** (Object Management Group; it began in the German car industry): an XML format for passing requirements between companies. Files end in `.reqif` or, zipped with attachments, `.reqifz`.
- **OSLC**, Open Services for Lifecycle Collaboration: a way for tools from different vendors to link to each other's items by web address and show a preview, without copying.
- **The rules that demand the chain:** DO-178C, ISO 26262, EN 50128, IEC 62304, the FDA's design controls (21 CFR 820.30), NASA's NPR 7123.1, the European space standards (ECSS-E-ST-10-06), and MIL-STD-961 for the form of a specification.

## Skip

Dashboards, document styling, and the screens for voting in reviews. For most work an agent needs item types, items, links, history and baselines.

## Without it

Everything here is memory and the checking of links, and fits one plain record. The suspect flag is a comparison of two times and can be computed when wanted (pattern G7).

What would still be needed: a person behind each ask, and their authority to ask; the asker's agreement, which these tools mostly do not hold now; a frozen copy that both customer and supplier accept; and someone who answers to the auditor for the chain.

## A member with no harness

Ask it, reading only:

1. Which item types, attributes and link types are defined here?
2. One container with its items in order.
3. The links of one item, in both directions.
4. The history of one item.
5. The baselines.

Then settle four things before trusting any answer: which id is permanent; how a deleted item appears; where status lives and what its values mean in this installation; and whether what you read is the live data or a baseline.
