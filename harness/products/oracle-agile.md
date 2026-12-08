# Oracle Agile

Agile PLM, from Agile Software, bought by Oracle in 2007.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** items, bills of materials, approved manufacturers for each part, and changes, for companies whose products are built by contract manufacturers.
- **Engine:** workflow; the change record computes and shows the difference it will make.
- **Speak to it:** a browser client, a Java kit, SOAP services, and export packages in XML. Later versions add a JSON interface.
- **Unlike its family:** a revision exists only because a change order released it. Each change order shows the bill of materials and the manufacturer list as marked-up differences, old beside new. It is strong on the supplier side: each internal part number maps to the manufacturers' part numbers approved for it.

## Made because

Agile Software, founded in San Jose in 1995, sold to electronics companies that had handed their manufacturing to contractors and needed the contractor to build from exactly the released bill, with exactly the approved components. Oracle bought it and has since steered customers toward its cloud successor. Many electronics, semiconductor and medical device firms still run it.

## What it holds

- **Item:** number, revision, lifecycle phase (Preliminary, Prototype, Pilot, Production, Inactive, Obsolete). A revision in brackets is pending on a change not yet released.
- **Bill of materials,** and the **approved manufacturer list** for each item.
- **Changes** of several kinds: engineering change request and order, manufacturer change order (for the manufacturer list alone), site change order, deviation, stop ship. Each has affected items with redlines, a workflow with statuses, and approvers and observers.
- **Quality records:** problem reports, nonconformances, corrective actions, audits.
- **Sites,** for bills that differ by factory. **Attachments** in a file vault.
- **Substances and declarations** for material compliance.

## The six things

As the family. Basis is better than most: the redline is the exact difference the approvers saw.

## Exits

Deviation is a named change type for accepting a difference for a time. Stop ship is a named way of holding everything.

## Speak to it

Packages for partners and planning systems are written in its own XML or in the electronics industry's exchange format (PDX). For reading from a program, the SOAP services or the newer JSON interface; details not recalled reliably.

## Hollow use

As the family, and: manufacturer parts approved in bulk from a spreadsheet; deviations extended repeatedly.

## Without it

As the family.

## Probes

None. Not installed here.
