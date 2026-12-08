# Modern Requirements

Full name: Modern Requirements4DevOps. Earlier inteGREAT.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** nothing of its own for the requirement itself. A requirement is a work item in Azure DevOps. The product adds documents, baselines, reviews and trace views over those work items.
- **Engine:** baselines of work items and their comparison; trace analysis.
- **Speak to it:** through Azure DevOps. Requirements are read as work items with Azure DevOps' own interface and query language.
- **Unlike its family:** it is an extension inside another product. It exists because teams were already keeping requirements in their tracker.

## Made because

A Canadian company (eDev Technologies, near Toronto) made tools around Microsoft's Team Foundation Server and then moved inside its successor, Azure DevOps. Teams on the Microsoft stack kept requirements as work items because the tracker was there, and then met auditors who wanted documents, baselines and signed reviews. This product supplies those without moving the data.

## What it holds

- **Smart Docs:** a document view over work items, so that a specification can be read and edited in order.
- **Baselines** of a set of work items, with comparison and roll-back.
- **Reviews** with approvals and signatures.
- **Trace analysis** and matrices across work item links.
- Diagrams, mock-ups and use cases attached to work items, and an assistant that drafts and checks requirement text.

The work items, their fields, links and history belong to Azure DevOps. The documents, baselines and reviews are the extension's own data.

## Speak to it

Read requirements as Azure DevOps work items (see the Azure DevOps file when written): query with WIQL, read each item with its relations and its updates. How to read the extension's own baselines and reviews from a program is not known.

## Patterns frozen in

G11 (the loop lands in the nearest form) turned into a product: the tracker was nearest, so the requirements practice was added on top of it.

## Hollow use

As the family, and the tracker's own: requirement work items closed like tasks, as if an ask were finished when someone stopped editing it.

## Without it

All of it, given the work items.

## Probes

None. Not installed here.
