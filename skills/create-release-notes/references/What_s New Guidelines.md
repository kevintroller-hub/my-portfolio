# What's New Guidelines

> **Note**: This page gives guidance and before/after rewrite examples for new features. For information on writing fixed issue descriptions, see Fixed Issue Descriptions. For information on structuring and formatting Release Notes, see Use the Release Notes Templates.

## General Guidelines

- Describe the feature or change in terms of user benefit.
- Include a link to the product documentation. For example:

```asciidoc
* You can now use multiple IdPs with Access Management in [Platform].
+
For more information about multiple IdP support,
see xref:product-docs::configure-multiple-credential-providers.adoc[].
* <Change2>
```

Make sure to merge any product doc changes before merging the RN PR.

- Prioritize and clearly call out behavior changes that impact users, especially those that affect existing implementations.
  - Best practice: Avoid changing default behaviors. Instead, introduce new behavior as an opt-in option (via configuration flag, parameter, or setting) and clearly document how to enable it in the What's New section.
  - If default behavior must change: Explicitly state both the previous and new default behavior in the What's New section. Don't rely on links or Fixed Issues entries alone to convey this information.
  - If a user upgrading product versions experiences different behavior without changing configuration, include the change in this section.
- List the features/changes in order of importance, if possible.
- Don't include ticket numbers for items in this section.
- If you include this section, also:
  - Update the `:page-revdate:` attribute to add the RN to the Latest Releases list on the landing page.
  - Submit an announcement to the doc announcements channel.

## What's New Subsections

If the release includes many changes, add subsections to organize the content into the types.

The What's New section can include (in this order):

1. **Features**  
   Feature, action, or workflow that did not exist in any form in previous releases of the product.
2. **Enhancements**  
   Upgrade or improvement to an existing feature, including security and operating system updates - not bug fixes.
3. **Changes**  
   Features or behaviors that changed from previous versions, including default behavior changes, behavior changes introduced by bug fixes, and backward-incompatible updates.
4. **Deprecations**
5. **Bundled Components**

## New Product Feature Descriptions

Use the following guidelines when writing new feature descriptions:

- List and describe all new product features in the What's New section.
- Try to remove verbiage such as "The following new features and enhancements are introduced in <product and version>" or "This release includes the following changes:"
- Write the new feature description in terms of how the new functionality benefits the user. Put the user benefit first.
- Try to keep the new feature description short (one to four lines).
- Provide a link to the detailed documentation for the feature, if applicable. For example, you might link to an Upgrade topic or to another topic or topic section that describes how to use the new feature.

Because new features have varying levels of impact and complexity, the descriptions for these features will vary. However, you can use the following patterns for many new feature descriptions:

### You can now <action> with/using <existing component>.

Examples:

- You can now secure and govern the following types of HTTP and HTTPS endpoints using the API gateway:
  - Receive from partners
  - Source at host

- You can now configure Azure Active Directory (Azure AD) as a client provider. As your client provider, Azure AD provides a stateless microservice to convert OAuth 2.0 client application registration requests to requests supported by Azure AD. Additionally, configuring Azure AD as a client provider enables you to authenticate and authorize existing API consumers.

### <new component> <action>.

Examples:

- The new persistCache property prevents cache clearing in the request panel after an AMF property change.

- Users can load configuration properties into their app with the new <configuration-properties> syntax, without needing to add the Spring module or learn Spring.

### <new component> can now <action>.

Examples:

- [Platform] VPCs can now attach to your AWS Transit Gateways.

### <product> now <actions>.

Examples:

- [Product] now supports authentication with OAuth 2.0 Client Credentials. For information, see Supported Authentication Methods.
- [Connector] now provides the ability to log requests and responses. To enable this feature, add this XML code to the `Log4J` configuration file:

```xml
<AsyncLogger
  name="com.example.connector.internal.connection.provider.soap.JavaWSDispatcher"
  level="DEBUG"/>
```

### <product> now supports <object or process>.

Examples:

- [Connector] now supports the latest platform release.
- [Connector] now supports short-term credentials.

### <product> now includes improved <object of improvement> to|for <improvement result>.

Example:

- [Platform] now includes improved warnings and trace information for better error management.

## Security and Efficiency Improvements

Use the following guidelines when writing about security and efficiency improvements:

- Include all descriptions of security and efficiency improvements in the What's New section.
- If a security or efficiency improvement is associated with a work item, include the description in both the What's New section and the Fixed Issues section. Add the issue number in the Fixed Issues section only.

You can use the following patterns for many security and efficiency improvements (unless your PM wants these descriptions written in a particular way).

### Security Fixes with Dependency Upgrades

#### What's New Section

- The com.fasterxml.jackson.core library is upgraded to 2.13.1 to address reported security vulnerabilities.

*or, if there are multiple dependency upgrades that address reported security vulnerabilities...*

These libraries are upgraded to address reported security vulnerabilities:

- The com.fasterxml.jackson.core library is upgraded to 2.13.1.
- xxx

#### Fixed Issues Section

| The com.fasterxml.jackson.core library is upgraded to 2.13.1 to address reported security vulnerabilities. | TICKET-10920455

### Security Fixes by Themselves (in the What's New section)

- Reported security vulnerabilities are now fixed.

### Efficiency Improvements (in the What's New section)

- Header manipulation engine performance is improved.

- The overall stability and performance of the connector are improved. (Special wording for specialist connectors when the corresponding Composer connector is updated).

## Dependency Updates (including library updates)

Use these guidelines when writing about dependency updates:

- Include all descriptions of dependency upgrades in the What's New section.
- If a dependency upgrade is associated with a work item, include the upgrade description in both the What's New section and the Fixed Issues section.
- If possible, state the benefits of the dependency upgrade, such as improved security. However, it might be hard to get this information or there might be too many benefits to summarize.

You can use the patterns that follow for many dependency updates:

### Dependency Upgrades by Themselves (in the What's New section)

- The Amazon SDK for Java dependency is upgraded to 1.11.969.
- Several dependency libraries are updated for the connector.

### Dependency Upgrades with Security Fixes

See Security Fixes with Dependency Upgrades.
