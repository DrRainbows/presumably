# Zephyr

The real-time operating system, a Linux Foundation project. The test management products also called Zephyr are [a different thing](zephyr-test-management.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems). Open source.
- **Memory for:** as [VxWorks](vxworks.md): an operating system, not a record. Its configuration is unusually readable.
- **Engine:** a real-time kernel for small connected devices, with networking, drivers for hundreds of boards, and a test runner.
- **Speak to it:** a command-line tool (`west`) that fetches, builds and loads; a hardware description in text; and configuration in the same form the Linux kernel uses.
- **Unlike its family:** an operating system with a full open ecosystem around it, governed by a foundation and backed by the chip makers. It describes the hardware in a separate text file, so the same software moves between boards.

## The six things

The hardware description and the configuration are text under version control, so what a build was made for is on record.

## Probes

None. Not installed here.
