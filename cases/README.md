# Documentation cases

> Back to the [portfolio home](../README.md)

Case studies of documentation I designed and wrote. Each case explains the decisions behind the work: the reader and the task, the topic structure, the information architecture, the constraints, and how I used AI along the way. Before-and-after outlines show the structure, and each case links to the published pages instead of copying them.

## Cases

| Case | What it shows | Doc types |
| --- | --- | --- |
| [Restructuring ingress configuration](configuring-ingress/) | Four overlapping pages turned into one configuration path, with matching navigation labels and a shared section order. Includes an AI-assisted draft and the correction I made to it. | Configuration, troubleshooting, reference tables |
| [Hyperforce: structure and reusability](hyperforce/) | One feature-availability table written once and reused on three pages, each showing the slice that matches its reader's job. | Feature matrix, region reference, release notes |
| [Runtime Fabric navigation reorganization](rtf-toc-reorganization/) | A flat navigation reorganized around the life of a fabric and the life of an app: 18 root topics became 11 sections. Includes screenshots. | Navigation for installation, configuration, troubleshooting, and reference |
| [RTFCTL command reference](rtfctl-reference/) | A command reference split from its task pages, ordered by the job, with index tables that match the command headings. | Command reference |
| [Troubleshooting HTTP Connector](troubleshoot-http/) | A troubleshooting page rebuilt to start from the failure, with one named section per fault and a consistent order inside each. | Troubleshooting, configuration examples |

## More published work

Other pages I wrote or rewrote on the MuleSoft documentation site.

### Pages

| Page | Doc type |
| --- | --- |
| [Configure HTTP Listener Source](https://docs.mulesoft.com/http-connector/latest/http-listener-ref) | Reference |
| [Configure Authentication for HTTP Requests](https://docs.mulesoft.com/http-connector/latest/http-request-ref) | Configuration |
| [Troubleshooting HTTP Connector](https://docs.mulesoft.com/http-connector/latest/http-troubleshooting) | Troubleshooting |
| [Use Anypoint Code Builder to Configure HTTP Connector](https://docs.mulesoft.com/http-connector/latest/http-connector-config-acb) | Procedure |
| [Salesforce Hyperforce](https://docs.mulesoft.com/hyperforce/) | Overview and feature matrix |
| [MuleSoft Government Cloud Plus](https://docs.mulesoft.com/govcloud-plus/) | Overview |
| [Installing Anypoint Platform Private Cloud Edition](https://docs.mulesoft.com/private-cloud/latest/install-workflow) | Installation |
| [Configure Horizontal Pod Autoscaling](https://docs.mulesoft.com/runtime-fabric/latest/configure-horizontal-autoscaling) | Configuration |

### Videos

Video scripts I wrote, embedded in the Runtime Fabric docs.

| Video | Where it appears |
| --- | --- |
| [Deploy Mule Apps to Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/deploy-to-runtime-fabric#:~:text=Watch%20this%20video%20to%20see%20how%20to%20deploy%20a%20Mule%20application%20to%20Runtime%20Fabric%20using%20Runtime%20Manager) | Deploying Mule Apps to Runtime Fabric |
| [Protect Mule App Properties](https://docs.mulesoft.com/runtime-fabric/latest/protect-app-properties) | Protecting App Property Values |
| [Review Mule App Versioning](https://docs.mulesoft.com/runtime-fabric/latest/app-versioning) | Reviewing App Versioning |

## How the cases are written

Each case follows the same template, created with my [create-portfolio-case](../skills/create-portfolio-case/) skill:

```
Case
├─ Published pages
├─ What this shows
├─ Situation
├─ Constraints
├─ Decisions
├─ Result
└─ Before and after
```
