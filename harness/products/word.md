# Word

From Microsoft.

## Status

Recalled on 2026-11-26; known well. Word is installed on this machine and was not exercised for this file. Every file path below is a lead.

## At a glance

- **Family:** 16, speech.
- **Memory for:** documents: specifications, contracts, procedures, proposals, reports, letters.
- **Engine:** none on the content. Comparison of two versions.
- **Speak to it:** the file. A `.docx` is a zip archive of XML, and open libraries read it.
- **Unlike its family:** it is where the formal ask lives in most organizations. The specification, the statement of work and the procedure are Word documents before they are anything else, and often only that.

## Made because

Written in 1983 by people who had built the first what-you-see-is-what-you-get editor at a research laboratory. It replaced the typewriter and the typing pool. Its documents look like paper because paper was the form the organization already ran on.

## What it holds

- **Paragraphs** with styles. A heading is a heading only if the author used a heading style; otherwise it is large bold text.
- **Tables, pictures, text boxes, footnotes, headers and footers.**
- **Tracked changes:** each insertion and deletion with its author and time. This is a record of a negotiation, and "accept all" erases it.
- **Comments,** threaded, each resolved or not.
- **Fields:** generated content such as cross-references, tables of contents and list numbers.
- **Properties:** author, last editor, created and modified dates, revision count. Files often carry more of this than their senders realize.
- **In the file:** `word/document.xml` (the text), `word/comments.xml`, `word/styles.xml`, `docProps/core.xml`.

## The six things

For the document as a whole: an author and dates. For each tracked change and comment: who and when. For a sentence in the accepted text: nothing. A "shall" marks an ask by wording alone. Authority is a signature block, often a scanned picture.

## Exits

In a tracked document, each proposed change is accepted or rejected, by whoever holds the file. That is a small loop between the parties to a contract or the reviewers of a specification, and it is the only one the tool keeps.

## Speak to it

- Unzip and read `word/document.xml`, or use a library. Insertions are wrapped in `w:ins` and deletions in `w:del`, each with an author and a date.
- A converter such as pandoc can turn a document into plain text and keep the tracked changes and comments as marked spans.
- Microsoft Graph gives the file and its version history, not its paragraphs.

Things an agent gets wrong:

- Reading the text and ignoring tracked changes, so that deleted words appear, or proposed ones are taken as agreed.
- Quoting "section 3.2.1". List and heading numbers are generated when the document is displayed and are not in the text.
- Trusting a cross-reference that was never refreshed.
- Missing text in text boxes, headers and footnotes.

## Same thing elsewhere

A requirement in a Word specification is also a row in a requirements tool, a line in a compliance matrix and a sentence on a review slide. The Word file, signed and sent as a PDF, is usually the copy the contract refers to.

## Hollow use

- A template with every section present and half of them saying "not applicable".
- A "living document" not opened in a year.
- Tracked changes accepted wholesale by the last person to touch the file.
- Review comments answered "noted".

## Without it

All of it. What stays: a frozen, signed copy that two parties both hold.

## Probes

None. Not exercised here.
