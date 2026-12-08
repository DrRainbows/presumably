# Gerrit

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control), and family 10 as a review tool. Open source.
- **Memory for:** every proposed change to a Git repository, each as one commit under review, with its successive patch sets, the votes on it and the comments.
- **Engine:** rules that say which votes a change needs before it may be submitted.
- **Speak to it:** a REST interface and a query command over SSH. Changes are proposed by pushing to a special reference.
- **Unlike its family:** nothing enters a branch unreviewed, and the unit of review is a single commit that is revised until accepted. It also records whose turn it is to act on each change.

## Made because

Google wrote it in 2008 for the Android project, modelled on its internal review tool. Android has hundreds of repositories and thousands of contributors from rival companies, and its owners wanted every commit looked at and voted on by someone entitled to accept it. Chromium, Qt, OpenStack and many makers of chips and embedded software use it.

## What it holds

- **Change:** identified by a `Change-Id` line in the commit message, which stays the same while the commit is amended. Each amended commit pushed is a new **patch set.**
- **Labels:** named votes. The usual two are `Code-Review` from -2 to +2 and `Verified` from -1 to +1. A +1 says "looks good to me"; a +2 says "I approve, and I am allowed to". A -2 blocks until its giver withdraws it. `Verified` is normally set by the build system.
- **Submit requirements:** which labels at which values a change needs.
- **Attention set:** the people whose move it is, changed automatically as votes and replies arrive.
- **Comments** on lines of each patch set, each resolved or unresolved.
- **Permissions per branch** by group, inherited from parent projects.
- **Status:** new (open), merged, abandoned.

## The six things

Strong on authority: the scale of votes separates opinion from the right to approve, and permissions say who holds that right on each branch. Strong on "whose move", which almost no other tool records.

## Exits

Merged; abandoned (with a message, and it can be restored); or open, with the attention set saying who is holding it.

## Speak to it

- `GET https://<host>/changes/?q=status:open+project:<name>&o=DETAILED_LABELS&o=CURRENT_REVISION`. Search terms include `owner:`, `reviewer:`, `label:Code-Review=+2`, `is:submittable`, `age:1w`, `attention:<user>`.
- `GET /changes/<id>/detail` and `/changes/<id>/comments`.
- Every JSON answer starts with a line `)]}'` that must be stripped before parsing.
- Over SSH: `ssh -p 29418 <host> gerrit query --format=JSON status:open project:<name>`.

## Patterns frozen in

E12 (a second pair of eyes) as an absolute rule. G3 (a name that does not change) for a change under revision. B5 (one who answers), through the attention set.

## Hollow use

- +2 given within a minute of upload.
- The same two people approving each other's changes.
- `Verified` set by hand.
- Changes open for a year with an empty attention set.

## Without it

As GitHub. The two ideas to keep are the vote that distinguishes opinion from authority, and the record of whose move it is.

## Probes

None. Not installed here.
