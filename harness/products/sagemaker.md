# SageMaker

Amazon SageMaker.

## Status

Recalled on 2026-11-26; known thinly. Not checked against an account.

## At a glance

- **Family:** 20, finding out (experiments in machine learning).
- **Memory for:** notebooks, training jobs, experiments, pipelines, a registry of models, and the endpoints that serve them, in Amazon's cloud.
- **Unlike its family:** every part is a managed service of one cloud.

## What it holds

A model in the registry has an approval status: waiting for a person's approval, approved, or rejected. A pipeline can be set to deploy only what was approved, so a named person's decision stands between a trained model and its use.

## Things an agent gets wrong

Starting things. A training job or an endpoint bills by the hour until someone stops it.

## Patterns frozen in

C7 (a gate before each step you cannot undo).

## Probes

None. It is a hosted service.
