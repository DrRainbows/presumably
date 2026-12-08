# Kafka

Apache Kafka. Open source.

## Status

Recalled on 2026-11-26; known well. Not checked against a cluster; it is not installed here. Every command below is a lead.

## At a glance

- **Family:** 18, integration and data (message pipes).
- **Memory for:** streams of messages, each stream an ordered log that is only ever added to; and for each group of readers, how far it has read.
- **Engine:** a cluster of servers that store the logs and copy them among themselves.
- **Speak to it:** its own wire protocol, through command line tools and libraries.
- **Unlike its family:** a message is not removed when it is read. It stays for a set time, and any number of readers read the same log, each at its own pace, and can read it again from the start. Made at a large social network in 2011. Its protocol is now imitated by other products, so the interface outlived the need for the original software.

## What it holds

- **Topics,** each split into partitions. Order is kept within a partition and not across them.
- **Messages,** each with a position number, a key, a body and a time.
- **Consumer groups,** each with its position in every partition. The distance between a group's position and the end of the log is its lag.
- **In a companion registry:** the agreed form of the messages on each topic, with rules for how that form may change.

**Ask the tool what it holds:** list the topics and the groups.

## Speak to it

- `kafka-topics.sh --list --bootstrap-server <host>:9092`
- `kafka-consumer-groups.sh --describe --group <name> --bootstrap-server <host>:9092` shows each group's lag.

Things an agent gets wrong:

- **Assuming each message arrives once.** By default a message may be delivered again after a failure.
- **Assuming order across a whole topic.**
- **Looking for an old message.** It may have passed the retention time.
- **Reading as an existing group.** That moves the group's position. Read under a new name.

## The six things

Lag is a stored figure for what a named reader has not yet received. Most tools cannot say whether a message reached anyone.

## Patterns frozen in

G5 (nothing erased), within the retention time. B2 (agree at the cut), as the registered form of a topic's messages.

## Used for what it was not made for

As a database, and as a queue of tasks.

## Probes

None. Not installed here.
