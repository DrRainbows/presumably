# KQML and FIPA ACL

Two languages for messages between software agents, from the 1990s.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the specifications. The lists below are from memory and may be incomplete.

## At a glance

- **Family:** 18, integration and data (protocols between assistants and tools).
- **Memory for:** nothing. They fix the kinds of message one agent may send another.
- **Unlike its family:** nearly forgotten, and the nearest earlier work to this project's theory. The protocols of the 2020s kept the envelope and dropped the kinds.

## What they fix

- **KQML** (1993, from a United States research programme on sharing knowledge between programs). Every message names its kind: ask, tell, reply, achieve, subscribe, advertise and others. It also names the sender, the receiver, the message it replies to, and the vocabulary its content uses.
- **FIPA ACL** (1997 to 2002, from an industry body, later under an engineering society). About twenty kinds of act, among them: request, agree, refuse, inform, failure, confirm, call for proposals, propose, accept proposal, reject proposal, cancel, not understood. Each message can carry a conversation identifier, the message it replies to, and a time by which a reply is wanted.
- **Fixed conversations** built from those acts. In the request protocol, a request is answered by agree or refuse, and an agreement is followed by a report that the thing was done or that it failed. In the contract net, a call for proposals is answered by proposals, one of which is accepted.

## The six things

| Thing | In these languages |
|---|---|
| Kind | Fixed by standard: request is the ask, agree is the promise, inform is the report, and refuse and failure are named outcomes. |
| Who | Sender and receiver. Authority is not carried. |
| When | A reply-by time. |
| Basis | Not carried. |
| What it answers | "In reply to", and the conversation identifier. |
| Which vocabulary | A field of the message. |

There is no act by which the asker accepts the result.

## Why they faded

Their meaning was defined by what the sending agent believed and intended, which nobody outside the agent could check. A later proposal defined a message by the public commitment it creates, which can be checked, and that is close to this theory. Little of either reached industry.

## Patterns frozen in

G1 (shall, will, is). E1 (the loop). F3 (a promise has a name and a date).

## Probes

None. They are specifications.
