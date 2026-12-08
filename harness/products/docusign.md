# DocuSign

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Its own terms below are leads.

## At a glance

- **Family:** 2, getting the work (contracts and signing), and 16, speech.
- **Memory for:** documents sent for signature, who must sign in what order, and what each person did and when.
- **Engine:** it sends the document to each signer in turn, checks who they are by the means the sender chose, collects each signature, and seals the result so that any later change shows.
- **Speak to it:** a REST interface.
- **Unlike its family:** the best known of its kind, since 2003. Its name is used as a verb.

## What it holds

An "envelope": the documents, the recipients with their roles, and the fields each must fill. An envelope is created, sent, delivered, signed, completed, declined or voided.

With the finished document comes a certificate: every event with its time, the address it came from, and how the person was identified.

## The six things

| Thing | In DocuSign |
|---|---|
| Kind | A request for a signature is an ask. A signature binds a promise. A decline, with a reason, is a recorded refusal. |
| Who | Each signer, as well identified as the chosen method allows. By default that is access to a mailbox. |
| When | A time on every event. |
| Basis | Not held; the document is the basis. |
| What it answers | The envelope. |
| Who may read | The sender and the recipients. |

## Things an agent gets wrong

- **"Delivered" means opened.** It does not mean read.
- **Sending is an outward act** in the sender's name.
- **Who signed** is only as certain as the check used.
- **Some documents** may not be signed this way under some laws.

## Patterns frozen in

F12 (a person is the author), with a seal. F4 (say it back), in a thin form: opened, then signed.

## Probes

None. It is a hosted service.
