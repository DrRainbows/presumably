# QNX

From BlackBerry.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems).
- **Memory for:** as [VxWorks](vxworks.md): an operating system, not a record.
- **Engine:** a microkernel. Drivers and file systems are ordinary programs that talk to each other by messages, so one failing does not bring the system down.
- **Speak to it:** a Unix-like command line on the running system.
- **Unlike its family:** it is in hundreds of millions of cars, in medical devices and in industrial controls, with safety certification to the highest automotive level.

## The six things

Its message passing is a request and a reply: the sender waits until answered. The system's process listing shows each thread's state, including "waiting for a reply from" and "waiting to receive". At the level of the operating system, whose move it is can be read off a screen.

## Probes

None. Not installed here.
