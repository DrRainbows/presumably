# Vehicle recall databases

In the United States, the records of the National Highway Traffic Safety Administration.

## Status

Checked in part on 2026-11-26: the agency's open interface returned the recalls for one make, model and year without an account (seen here). The rest was recalled the same day and is known thinly.

## At a glance

- **Family:** 19, rules and records between organizations (shared records of failure), and 11, quality.
- **Memory for:** safety recalls of vehicles and equipment, the complaints of owners, the agency's investigations, and the makers' bulletins to their dealers.
- **Speak to it:** an open interface at `https://api.nhtsa.gov/` (seen here), and a lookup by a vehicle's identification number that says whether that one vehicle has a recall not yet done.
- **Unlike its family:** it reaches the single unit. An owner can ask of their own car whether the fix was made.

## Exits

Makers report each quarter what share of the recalled vehicles has been repaired. Many recalls never reach all of them, and the figure is public.

## Patterns frozen in

A11 (tell the others what broke), G3 (a name that does not change) as the vehicle's number.

## Probes

```probes
curl -s -A harness-check/1.0 https://api.nhtsa.gov/recalls/recallsByVehicle?make=honda&model=accord&modelYear=2012 => Count
```
