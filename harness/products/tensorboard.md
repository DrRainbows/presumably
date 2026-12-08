# TensorBoard

Open source, from Google.

## Status

Checked in part on 2026-11-26: the command is installed in this machine's system Python, and it failed to start, reporting a missing module (seen here). It was not repaired, since nobody asked. The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 20, finding out (experiments in machine learning).
- **Memory for:** nothing of its own. It reads the event files that a training program writes into a folder, and draws them.
- **Speak to it:** `tensorboard --logdir <folder>` starts a web page, by default on port 6006.
- **Unlike its family:** the oldest and simplest: curves of a run's measures over time, on the person's own machine. Its hosted sharing service was shut down.

## Things an agent gets wrong

Assuming an installed tool works. This one is on the path here and does not start.

## Probes

None. It does not run here as found.
