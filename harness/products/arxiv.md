# arXiv

Run by Cornell University.

## Status

Checked in part on 2026-11-26: its public query interface answered a search without an account (seen here). The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 20, finding out (finding what is known), and 16, speech.
- **Memory for:** papers in physics, mathematics, computing, statistics and neighbouring fields, posted by their authors before or apart from any journal.
- **Speak to it:** `https://export.arxiv.org/api/query?search_query=<terms>` (seen here). Each paper has an identifier of the form year and month, a dot, and a number.
- **Unlike its family:** free to post and free to read, since 1991. Papers are screened for being on topic and are not reviewed.

## The six things

Every version of a paper is kept and stays readable: the first posting, and each revision, with its date. A withdrawn paper leaves a notice. The posting date is how priority is settled in the fields that use it.

## Things an agent gets wrong

- **Reading a paper here as reviewed.** Look for the journal reference, if there is one.
- **Citing without the version.** The second version may say something else.
- **Asking too fast.** Its interface wants a pause of a few seconds between requests.

## Patterns frozen in

G5 (nothing erased), G3 (a name that does not change), G4 (who said it, when, on what basis) for "when".

## Probes

```probes
curl -s -L -A harness-check/1.0 https://export.arxiv.org/api/query?search_query=all:electron&max_results=1 => arXiv Query
```
