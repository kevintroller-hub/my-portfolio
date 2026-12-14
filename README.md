# Kevin Troller — Technical Writing & Docs Automation Portfolio

> **© 2026 Kevin Troller. All rights reserved.** The skills, projects, and case write-ups in this repository are my original work. You may view them, but you may not copy, modify, redistribute, or reuse them without my written permission. See [LICENSE](LICENSE).

Hi, I'm **Kevin Troller**, a Staff Technical Writer with 8+ years documenting integration platforms, APIs, and cloud infrastructure at MuleSoft (Salesforce).

I lead content strategy and information architecture across multiple product areas, set the standards my team follows, and build AI workflows that produce, audit, and improve docs at scale. I design content for developers and for the AI agents that now read our docs, structured for reuse and AI retrieval. I'm still hands-on: I write API references, troubleshooting guides, code samples, release notes, and video tutorials in a docs-as-code workflow (Git, GitHub, AsciiDoc, Antora, Cursor, VS Code).

This portfolio collects the skills and automation projects I built, plus case studies of documentation I designed and wrote.

## What's here

| Section | What you'll find |
| --- | --- |
| [📚 Documentation cases](cases/) | Case studies of published documentation: the structure, information architecture, and AI-assisted decisions behind each one, plus more published pages and videos. |
| [🧩 Skills](skills/) | 17 AI agent skills for creating, reviewing, building, and reporting on documentation. Each one runs in Claude Code, Cursor, or a similar agent. |
| [⚙️ Automation projects](projects/) | Larger, multi-step automations such as multi-agent pipelines that work across whole documentation repositories. |

## 📚 Documentation cases

Case studies of documentation I designed and wrote. Each one explains my decisions: the reader and the task, the topic structure, the information architecture, the constraints, and how I used AI. Before-and-after outlines show the structure, and each case links to the published pages.

| Case | What it shows | Technologies | Doc type and content |
| --- | --- | --- | --- |
| [Restructuring the CloudHub 2.0 API overview and reference](cases/cloudhub-api/) | An API overview reordered to follow the call, from choosing an API to reading a status code, and an endpoint index that names the API on every row. Includes PDFs of the before versions. | REST APIs, bearer-token authentication, curl, JSON, HTTP status codes and rate limits, VPN, AWS PrivateLink and Transit Gateway endpoints | **API overview:** task-based guide with inline curl examples, JSON responses, and status-code tables. **API reference:** endpoint index tables (method, API, path) |
| [Restructuring ingress configuration](cases/configuring-ingress/) | Four overlapping pages turned into one configuration path, with matching navigation labels and a shared section order. Includes an AI-assisted draft and the correction I made to it, plus PDFs of the before versions. | Kubernetes ingress, endpoints for Mule apps and their APIs, TLS secrets, Handlebars templates, cluster permissions | **Overview:** conceptual intro and a four-step task. **Template pages:** how-to guides with kubectl commands, YAML templates for Kubernetes Ingress, OpenShift Route, and Gateway API, placeholder tables, and troubleshooting scenarios. **Endpoints:** step-by-step UI guide with a screenshot |
| [Hyperforce: structure and reusability](cases/hyperforce/) | **Written from scratch.** A new doc set built around one feature-availability table, written once and reused on three pages, each showing the slice that matches its reader's job. | Multi-region cloud control planes, runtime version compatibility, single-sourced AsciiDoc includes | **Overview:** feature-availability matrix by region with Available, Planned, and Not planned status. **Also:** region reference and release notes |
| [Runtime Fabric navigation reorganization](cases/rtf-toc-reorganization/) | A flat navigation reorganized around the life of a fabric and the life of an app: 18 root topics became 11 sections. Includes screenshots. | Kubernetes, Helm, Red Hat OpenShift, Mule app and API deployment, FIPS compliance, CLI tooling | **Information architecture:** navigation for installation, configuration, troubleshooting, and reference topics, with before-and-after screenshots |
| [RTFCTL command reference](cases/rtfctl-reference/) | A command reference split from its task pages, ordered by the job, with index tables that match the command headings. | Command-line tool, Kubernetes, backup and restore, PEM and PKCS#12 truststores, heap and thread dumps | **Command reference:** grouped by task, with a summary table per group, syntax blocks, and example commands for each command, plus a numbered uninstall procedure |
| [Troubleshooting HTTP Connector](cases/troubleshoot-http/) | A troubleshooting page rebuilt to start from the failure, with one named section per fault and a consistent order inside each. | REST APIs, HTTP, TLS debugging, wire logging, OAuth 2.0 authorization code grant, XML configuration | **Troubleshooting guide:** organized by symptom, with XML configuration fixes, a Log4j wire-logging configuration, numbered Studio steps, and an error-type reference |

### More published work

Other pages I wrote or rewrote on the MuleSoft documentation site.

