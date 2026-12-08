# 16. Speech: documents, slides, spreadsheets, mail, chat, meetings

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Several members are installed on this machine, and their files say what was seen (Excel, LaTeX, Sphinx, the PDF tools, Claude Code). Nothing else here was checked.

## At a glance

- **Memory for:** what people say to each other, in writing and aloud. Every ask, promise and report starts here or passes through here, and most never go anywhere else.
- **Its part of the loop:** all of it, unmarked. One mail can hold an ask, a promise, three reports and a decision in a single paragraph, and nothing in the tool says which is which.
- **Engine:** almost none on the content, with two exceptions. The spreadsheet recalculates. And since about 2023, language models read and write the content: summaries, drafts, answers drawn from the whole store.
- **Who uses them:** everyone, all day.
- **Read this file when:** anything is in a document, a slide, a spreadsheet, a mail, a chat, a meeting or a wiki. That is nearly always.

## Made because

Speech comes before every other tool, and writing is speech that is kept. The office programs copied the paper forms that organizations already ran on: the memo, the ledger sheet, the slide, the internal mail, the telephone, the meeting. Each made its form cheap to produce and to copy.

Because these tools impose no structure, anything can be put into them, and so everything is. A loop that has no tool of its own lands in the nearest form to hand (pattern G11), and the nearest form is always one of these. The largest share of an organization's asks, promises and reports is here, in sentences.

## What these tools hold

- **A document:** text with headings, tables and figures; comments; suggested changes, each with an author and a time; a history of versions; a sharing setting.
- **A spreadsheet:** cells holding values and formulas. Very often used as a list of items with columns for an id, an owner, a status and a date, which is the skeleton of every tool, built by hand.
- **A slide deck:** pages with a title, a few phrases and pictures. This is the form in which decisions are asked for and status is reported upward.
- **A message:** a sender, recipients, a time, a subject, a body, attachments, and a link to what it replies to. In chat: a channel, threads, mentions of people, and reactions.
- **A meeting:** an invitation (who, when, what about), the talk itself, and afterwards notes and a list of actions. Increasingly also a recording, a transcript and a machine-written summary.
- **A page** in a wiki: a document with an address, a place in a tree, and links to and from other pages.
- **A board:** notes and shapes arranged in space, where nearness carries the meaning.

**Ask the tool what it holds.** For each: what is the unit (a message, a page, a file, a cell), what is its lasting address, who can see it, and where is its history.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Not marked. The reader works it out from the wording. A few forms mark it by convention: an "action" in minutes, "for decision" at the head of a memo, a tag in a subject line. A language model can read kind from wording, which no earlier software could. |
| Who, and with what authority | The sender or author is recorded reliably. Authority comes from the person's position and is not in the record, except as a signature block or "on behalf of". The copy line shows who was told. |
| When | Sent and modified times. In a document, the last-modified date hides when each sentence was written; the version history has it. |
| Basis | Attachments, links, quoted text. Often "as discussed". |
| What it answers | For a message, the reply link and the quoted text. For a sentence in a document or a number on a slide, nothing: once copied, it has no way back to its source. |
| Who may read | Recipients, members of a channel, the sharing settings of a file. Often wider than anyone intended. |

A mail, by its header standard of 1982, already carries five of the six: who, when, to whom, in reply to what, with what attached. Only the kind is missing.

## Exits

None are named. A thread stops. Silence is the commonest end of a loop in this family, and it cannot be read: it may mean agreement, refusal, or that the message was never seen. The standing mismatch lives in unanswered messages. "Closing the loop" is this family's own phrase for what it lacks.

People invent markers where the tools give none: a thumbs-up for "seen", an eyes symbol for "I am looking at it", a tick for "done".

## Speak to them

- **Microsoft 365:** one interface, Microsoft Graph, reaches mail, calendars, files, chats, meetings and notebooks. It can act with one person's own access, seeing what that person may see.
- **Google Workspace:** an interface per product, under one sign-in.
- **Files:** Word, Excel and PowerPoint files are zip archives of XML, and open libraries read them. PDF is fixed pages and gives up its text less cleanly.
- **Chat and meeting tools:** an interface each. Vendors increasingly limit how much an outside program may read in bulk.

Things an agent gets wrong:

- Reading a spreadsheet's values without its formulas, or the reverse; missing hidden rows, sheets and columns; missing that a cell's colour was carrying the status.
- Reading a document's final text and missing the suggested changes and comments, where the real argument was.
- Quoting a heading number that exists only on screen, because the numbers are generated and are not in the text.
- Trusting the quoted part of a mail thread, which anyone in the chain could have edited.
- Treating a link as the version that was sent. A link shows the file as it is now.
- Mixing time zones in calendars.
- Taking a machine-written meeting summary for what was decided. It reports what was said, and may promote a passing suggestion to a decision.

