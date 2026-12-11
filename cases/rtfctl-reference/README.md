# Command Reference - Runtime Fabric RTFCTL

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

A command reference that follows the job. A developer can look up an `rtfctl` command without leaving the task they were doing. The outlines below are the change. These notes are the judgment.

## Published pages

- [RTFCTL Reference](https://docs.mulesoft.com/runtime-fabric/latest/rtfctl-reference)

Before screenshots: add here.

## What this shows

**Information architecture.** Using RTFCTL Tool leads to a task page for the job and to RTFCTL Reference for the command. The reference title matches the navigation label. Each section lists commands in the same order as its index table.

**Complex technical content.** The page is a command reference: index tables plus syntax for installation, configuration, troubleshooting, application management, and uninstall.

## Situation

Two readers share the tool. One is installing, configuring, backing up, troubleshooting, or uninstalling a fabric, or managing an application or the agent truststore. That reader uses the task page. The other already knows the command and needs the form. That reader uses the reference.

Before this split, both readers opened one page. Navigation labels for configuring, troubleshooting, managing apps, and the reference landed on anchors in that page. The page title was Using the Runtime Fabric Command Line Tool. The navigation label was RTFCTL Reference.

## Constraints

The command text has to stay shared. The install guide, the backup page, the configure page, the troubleshoot page, the truststore page, and the uninstall page all show the same commands as the reference. A second write-up would drift. The same command block has to sit under a task-page title and under a section on the reference.

The Mule app task page still includes a separate copy of the app commands.

## Decisions

- The reference is the catalog. The task page keeps the job. Truststore explanation and sample workflows stay on Managing the Agent Truststore. The install procedure stays on Installing Runtime Fabric.
- Section order follows the life of a fabric: install and validate, back up and restore, configure, troubleshoot, manage apps, truststore, uninstall. The shared command file stores the app commands earlier. The reference places configure and troubleshoot before them.
- Each command group opens with a two-column index. The command headings repeat that row order.
- Inside a command, the base form comes first. Variants follow: another flag, a chosen replica, another control plane, or a non-interactive form. Truststore commands follow the work: inspect, retrieve, edit a local file, write it back, then the one-step refresh.
- Uninstall stays a numbered procedure. It runs through Runtime Manager and the cluster, then the command.
- The old page's essays left the catalog: auditing, command output, and downloads of older CLI builds. License, heap dump, and replica how-tos became forms under the command that does the work.
- The page title is the navigation label: RTFCTL Reference.

## Result

One reference page, seven command groups, and a see-also link back to Using RTFCTL Tool. The tool navigation now separates setup, fabric tasks, app tasks, and the reference. A reader doing the job stays on the task page. A reader looking up a form uses the reference, in the same job order, with the index and the headings aligned. The result is structural. This note has no traffic or support-ticket numbers for the change.

## Before and after

Each section shows Before, with After below it. Command headings are included because the order is the point.

### Using RTFCTL Tool

Before

```text
Using RTFCTL Tool
├─ Setting Up RTFCTL
│  ├─ Enabling RTFCTL Kubernetes Permissions
│  └─ Installing RTFCTL Tool
├─ Using RTFCTL for Runtime Fabric
│  ├─ Installing Runtime Fabric
│  ├─ Configuring Runtime Fabric
│  ├─ Uninstalling Runtime Fabric
│  ├─ Upgrading Runtime Fabric
│  ├─ Backing Up and Restoring Runtime Fabric
│  ├─ Troubleshooting Runtime Fabric
│  └─ Replacing a Mule License Key
├─ Using RTFCTL for Deployed Mule Apps
│  ├─ Managing Mule Apps Deployed to Runtime Fabric
│  └─ Protecting Mule App Property Values
└─ RTFCTL Reference
```

After

```text
Using RTFCTL Tool
├─ Setting Up RTFCTL
│  └─ Installing RTFCTL Tool
├─ Using RTFCTL for Runtime Fabric
│  ├─ Installing Runtime Fabric
│  ├─ Configuring Runtime Fabric
│  ├─ Backing Up and Restoring Runtime Fabric
│  ├─ Managing the Agent Truststore
│  ├─ Troubleshooting Runtime Fabric with RTFCTL
│  └─ Uninstall Runtime Fabric
├─ Using RTFCTL for Deployed Mule Apps
│  └─ Managing Mule Apps Deployed to Runtime Fabric
└─ RTFCTL Reference
```

### RTFCTL Reference

Before, this was one page. The navigation label RTFCTL Reference opened it, and so did the task labels, at different anchors.

```text
Using the Runtime Fabric Command Line Tool
├─ Install rtfctl
│  ├─ Running Commands
│  └─ Checking for Proxy Settings
├─ Commands for Configuring Runtime Fabric
│  ├─ `apply`
│  ├─ `update`
│  ├─ `wait`
│  └─ `renew`
├─ Commands for Installing and Upgrading Runtime Fabric
│  ├─ `install`
│  ├─ `backup`
│  ├─ `restore`
│  ├─ `validate`
│  └─ `version`
├─ Commands for Managing Applications on Runtime Fabric
│  ├─ `delete`
│  ├─ `disk`
│  └─ `restart`
├─ Commands for Troubleshooting Runtime Fabric
│  ├─ `get`
│  ├─ `ping`
│  ├─ `report`
│  ├─ `status`
│  └─ `test`
├─ Usage
│  ├─ Install a Mule license
│  ├─ Capture a Heap Dump
│  └─ Working with Multiple Replicas
├─ Auditing rtfctl Operations
├─ Understanding rtfctl Output
├─ Download Previous rtfctl CLI Versions
└─ See Also
```

After

```text
RTFCTL Reference
├─ Install, Upgrade, and Validate Runtime Fabric with RTFCTL
│  ├─ `install`
│  ├─ `validate`
│  └─ `version`
├─ Back Up and Restore a Runtime Fabric with RTFCTL
│  ├─ `backup`
│  └─ `restore`
├─ Configure Runtime Fabric with RTFCTL
│  ├─ `apply`
│  ├─ `update`
│  ├─ `wait`
│  └─ `renew`
├─ Troubleshoot Runtime Fabric with RTFCTL
│  ├─ `get`
│  ├─ `ping`
│  ├─ `report`
│  ├─ `status`
│  └─ `test`
├─ Manage Mule Apps on Runtime Fabric with RTFCTL
│  ├─ `delete`
│  ├─ `describe`
│  ├─ `disk`
│  ├─ `memory`
│  ├─ `package`
│  ├─ `restart`
│  ├─ `heapdump`
│  └─ `threaddump`
├─ Manage the Agent Truststore with RTFCTL
│  ├─ `agent-truststore info`
│  ├─ `agent-truststore retrieve-agent-truststore`
│  ├─ `agent-truststore retrieve-ca-pem`
│  ├─ `agent-truststore merge-pem-into-p12`
│  ├─ `agent-truststore merge-pem-into-pem`
│  ├─ `agent-truststore update-truststore-in-secret`
│  ├─ `agent-truststore update-ca-pem-in-secret`
│  └─ `agent-truststore refresh-secret-with-pem`
├─ Uninstall Runtime Fabric with RTFCTL
└─ See Also
```

### Shared shape

The install procedure and the truststore workflows exist only on their task pages. The reference and those task pages share the command group.

```text
Command group
├─ Intro line
├─ Command table
└─ Command
   ├─ Purpose
   ├─ Base form
   └─ Variants
```
