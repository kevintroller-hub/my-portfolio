# Fixed Issue Descriptions

> **NOTE**: This page gives guidance and before/after rewrite examples for fixed issues. For information on writing new feature descriptions, see What's New Guidelines. For information on structuring and formatting Release Notes, see Release Notes Style Guidelines and Use the Release Notes Templates.

## General Guidelines

- Describe the fixed issue in terms of how the user experienced it.
- Don't include back-end changes or changes that don't affect the user interface, behavior, or usage.  
  This type of change should appear in the Change Log only, unless specifically requested by the PM.
- Present fixed issues in a table with the ticket number in the second column. Do not link to the ticket number.  
  The ticket number is required for auditing purposes. Contact your team if you don't have a ticket number.
- List the fixed issues in order of importance, if possible.

## Writing Fixed Issue Descriptions

Use these guidelines when writing fixed issue descriptions:

- Remove verbiage such as "Fixed an issue in which (or where) *something happened*".
- Remove descriptions of **how** the issue was fixed.
- Describe the issue in terms of the user experience and how it now works correctly.
- Write the issue description in terms of how the user experienced it.
- Describe the issue in terms of how it now works correctly.
- Try to describe the issue in present tense, active voice, as shown in the documented patterns. (Doesn't apply to descriptions of library upgrades.)
- Provide a link to the full documentation, if applicable; for example, if a fix involves a new feature.
- Use the patterns in the sections that follow when writing release note descriptions.

We are handling inclusive language changes in the What's New section. See Inclusive Language Enhancements in Release Notes.

NOTE: Whether or not to bold component names depends on the standards for your product.

## Using AI to Check Fixed Issue Descriptions

Don't use external style guidelines that don't apply to this product's release notes format — other products' RN guidelines can result in suggestions that completely contradict the correct style.

Instead, use the guidance in this page (point your LLM/agent at the page directly or download the markdown version).

## Example Fixed Issues Section

```asciidoc
[%header%autowidth.spread]
|===
|Issue Resolution|ID
|Message Flows now appear in chronological order. |TICKET-12345678
|Batch jobs no longer hang when using persistent queues. |TICKET-91234567
|`NullPointerException` errors no longer occur when using HTTP Connector
inside a connector built with an XML SDK. |TICKET-89123456
|===
```

## Fixes for Issues That Returned Error Messages

### *<error-message>* errors no longer occurs when *<action>* and *<optional condition>*.

| Before | After |
|--------|-------|
| Fixed an issue that raised `NoSuchBeanDefinitionException` errors when deploying policies with extensions that were also used by the targeted application. | `NoSuchBeanDefinitionException` errors no longer occur when you deploy policies with extensions that are also used by targeted applications. |
| Fixed `An internal error occurred during: "Reload types…​"` error when creating a new metadata definition using the Transform Message component in a flow. | `internal error occurred during: "Reload types…​"` errors no longer occur when Studio creates a new metadata definition using the Transform Message component in a flow. |

## Fixes for Issues Related to Incorrect Behavior

When a fixed issue changes user-visible behavior, include the fix in the *What's New* section if:

- The fix changes default behavior (users upgrading will experience different behavior without changing their configuration)
- The fix changes behavior in ways that affect user workflows, outputs, or expectations
- The change is documented or requires documentation

If included in What's New:

- Provide a link to the relevant documentation
- For default behavior changes, explicitly state both the previous and new default behavior

### *<feature>* now *<behavior>* when *<condition>*.

| Before | After |
|--------|-------|
| Application doesn't get stuck when a dynamic flow reference resolves to non existent flow. | Applications now continue to run correctly when a dynamic flow reference resolves to a nonexistent flow. |
| Fixed error propagation with [Product] cluster setups when the error was not serializable. | The error propagation mechanism now works correctly in [Product] clusters when an error is unserializable. |
| Fixed an issue in which [Product] did not honor the TTL (time to live) configured in the app Cache scope. | [Product] now correctly honors the time to live (TTL) configured in the app Cache scope. |
| For users who are not logged in, public portals display a disabled request access button with a tooltip explaining that the user must log in to make a request. | Public portals now enable the **Request Access** button for users who aren't logged in. |

### *<Feature>* no longer *<behavior>* due to *<condition>*.

| Before | After |
|--------|-------|
| Resolved problem where a scheduler job gets stuck due to a parallel concurrency condition. | Scheduler jobs no longer stop due to a parallel concurrency condition. |
| The connector threw a `NumberFormatException` when using an empty string in proxy-related system properties. | The connector no longer throws a `NumberFormatException` error when proxy-related system properties include empty strings. |
| Partner Manager sent sync message disposition notifications (MDNS) and async MDNs when the sender explicitly requested async MDNs for AS2 inbound messages. | Partner Manager no longer sends sync message disposition notifications (MDNS) and async MDNs when the sender explicitly requested async MDNs for AS2 inbound messages. |
| Processing events using the Replay Channel listener or the Replay Topic listener created many objects in memory that were not properly cleared, which caused applications to crash. | Processing events by using the **Replay Channel Listener** source or the **Replay Topic Listener** source no longer creates objects in memory that aren't cleared correctly. The previous behavior caused applications to crash. |
| Partner-specific endpoints did not always appear in the endpoint selector window due to caching issues. | A caching issue that prevented partner-specific endpoints from appearing in the endpoint selector window no longer occurs. |

### *<Feature>* now *<behavior>, instead of* *<previous behavior>*.

| Before | After |
|--------|-------|
| Previously, the connector checked the RETURN tag only in the export parameter part of the SAP BAPI response. Now, the connector checks the RETURN tag in the export parameter, changing parameter, import parameter, and table parameter of the SAP BAPI response. | The connector now checks the RETURN tag in the export parameter, changing parameter, import parameter, and table parameter of the SAP BAPI response, instead of checking the RETURN tag only in the export parameter part of the SAP BAPI response. |
| Fixed an issue where the default connection timeout was too short, causing failures in high-latency environments. The default timeout is now increased from 30 seconds to 60 seconds | The default connection timeout is now 60 seconds, instead of 30 seconds. Applications that relied on the previous 30-second timeout behavior might need to explicitly configure the timeout value. |
| Auto-retry is now enabled by default to improve reliability. Previously, it was disabled by default and required manual configuration. | Auto-retry is now enabled by default, instead of being disabled. If your application handles retries at a higher level, you must explicitly disable this feature to avoid duplicate retry logic. |

## Fixes That Resulted in the Creation of New Components

When writing the fixed issue description for these types of fixes, do not include many details about the new component. Instead, add a link that references the topics that describe the new component. In most of these cases, you must also add a description of the new components to the What's New section. If possible, try to word the descriptions a little differently in the two sections, with the What's New section description focusing on what's *different* in the new release and the Fixed Issues section focusing on the *issue* that the new components address.

### The new *<component> <behavior>*.

| Before | After |
|--------|-------|
| The Streaming sources were not throwing an exception when the daily API limit was exceeded, which is fixed with the addition of a new advanced parameter Throw Exception When Organization Daily Limit Exceeded. | The new `Throw Exception When Organization Daily Limit Exceeded` advanced parameter directs the connector to throw an exception when the daily API limit is exceeded. |
| Added a new reader property called `tableLimit` to control the boundaries of where to read data. Options are: `HeaderSize`, `Unbounded`, or the name of the column. | The new `tableLimit` reader property enables you to control the boundaries of where to read data. For more information, see ***<topic where the component is documented>***. |

### You can now *<behavior>* by using *<component>*.

| Before | After |
|--------|-------|
| The connector did not support a timeout configuration for login requests. You can now set a timeout for login requests by using the new Login Request Timeout field. | You can now configure a timeout for login requests by using the new **Login Request Timeout** field. |
| The result of the **Batch result stream** operation could not be processed successfully. The new, optional **Output Mime** **Type** field fixes this issue by enabling you to specify the content type provided when creating the batch. | You can now specify the content type in the new **Output Mime Type** field when creating a batch, which enables the **Batch result stream** operation results to process successfully. |

## Fixes That Involve the Deprecation of a Component or Feature

| Before | After |
|--------|-------|
| Updated code to use the `poll(java.time.Duration)` method provided in the new library that replaces the deprecated `poll(long)` method. The deprecated method did not block beyond the timeout for waiting on a partition assignment. (KIP-266) | In Kafka Clients library 2.2.0, the new `poll(java.time.Duration)` method replaces the `poll(long)` method, which was deprecated because it didn't block beyond the timeout for waiting on a partition assignment. |
| The **Query** operation did not map the response correctly. The new **Query Xml Stream** operation fixes this issue. The **Query** operation is now deprecated. | The new **Query Xml Stream** operation replaces the **Query** operation, which was deprecated because it didn't map the response correctly. |
| The **Query Result Stream** operation returned only the first set of results when reading the result of a batch query that contained multiple response IDs. Use the two new operations **Query Result List** and **Query Result Stream By Id** instead. The **Query Result Stream** operation is now deprecated. | You can now use the new **Query Result List** and **Query Result Stream By Id** operations instead of **Query Result Stream** to return all sets of results. The **Query Result Stream** operation was deprecated because it returned only the first set of results when reading the result of a batch query that contained multiple response IDs. |

## Security-Related Fixes

If a security-related fix doesn't have an associated bug number, add the fix description to the What's New section of the release notes only. If a security-related fix has a bug number, add it to both the What's New section (without the bug number) and the Fixed Issues section (with the bug number). For more information, see the What's New Guidelines.

| Before | After |
|--------|-------|
| Fixed reported security vulnerabilities by upgrading the Jackson Databind library from `com.fasterxml.jackson.core:jackson-databind:2.13.1` to `com.fasterxml.jackson.core:jackson-databind:2.13.2.2`. \| TICKET-10920464 | The Jackson Databind library is updated to com.fasterxml.jackson.core:jackson-databind:2.13.2.2 to fix reported security vulnerabilities \| TICKET-10920464 |

## Library Updates

If a library upgrade doesn't have an associated bug number, add the upgrade description to the What's New section of the release notes only. If a library upgrade has a bug number, add it to both the What's New section (without the bug number) and the Fixed Issues section (with the bug number). For more information, see the What's New Guidelines.

If a library was updated for security reasons, see the previous section (Security-Related Fixes).

For descriptions of other library updates, use this pattern:

The ***<library name>*** is upgraded to ***<version number>***.

## Internal Fixes

As a general rule, we provide release notes for customer-impacting fixes only. However, because we don't yet have a Release Feed, you might be asked to include "internal fixes" in the Release Notes.

In this case, include the `fixedIssue` partial in the `docs-release-notes` repo as a paragraph (not bullet or table):

```asciidoc
include::partial$release-notes/rn-internal-fix.adoc[tag=fixInternal]
```

This partial results in this paragraph:

> This release includes only non-user-impacting changes.

## Reversion Releases

If all or part of a release is reverted, keep the release notes for the reversion release simple.

- Entire release reverted:  
  This patch update reverts January 10, 2022 release.
- Part of a release reverted:  
  This patch update reverts the fixes for the following issues: W-12245298 and W-12161504.
