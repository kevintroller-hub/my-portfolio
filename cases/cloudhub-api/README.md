# Restructuring API Overview and Reference - CloudHub 2.0

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

I restructured the API overview and the endpoint index so a developer can choose an API and make a call, and a reader who already knows the task can find the method and path. The outlines below are the change. These notes are the judgment behind them.

## Published pages

- [CloudHub 2.0 API](https://docs.mulesoft.com/cloudhub-2/ch2-api)
- [CloudHub 2.0 API Reference](https://docs.mulesoft.com/cloudhub-2/ch2-api-reference)

### Before versions

PDF copies of the two pages as they were published before the change:

| Page | Before (PDF) |
| --- | --- |
| CloudHub 2.0 API | [before-cloudhub-2-api.pdf](before-pdfs/before-cloudhub-2-api.pdf) |
| CloudHub 2.0 API Reference | [before-cloudhub-2-api-reference.pdf](before-pdfs/before-cloudhub-2-api-reference.pdf) |

## What this shows

**Information architecture.** The overview follows the call, from choosing an API to reading a status code. The reference stays an index, and each row names which API to use.

**AI-augmented writing.** I used an AI workflow to draft the restructure and check the wording against our style guide and an agent-readiness guide. The draft turned every reference section into a long explanation. I put that page back to a short lead and a table. What to add, what to leave on the task pages, and what not to guess stayed my decisions.

**Complex technical content.** The reference is a set of tables. The overview is the task for authenticating and making one call, with tables for the API choice, the task, and the status codes.

## Situation

Two readers share these pages, and they do not need the same thing. A developer who is starting needs to know which API owns the job, how to authenticate, and what a status code means. A reader who already has a task needs the method, the path, and which API to call. The old overview mixed a capability list, one sample, and status codes, and it did not assign each job to an API. The index listed common endpoints and left out operations that already lived on other task pages. One scheduler row named an API whose host the source page never printed.

## Constraints

Page titles, file names, and navigation labels stayed. The API portal remains the source for parameters and schemas. The task pages remain the source for full requests. A path stayed out of the index when the source pages never printed it.

## Decisions

- Order the overview as the call happens: choose an API, choose a task, authenticate, run one example, then read status codes.
- Keep the reference as tables, and name the API on every row.
- Leave full requests on the existing task pages, so the index does not become a second copy.
- Add the missing operations as short table sections. Leave the scheduler reset host unmarked.
- Remove the long reference draft. One sentence and a table are enough to scan.

## Result

The change covers two pages. Navigation did not change. A reader who is starting uses the overview. A reader who is looking up an operation uses the index, and the row names the API. The result is structural. This note has no traffic or support-ticket numbers for the change.

## Before and after

Each page shows Before, with After below it. Subsections are omitted. Navigation is unchanged, so it is not shown. The two pages do not share a section order, so there is no shared shape.

### CloudHub 2.0 API

Before

```text
CloudHub 2.0 API
├─ Base URLs
├─ Use the CloudHub 2.0 APIs
├─ Data Format
├─ Rate Limits
├─ Status Codes and Error Handling
└─ See Also
```

After

```text
CloudHub 2.0 API
├─ Choose the CloudHub 2.0 API or the Application Manager API
├─ Choose a CloudHub 2.0 API Task
├─ Authenticate and Collect Identifiers
├─ Call the APIs with curl
├─ Handle HTTP Status Codes and the Rate Limit
└─ See Also
```

### CloudHub 2.0 API Reference

Before

```text
CloudHub 2.0 API Reference
├─ Deployments (TCP)
├─ Private Spaces
├─ VPC Endpoints (Private Link)
├─ VPNs
├─ Transit Gateways
├─ Schedulers
└─ See Also
```

After

```text
CloudHub 2.0 API Reference
├─ Deployments (TCP)
├─ Private Spaces
├─ VPC Endpoints (Private Link)
├─ Inbound Endpoint Service
├─ VPNs
├─ Transit Gateways
├─ Schedulers
├─ Traffic Switching
├─ Private Space Upgrade
└─ See Also
```
