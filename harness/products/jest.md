# Jest

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (software test frames). Open source.
- **Memory for:** tests of JavaScript and TypeScript code, stored snapshots of expected output, and coverage figures.
- **Speak to it:** the `jest` command line (often through `npm test`).
- **Unlike its family:** it made the snapshot test popular: the first run stores whatever the code produced, and later runs compare against it. One option rewrites every stored snapshot to match the current output.

## Made because

Facebook released it in 2014 for testing its web interface code, with everything a project needed included so that there was nothing to configure. A newer tool with the same way of writing tests, Vitest, has taken over in projects built with the Vite toolchain.

## What it holds

- **Tests:** `test('name', () => { expect(x).toBe(y); })`, grouped with `describe`.
- **`test.skip`,** **`test.only`,** and **`test.todo('name')`,** a test that exists only as a title: a promise to write one.
- **Snapshots:** files under `__snapshots__` holding the output recorded when each snapshot test first ran.
- **Coverage,** with optional thresholds in the configuration that fail the run if not met.

## Speak to it

`jest --listTests` lists test files. `jest --json --outputFile=<file>` writes results. `jest --coverage` reports coverage. `jest -u` rewrites snapshots.

## Exits

`jest -u` is the "ask was changed" exit, taken for every snapshot at once with one keystroke and no reason. A reviewer sees only that the snapshot file changed.

## Hollow use

- Snapshot files that change in nearly every commit alongside the code.
- `test.todo` entries years old.
- Coverage thresholds lowered when they were missed.

## Without it

All of it.

## Probes

None. Not installed in this project, though Node.js and npm are on this machine.
