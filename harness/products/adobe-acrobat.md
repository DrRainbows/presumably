# Adobe Acrobat

And the PDF format it was made for.

## Status

Recalled on 2026-11-26; known well. Acrobat itself was not used. Two open command-line tools for reading PDFs are installed on this machine (`pdftotext` version 4.00 and `pdfinfo` version 25.02.0), as is the Python library pypdf, and the probes below confirm the commands exist.

## At a glance

- **Family:** 16, speech.
- **Memory for:** a document as fixed pages that look the same everywhere, with optional comments, form fields and signatures.
- **Engine:** none on the content. Comparison of two files; recognition of text in scanned pages.
- **Speak to it:** open tools and libraries read the text, the properties and the annotations of a PDF. Language models can also read pages as pictures.
- **Unlike its family:** it is the final form. Contracts, drawings, reports, deliverables, invoices and submissions to regulators are exchanged as PDF, and a digitally signed PDF is the most widely accepted signed record there is.

## Made because

Adobe released the format in 1993 so that a document would print and display identically on any machine. Giving the reader program away made it universal, and it became an international standard in 2008. It is electronic paper, with paper's virtue (it does not change) and paper's limit (it has no structure).

## What it holds

- **Pages** of positioned text, lines and images. Reading order, headings and tables are not recorded unless the file was made "tagged".
- **A scanned PDF** is pictures of pages, with no text until it is recognized.
- **Properties:** title, author, the program that made it, created and modified dates.
- **Annotations:** comments, highlights, stamps, each with an author and a date (see [Bluebeam Revu](bluebeam-revu.md)).
- **Form fields.**
- **Digital signatures:** who signed, when, and a seal over the content, so any later change shows.
- **Earlier states:** a file saved incrementally can still contain what it held before.
- **Variants** for particular uses, such as PDF/A for long-term archives.

## The six things

For a signed file: who, when, and proof that the content is what was signed. Kind and what it answers are in the wording, if anywhere. A signature attests to the signer and the content; it says nothing about whether the content is true.

## Speak to it

- `pdfinfo <file>` prints the properties and page count.
- `pdftotext -layout <file> <out.txt>` extracts text, trying to keep columns in place.
- A library such as pypdf reads pages, properties, form fields and annotations.

Things an agent gets wrong:

- Trusting the order of extracted text across columns, tables, headers and footers.
- Missing that the file is a scan.
- Taking a black box over text for a redaction. Unless the text was removed, it is still there.
- Confusing the date printed on the page with the dates in the properties.

## Same thing elsewhere

Every PDF was made from something else: a Word file, a CAD drawing, a report. The PDF is the copy that was sent, and the source usually went on changing afterwards.

## Patterns frozen in

C5 (freeze it, then change it on purpose) and G5 (nothing erased), for one document.

## Hollow use

A signed PDF of a document nobody read; a "controlled copy" printed and annotated by hand on the shop floor.

## Without it

A fixed, signed copy is what stays, in whatever format carries it.

## Probes

```probes
pdftotext -v => pdftotext version
pdftotext -h => -layout
pdfinfo -v => pdfinfo version
```
