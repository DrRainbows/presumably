# Stripe

## Status

Checked in part on 2026-11-26: the Stripe command line tool, version 1.27.0, is installed on this machine, and its help was read (seen here). It was not signed in and no account was read. The rest was recalled the same day and is known in outline. Every object name below is a lead.

## At a glance

- **Family:** 15, money (paying, spending, collecting).
- **Memory for:** a business's payments from its customers over the internet: each customer, each attempt to pay, each refund and dispute, subscriptions and invoices, and what was paid out to the business's bank.
- **Engine:** it carries a payment through the card networks and banks, retries, checks for fraud, and bills subscriptions.
- **Speak to it:** a REST interface with a secret key; a command line tool with commands to listen for events, fetch a record, read request logs and trigger test events (seen here).
- **Unlike its family:** made in 2010 for programmers. Its documentation and the evenness of its interface set the standard that other services are measured by.

## What it holds

A payment has explicit states, from needing a payment method, through needing the customer to act, to processing, succeeded or cancelled. A refund and a dispute are records of their own that point to the payment. Every change produces an event, which is kept and can be sent to the business's own systems.

## Three things worth copying

- **A test mode.** Every account has a second world with its own keys in which nothing is real. The whole flow can be tried there.
- **A key for "the same ask".** A request can carry a key chosen by the caller. If the same request arrives again with that key, it is done once. An ask repeated by accident does not pay twice.
- **A fixed version per account.** An account stays on the version of the interface it started with until its owner chooses to move. Old integrations do not break.

## Things an agent gets wrong

- **Amounts are in the smallest unit.** 1000 means ten dollars.
- **Test keys and live keys look alike.** Check which before any call. A live key moves real money.
- **A key printed in a log is a key lost.**
- **The command that triggers events creates records.** In test mode they are harmless, and it should be used nowhere else.

## Exits

A dispute is the customer's bank taking the payment back. The business may answer with evidence by a deadline, and the bank decides. The asker withdraws acceptance, and a third party rules.

## Patterns frozen in

C9 (try it early where it is cheap), as the test mode. G3 (a name that does not change), for an interface. E2 (four exits), with states named for each.

## Probes

```probes
stripe --version => stripe version
stripe --help => Listen for webhook events
```
