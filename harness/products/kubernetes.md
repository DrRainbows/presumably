# Kubernetes

Open source, begun at Google in 2014.

## Status

Checked in part on 2026-11-26 against the `kubectl` client v1.32.2 installed here. No cluster is configured on this machine (seen here), so nothing was read from a running system. The rest was recalled the same day and is known well.

## At a glance

- **Family:** 8, making (the software factory), and 13, operating and sustaining.
- **Memory for:** what should be running and what is. Every object states what is wanted (`spec`), and the system writes back what it observes (`status`).
- **Engine:** controllers that compare the two without pause and act to close the difference, and a scheduler that places work on machines.
- **Speak to it:** `kubectl`, or the REST interface it uses.
- **Unlike its family:** the ask and the report sit side by side in one record, by design, and a machine works to make them agree. No other tool on the registry holds the loop so plainly.

## What it holds

- **Objects** of many kinds: pod, deployment, service, job, secret, namespace, and kinds that others define.
- **In each object's `metadata`:** name, labels, `ownerReferences` (this belongs to that), `generation` (how many times the ask has changed), and `managedFields` (which program or person set which field).
- **In `status`:** conditions, each with a type, true or false, a reason, a message and the time it last changed; and `observedGeneration`, the version of the ask that the status describes.
- **Events:** short reports, kept for about an hour.
- **A deployment's history** of earlier versions.

**Ask the tool what it holds:** `kubectl api-resources` lists the kinds; `kubectl explain deployment.spec` describes a field.

## Speak to it

- `kubectl get <kind> <name> -o yaml`, `kubectl describe <kind> <name>`.
- `kubectl get events --sort-by=.lastTimestamp`.
- `kubectl rollout status` and `rollout history`.
- `kubectl diff -f <file>` shows what applying a file would change (seen here in the help).
- `kubectl auth can-i --list` shows what the caller may do.

Things an agent gets wrong:

- **Changing a running system.** `apply`, `delete`, `scale` and `rollout undo` act at once. Ask first.
- **Reading "Running" as working.** Look at the Ready condition.
- **Reading a status that describes an older ask.** Compare `generation` with `observedGeneration`.
- **Assuming the files in the repository are what is running.** Someone may have edited the live object. `kubectl diff` tells.
- **Printing a secret.** Secrets are only encoded, not encrypted, in what `get` returns.
- **Concluding nothing happened** because there are no events. They expire.

## The six things

| Thing | In Kubernetes |
|---|---|
| Kind | `spec` is the ask and `status` is the report. The promise is not stored: the controller's taking up of the ask is implied. |
| Who, and with what authority | `managedFields` names who set each field. An audit log, if switched on, names the user. Roles say who may do what. |
| When | Creation time, and a time on every condition. |
| Basis | Not held, beyond an optional note. Why three copies and not five is in the repository's history or nowhere. |
| What it answers | `ownerReferences`. |
| Who may read | Roles, by namespace, kind and action. |

## Exits

The usual exit is that the controller fixes the thing. The ask can be changed. A difference that the controller cannot close stays visible as a condition (pending, crash loop, progress deadline exceeded) until someone acts. There is no way to record that a difference has been accepted.

## Patterns frozen in

E1 (the loop), run by a machine. G1 (shall, will, is), with the "will" left out. E3 (the standing mismatch), as a condition that stays false.

## Hollow use

Limits and health checks left unset. Objects edited by hand and never put back in the repository. A cluster for something that needed one computer.

## Probes

```probes
kubectl version --client => Client Version
kubectl --help => rollout
kubectl diff --help => --server-side
```
