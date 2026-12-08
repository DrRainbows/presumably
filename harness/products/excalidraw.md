# Excalidraw

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 16, speech (whiteboards), and 4, as a drawing tool. Open source.
- **Memory for:** a sketch: boxes, diamonds, arrows and text, drawn to look done by hand.
- **Engine:** none.
- **Speak to it:** the file, which is JSON an agent can read and write.
- **Unlike its family:** the hand-drawn look is the point. A wobbly box says "this is a proposal", and people comment on it more freely than on a crisp diagram that looks decided.

## Made because

A software engineer wrote it in early 2020 for sketching architecture during calls. It needs no account, encrypts shared sessions so its own server cannot read them, and can be built into other tools, which many have done.

## What it holds

A `.excalidraw` file: a list of elements, each with a type, a position, a size and text. An arrow records which element it starts from and which it ends at, so the sketch can be read as a graph. An exported picture can carry the file inside it.

## The six things

None. But the style marks one thing about every statement in it that other drawing tools cannot: that it is tentative.

## Patterns frozen in

C9 (try it early where it is cheap), for an idea shown to others.

## Without it

All of it.

## Probes

None. Not installed here. The web version needs no account.
