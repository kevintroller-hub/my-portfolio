# Restructuring Ingress Configuration for Anypoint Runtime Fabric

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

I restructured the ingress configuration docs for Anypoint Runtime Fabric so a reader can follow one sequence from the overview to deploy. The outlines below are the change. These notes are the judgment behind them.

## Published pages


- [Configuring Ingress in Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/configure-ingress)
- [Configuring Ingress with HTTP Route-Template Custom Resource in Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/configure-ingress-http-resource)
- [Configuring Ingress Resource Template in Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/custom-ingress-configuration)
- [Configuring Ingress Endpoints for a Mule Application in Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/configure-ingress-endpoints)

### Before versions

PDF copies of the four pages as they were published before the change:

| Page | Before (PDF) |
| --- | --- |
| Configuring Ingress in Runtime Fabric | [before-configuring-ingress-overview.pdf](before-pdfs/before-configuring-ingress-overview.pdf) |
| Configuring Ingress with HTTP Route Template Custom Resource In Runtime Fabric | [before-http-route-template.pdf](before-pdfs/before-http-route-template.pdf) |
| Configuring Ingress Resource Template in Runtime Fabric | [before-ingress-resource-template.pdf](before-pdfs/before-ingress-resource-template.pdf) |
| Configuring Ingress Endpoints for Mule App Deployment | [before-ingress-endpoints.pdf](before-pdfs/before-ingress-endpoints.pdf) |

## What this shows

**Information architecture.** I turned four overlapping pages into one configuration path: navigation labels match the page titles, both template pages use the same sections, and the deployment step comes last.

**AI-augmented writing.** I used an AI workflow to draft the pages and check the new wording against our style guide. The draft repeated the ingress definition on every page. I kept that definition on the overview only. The structure, what to remove, and what not to document stayed my decisions.

**Complex technical content.** The pages walk through the configuration, keep a troubleshooting section for when the endpoint fails, and use tables to list each template value, where it goes, and what it means.

## Situation

Four pages described how a client reaches an application by URL, and they did not follow the order of the work. An administrator applies a template on the cluster. A developer selects the host and path when deploying. The pages mixed those two jobs. One template page put the deploy step before its prerequisites. The other was a concept article. The endpoints page sent every reader back through the older template. Navigation labels did not match the page titles.

## Constraints

File names and existing links stayed. A related routes page stayed a separate topic. Backup commands stayed on the command reference, because that tool cannot apply a template.

## Decisions

- Order the overview as the work happens: install, apply one template, finish prerequisites, then deploy.
- Use the newer template for a new setup. Keep the older template for clusters that already use it.
- Give both template pages the same sections. Define ingress once, on the overview.
- Make the endpoints page the last step for either template, and match each navigation label to its page title.
- Remove the upgrade instructions for unsupported versions. Move the question of which template to use onto the overview.

## Result

The change covers four pages, the navigation, and one shared task. A reader starts at the overview and walks one path. The two template pages now read as the same kind of task, and the endpoints page works after either one. The result is structural.

## Before and after

Each section shows Before, then After below it. Subsections are omitted.

### Navigation

Before

```text
Configuring Ingress
├─ Configuring Ingress Resource Template
├─ Configuring Ingress with HTTP Route Template Custom Resource In Runtime Fabric
└─ Configuring Ingress Endpoints for Mule App Deployment
```

After

```text
Configuring Ingress in Runtime Fabric
├─ Configuring Ingress with HTTP Route-Template Custom Resource in Runtime Fabric
├─ Configuring Ingress Resource Template in Runtime Fabric
└─ Configuring Ingress Endpoints for a Mule Application in Runtime Fabric
```

The OpenShift routes page stayed where it was, as a sibling of the overview.

### Overview

Before

```text
Configuring Ingress in Runtime Fabric
└─ No sections
```

After

```text
Configuring Ingress in Runtime Fabric
├─ How Ingress Reaches a Mule Application in Runtime Fabric
├─ Configure Ingress for a Mule Application in Runtime Fabric
└─ See Also
```

### Newer template

The title stayed. TLS and the permission grant moved above the endpoint step, and the FAQ section came out.

Before

```text
Configuring Ingress with HTTP Route-Template Custom Resource in Runtime Fabric
├─ Before You Begin
├─ How the HTTP Route Template Works
├─ Placeholder Properties
├─ Apply the HTTP Route Template
├─ Set the Endpoint in Runtime Manager
├─ Create the TLS Secret
├─ Grant the Agent Access to Create Routes
├─ Change a Template That Applications Already Use
├─ Frequently Asked Questions
└─ See Also
```

After

```text
Configuring Ingress with HTTP Route-Template Custom Resource in Runtime Fabric
├─ Before You Begin
├─ How the HTTP Route Template Works
├─ Placeholder Properties
├─ Apply the HTTP Route Template
├─ Create the TLS Secret
├─ Grant the Agent Access to Create Routes
├─ Set the Endpoint in Runtime Manager
├─ Change a Template That Applications Already Use
└─ See Also
```

### Older template

The title stayed. The page changed from a concept article into the same task sequence as the newer template.

Before

```text
Configuring Ingress Resource Template in Runtime Fabric
├─ Benefits of Custom Ingress Resource Templates
├─ How Ingress Resources Templates Work in Runtime Fabric
├─ Example Ingress Resource Templates
├─ Using TLS in the Ingress Template
├─ Modify an Existing Ingress Template
├─ Existing Ingress Configurations Translated Post-Upgrade
└─ Troubleshooting Ingress Issues
```

After

```text
Configuring Ingress Resource Template in Runtime Fabric
├─ Before You Begin
├─ How the Ingress Resource Template Works
├─ Placeholder Properties
├─ Apply the Ingress Resource Template
├─ Create the TLS Secret
├─ Set the Endpoint in Runtime Manager
├─ Change a Template That Applications Already Use
├─ Troubleshoot Ingress Resources
└─ See Also
```

### Endpoints

Before

```text
Configuring Ingress Endpoints for Mule App Deployment
├─ Before You Begin
├─ Create an Ingress Resource Template and Apply it in the Cluster
├─ Configure Ingress for a Mule App
└─ See Also
```

After

```text
Configuring Ingress Endpoints for a Mule Application in Runtime Fabric
├─ Before You Begin
├─ Configure the Endpoint in Runtime Manager
└─ See Also
```

### Shared shape of the two template pages

Both template pages follow this order. The permission step exists only on the newer template page. Troubleshooting remains on the older template page, after the change-a-template section.

```text
Both template pages
├─ Before You Begin
├─ How the Template Works
├─ Placeholder Properties
├─ Apply the Template
├─ Create the TLS Secret
├─ Grant the Agent Access to Create Routes
├─ Set the Endpoint in Runtime Manager
├─ Change a Template That Applications Already Use
└─ See Also
```
