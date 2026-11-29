# Use the Release Notes Templates

## Getting Started with the Release Notes Templates

Use one of these templates when you create release notes.

| Template | Description |
|----------|-------------|
| rn-template-multi-guided.adoc | Template for release notes with multiple releases (major.x, major.minor.x) per file, with embedded guidance. |
| rn-template-multi.adoc | Template for release notes with multiple releases (major.x, major.minor.x) per file, without embedded guidance. |
| rn-template-onefile-guided.adoc | Template for release notes with one release (major.minor.patch) per file, with embedded guidance. |
| rn-template-onefile.adoc | Template for release notes with one release (major.minor.patch) per file, without embedded guidance. |

The templates are located in the **_rn-templates** folder of the **docs-release-notes** repository, in the **Latest** branch.

### To get started with a template:

- Clone and pull the release notes repo.
- Use the latest branch.

#### For New Release Notes:

1. Copy the template from the **_rn-templates** folder directory to your project folder and rename it.  
   If you copied an unguided template, open the guided version of the template in a different window so you can follow the guidance as you work on the release notes.
2. Complete the sections, leaving the includes for the headings.
3. Delete the guidance and any headings that don't apply.
4. If the release meets the criteria, add the Latest Releases page attribute to the page.

#### For Existing Release Notes:

1. Copy the content of the template `.adoc` to your existing release notes file.
2. Complete the sections, leaving the includes for the headings.
3. Delete guidance and any headings that don't apply.
4. Don't change the format for previous releases.

## Quick Ref: Release Note Templates

The basic structure of the release notes template is:

### Multi-release:

```
= <ProductName> <Version> Release Notes

<ShortDescription_Product>

== <Version>

*<ReleaseDate>*

include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+2]

include::partial$release-notes/rn-headings.adoc[tag=compatibility,leveloffset=+2]

include::partial$release-notes/rn-headings.adoc[tag=fixedIssues,leveloffset=+2]

include::partial$release-notes/rn-headings.adoc[tag=knownIssues,leveloffset=+2] (for historical purposes only)

include::partial$release-notes/rn-headings.adoc[tag=upgrade,leveloffset=+2]

include::partial$release-notes/rn-headings.adoc[tag=seeAlso,leveloffset=+2]
```

### One file:

```
= <ProductName> <Version> Release Notes

<ShortDescription_Product>

== <ReleaseDate>

include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+1]

include::partial$release-notes/rn-headings.adoc[tag=compatibility,leveloffset=+1]

include::partial$release-notes/rn-headings.adoc[tag=fixedIssues,leveloffset=+1]

include::partial$release-notes/rn-headings.adoc[tag=knownIssues,leveloffset=+1] (for historical purposes only)

include::partial$release-notes/rn-headings.adoc[tag=upgrade,leveloffset=+1]

include::partial$release-notes/rn-headings.adoc[tag=seeAlso,leveloffset=+1]
```

## Change Log/Release Feed (Future)

The change log will include all changes to the platform, including back-end changes and changes that don't affect the user interface, behavior, or usage. It will also include links to the release notes for details on user-visible changes and any back-end release notes specifically requested by PMs.

The change log initiative is a separate effort outside of documentation. Until the change log is available, teams can provide this information to other internal teams by using a wiki page or a deployment channel rather than using release notes.
