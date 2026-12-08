# Selenium

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** nothing of its own. It is a way for a program to drive a browser. The tests and their results belong to whatever test library calls it.
- **Engine:** a standard protocol, now a web standard, that every browser maker implements for its own browser.
- **Speak to it:** libraries in Java, Python, C#, Ruby and JavaScript.
- **Unlike its family:** the oldest and most widely installed, standard in enterprise test departments, with a reputation for tests that fail from timing because the tester must write the waiting by hand.

## Made because

Written in 2004 at a consultancy that needed to test a web application across browsers. Its protocol was later adopted by the browser makers themselves, which is why it works everywhere and why newer tools could be built beside it.

## What it holds

A session with a browser, commands to find elements and act on them, and a grid for spreading sessions across many machines and browser versions. Verdicts, reports and history are in JUnit, pytest or whichever library wraps it.

## Used for what it was not made for

Copying data out of websites, and automating office work in applications that have no interface for programs.

## Hollow use

Fixed pauses ("wait five seconds") scattered through tests, and a suite everyone reruns until it passes.

## Without it

All of it, given something that can drive a browser.

## Probes

None. Not installed here.
