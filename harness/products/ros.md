# ROS

The Robot Operating System. The current generation is ROS 2.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product: it is not installed on this machine. Every command below is a lead.

## At a glance

- **Family:** 5, detailed design and analysis (flight software frames and operating systems). Open source.
- **Memory for:** a robot's software as programs that exchange typed messages, and recordings of everything they said.
- **Engine:** a message layer between programs, with tools to inspect, record and replay it, and a large body of shared software for navigation, manipulation and perception.
- **Speak to it:** the `ros2` command line.
- **Unlike its family:** the common framework of robotics research and much of the industry. A version hardened for spaceflight is being developed with NASA and space companies.

## Made because

A California robotics laboratory started it in 2007 so that researchers would stop rewriting drivers and message plumbing for every robot and could share the rest.

## What it holds

- **Nodes:** running programs.
- **Topics:** named streams of messages that any node may publish to or subscribe to.
- **Services:** a request and a reply.
- **Actions:** a longer exchange. One node sends a goal; the other accepts or rejects it; while working it sends feedback; at the end it sends a result with a status of succeeded, aborted or cancelled.
- **Message types,** defined in small text files. A stamped message has a header with a time and the name of the coordinate frame its numbers are in.
- **Bags:** recordings of chosen topics, which can be replayed as if live.
- **Parameters** of each node, and launch files that start a system.

## The six things

An action is the loop as a protocol between programs: an ask, an explicit acceptance, reports of progress, and a result with a stated outcome. The header on a stamped message carries when, and in which frame, with every value.

## Speak to it

`ros2 node list`; `ros2 topic list -t`; `ros2 topic echo <topic>`; `ros2 interface show <type>`; `ros2 action list`; `ros2 bag info <bag>`.

Things an agent gets wrong: comparing positions from two messages without checking their frames; mixing commands from the first and second generation.

## Patterns frozen in

E1 (the loop), between machines. C6 (which definition, which unit, as of when), in every header.

## Without it

It is code that runs on the robot. The action protocol is worth copying for work between any two agents.

## Probes

None. Not installed here.
