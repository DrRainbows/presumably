# Burp Suite

From PortSwigger, England.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (security checking).
- **Memory for:** every request and response exchanged with a web application during a security test, and the issues found.
- **Engine:** it sits between a browser and the application so a tester can read, repeat and alter the traffic, and it has an automatic scanner.
- **Speak to it:** for an assistant, its exported reports. The program is a desktop tool for a human tester; a separate edition runs scheduled scans and has an interface for programs.
- **Unlike its family:** the standard working tool of people who test web applications for security by hand. Each issue it reports carries a confidence as well as a severity.

## Made because

One tester wrote it in 2003 for his own work and it became the trade's common instrument. A web application's flaws are found by watching and altering what the browser sends, which browsers do not let people do.

## What it holds

- **A project file** with the full history of traffic, the map of the site, and the scope: which hosts the tester is permitted to touch.
- **Issues:** a name, a host and path, a severity (high, medium, low, information) and a confidence (certain, firm, tentative), with the request and response that show it.

## The six things

An issue's basis is the exact request and response, attached. Confidence is the tool saying how sure it is of its own report, which few tools state.

## Speak to it

Read an exported issue report (XML or HTML). Do not operate the tool against any system without written permission from its owner; the scope setting exists for that reason.

## Hollow use

Scanner output delivered as a "penetration test" with nothing verified by hand, tentative findings included.

## Without it

The findings fit a plain record. The test itself is skilled work against a live system.

## Probes

None. Not installed here.
