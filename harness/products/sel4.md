# seL4

Looked after by the seL4 Foundation.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems). Open source.
- **Memory for:** a microkernel, and beside it a machine-checked proof that its code does what its specification says.
- **Engine:** a small kernel in which every right to do anything is a token that must be held, and can be passed on only deliberately.
- **Unlike its family:** the first general-purpose operating system kernel proven correct, in 2009, with further proofs that it keeps partitions apart. In a United States defense program, attackers given full control of one partition of a helicopter's computer could not reach the flight software in another.

## Made because

An Australian research group set out to show that a real kernel could be proven and still be fast. The proof was done in [Isabelle](isabelle.md) and took many person-years.

## The six things

Authority is an object here. A program can act on something only if it holds the token for it, and who holds which tokens is the whole of the system's security. That is "with what authority" made mechanical.

The proof has a stated basis: particular processors, particular configurations, and assumptions about the hardware and the start-up code. A build outside the verified configuration is the same kernel without the proof.

## Things an agent gets wrong

Saying a system is verified because it uses this kernel. Ask which configuration was built and whether the proof covers it.

## Probes

None. Not installed here.
