# Known Issues Guidelines

## Guidelines

A *known issue* (KI) is a bug that can disrupt the normal workflow for many users and that they should know before upgrading. Typically, KIs are bugs found too late to fix for the current release that developers intend to fix in a later release.

IMPORTANT: Known issues are different than limitations. Always document product limitations in context in the documentation.

### Handle New Known Issues

How to handle a new known issue depends on when or whether the fix is planned:

- **Fix is planned for the next two years**:  
  Ask the PM to request that Support adds the issue to your company's Known Issues site.

- **Fix isn't planned and applies to most customers**:  
  Add the KI info to the documentation for the product.
  - If applicable, add the issue and workaround to the *Troubleshooting* topic.
  - Otherwise, add the KI information to the task where the user is likely to encounter it.

- **Fix isn't planned and applies to a few customers**:  
  Ask the PM to request that Support add the issue and workaround as a Knowledge Article.

### Handle Existing Known Issues

> **Note**: For KIs in beta and pilot releases, see Handle Known Issues in Beta/Pilot Releases.

If the **latest version** of your release notes includes a *Known Issues* section:

- Leave the existing Known Issues table in the release notes.
  - Remove any KIs that have been added to your company's Known Issues site.
  - As KIs are fixed, add them to the Fixed Issues section.

- In the *Known Issues* section, use the appropriate partial or include that links to your Known Issues site:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesLink]
```

- Add this partial as the last item in the *See Also* section in the release notes file:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

The partial includes the bullet and the current URL to the Known Issues site.

If your docs include Troubleshooting:

- Add this partial to the *See Also* section in the Troubleshooting topic:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

### Handle Known Issues in Beta/Pilot Releases

For beta or pilot releases, include the known issues temporarily in the release notes.

When the product releases:

- Remove the KIs from the final release notes.
- Ensure that all KIs that remain follow the guidance in Handle New Known Issues.

## Add the Known Issues Link to All Release Notes

Regardless of whether the product includes KIs, as you create new or update existing release notes, add this partial as the last item in the *See Also* section:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

## See Also

- Your company's Known Issues site
- Knowledge Article site
- Known Issues partials in your documentation repository
