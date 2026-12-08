# INTEGRITY

From Green Hills Software.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems).
- **Memory for:** as [VxWorks](vxworks.md): an operating system, not a record.
- **Engine:** a separation kernel. Each partition is given a fixed share of processor time and memory, and the kernel guarantees that no partition can take another's.
- **Unlike its family:** its avionics edition is certified at the highest level for airborne software, on several processor cores, and an earlier edition was the first operating system to pass the highest government security evaluation of its day. It is in military and civil aircraft.

## Patterns frozen in

C8 (budgets for what is conserved), enforced by the kernel: time and memory are allotted, and the allotment cannot be exceeded.

## Probes

None. Not installed here.
