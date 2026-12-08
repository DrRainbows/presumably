# Bazel

Open source, from Google.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 8, making (the software factory).
- **Memory for:** what every output is built from: the whole graph of targets, their declared inputs, and the commands that produce them.
- **Engine:** it rebuilds only what changed, runs each command where only its declared inputs can be seen, and keeps results in a store addressed by content, which can be shared and can sit on other machines.
- **Speak to it:** its command line.
- **Unlike its family:** a build is treated as a function of its declared inputs. Because an undeclared input cannot be seen, the graph is a true statement of what depends on what, and it can be asked questions.

## What it holds

`BUILD.bazel` files beside the source, naming targets and their dependencies. `MODULE.bazel` for outside dependencies, with a lock file. Labels of the form `//folder:target`.

## Speak to it

- `bazel query 'deps(//app:main)'`: everything this target needs.
- `bazel query 'rdeps(//..., //lib:x)'`: everything that needs this. It answers "what must be retested if this changes".
- `bazel aquery //app:main`: the commands that would run.
- `bazel mod graph`: outside dependencies.
- `bazel build` and `bazel test` build and run.

Things an agent gets wrong: trusting the graph where a rule reaches outside its declared inputs. Then the promise does not hold, and nothing says so.

## Patterns frozen in

G7 (computed, not stored), F8 (line of sight to the want) in the form of exact dependency.

## Probes

None. Not installed here.
