# Fireflies

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product. The query below is a lead.

## At a glance

- **Family:** 16, speech (meeting capture).
- **Memory for:** as [Otter](otter.md): transcripts, summaries and actions from meetings a recording participant joined.
- **Engine:** speech recognition and a language model. It sorts sentences by what they are: questions, tasks, dates, figures.
- **Speak to it:** a GraphQL interface that returns transcripts sentence by sentence with speaker and time, and the summary with its action items.
- **Unlike its family:** its filter by kind of sentence. A reader can ask for every question asked in a meeting, or every task mentioned. It also files its notes under the right customer in a sales system.

## Made because

Founded in 2016 by two engineers who wanted meetings to leave a searchable record without anyone taking notes.

## The six things

It is software reading the kind of a statement out of speech, which the tools of this family have never done. Its classes are coarse (a "task" is anything that sounds like one), and nothing says that the person named agreed.

## Speak to it

A query of the form `{ transcripts { id title date participants sentences { speaker_name text start_time } summary { action_items overview } } }` at its GraphQL address, with a key.

## Probes

None. It is a hosted service.
