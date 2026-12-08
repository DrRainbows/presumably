# Deltek Cobra

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (cost and earned value). It sits between family 7 and family 15.
- **Memory for:** the budget of a contract cut into control accounts and work packages, spread over time; the value earned in each period; the actual cost; and the forecast.
- **Engine:** earned value arithmetic, with the contractor's labour rates and overheads applied by fiscal year.
- **Speak to it:** its own client and database, and the report files it writes for the customer.
- **Unlike its family:** the standard earned value engine at United States defense, space and energy contractors. A company's validated system is usually this, a scheduling tool, an accounting system and an analysis tool, joined.

## Made because

The United States government has required earned value on large cost-type contracts since 1967: plan the work in budgeted packages, claim value only by a method fixed in advance, and compare with actual cost every month. Doing that across thousands of packages, with rates that change each year, needs a dedicated calculator, and this became the one the industry's auditors know.

## What it holds

- **Control account:** the meeting point of a branch of the work and a branch of the organization, with one manager.
- **Work packages** and **planning packages** inside it, each with a time-phased budget by kind of resource.
- **The earning method** of each package: nothing until complete; half at start and half at finish; weighted milestones; percent complete; level of effort.
- **Actual costs,** loaded from the accounting system.
- **Estimates to complete** and the resulting forecast at completion.
- **A baseline log:** every change to the budget, with its authority.
- **Management reserve** and budget not yet distributed, kept apart from the performance baseline.
- **Reports** in the government's formats, now delivered as a standard set of JSON files.

## The six things

The fullest in the family. A control account has a named manager who signed for its scope, budget and schedule. A budget change needs a logged request. A claim of progress has a basis fixed beforehand by the earning method. A variance past its threshold must be explained in writing by the manager: cause, impact and corrective action.

## Exits

For a variance: a corrective action (fix), a re-plan within the rules (the promise is changed), or carrying it in the forecast. For a contract that cannot be met: a formal over-target baseline, agreed with the customer.

## Patterns frozen in

B5 (one who answers), C8 (budgets for what is conserved), C5 (freeze it, then change it on purpose), A7 (a rule from outside).

## Hollow use

- Indices near 1.00 every month, kept there by quiet changes to the baseline.
- A third of the budget in level of effort.
- Variance explanations copied forward.
- Reserve spent to hide an overrun in one account.

## Without it

The arithmetic is simple. What stays: the manager's signature on each account, the customer's acceptance of the baseline, and actual costs that come from audited books.

## Probes

None. Not installed here.
