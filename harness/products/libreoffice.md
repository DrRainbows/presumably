# LibreOffice

From The Document Foundation.

## Status

Recalled on 2026-11-26; known in outline. Not installed on this machine. Every command below is a lead.

## At a glance

- **Family:** 16, speech. Open source.
- **Memory for:** documents, spreadsheets and presentations in the open OpenDocument format, and in the Microsoft formats.
- **Engine:** as the other suites. It can run with no screen and convert between formats.
- **Speak to it:** the command line, for conversion; its files, which are zip archives of XML.
- **Unlike its family:** nobody owns it. Governments choose it so that their documents do not depend on one foreign company. For an agent it is the general-purpose converter for office files where Microsoft's programs are absent.

## Made because

It descends from a German office suite of the 1980s that was opened in 2000. In 2010 its community left the company that then owned it and formed a foundation. Public bodies in Germany, Denmark, France and Italy have moved to it, most recently for reasons of sovereignty more than cost.

## What it holds

Writer, Calc, Impress and Draw files: `.odt`, `.ods`, `.odp`, `.odg`. Each is a zip archive with `content.xml`, `styles.xml` and `meta.xml`.

## Speak to it

- To PDF: `soffice --headless --convert-to pdf <file>`.
- A spreadsheet to CSV: `soffice --headless --convert-to csv <file>`.
- Between formats: `--convert-to docx`, `--convert-to xlsx`, and so on.

Converting a spreadsheet this way also recalculates it, which gives values to a file that a program wrote and no spreadsheet program has opened.

## Patterns frozen in

As [Forgejo](forgejo.md) and [OpenTofu](opentofu.md): the split from its parent was over who controls the tool.

## Without it

As the other suites.

## Probes

None. Not installed here. It installs without an account; the first probe would be `soffice --version`.
