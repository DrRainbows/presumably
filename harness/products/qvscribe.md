# QVscribe

From QRA Corp, Halifax, Nova Scotia.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements (a checker of wording).
- **Memory for:** nothing durable. It reads requirement sentences where they are and scores them.
- **Engine:** analysis of each sentence against rules for wording, and of the whole set for terms and units used inconsistently and for near-duplicates.
- **Speak to it:** an add-in inside Word, Excel, DOORS, Jama, Polarion and others. Whether it can be called by a program is not known.
- **Unlike its family:** it judges the sentence and holds no record.

## Made because

QRA began with a tool for checking control models and found that customers' trouble started earlier, in the wording of requirements. The INCOSE guide and the EARS templates already said what a well-formed requirement looks like, and reviewers were checking those rules by eye. This product checks them by machine, in the tool where the author is writing.

## What it holds

For each requirement, a score from 1 to 5 and the reasons: vague words ("appropriate", "as required", "user-friendly"), more than one "shall", passive voice with no actor, missing units, open-ended lists, "and/or", negatives, pronouns with unclear referents, and whether the sentence fits an EARS template. For the set: terms that look like the same thing under two names, units that disagree, and requirements that say nearly the same thing.

## The six things

It checks whether the kind is plain in the wording (a "shall" with an actor) and nothing else. It does not know who asked, on what basis, or what the requirement answers.

## Hollow use

- The score becomes the target (pattern E8). Sentences are reworded until they score 5 and still ask for the wrong thing.
- A score shown at a review in place of someone having read the requirements.

## Without it

All of it: a language model reads a requirement for these faults and can also ask whether it is the right requirement, which rules cannot. What rules give that a model does not is the same answer every time, which an auditor may want.

## Probes

None. Not installed here.
