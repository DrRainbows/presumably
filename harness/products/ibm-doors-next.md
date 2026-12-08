# IBM DOORS Next

Full name: IBM Engineering Requirements Management DOORS Next. Earlier names: Rational Requirements Composer, DOORS Next Generation (DNG).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead: try it read-only first.

## At a glance

- **Family:** 3, needs and requirements.
- **Memory for:** requirements as web resources, each with an address, grouped into modules, with typed links to work items and tests in sister tools.
- **Engine:** versions of whole sets of requirements (streams, baselines, change sets), where that option is switched on.
- **Speak to it:** OSLC over HTTP, returning RDF, and a second read-only interface made for reporting.
- **Unlike its family:** it shares only a name with DOORS. One requirement can sit in several modules. With versioning on, every question must say which version of the world it is asked about.

## Made because

IBM built it from about 2008 on its Jazz platform, to replace a Windows client with a browser and to tie requirements to IBM's work tracking and test tools (now Engineering Workflow Management and Engineering Test Management). Customers with decades in DOORS were asked to migrate. Many run both.

## What it holds

- **Project area > components > artifacts.** An artifact has a type, attributes and a number that is unique on the server. Its real identity is its web address.
- **Module:** an ordered structure of artifacts. The same artifact can be used in more than one module.
- **Links** with types: within the tool (satisfies, elaborates and others) and across tools (implemented by a work item, validated by a test case). A cross-tool link is stored on one side and shown on both.
- **Configurations**, where enabled: a stream is the moving version of a component, a baseline is a frozen one, a change set is a group of edits delivered together, and a global configuration picks one configuration from each tool so that requirements, tests and designs are read at matching versions.
- Collections, views, comments, reviews.

**Ask the tool what it holds:** start at `https://<server>/rm/rootservices`, follow it to the catalog of service providers, pick the project, and read its resource shapes. They list the artifact types and attributes as set up there.

## The six things

As the family, with two differences. "What it answers" can point into another tool by address. "When" is not one line of time: under configurations, the same artifact has different content in different streams, so a date alone does not say which text was in force.

## Exits

As the family. Approval is a review inside the tool or a workflow attribute. Under configurations, a change is "delivered" from a change set to a stream, and that delivery is the nearest thing to accepting a change.

## Speak to it

- **OSLC:** send `OSLC-Core-Version: 2.0` and `Accept: application/rdf+xml`. Query with `oslc.where` and `oslc.select` on the query address given by the service provider.
- **Reporting interface:** `https://<server>/rm/publish/resources?projectURI=...`, and `/rm/publish/modules`. Read-only, XML, good for pulling whole modules.
- **Login** is by a form or through IBM's authorization server, not by a simple key. A script has to follow redirects and keep cookies.
- **Out of the tool:** ReqIF, CSV and spreadsheet round trips.

Things an agent gets wrong:

- Leaving out the configuration. With versioning on, a request without a configuration (a header, or the `oslc_config.context` parameter) quietly returns the default stream.
- Treating the artifact number as the identity. It is the address, and under configurations the address of the idea differs from the address of one version of it.
- Looking for a link on the wrong server. Ask the tool that owns that link type.

## Hollow use

As the family, and: global configurations that nobody maintains, so the links between requirements and tests point across versions that never went together; change sets delivered without review because a review needs the approver to open the tool.

## Without it

As the family. The idea worth keeping is the global configuration: a named choice of which version of each record goes with which. A plain record still needs that.

## Probes

None. Not installed here. First reads on a real one: `GET /rm/rootservices`, then the service provider catalog it names.
