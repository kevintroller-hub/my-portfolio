# Use the Release Notes Templates

## Getting Started with the Release Notes Templates

Use one of these templates when you create release notes.

| Template | Description |
|----------|-------------|
| `rn-template-multi-guided.adoc` | Template for release notes with multiple releases (major.x, major.minor.x) per file, with embedded guidance. |
| `rn-template-multi.adoc` | Template for release notes with multiple releases (major.x, major.minor.x) per file, without embedded guidance. |
| `rn-template-onefile-guided.adoc` | Template for release notes with one release (major.minor.patch) per file, with embedded guidance. |
| `rn-template-onefile.adoc` | Template for release notes with one release (major.minor.patch) per file, without embedded guidance. |

The templates are located in the **_rn-templates** folder of the release notes repository, in the **Latest** branch.

### To get started with a template:

- Clone and pull the release notes repo.
- Use the latest branch.

#### For New Release Notes:

1. Copy the template from the **_rn-templates** folder directory to your project folder and rename it.  
   If you copied an unguided template, open the guided version of the template in a different window or monitor so you can follow the guidance as you work on the release notes.
2. Complete the sections, leaving the includes for the headings.
3. Delete the guidance and any headings that don't apply.
4. If the release meets the criteria, add the Latest Releases page attribute to the page.

#### For Existing Release Notes:

1. Copy the content of the template `.adoc` to your existing RN file.
2. Complete the sections, leaving the includes for the headings.
3. Delete guidance and any headings that don't apply.
4. Don't change the format for previous releases.

#### For Product-Specific Repositories:

Some products don't use the central release notes repository and require adjustments to the templates. See [Set Up the Templates for Product-Specific Release Notes](#set-up-the-templates-for-product-specific-release-notes).

If you have issues with the template guidance, let your team lead know. If you have technical issues while trying to implement the template, post the issue in the infrastructure requests channel.

## Quick Ref: Release Note Templates

The basic structure of the RN template is:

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

## Set Up the Templates for Product-Specific Release Notes

Because some products do not use the central release notes repository, to access these templates, you must first add them to the project manually. If there are updates to the templates, please follow this process to update the templates.

To add the templates to a product-specific project:

1. Access the release notes repository.
2. Set the branch to **Latest**, fetch origin, and open the files in Finder.
3. Navigate to **Modules** > **Root** > **Pages** > **_partials** and copy the following to your desktop:
   1. The **release-notes** folder
   2. The **_rn-templates** folder
4. Access the product documentation repository.
5. Set the branch to **main** and fetch origin.
6. Create a new branch based on **main**.
7. In Finder:
   1. Navigate to **src** > **docs** > **_partials** and paste the **rn-headings.adoc** folder in the **_partials** folder.
   2. Navigate to **src** > **docs** and paste the **_rn-templates** folder in the **docs** folder.
8. Open the templates and use find and replace to adjust include paths for this repo:
   1. To fix H3s, search for **leveloffset+2** and replace with **leveloffset+3**
   2. To fix the includes, search for **:partial$** and replace with **:_partials$**
9. Commit the new files and updates to the project and merge to **main**.

After you have added the templates to the project, use the above instructions to use the templates.

## Change Log/Release Feed (Future)

The change log will include all changes to the platform, including back-end changes and changes that "don't" affect the user interface, behavior, or usage. It will also include links to the release notes for details on user-visible changes and any back-end release notes specifically requested by PMs.

The change log initiative is a separate effort outside of documentation. Until the change log is available, teams can provide this information to other internal teams by using a wiki page or a deployment channel rather than using release notes.
