# RabbitMQ

Open source. Owned by Broadcom.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a server. Every address below is a lead.

## At a glance

- **Family:** 18, integration and data (message pipes).
- **Memory for:** messages waiting in queues, and the rules that route each published message to queues.
- **Engine:** a broker. Senders publish to an exchange, the exchange routes by rules to queues, and readers take messages from queues and acknowledge each one.
- **Speak to it:** a standard messaging protocol; a management web page and HTTP interface on port 15672; a command line tool.
- **Unlike its family:** the opposite of [Kafka](kafka.md) in one respect. A message that has been read and acknowledged is gone.

## What it holds

Queues with the count of messages ready and the count delivered and not yet acknowledged. A message not acknowledged is delivered again. A side queue takes messages that could not be delivered.

## Speak to it

- `/api/queues` and `/api/overview` describe the broker.
- `rabbitmqctl list_queues name messages messages_unacknowledged`

## Things an agent gets wrong

**Looking at a message.** To read from a queue is to take from it. A look through the management page removes the message or changes its order and marks it as delivered before. The real reader may never see it. Read the counts and leave the messages.

## The six things

An acknowledgement is a stored receipt, per message, from the reader that took it.

## Probes

None. Not installed here.
