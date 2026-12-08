# hledger

Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the program; it is not installed here. Every command below is a lead.

## At a glance

- **Family:** 15, money (ledgers as text files), and 17, personal.
- **Memory for:** as [Ledger](ledger.md): nothing of its own. It reads a text file of entries.
- **Speak to it:** `hledger -f <file> balance`, `register`, `print`, `accounts`, `stats`; `bs` and `is` for the two main statements.
- **Unlike its family:** a rewrite of Ledger that puts weight on being dependable and well documented. It reads the same kind of file, and also bank exports.

## What the file adds

- **A balance assertion.** After an amount, `= 1,250.00 USD` states what the account's balance should now be. Every run checks it and stops with an error if the computed balance differs.
- **`hledger check`,** with stricter options: that every account used was declared, that entries are in date order, and others.

## With this theory

The balance assertion is the loop in one line of text: what should be, written beside the entries; what is, computed from them; and a refusal to go on when they differ.

## Patterns frozen in

E1 (the loop), D4 (stop the line), G7 (computed, not stored).

## Probes

None. Not installed here.
