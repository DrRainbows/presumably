# Nmap

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: it is not installed on this machine.

## At a glance

- **Family:** 10, checking (security checking), and equally a tool for knowing what is on a network.
- **Memory for:** nothing between runs. Each run reports which machines answered, which network ports on them are open, and what appears to be listening.
- **Engine:** sending carefully chosen packets and reading the replies to infer what is there.
- **Speak to it:** its output files, of which the XML form is meant for programs.
- **Unlike its family:** it reports the network as it is, from the outside, with no reliance on any record of what should be there. Administrators use it for that reason, and so do attackers.

## Made because

Released in 1997 by one author, who still maintains it. Every network has machines and services its owners have forgotten. The quickest way to learn what is really reachable is to look.

## What it holds

In its XML output: a `host` per machine with its addresses, and under it a `port` per port examined, with a `state` and, where it could tell, the `service` name, product and version.

Port states: open, closed, filtered, unfiltered, open|filtered, closed|filtered. Four of the six say in different ways that it could not be sure.

A companion program compares two saved scans and lists what changed.

## The six things

Its output is a report with an honest account of its own uncertainty. The basis includes where the scan was run from: the same network looks different from inside and outside a firewall.

## Speak to it

Read saved XML results. Running a scan sends traffic to other people's machines; do it only on networks whose owner has agreed, since elsewhere it can be taken as hostile and may be unlawful.

## Same thing elsewhere

The asset inventory and the configuration database say what should be on the network. A scan says what is. The difference between them is among the most useful mismatches an operations team can look at.

## Patterns frozen in

G9 (unknown is a value), in its port states.

## Without it

Nothing substitutes for asking the network itself.

## Probes

None. Not installed here.
