# Veracode

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (static analysis for security).
- **Memory for:** security flaws in applications, the policy each application must meet, whether it complies, and the mitigations proposed and approved for flaws that will not be fixed.
- **Engine:** analysis of the compiled program, so that what is checked is what ships, including parts whose source the company does not have.
- **Speak to it:** a hosted service with web interfaces for programs and a scanner for build pipelines.
- **Unlike its family:** a hosted service from the start. It has the most formal record of an accepted flaw of any tool in the family.

## Made because

Founded near Boston in 2006 by people from a well-known security research group. Analysing binaries let a buyer check software from a supplier without seeing the source, and customers began to demand such reports from their vendors.

## What it holds

- **Application profile** with a business criticality, which selects a **policy:** which severities of flaw are allowed, and how many days each severity may stay open.
- **Scans** and **flaws,** each with a severity and a place.
- **Policy status:** pass, conditional pass (inside the grace period), did not pass.
- **Mitigation:** a proposal on a flaw, of a stated type (mitigated by design, by the network environment, by the operating environment; potential false positive; accept the risk), with a comment in a fixed form: technique, specifics, remaining risk, verification. A person with the approver role accepts or rejects it.

## Exits

All four, each with a record: fixed, and confirmed by rescan; potential false positive, approved; the policy changed; risk accepted or mitigated, proposed by one person and approved by another, with the remaining risk written down.

## Patterns frozen in

F3 (a promise has a name and a date), as days allowed per severity. D7 (accepting a difference spends margin), made visible: the mitigation form asks what risk remains.

## Hollow use

Mitigations approved by the proposer's own manager within minutes; grace periods reset by re-creating the application profile.

## Without it

The records fit a plain record. Analysing a binary is heavy computation.

## Probes

None. Not installed here; it is a hosted service.
