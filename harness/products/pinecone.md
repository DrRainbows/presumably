# Pinecone

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 18, integration and data (stores for an assistant's memory and lookup).
- **Memory for:** numerical fingerprints of pieces of text or other content, each with an identifier and some labels.
- **Engine:** given a fingerprint, it returns the stored ones nearest to it, narrowed by label.
- **Speak to it:** a REST interface and libraries.
- **Unlike its family:** a hosted service only, founded in 2019, and the name most people met first when assistants began to look things up.

## Things an agent gets wrong

These hold for every store of this kind.

- **It always answers.** It returns the nearest items it has, however far away. There is no "not found".
- **The fingerprints mean nothing without the model that made them.** Change the model and every stored one must be made again.
- **It holds a copy** of text from somewhere else, without that place's permissions, and as old as its last loading.

## The six things

Whatever is wanted (the source, the author, the date, who may read) has to be put into the labels by whoever loads it. The store itself keeps none.

## Probes

None. It is a hosted service.
