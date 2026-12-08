# Ledger

The command line accounting program. Open source. Not the maker of hardware for digital money.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the program; it is not installed here.

## At a glance

- **Family:** 15, money (ledgers as text files), and 17, personal.
- **Memory for:** nothing. The books are a text file that the user writes. This program reads it and reports.
- **Engine:** double entry. It adds up the entries and prints balances and registers.
- **Speak to it:** `ledger -f <file> balance` and `ledger -f <file> register <account>`.
- **Unlike its family:** written in 2003 on one idea: the program never changes the data. Its descendants are [hledger](hledger.md) and [Beancount](beancount.md).

## What the file holds

Entries of this form:

```
2026-11-26 * Office supplies
    Expenses:Office          42.00 USD
    Assets:Bank:Checking
```

A date, a mark that the entry has cleared, a description, and two or more lines that must sum to zero. The amount left blank is worked out.

## With this theory

It is a plain record with an engine pointed at it. History, authorship and review come from keeping the file under version control. Nothing here could not be read in fifty years.

## Patterns frozen in

G13 (an engine does not care what it is pointed at), G7 (computed, not stored), C8 (budgets for what is conserved).

## Probes

None. Not installed here.
