# Stack Overflow for Teams

The private version of the public question-and-answer site for programmers. Renamed Stack Internal in 2025.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 16, speech (wikis and shared notes).
- **Memory for:** questions, the answers given to each, which answer the asker accepted, and how others voted.
- **Engine:** none on the content. It works out who the experts on each topic are from who answers what, and flags old answers for review.
- **Speak to it:** a REST interface, and connections to chat tools so that a question asked in a channel is captured.
- **Unlike its family:** it records the asker's acceptance. A question is open until the person who asked it marks one answer as the one that solved their problem.

## Made because

The public site opened in 2008 because programmers' questions were being answered in forums where the right answer was buried on page six. Its form put the best answer at the top by vote and let the asker mark what worked. The private version, from 2018, sells that form to companies for their internal knowledge. Use of the public site fell sharply once language models, trained partly on it, could answer directly, and the company now presents the private product as a source of checked knowledge for assistants.

## What it holds

- **Question:** an asker, a time, tags, a body, and a state.
- **Answers,** each with an author, a time, votes, and at most one marked **accepted** by the asker.
- **Comments,** edits with full history, and links between duplicate questions.
- **Closure,** with a reason: duplicate, needs detail, off topic.
- **Reputation,** earned from votes, which unlocks the right to edit and to close.

## The six things

A question is an ask by a named person. Answers are reports by named people. Acceptance by the asker is a field. Others' judgment is recorded as votes. Authority to moderate is earned by a visible track record. This form keeps a whole loop, including the step almost every other tool omits.

## Exits

Answered and accepted; closed as a duplicate, which merges it with an earlier question; closed for another stated reason; or left open, which is visible to everyone.

## Patterns frozen in

E1 (the loop), complete. F7 (know who knows), computed from behaviour.

## Hollow use

In a company: a few hundred questions from the launch month and none since, because asking in chat was quicker.

## Without it

A plain record holds questions and answers. What stays: the asker saying whether they were answered.

## Probes

None. Not exercised here.
