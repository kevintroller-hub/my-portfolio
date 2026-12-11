# Troubleshooting - HTTP Connector

> Back to the [documentation cases](../README.md) · [portfolio home](../../README.md)

A troubleshooting page that starts with the failure. A developer can turn on the logs, open the section that names the failure, and copy a configuration that changes it. The outlines below are the change. These notes are the judgment.

## Published pages

Published on the latest HTTP Connector docs.

- [Troubleshooting HTTP Connector](https://docs.mulesoft.com/http-connector/latest/http-troubleshooting)

Before screenshots: add here.

## What this shows

**Information architecture.** Diagnostics come first. Each failure is its own section, titled with the problem. A throw-message list sits after the faults, and See Also points back to the listener and request references.

**Complex technical content.** The page is troubleshooting. The fault sections include configuration examples.

## Situation

The reader is a developer whose app fails on an HTTP request or listener. Some readers need the raw traffic before they know the fault. Others already have the error text. The throw list is for the second group, when the app surfaces a message such as `HTTP:TIMEOUT` and the reader needs to know what it means.

The earlier guide put wire logging and TLS debugging first, then folded the host-header fault and the encoding fault under one heading, Common Issues. There was no list of throw messages.

## Constraints

The workaround is a connector change the reader can make while the other system is fixed. Host header and encoding both tell the reader to report the failure to the server or client owner. The example shows only the setting that changes the failure. The navigation label matches the page title, Troubleshooting HTTP Connector. This change did not reorder the rest of the connector navigation.

## Decisions

- Put Enable Wire Logging and Enable TLS Debugging first. Wire logging is a Studio procedure plus the logger entry. TLS debugging is the system property.
- Remove the Common Issues wrapper. Host header misuse and HTTP encoding each became a section a reader can open by name.
- Inside those faults, use one order: what fails, why the connector and the other system disagree, what to do, then the example. What to do is two steps: report it, then the workaround. Encoding has two examples, one for the listener and one for the request. The host-header section also says what the connector sends if the example is skipped.
- Write OAuth as the error text, then three checks. That fault has no single configuration to paste.
- Write the closed-connection fault in the same order: the error text, the idle-timeout cause, the timeout to set, then a request-configuration example. That section was added later.
- Keep Understand Common Throws as a list after the faults. Each entry is the message, then what it means.

## Result

One troubleshooting page. The guide's two nested faults became named sections, and later faults follow that order. A reader who needs the traffic starts at wire logging. A reader who has the failure opens that section and gets the example. A reader who has only a throw message uses the list at the end. The result is structural. This note has no traffic or support-ticket numbers for the change.

## Before and after

The fault order below is the order inside a fault section. Those words are not headings on the page. No second page shares this shape.

### Troubleshooting HTTP Connector

Before

```text
HTTP Connector Troubleshooting Guide
├─ Wire Logging
├─ TLS Debug
├─ Common Issues
│  ├─ Host Header Misuse
│  └─ HTTP Encoding Support
└─ See Also
```

After

```text
Troubleshooting HTTP Connector
├─ Enable Wire Logging
├─ Enable TLS Debugging
├─ Troubleshoot Host Header Misuse
├─ Troubleshoot HTTP Encoding
├─ Troubleshoot OAuth2 Authorization Code Grant Type Issues
├─ Troubleshoot Remote Host Closed Connection Errors
├─ Understand Common Throws
└─ See Also
```

### Fault order

Host header, encoding, and the closed-connection fault use this order. OAuth stops at the checks. Understand Common Throws is the message, then what it means.

```text
Fault section
├─ What fails
├─ Why
├─ What to do
└─ Example
```
