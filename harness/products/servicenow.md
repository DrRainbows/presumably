# ServiceNow

Covers the platform and its main uses, including its configuration database and its risk and compliance product.

## Status

Recalled on 2026-11-26; known well. Not checked against an instance. Every address below is a lead, and every installation is configured differently.

## At a glance

- **Family:** 7, planning and tracking work (workflow and service desks). Its configuration database belongs to family 6 and its risk product to family 11.
- **Memory for:** every request, incident, problem and change in a large organization's IT, and by extension its HR cases, customer service cases, security findings, risks and assets, all on one data model.
- **Engine:** workflow; clocks that count toward a promised response or resolution; discovery of what is on the network.
- **Speak to it:** a REST interface over every table, with the data dictionary itself readable through it.
- **Unlike its family:** the skeleton is its base class. Nearly every record type extends one table called `task`, which has a number, a short description, a state, an assignee, an assignment group, a priority, who opened it and when, and when it was closed.

## Made because

Founded in San Diego in 2004 to replace the ticketing systems of large IT departments with one hosted platform. Because every kind of ticket inherited from the same table, the company could add a new department's cases (HR, security, legal, customer service) by adding a table, and it has done so for twenty years. Most of the world's largest companies run it.

## What it holds

- **`task`** and its children: `incident`, `problem`, `change_request`, the three levels of a catalog request, and cases of many kinds.
- **Two ids:** `number` (such as INC0012345), which people quote, and `sys_id`, which is permanent.
- **Incident states:** new, in progress, on hold (with a **hold reason:** awaiting caller, change, problem or vendor), resolved (with a **close code** and notes), closed, cancelled.
- **Resolved, then closed:** a resolved incident waits some days. The caller can reopen it. If they do not, it closes. A count of reopenings is kept.
- **Problem** records carry a root cause, a workaround, and a resolution code whose values include fix applied and **risk accepted.**
- **Change requests** move through assess, authorize, scheduled, implement and review, with a type (standard, normal, emergency), a risk rating, and a table of who approved or rejected.
- **Two kinds of comment:** comments the caller sees and work notes only staff see.
- **Service level clocks:** definitions that say when a clock starts, pauses and stops.
- **The configuration database:** items (servers, applications, services) and typed relations among them.
- **An audit history** of every field change.

**Ask the tool what it holds:** `GET /api/now/table/sys_db_object` lists tables. `sys_dictionary` gives the fields of a table, and `sys_choice` the values and labels of a choice field, such as the states of an incident as configured here.

## The six things

| Thing | In ServiceNow |
|---|---|
| Kind | By table. An incident is a report that something is wrong and an ask to restore it. A request is an ask. A change is a proposal needing a decision. |
| Who, and with what authority | Opened by, assigned to, and for approvals a row per approver with their decision and time. |
| When | Opened, updated, resolved and closed times, and the service level clocks. |
| Basis | Work notes and attachments. A close code says how it ended, not on what evidence. |
| What it answers | A parent task; the caller; for a change, the incident or problem behind it; the configuration item concerned. |
| Who may read | Access rules by table, row and field. Work notes are hidden from callers. |

## Exits

Named more fully than in most tools. Close codes separate solved, solved by a workaround, not reproducible, and not solved because too costly. A problem can be closed as risk accepted. The hold reasons name why something is staying open. The step from resolved to closed is the caller's acceptance, given by silence.

## Speak to it

`GET https://<instance>.service-now.com/api/now/table/incident?sysparm_query=active=true^priority=1&sysparm_fields=number,short_description,state,assigned_to,opened_at&sysparm_limit=50&sysparm_display_value=true`.

Things an agent gets wrong:

- A state comes back as a number (6, not "Resolved") and a reference as a `sys_id`, unless `sysparm_display_value=true` is sent.
- Reading comments and missing work notes, or showing work notes to a caller.
- Assuming the states and codes above. Each installation edits them. Read `sys_choice`.

## Same thing elsewhere

An incident is also a message in chat, an alert in a monitoring tool, and often an issue in the developers' tracker, to which it is copied by an integration. The configuration database is also a spreadsheet somebody trusts more.

## Patterns frozen in

G10 (a form is a theory): the `task` table is the skeleton stated as a data model. F6 (nested clocks), as data. E3 (the standing mismatch), given typed reasons.

## Hollow use

- Incidents resolved before the clock runs out and reopened the next morning.
- "Awaiting caller" set to pause the clock.
- Close notes that say "resolved".
- Changes filed as standard to avoid the approval.
- A configuration database nobody believes, so every change is assessed from memory.

## Skip

Dashboards, the service portal's styling, most of the platform's builder tools.

## Without it

All of it fits a plain record. What stays: people with authority to approve a change, the caller's acceptance, and clocks that someone has promised to meet.

## Probes

None. Not exercised here. A free developer instance needs an account with the vendor.
