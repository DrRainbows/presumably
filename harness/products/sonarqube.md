# SonarQube

From SonarSource, Geneva. The hosted version is SonarQube Cloud, formerly SonarCloud.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 10, checking (static analysis).
- **Memory for:** for each project and each analysis: issues in the code, measures such as test coverage and duplication, and whether the project passed its quality gate.
- **Engine:** rule checking in some thirty languages, and the gate: a set of conditions that turns many measures into one pass or fail.
- **Speak to it:** a scanner run in the build, and a web interface on the server.
- **Unlike its family:** the gate judges new code only. Old problems are counted and left; anything added or changed must meet the standard. That rule is why teams with large old code bases could adopt it.

## Made because

Founded in 2008 to put code quality in front of every developer as a routine measurement. Earlier tools produced reports that showed tens of thousands of old problems, which nobody could act on. The answer was to stop the backlog growing: hold each change to the standard and let the old debt shrink as code is touched.

## What it holds

- **Project > branches and pull requests > analyses.**
- **Issue:** a rule, a file and line, a kind (bug, vulnerability, code smell), a severity and a status. Recent versions use the statuses open, accepted, false positive and fixed. "Accepted" replaced the older name "won't fix".
- **Security hotspot:** code that needs a person to look, with a review status and an outcome of acknowledged, fixed or safe.
- **Measures:** coverage (imported from the test tools, not computed here), duplication, complexity, counts of issues, and estimates of effort to fix.
- **Quality profile:** which rules are on for a language. **Quality gate:** conditions such as "coverage on new code at least 80 percent" and "no new blocker issues".

## The six things

An issue is a claim with a rule and a place. Who changed its status, and when, is kept. A gate result is a report with its basis: the conditions and the measures at that analysis.

## Exits

Fixed; false positive (the report was wrong); accepted (the difference is accepted, and the tool now says so in that word). Changing the profile or the gate changes the ask.

## Speak to it

| To do this | Call |
|---|---|
| Open issues | `GET /api/issues/search?componentKeys=<project>&resolved=false` |
| Gate result | `GET /api/qualitygates/project_status?projectKey=<project>` |
| Measures | `GET /api/measures/component?component=<project>&metricKeys=coverage,new_coverage,bugs` |
| Hotspots | `GET /api/hotspots/search?projectKey=<project>` |
| Past analyses | `GET /api/project_analyses/search?project=<project>` |

Things an agent gets wrong: reading "gate passed" as "the code is good" (it says the new code met the conditions); reading coverage as measured here (it is whatever the build reported).

## Patterns frozen in

E3 (the standing mismatch), handled by rule: the old backlog is declared standing, and only new differences demand an exit.

## Hollow use

- A gate with conditions nobody can fail.
- Issues marked false positive or accepted in bulk by one account.
- "New code" defined so that almost nothing counts as new.
- A coverage condition met by tests that assert nothing.

## Without it

Issues, measures and gate results fit a plain record. Rule checking is computation.

## Probes

None. Not installed here. It installs without an account; the first read on a running one is `GET /api/system/status`.
