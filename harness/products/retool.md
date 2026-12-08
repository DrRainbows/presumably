# Retool

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** internal tools: screens of tables, forms and buttons, each bound to queries against the company's own databases and services.
- **Engine:** none of its own on the data. It runs the queries its builders wrote.
- **Speak to it:** an interface for managing applications, users and permissions. The data is wherever the queries point.
- **Unlike its family:** made for developers, to build in an afternoon the back-office screens nobody wants to build: the refund tool, the support console, the approval queue. It keeps no copy of the data. It logs every query each person ran, with its parameters.

## Made because

Founded in San Francisco in 2017 on the observation that every company's internal tools are the same handful of parts over different tables, and that engineers resent writing them.

## The six things

It lays three parts of the skeleton over records a company already has: a form, permissions, and an audit log of who did what. Nothing is copied (pattern G8). Its applications can be kept in a code repository and reviewed like code.

## Without it

All of it. An assistant with the same access to the same tables does the same job, and needs the same audit log.

## Probes

None. Not exercised here.
