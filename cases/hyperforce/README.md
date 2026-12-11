# Hyperforce - Structure and Reusability 

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

I wrote this doc set from scratch: there were no Hyperforce pages before it. A reader can see which platform features run in which region, then follow a link to sign in, deploy, or open the public-sector control plane. The outlines below are the set. These notes are the judgment.

## Published pages

Published. These URLs are the live pages.

- [Salesforce Hyperforce Overview](https://docs.mulesoft.com/hyperforce/)
- [Hyperforce Release Notes](https://docs.mulesoft.com/hyperforce/hyperforce-release-notes)

The same table is included on:

- [Anypoint Platform Control Planes Overview](https://docs.mulesoft.com/control-planes/)
- [MuleSoft Government Cloud Plus](https://docs.mulesoft.com/govcloud-plus/)


## What this shows

**Information architecture.** The overview is the availability check. Sign-in, create, deploy, and configure stay on the control-plane task pages the overview links to. The navigation label is Hyperforce Infrastructure, with Overview and Release Notes under it.

**Complex technical content.** The set is a feature matrix and a region reference table, plus a dated release log. Each feature is marked Available, Planned, or Not planned.

## Situation

Someone choosing a region needs the matrix and the region list. Someone ready to build or deploy needs the control-plane task pages. Someone on the public-sector control plane needs that column on its own page. Those are three reading jobs, so the matrix is written once and each page includes the slice that matches the job.

## Constraints

The same availability facts appear on the overview, the control-plane overview, and the government page. A second copy of the table would drift the next time a region or a feature status changed. The status key has to name the page it sits on, so it stays outside the shared table. Regions stay grouped as Americas, Europe, Asia Pacific, and Government, matching the cloud names.

## Decisions

- One shared table, four region groups, included by tag. The overview includes every group. The control-plane overview includes Americas, Europe, and Asia Pacific. The government page includes only the Government table.
- The Available, Planned, and Not planned key is written on each page, in that page’s own words.
- The overview stops at availability, runtime compatibility, and links. Create, deploy, and configure stay on the control-plane pages.
- The duplicate endpoint table left this set. Those URLs already sit on the control-plane sign-in steps.

## Result

This navigation has two pages. The shared table also feeds the control-plane overview and the government page, and other task pages link back to the overview for the full matrix. A reader can check a region and leave for the task. The result is structural. This note has no traffic or support-ticket numbers for the change.

## Structure

There is no previous outline. These pages were new.

### Navigation

```text
Hyperforce Infrastructure
├─ Overview
└─ Release Notes
```

### Salesforce Hyperforce Overview

```text
Salesforce Hyperforce Overview
├─ Features Supported on Hyperforce
├─ Control Plane Regions
├─ Mule Runtime Version Compatibility
└─ See Also

```

### Shared table

The overview includes every region group. The control-plane overview includes the three commercial groups. The government page includes only the Government table.

```text
Features supported (shared table)
├─ Americas
├─ Europe
├─ Asia Pacific
└─ Government
```
