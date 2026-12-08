# Microsoft Teams

Part of [Microsoft 365](microsoft-365.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against a tenant. Every address below is a lead.

## At a glance

- **Family:** 16, speech.
- **Memory for:** chat in channels and in private, meetings with their recordings and transcripts, and the files shared in both.
- **Engine:** none on the content. Its assistant writes a recap of a meeting: a summary, the tasks it heard, and who said what.
- **Speak to it:** Microsoft Graph.
- **Unlike its family:** it comes with the office suite, so it is the default chat and meeting tool of most large organizations, whatever they would have chosen. Its files are not in it: they sit in SharePoint and OneDrive.

## Made because

Released in 2017 as Microsoft's answer to Slack, built on the mail, file and calling services it already ran. Bundling it with the suite gave it more users than any rival within three years.

## What it holds

- **Teams > channels > posts,** each post with threaded replies.
- **Chats** between two people or a group, and one per meeting.
- **A message:** sender, created time, last edited time, deleted time if any, body, mentions, reactions, the id of the post it replies to, and an importance mark.
- **Meetings:** the invitation, who attended and when they joined and left, a recording, a transcript with speakers named, and the machine-written recap.
- **Files:** a channel's files are a folder in the team's SharePoint site. Files sent in a chat are in the sender's own OneDrive.
- **Approvals:** a small built-in form: someone asks, named people approve or reject, and the outcome is kept.

## The six things

For a message: who, when, who may read, and within a thread, what it answers. Kind is unmarked. An approval is one of the few places a decision is a record of its own. An attendance report says who was in the room when something was said.

## Exits

None for talk. The recap lists tasks and names people for them. Nobody named has agreed to anything: it is an assignment made by a machine from overheard speech.

## Speak to it

| To do this | Call |
|---|---|
| Posts in a channel | `GET /teams/<team>/channels/<channel>/messages` |
| Replies to one | `GET /teams/<team>/channels/<channel>/messages/<id>/replies` |
| A person's chats | `GET /me/chats`, then `/chats/<id>/messages` |
| A meeting's transcripts | under the user's online meetings: `/transcripts` |

Reading other people's channel messages in bulk needs permissions an administrator must grant, and some of those calls are metered.

Things an agent gets wrong: looking for a file inside Teams; treating an edited message as what was first said; reading the recap as minutes.

## Hollow use

As the family. Particular to Teams: a team and a channel created for every initiative, most of them silent within a month.

## Without it

A plain record holds the messages. People in a room agreeing, or a call, is what stays.

## Probes

None. Not exercised here.
