# PagerDuty

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 13, operating and sustaining (running software services).
- **Memory for:** who is on call for what and when; every alert that became an incident; who was notified, by what means, at what time; who acknowledged; and when it was resolved.
- **Engine:** schedules of people, and escalation: if nobody acknowledges within a set time, the next person is called.
- **Speak to it:** a REST interface with a token, and an address to which monitoring tools post events.
- **Unlike its family:** it holds no measurements. Since 2009 its one job has been getting the news of a fault to a person who will act, and proving that it did.

## What it holds

Services, each with an escalation policy. Schedules. Incidents in three states: triggered, acknowledged, resolved. A log for each incident of every notification and every response.

## The six things

It stores that a named person received the message, with the time. Few tools hold receipt at all; here it is the centre.

## Speak to it

- `https://api.pagerduty.com/incidents` lists incidents.
- A monitoring tool posts to `https://events.pagerduty.com/v2/enqueue` with an action of trigger, acknowledge or resolve. Posting there pages a person. Do not.

## Hollow use

Acknowledged within a minute and untouched for an hour. The same person paged every night. Low-urgency noise sent as pages, until people sleep through them.

## Patterns frozen in

E10 (bad news travels slowly upward), answered by a timer that sends it upward. F4 (say it back), as the acknowledgement. B5 (one who answers), by schedule.

## Probes

None. It is a hosted service.
