# Hugging Face Hub

## Status

Checked in part on 2026-11-26: its public interface returned a list of models without an account, and its command line is installed in this machine's system Python (seen here). Asking that command line for its version failed on this console with a character-encoding error (seen here). Nothing was downloaded. The rest was recalled the same day and is known in outline.

## At a glance

- **Family:** 20, finding out (experiments in machine learning), and 6, product data and change.
- **Memory for:** published models, datasets and small demonstration applications, more than a million of each of the first two. Each is a repository with a history.
- **Speak to it:** `https://huggingface.co/api/models` (seen here); a Python library; and a command line.
- **Unlike its family:** it is where the field publishes. A model's page is the model.

## What it holds

In each repository: the files; a history of commits; discussions; and a card, which is a text file with a header of fields (licence, languages, the datasets used, the model it was derived from) and a description of what the model is for and where it fails. From the "derived from" field the site draws each model's family tree.

## Things an agent gets wrong

- **Ignoring the licence and the terms.** Some models are open only after a person accepts conditions.
- **Loading an old-format weights file.** That format can run code when opened. A newer format cannot.
- **Reading a card as tested fact.** It is the publisher's own account.
- **Downloading carelessly.** Models are many gigabytes.

## Patterns frozen in

C15 (everything is a version of something older), recorded as a field. G4 (who said it, when, on what basis), in the card, as far as the publisher filled it in.

## Probes

```probes
curl -s -A harness-check/1.0 https://huggingface.co/api/models?limit=1 => "id"
```