| Page | What it covers | Technologies | Doc type and content |
| --- | --- | --- | --- |
| [Configure HTTP Listener Source](https://docs.mulesoft.com/http-connector/latest/http-listener-ref) | How an app receives HTTP requests, routes them to flows, and sends responses | REST APIs, HTTP/HTTPS, TLS keystores and truststores, chunked encoding, DataWeave, XML, Anypoint Studio | **Task-based how-to:** about 48 numbered Studio steps, 9 XML configuration examples, DataWeave expressions, screenshots, and a complete sample app tested with curl |
| [Configure Authentication for HTTP Requests](https://docs.mulesoft.com/http-connector/latest/http-request-ref) | Connection setup, headers, parameters, response validation, streaming, and retries for outbound requests | REST API calls, Basic, Digest, and NTLM authentication, two-way TLS, DNS load balancing, RFC 7230 | **Task-based how-to:** numbered Studio steps for each setting, about 19 XML configuration examples, DataWeave expressions, limits tables, and screenshots |
| [Troubleshooting HTTP Connector](https://docs.mulesoft.com/http-connector/latest/http-troubleshooting) | Diagnosing and fixing HTTP request and listener failures (see the [case](cases/troubleshoot-http/)) | REST APIs, wire logging, TLS debugging, OAuth 2.0, HTTP encoding | **Troubleshooting guide:** organized by symptom, with XML configuration fixes and a Log4j wire-logging configuration |
| [Use Anypoint Code Builder to Configure HTTP Connector](https://docs.mulesoft.com/http-connector/latest/http-connector-config-acb) | Creating an integration project and configuring the listener, request, and security components in the IDE | REST APIs, VS Code–based IDE, Java, Apache Maven, XML | **Step-by-step IDE guide:** numbered procedures with XML and pom.xml snippets, settings reference tables, and screenshots |
| [Salesforce Hyperforce](https://docs.mulesoft.com/hyperforce/) | Which platform features are available, planned, or not planned in each regional cloud. Written from scratch (see the [case](cases/hyperforce/)) | Multi-region cloud infrastructure, data residency, control planes | **Overview:** feature-availability matrix by region with Available, Planned, and Not planned status |
| [MuleSoft Government Cloud Plus](https://docs.mulesoft.com/govcloud-plus/) | The US public-sector control plane: supported features, runtimes, and deployment models | FIPS 140-3, IPsec VPN, AWS Transit Gateway, AWS PrivateLink | **Reference:** feature-availability matrix of about 100 rows, plus runtime, deployment, and API contract enforcement tables |
| [Installing Anypoint Platform Private Cloud Edition](https://docs.mulesoft.com/private-cloud/latest/install-workflow) | Installing or upgrading the self-hosted platform, from pre-install checks to the install command | Kubernetes, NFS and CSI storage, container registries, DNS, TLS certificates | **Installation guide:** four stages, eight numbered pre-install steps, pcectl commands, and an annotated input.yaml template |
| [Configure Horizontal Pod Autoscaling](https://docs.mulesoft.com/runtime-fabric/latest/configure-horizontal-autoscaling) | CPU-based autoscaling for apps: cluster setup, scaling policy, status checks, and troubleshooting | Kubernetes HPA, Mule apps and APIs, metrics server, Cluster Autoscaler, Helm, kubectl, Amazon EKS | **Task-based how-to:** six steps mixing kubectl and Runtime Manager UI, YAML manifests, and a Helm troubleshooting section |

### Release notes

Release notes I wrote, as part of each product's release cycle.

| Release notes | What it covers | Technologies | Doc type and content |
| --- | --- | --- | --- |
| [Runtime Fabric 3.x Release Notes](https://docs.mulesoft.com/release-notes/runtime-fabric/runtime-fabric-release-notes-3.x.x) | Agent releases for the Kubernetes-based runtime, with supported Kubernetes versions and upgrade notes | Kubernetes, Helm, Red Hat OpenShift, container registries, TLS and mTLS certificates, FIPS | **Versioned release notes:** newest first, each with What's New, a Fixed Issues table, and supported Kubernetes versions, plus a Kubernetes support matrix |
| [Hyperforce Release Notes](https://docs.mulesoft.com/hyperforce/hyperforce-release-notes) | Each new regional cloud and the features available in it. Written from scratch (see the [case](cases/hyperforce/)) | Multi-region cloud infrastructure, data residency, control planes | **Dated release notes:** What's New entries by region launch, with a feature table |
| [CloudHub 2.0 Release Notes](https://docs.mulesoft.com/release-notes/cloudhub-2/cloudhub-2-release-notes) | Features and fixes for the managed container platform, from its launch onward | Ingress and path rewrite, VPN, private spaces, transit gateways, AWS PrivateLink, Horizontal Pod Autoscaling, Maven | **Dated release notes:** What's New entries and Fixed Issues tables |

### Videos

Video scripts I wrote, embedded in the Runtime Fabric docs.

| Video | What it covers | Technologies |
| --- | --- | --- |
| [Deploy Mule Apps to Runtime Fabric](https://docs.mulesoft.com/runtime-fabric/latest/deploy-to-runtime-fabric#:~:text=Watch%20this%20video%20to%20see%20how%20to%20deploy%20a%20Mule%20application%20to%20Runtime%20Fabric%20using%20Runtime%20Manager) | Deploying an app to a Kubernetes-based runtime from the management console | Kubernetes, Mule app and API deployment |
| [Protect Mule App Properties](https://docs.mulesoft.com/runtime-fabric/latest/protect-app-properties) | Encrypting sensitive app property values so no user can read them after they're set | Secrets management, encryption |
| [Review Mule App Versioning](https://docs.mulesoft.com/runtime-fabric/latest/app-versioning) | Viewing configuration history, updating a deployed app, and rolling back to an earlier version | Configuration versioning, rollback |

Each case follows the same template, created with my [create-portfolio-case](skills/create-portfolio-case/) skill.

## 🧩 Skills

| Area | Skills |
| --- | --- |
| ✍️ Create content | [create-release-notes](skills/create-release-notes/) · [create-faq](skills/create-faq/) · [create-video-script](skills/create-video-script/) · [create-integration-diagram](skills/create-integration-diagram/) · [create-comms](skills/create-comms/) · [draft-doc-from-issue](skills/draft-doc-from-issue/) · [process-rn-intake](skills/process-rn-intake/) |
| 🔍 Review & audit | [review-release-notes](skills/review-release-notes/) · [create-content-audit](skills/create-content-audit/) · [audit-question-coverage](skills/audit-question-coverage/) · [cx-content-ai-optimize](skills/cx-content-ai-optimize/) · [cx-ui-text-json-review](skills/cx-ui-text-json-review/) |
| 🛠️ Build & tooling | [fix-cx-build](skills/fix-cx-build/) · [docs-ui-mockup](skills/docs-ui-mockup/) |
| 📊 Reporting & career | [run-monthly-tracker](skills/run-monthly-tracker/) · [check-resume-role](skills/check-resume-role/) · [create-portfolio-case](skills/create-portfolio-case/) |

### Measured impact

| Skill | What it automates | Time with the skill | Time by hand | Example |
| --- | --- | --- | --- | --- |
| [create-content-audit](skills/create-content-audit/) | A seven-phase audit of a whole docs repository | 10–15 minutes | About 48 hours | [Content audit report](https://kevintroller-hub.github.io/my-portfolio/skills/create-content-audit/examples/runtime-platform-content-audit.html) |
| [audit-question-coverage](skills/audit-question-coverage/) | Measuring one page or section against real user and agent questions, across several sources | 3–5 minutes | 4–6 hours | [Coverage audit (demo)](https://kevintroller-hub.github.io/my-portfolio/skills/audit-question-coverage/examples/webhook-retries-question-coverage-audit-demo.html) |
| [draft-doc-from-issue](skills/draft-doc-from-issue/) | Analyzing a doc request, finding existing content, and drafting the update | 3–7 minutes | — | — |
| [create-video-script](skills/create-video-script/) | Turning one doc page into a first-draft video script | 5 minutes | About 1 hour | [Video script](skills/create-video-script/examples/alerts-in-management-console-video-script.md) |

See the [skills index](skills/) for a summary of each skill.

## ⚙️ Automation projects

| Project | Summary | Impact | Example |
| --- | --- | --- | --- |
| [video-script-pipeline](projects/video-script-pipeline/) | A multi-agent Claude Code pipeline that scans whole docs repos, finds pages that suit video, and writes, reviews, and logs a script for each one. | **151 files** analyzed and **29 scripts** written in **25 minutes**, down from more than 3 weeks (**99% less time**) | [Generated script](projects/video-script-pipeline/examples/alerts-in-management-console-video-script.md) |
| [expense-analyzer](projects/expense-analyzer/) | Automates monthly credit card statement analysis: parses transactions, categorizes spend, and generates interactive HTML dashboards with charts, savings tips, and a year-over-year comparativo. | Runs automatically every month, with no manual steps | [Live demo dashboard](https://kevintroller-hub.github.io/my-portfolio/projects/expense-analyzer/demo/Annual_2027_demo.html) |

See the [projects index](projects/) for details.

> **Note:** In the skills and projects, product names, repos, and internal identifiers are replaced with placeholders such as `[your-product]` or `[your-org]`. The documentation cases link to my published, public pages.

## Repository structure

```
├── README.md                    ← you are here (portfolio home)
├── cases/                       ← documentation case studies, one folder per case
├── skills/                      ← AI agent skills, one folder per skill
│   └── README.md                ← skills index
└── projects/                    ← automation projects, one folder per project
    ├── README.md                ← projects index
    ├── video-script-pipeline/   ← multi-agent video script pipeline
    └── expense-analyzer/        ← monthly expense dashboard automation
```

## Contact

Find me on GitHub at [@kevintroller-hub](https://github.com/kevintroller-hub).

## Copyright

© 2026 Kevin Troller. All rights reserved. See [LICENSE](LICENSE) for details. The published documentation pages, PDFs, and screenshots referenced in the [documentation cases](cases/) belong to their respective owners and are included only as examples of my work.
