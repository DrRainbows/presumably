# ERPNext

From Frappe Technologies. Open source.

## Status

Checked in part on 2026-11-15 and 2026-11-18 against its source code (the develop branch at commit `f6c7d5b1db8565799e749d575df799a4eeb6b1a8`), by reading the definitions of its record types. Lines marked (seen in the source) come from that. No running system was used. The rest was recalled on 2026-11-26 and every address is a lead.

## At a glance

- **Family:** 8, making (resource planning), and 15, money.
- **Memory for:** a small or mid-sized company's sales, purchases, stock, production, accounts, projects and assets.
- **Engine:** stock and accounting ledgers that are rebuilt from the documents, and planning of production.
- **Speak to it:** a REST interface, the same for every record type.
- **Unlike its family:** free and open in full, with no paid edition. Started in Mumbai in 2008. Every record type is described by a file of plain data, so the whole of what the system holds can be read without running it. This project did that.

## What it holds

- 536 record types ("DocTypes"), 251 of them top level and the rest line items and settings (seen in the source).
- 84 can be submitted: they go from draft to submitted to cancelled (seen in the source). A submitted document cannot be edited.
- Every record carries `owner`, `creation`, `modified`, `modified_by` and `docstatus` (seen in the source). `docstatus` is 0 for draft, 1 for submitted, 2 for cancelled.
- 79 of the 84 carry `amended_from` (seen in the source): a corrected document is a new one that names the cancelled one it replaces.
- 2,302 of 10,768 fields are links to other records (seen in the source).
- 12 types store how much of the document has been answered, as a percentage: `per_delivered`, `per_billed`, `per_received` and others (seen in the source). A sales order knows what fraction of itself has been delivered and billed.
- 47 types have a list of status words, 100 distinct words in all (seen in the source).

The 84 submittable types were sorted by one rater, the assistant, into asks (14, among them material request and request for quotation), promises (13, among them sales order, purchase order and work order), reports that something was done or moved (31), records derived by the system (16) and others. The table is in [third_pass_erp_acts.py](../../scripts/third_pass_erp_acts.py).

**Ask the tool what it holds:** read the record type itself, `/api/resource/DocType/<name>`, or its file in the source.

## Speak to it

- `GET /api/resource/<record type>` lists; add `?fields=["name","status"]&filters=[["docstatus","=",1]]`.
- `GET /api/resource/<record type>/<name>` reads one.
- `/api/method/<path>` calls a server function.
- A header `Authorization: token <key>:<secret>`.

Things an agent gets wrong: counting drafts and cancelled documents as real. Filter on `docstatus = 1`.

## The six things

| Thing | In ERPNext |
|---|---|
| Kind | The record type. |
| Who, and with what authority | `owner` and `modified_by`; roles decide who may submit, and a workflow can add approval steps. |
| When | `creation` and `modified`, and a posting date on transactions. |
| Basis | Link fields to the document it was made from. |
| What it answers | Those links, and the percentage answered. |
| Who may read | Roles per record type, narrowed by company or other field values. |

## Exits

Cancel and amend. A stock reconciliation corrects the book to the count.

## Patterns frozen in

G5 (nothing erased), in a strict form: submitted documents are cancelled and amended, never edited. G7 (computed, not stored): the ledgers are rebuilt from the documents.

## Without it

Its ledgers are derived from its documents (16 derived types, seen in the source). That is the plan of a plain record with a ledger computed from it.

## Probes

None. Not installed here. The source can be fetched again with the command in the header of the script named above.
