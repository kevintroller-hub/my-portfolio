# Release Notes Style Guidelines

## Use the Release Notes Templates

The Release Notes templates provide guidance for writing content for most of the sections in the release notes.  
Some expanded guidance can be found here and in other sections of the wiki.

## General Guidelines

- Release Notes **must include at least one of What's New or Fixed Issues**.  
  If a section does not apply, **delete it**.  
  For example, if a release contains no fixed issues or compatibility doesn't apply.
- What's New sections must include a link to the feature documentation.
- Titles are always plural, regardless of the number of notes under the title.  
  Use the includes to keep titles consistent.
- For bulleted lists:
  - Always use bullets - even if there is only one!
  - Always add a period - even for incomplete sentences!
- List items in order of importance, if known.
- Release Notes follow the same authoring and approval process as other documentation.
- If Release Notes include links to new or changed feature documentation, make sure to merge those changes before merging the RN PR.

**Important**: Release Notes must include, at a minimum, the What's New or Fixed Issues sections. For example, new releases have no fixed issues; patch releases often contain bug fixes only.

## Section Order

```
== Version or ReleaseDate
== What's New
== Compatibility
== Fixed Issues
== Known Issues (for historical purposes only)
== Upgrade
== See Also
```

## Version and ReleaseDate

- `<Version>` is required in either the title or H2 heading, depending on the granularity of releases in the `.adoc`.  
  Include only the version number - omit "v" or "version" from the heading.
- `<ReleaseDate>` is required as either the first H2 heading or as text in the Version section.
  
  This date is the date the product is released. If a product is released in the EU before in the US, the date is the EU release date.
  
  Use this format:
  - Most releases: April 22, 2021
  - For monthly releases with no specific date: April 2021

The product team/PM decides the granularity of releases in a single file and the `<Version>` in the title reflects the granularity.

### Version Formatting by Granularity

| Granularity | Templates | Title Format | H2 Format | Version in Title req'd? | Version H2 req'd? |
|-------------|-----------|--------------|-----------|------------------------|-------------------|
| All releases in a single file | rn-templates-multi<br>rn-templates-multi-guided | `= <ProductName> Release Notes` | `== 1.0`<br>`== 1.0.1`<br>`== 1.1`<br>`== 2.0` | No | Yes |
| One release per file, including monthly patches | rn-templates-onefile<br>rn-templates-onefile-guided | `= <ProductName> 4.3.0 Release Notes` | `== <ReleaseDate>` | Yes | N/A |
| All minor and patch releases under a single major version number | rn-templates-multi<br>rn-templates-multi-guided | `= <ProductName> 2.x Release Notes` | `== 2.0`<br>`== 2.0.1`<br>`== 2.1`<br>`== 2.1.1`<br>`== 2.2` | Yes | Yes |
| All (patch) releases under a single major.minor version number | rn-template-multi<br>rn-template-multi-guided | `= <ProductName> 2.1.x Release Notes` | `== 2.1.0`<br>`== 2.1.1`<br>`== 2.1.2` | Yes | Yes |

## What's New

See the What's New Guidelines for guidance.

## Compatibility

The Compatibility section includes any compatibility information (if applicable) required before installing/upgrading:

- If applicable, include other requirements, such as hardware or software, in this section.

Present compatibility information in a table.  
For example:

```
[%header%autowidth.spread]
|===
|Application/Service|Version
|[Runtime] |4.1.1 and later
|[IDE] |7.1 and later
|===
```

## Fixed Issues

See the Fixed Issue Descriptions for guidance.

## Known Issues

As of October 2024, we no longer document known issues in the Release Notes.

For information about what to do instead, see Known Issues Guidelines.

## Upgrade

The Upgrade section includes any information a user needs to know before and immediately after upgrading (such as hardware, software, and workspace upgrade requirements).

### Guidelines for Upgrade

Don't include upgrade details, such as the steps for upgrading or tables of differences between two releases, in the release notes. Instead, if a product release requires step-by-step instructions or other upgrade details, include an Upgrade or Migrate topic/section in the product documentation and link to that topic from the release notes.

If you link to the product doc, make sure to merge any product doc changes before merging the RN PR.

The Upgrade topic can vary by product, but the sections should be consistent within a product. Upgrade topics can include the following sections. For examples, see the Connector documentation.

### Upgrade Topic Structure

```
= Upgrade Topic Title
== Supported Upgrade Paths
== Changes in this Release
== Upgrade Requirements
== Upgrade Prerequisites
== Upgrade Steps
== Post-Upgrade Steps
== Troubleshooting
== See Also
* Link to Release Notes
```
