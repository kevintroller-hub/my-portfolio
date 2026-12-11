# Reorganization of TOC - Runtime Fabric

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

A navigation that follows the job. A reader can move from setting up a fabric, to running it, to deploying an app, without hunting through a flat list. The outlines below are the change. These notes are the judgment.

## Published pages

Version 2.5 and version 3.0 are both published. Each version keeps its own navigation. The 3.0 URL shows the new structure.

- [Anypoint Runtime Fabric 2.5](https://docs.mulesoft.com/runtime-fabric/2.5/)
- [Anypoint Runtime Fabric 3.0](https://docs.mulesoft.com/runtime-fabric/3.0/)

Screenshots of both navigations are at the [end of this page](#screenshots).


## What this shows

**Information architecture.** The root follows the life of a fabric, then the life of an app, then the command line, then troubleshooting. Section titles and page titles use the same gerund pattern, so the label in the navigation matches the page.

**Complex technical content.** The navigation organizes installation, configuration, troubleshooting, and the command reference.

## Situation

Two readers share the product. One sets up, operates, and hardens the fabric. The other deploys, manages, monitors, and hardens applications. A third path is the command line, used for both jobs.

In 2.5 those jobs sat side by side. Install, upgrade, uninstall, network, security, ingress, routes, persistence, and environment association were root topics. Deploy, monitor, schedules, property protection, and patch updates shared one list, Deploy and Manage Applications. The command line was a single link under Manage Runtime Fabric. Backup lived in that same manage list.

## Constraints

Both versions stay on the site, so 2.5 keeps the old list. Pages that serve setup and the command line remain on both paths: install, configure, back up, and uninstall. The 3.0 line also added pages. The new navigation had to absorb them without returning to a flat root.

## Decisions

- Order the root as overview, setup, fabric operations, fabric hardening, deploy, manage, monitor, harden apps, the command line, then troubleshooting.
- Remove Deploy and Manage Applications. Deploy, manage, monitor, and harden apps each get a section, because a platform admin and an app owner were sharing one list.
- Move the old root setup tasks under Setting Up Runtime Fabric: cluster preparation, network, install, configure, upgrade, and uninstall. Ingress, routes, persistence, proxies, and environment association sit under Configuring Runtime Fabric.
- Move security, Kubernetes practices, and permissions under Hardening Runtime Fabric. App property protection sits under Hardening Mule Apps.
- Give the command line its own section, Using RTFCTL Tool, with setup, fabric tasks, app tasks, and the reference. It had been one link under Manage Runtime Fabric.
- Retitle the short imperatives as gerunds so the navigation label matches the section: Install Runtime Fabric became Installing Runtime Fabric.

## Result

Eighteen root topics became eleven sections. The navigation lists 56 links in 2.5 and 90 in 3.0. Part of that growth is pages added on the 3.0 line. A reader setting up a fabric stays under Setting Up. A reader shipping an app moves through Deploying, Managing, Monitoring, and Hardening Mule Apps. A reader who needs a command uses Using RTFCTL Tool. The result is structural. This note has no traffic or support-ticket numbers for the change.

## Before and after

No shared page shape. This change is the navigation. Titles are the navigation labels. Where 2.5 left a label blank, the tree uses the page title readers saw.

### Anypoint Runtime Fabric

Before

```text
Anypoint Runtime Fabric
├─ Anypoint Runtime Fabric Overview
├─ Release Notes
├─ Requirements and Limitations
├─ Resource Allocation
├─ Preparing your VM/Bare Metal Cluster for Runtime Fabric Installation
├─ Secure Runtime Fabric
│  ├─ Configure Authorized Namespaces
│  ├─ Enable FIPS 140-2 Compliance Mode
│  ├─ Kubernetes Hardening Guide
│  ├─ MuleSoft Anypoint Runtime Fabric Security Architecture
│  ├─ RTFCTL Kubernetes Permissions
│  └─ Use a Local Registry
├─ Network Configuration
│  └─ Manage Proxies
├─ Install Runtime Fabric
│  ├─ Install Runtime Fabric Using rtfctl
│  ├─ Install Runtime Fabric Using Helm
│  ├─ Install Runtime Fabric as a Kubernetes (K8s) Operator
│  ├─ Install Multiple Instances on a Single Cluster
│  └─ Install Multiple Instances on a Single OpenShift Cluster
├─ Upgrade Runtime Fabric
│  ├─ Upgrade Runtime Fabric Using rtfctl
│  ├─ Upgrade Runtime Fabric Using Helm
│  └─ Upgrade Runtime Fabric as a Kubernetes (K8s) Operator
├─ Manage Runtime Fabric
│  ├─ View Runtime Fabric Health Details
│  ├─ Use the Runtime Fabric Command Line Tool
│  ├─ Replace a Mule License Key
│  ├─ Back Up and Restore Runtime Fabric
│  └─ Migrating to Helm Managed Runtime Fabric
├─ Uninstall Runtime Fabric
├─ Kubernetes (K8s) Best Practices for Runtime Fabric
│  ├─ Scalability Benchmarks
│  └─ Cluster Configurations
├─ Deploy and Manage Applications
│  ├─ Manage Mule Runtime Patch Updates
│  ├─ Create Namespaces for Application Deployments
│  ├─ Perform Mule Runtime Hardening
│  ├─ Deploy Mule Applications
│  ├─ Deployment Status Messages
│  ├─ Deploying and Managing Mule Apps from the CLI
│  ├─ Deploying Applications to Runtime Fabric using Maven
│  ├─ Monitor Applications Deployed to Runtime Fabric
│  ├─ Use a Log4j Appender
│  ├─ Protect App Property Values
│  ├─ Protect App Property Values with rtfctl
│  ├─ Review Application Versioning
│  ├─ Send Application-to-Application Requests
│  ├─ Deploy API Proxies
│  └─ Manage App Schedules
├─ Customize Mule application Kubernetes Resources
├─ Configure Ingress
├─ Configure OpenShift Routes
├─ Use Persistence Gateway
└─ Associate Business Groups and Environments
```

After

```text
Anypoint Runtime Fabric
├─ Anypoint Runtime Fabric Overview
│  └─ Requirements and Limitations
├─ Release Notes
├─ Setting Up Runtime Fabric
│  ├─ Preparing your VM/Bare Metal Cluster for Runtime Fabric Installation
│  ├─ Configuring Network
│  ├─ Installing Runtime Fabric
│  │  ├─ Installing Runtime Fabric Using Helm
│  │  ├─ Installing Runtime Fabric on OpenShift
│  │  ├─ Installing Multiple Instances on a Single Cluster
│  │  └─ Installing Multiple Instances on a Single OpenShift Cluster
│  ├─ Configuring Runtime Fabric
│  │  ├─ Associating Business Groups and Environments
│  │  ├─ Configuring Runtime Fabric Using RTFCTL
│  │  ├─ Configuring Ingress in Runtime Fabric
│  │  │  ├─ Configuring Ingress with HTTP Route-Template Custom Resource in Runtime Fabric
│  │  │  ├─ Configuring Ingress Resource Template in Runtime Fabric
│  │  │  └─ Configuring Ingress Endpoints for a Mule Application in Runtime Fabric
│  │  ├─ Configuring Red Hat OpenShift Routes
│  │  ├─ Configuring Persistence Gateway
│  │  ├─ Configuring Proxies
│  │  └─ Configuring Horizonal Pod Autoscaling (HPA)
│  ├─ Uninstalling Runtime Fabric
│  └─ Upgrading Runtime Fabric
│     ├─ Upgrading Runtime Fabric Using RTFCTL
│     ├─ Upgrading Runtime Fabric Using Helm
│     ├─ Upgrading Runtime Fabric on OpenShift
│     └─ Update rtfd Container Resources Before Upgrading on OpenShift
├─ Managing Runtime Fabric
│  ├─ Viewing Runtime Fabric Health Details
│  ├─ High Availability and Disaster Recovery
│  ├─ Replacing a Mule License Key
│  ├─ Downgrading Runtime Fabric Version
│  ├─ Migrating to Helm Managed Runtime Fabric
│  └─ Enabling Forwarding When Using firewalld
├─ Hardening Runtime Fabric
│  ├─ Securing Runtime Fabric
│  │  ├─ Runtime Fabric Security Architecture
│  │  ├─ Configuring Authorized Namespaces
│  │  ├─ Enabling FIPS 140-2 Compliance Mode
│  │  ├─ Using a Local Registry
│  │  └─ Hardening Mule Runtime
│  ├─ Configuring Kubernetes for Runtime Fabric
│  │  ├─ Kubernetes (K8s) Best Practices for Runtime Fabric
│  │  ├─ Scalability Benchmarks
│  │  ├─ Kubernetes Hardening Guide
│  │  └─ Customizing Mule Apps Kubernetes Resources
│  └─ Runtime Fabric Kubernetes Permissions
│     ├─ RTFCTL Kubernetes Permissions
│     ├─ Runtime Fabric Core Software Kubernetes Permissions
│     └─ Mule App Deployments Kubernetes Permissions
├─ Deploying Mule Apps
│  ├─ Allocating Resource for Application Deployments
│  ├─ Creating Namespaces for Application Deployments
│  ├─ Deploying Mule Apps Using Runtime Manager
│  ├─ Deploying Mule Apps Using Anypoint CLI
│  ├─ Deploying  Mule Apps Using Maven (Mule 4)
│  ├─ Deploying API Proxies
│  ├─ Deploying and Managing Mule Applications Using Anypoint Controller for Kubernetes
│  └─ Deployment Status Messages
├─ Managing Mule Apps
│  ├─ Managing Mule Apps Deployed to Runtime Fabric Using RTFCTL
│  ├─ Sending Application-to-Application Requests
│  ├─ Reviewing Mule App Versioning
│  ├─ Managing Mule App Schedules
│  ├─ Managing Mule Runtime Patch Updates
│  └─ Restarting Mule Applications on Runtime Fabric
├─ Monitoring Mule Apps
│  ├─ Exporting Telemetry Externally
│  ├─ Using Anypoint Monitoring with Runtime Fabric
│  ├─ Generating Apps Diagnostics and Analyzing with Einstein
│  └─ Migrate Log Forwarding Before Upgrading Runtime Fabric
├─ Hardening Mule Apps
│  ├─ Protecting Mule App Property Values
│  └─ Protecting Mule App Property Values Using RTFCTL
├─ Using RTFCTL Tool
│  ├─ Setting Up RTFCTL
│  │  └─ Installing RTFCTL Tool
│  ├─ Using RTFCTL for Runtime Fabric
│  │  ├─ Installing Runtime Fabric
│  │  ├─ Configuring Runtime Fabric
│  │  ├─ Backing Up and Restoring Runtime Fabric
│  │  ├─ Managing the Agent Truststore
│  │  ├─ Troubleshooting Runtime Fabric with RTFCTL
│  │  └─ Uninstall Runtime Fabric
│  ├─ Using RTFCTL for Deployed Mule Apps
│  │  └─ Managing Mule Apps Deployed to Runtime Fabric
│  └─ RTFCTL Reference
└─ Troubleshooting Runtime Fabric
```

## Screenshots

Version 2.5 navigation, before the change:

![Runtime Fabric 2.5 navigation on the docs site](screenshots/navigation-2.5.png)

Version 3.0 navigation, after the change:

![Runtime Fabric 3.0 navigation on the docs site](screenshots/navigation-3.0.png)