## Same thing elsewhere

Everything. Every record in every other family has copies here: the requirement in a specification document, the schedule on a slide, the bill of materials in a spreadsheet, the nonconformance argued over in mail, the decision made in chat. These tools hold the second and third copy of everything and the only copy of most things. When a person carries something between two systems (pattern F11), they carry it through one of these.

## Patterns frozen in

F2 (write it where you will find it), F4 (say it back), F5 (one picture everyone can see: the slide, the whiteboard), F6 (nested clocks: the daily, weekly, monthly and quarterly meeting), F7 (know who knows: the directory, the mention), C13 (decide once, write why: the memo), B6 (authority runs down, work runs across: the copy line, the channel), E10 (bad news travels slowly upward) and E11 (the record serves the reader with power), both at home on the status slide, and G11 (the loop lands in the nearest form), for which this family is the form.

The practice the family was made to carry: say plainly what is asked, of whom, by when; say back what you understood; write down what was decided and why; put it where the people who need it will find it; and close what you open.

## Hollow use

Signs visible in the data:

- A status that is green every week until the week it is red. The same slide passed upward with its wording softened at each level; comparing the versions shows it.
- Meetings that end with no decision and no action. An action list read out unchanged week after week. Minutes that record who came and not what was decided.
- Asks addressed to nobody ("can someone") with no date. Copy lines that grow with each reply. Threads in which everyone answered and the question was not.
- Decisions made in a private chat that the people affected never see. A reaction taken as approval.
- A tracker that only its author updates. Typed-in numbers where formulas were. Six files named "final".
- Template sections filled with "not applicable". Review by silence: "approved unless I hear otherwise by Friday".
- Wiki pages last edited years ago at the top of every search, and one copy of "how we do it" per team.
- The notes from a workshop photographed and never typed up.
- Every meeting transcribed and summarized, and the summaries unread. Actions extracted by a machine and assigned to people who never agreed.
- Finished-looking text with nothing behind it; a reply written by one model and summarized by another.

## Used for what it was not made for

The spreadsheet as database, tracker, requirements tool, schedule, bill of materials, risk register and customer list. Slides as the engineering record and as the report itself. Mail as file transfer, task list, archive and approval system. Chat as a ticket queue. A wiki as a database. Shared folders as a product data system or a quality system.

## Frameworks and standards

**Forms that are older than any tool, and outlast each:**

- **The memo:** to, from, date, subject, and the purpose first. One large company replaced slides with six-page written memos read in silence at the start of each meeting.
- **Minutes:** who was present, what was decided, and the actions.
- **The action list:** item, owner, due date, status. The smallest tracker there is (pattern F3).
- **The briefing:** the conclusion first, and a stated purpose: for decision or for information.
- **The white paper, the letter, the telephone call.** A call is speech deliberately left unrecorded.
- **Voice loops in operations rooms:** many channels at once, each controller listening to several, with a strict form: who is calling whom, the message, and an acknowledgement. In the radio form, "roger" means received and "wilco" means will comply, which marks the difference between hearing an ask and promising to meet it.
- **A wall of sticky notes.**
- **The scientific paper,** the most developed form of a report: named authors, dates of receipt and acceptance, methods (the basis), citations (what it builds on), review by peers before publication, a permanent identifier, and published corrections and retractions when a report turns out wrong. Conferences and journals are the institutions that run it.

**Standards under the tools:** the file formats of the office suites (Office Open XML, OpenDocument) and PDF; the mail protocols and the header format; iCalendar for events; Markdown and Unicode for text; Matrix for chat between organizations.

**Rules about keeping speech:** records laws, legal holds and retention policies decide which speech must be kept and for how long. Financial regulators have fined banks heavily for business done in private messaging apps where the firm kept no record.

## Skip

Formatting, themes, animations, emoji, and most settings. An agent needs the content, who wrote it and when, what it replies to, and who can see it.

## Without it

People will still talk. What the tools add (keeping, finding, copying) an assistant holding one record can do.

What would still be needed: a person saying it and standing behind it; the hearer saying it back; a meeting of people when a decision needs them to commit in front of each other; the right to leave some speech unrecorded; and attention, which is conserved. When writing costs nothing, reading does not get cheaper, and a finished-looking text stops being evidence of thought.

This is also the family where authorship happens. If people remain the authors of what enters the record, these are the tools in which they will write it.

## A member with no harness

Ask it, reading only:

1. What is the unit, and what is its lasting address?
2. Who can see it?
3. Its history: who changed what, when?
4. How do replies, threads and comments link to what they answer?
5. How is it searched?
6. In what form can it be taken out?
