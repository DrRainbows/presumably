# Arena

Arena PLM and Arena QMS. Part of PTC since 2021.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change, with a quality system (family 11) in the same product.
- **Memory for:** items, bills of materials, sourcing, files and changes for small and mid-sized hardware companies, shared with their contract manufacturers.
- **Engine:** change routing; comparison of bills.
- **Speak to it:** a JSON web interface.
- **Unlike its family:** hosted from the start, one version for all customers, usable within weeks. Suppliers log in to the same system.

## Made because

Founded in Silicon Valley around 2000 as a hosted bill of materials, when product data systems were projects that took a year. Its buyers are electronics and medical device companies of a few dozen to a few thousand people who outsource manufacturing and have no staff to run a system.

## What it holds

- **Items** with number, revision, lifecycle phase and category; **bill of materials**; **sourcing** (the manufacturer and vendor parts approved for each item); **files.**
- **Changes:** requests, orders and deviations, routed to approvers.
- **Quality processes:** corrective actions, nonconformances and complaints, linked to the items they concern.
- **Training records, projects, and compliance** data on substances.
- Records are identified by a long unique id; people quote the number.

## Speak to it

Base `https://api.arenasolutions.com/v1/`. Log in with `POST /login` to get a session id, sent as a header on later calls. Then `GET /items?number=<number>`, `GET /items/<id>/bom`, `GET /items/<id>/sourcing`, `GET /changes`, `GET /changes/<id>/items`.

## Hollow use

As the family. A sign particular to small companies: one person is creator, approver and administrator of nearly every change.

## Without it

As the family.

## Probes

None. Not installed here; it is a hosted service.
