# GitHub

Owned by Microsoft since 2018.

## Status

Recalled on 2026-11-26; known well. The `gh` command line is installed on this machine and was used on 2026-11-26 to check that this project's repository is private and to push to it; the probes below cover the commands that need no login. Other lines are recalled.

## At a glance

- **Family:** 6, product data, configuration and change (hosting for version control).
- **Memory for:** Git repositories, and around them the proposed changes (pull requests) with their reviews and automatic checks, issues, releases, and the rules about who may merge what.
- **Engine:** running checks on every proposed change and blocking the merge until they pass; code scanning; search.
- **Speak to it:** the `gh` command line, a REST interface and a GraphQL interface.
- **Unlike its family:** where the world's open-source code lives, so its forms have become everyone's defaults. The pull request is the most widely used change-control form there is.

## Made because

Founded in San Francisco in 2008. Git made every copy a full repository and left open how strangers would offer each other changes. GitHub's answer was the fork and the pull request: copy the project, change the copy, ask the owner to pull, and discuss it in one thread. Companies then adopted the same form for work between colleagues.

## What it holds

- **Repository,** owned by a user or an organization, public, internal or private.
- **Pull request:** a numbered request to merge one branch into another. It has commits, a discussion, reviews (approve, request changes, comment), the results of checks, and a state: open, draft, merged, or closed without merging.
- **Issue:** numbered in the same sequence as pull requests, with labels, assignees, a milestone and a state. A closed issue carries a reason: completed, not planned, or duplicate.
- **Rules on branches:** required reviews, required checks, and a `CODEOWNERS` file naming who must review which paths.
- **Actions:** workflows defined in the repository under `.github/workflows`, run on events, each run kept with its logs.
- **Releases and tags, packages, security alerts** on dependencies and code, and an **audit log** for organizations.

**Ask the tool what it holds:** `gh repo view --json name,visibility,defaultBranchRef`, and `gh api repos/<owner>/<repo>` for everything else.

## The six things

| Thing | In GitHub |
|---|---|
| Kind | A pull request is an ask to change the shared line. A review is a decision. A check result is a report. Issues are not marked: an issue may be an ask, a report or a question, told apart by labels at best. |
| Who, and with what authority | Author, reviewers and merger, by account. The branch rules and `CODEOWNERS` state who is entitled to approve. Administrators can be allowed to bypass. |
| When | Every event is timed. The issue timeline keeps them all. |
| Basis | The difference itself, the check results attached to it, and the discussion. |
| What it answers | A pull request that says "Closes #123" is linked to that issue and closes it on merge. Otherwise only by mention. |
| Who may read | The whole repository or none of it. |

## Exits

A pull request: merged; closed unmerged, which may mean rejected, replaced or abandoned and does not say which; left open. An issue: completed, not planned, duplicate. "Changes requested" is a way of staying open with the next move assigned to the author.

## Speak to it

| To do this | Run |
|---|---|
| Proposed changes and their outcome | `gh pr list --state all --json number,title,author,reviewDecision,mergedAt` |
| One of them in full | `gh pr view <n> --json reviews,commits,statusCheckRollup,closingIssuesReferences` |
| Issues | `gh issue list --state all --json number,title,state,stateReason,labels` |
| Everything that happened to an issue | `gh api repos/<owner>/<repo>/issues/<n>/timeline` |
| The rules on a branch | `gh api repos/<owner>/<repo>/branches/<branch>/protection` |
| Check runs | `gh run list --json name,conclusion,createdAt` |

Things an agent gets wrong: the issues list in the REST interface includes pull requests; a number may be either; rate limits apply per hour.

## Hollow use

- Approvals seconds after the request, or with no comment on changes of thousands of lines.
- A required check that has never failed.
- One team listed as owner of every path.
- Administrators merging past the rules as a habit.
- Issues closed by a robot for being old. That is an exit nobody chose.
- Pull requests with no linked issue and a one-word description.

## Skip

Projects boards, discussions, wikis, pages and sponsorship, unless the task is about them.

## Without it

The repository is Git and needs no host. What stays: the rule about who may accept a change, the reviewer who stands behind an approval, and a place that strangers both trust to hold the shared copy.

## Probes

```probes
gh --version => gh version
gh pr list --help => --state
gh issue list --help => --json
gh api --help => --paginate
```
