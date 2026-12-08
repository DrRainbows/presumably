# Pulumi

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (computer systems as text).
- **Memory for:** as [Terraform](terraform.md): the declared set-up of cloud resources, and a state recording what exists.
- **Engine:** the same comparison of declared and real, with a preview before any change.
- **Speak to it:** the `pulumi` command line.
- **Unlike its family:** the declaration is a program in an ordinary language (TypeScript, Python, Go, C#, Java), not a special configuration language. Loops, functions, tests and packages come with the language. Secrets in the state are encrypted by default.

## Made because

Founded in Seattle in 2017 by former Microsoft engineers. Their view was that a configuration language grows until it is a poor programming language, so start with a real one and let developers use the tools they have.

## What it holds

- **Project:** a program and a settings file.
- **Stack:** one instance of the project (development, production), with its own configuration values and its own state.
- **State,** by default in the vendor's hosted service, or in storage the user chooses.
- **History** of every update to a stack, with who ran it and what changed.

## Speak to it

Reading only: `pulumi whoami`, `pulumi stack ls`, `pulumi stack output --json`, `pulumi stack history`, `pulumi stack export` (the state as JSON). `pulumi preview` shows what an update would do and contacts the provider.

Things an agent gets wrong: reading the program and assuming it knows the result. The resources are whatever the program computes when run, which can depend on configuration and on lookups.

## Hollow use

As Terraform.

## Without it

As Terraform.

## Probes

None. Not installed here.
