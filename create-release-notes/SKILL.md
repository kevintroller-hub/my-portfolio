---
name: create-release-notes
description: >
  Create release notes from work items, docs PRs, or engineering notes.
  Generates AsciiDoc with correct patterns. Use when drafting new release notes or adding releases.
---

# Create Release Notes

Creates or updates release notes in AsciiDoc format, following documentation guidelines. Automatically categorizes items into What's New and Fixed Issues sections, applies correct writing patterns, and detects cross-section requirements.

## When to Use This Skill

Use this skill when:
- Creating new release notes from scratch
- Adding a new release to an existing release notes file
- Drafting release notes from work items, docs PRs, or engineering notes
- Converting engineering changelog data into customer-facing release notes

## How This Skill Works

The skill will:
1. **Determine the mode**: Creating new file or adding to existing file
2. **Gather release metadata**: Product, version, date
3. **Collect release items**: From work items, docs PRs, or provided descriptions
4. **Categorize automatically**: What's New vs Fixed Issues
5. **Apply correct patterns**: User benefit focus, approved writing patterns
6. **Detect cross-section needs**: Items that belong in both sections
7. **Generate AsciiDoc**: Following documentation templates and conventions
8. **Optionally update by-date index**: Remind about the by-date-index.adoc update process

## Instructions

### Phase 1: Determine Mode and Gather Basic Info

#### Step 1.1: Ask About Mode

Use `AskUserQuestion` with question "Are you creating a new release notes file or adding to an existing one?" and these options:

- **Create new file** — Start a new release notes file from scratch (recommended for first release of a product)
- **Add to existing file** — Add a new release section to an existing release notes file (most common for ongoing releases)

#### Step 1.1a: If Creating New File - Ask About Structure

If the user chose "Create new file" in Step 1.1, ask which structure to use:

Use `AskUserQuestion` with question "Which release notes structure will this product use?" and these options:

- **Multiple releases in one file (Recommended)** — All releases for this product will be documented in one file (e.g., connector-name-release-notes.adoc with version 1.0, 1.1, 2.0 all in the same file). Most common for products with ongoing releases.
- **One file per release** — Each release gets its own separate file (e.g., connector-name-1.0-release-notes.adoc, connector-name-1.1-release-notes.adoc). Used when product releases infrequently or by PM/team preference.

**Why this matters:**
- **Multiple releases** structure uses `leveloffset=+2` in includes and version as `==` heading
- **One file per release** structure uses `leveloffset=+1` in includes and includes version in title

Store this choice to use in Phase 5 when generating the AsciiDoc structure.

#### Step 1.2: Gather Release Metadata

Ask for this information (can combine into one question or ask separately based on context):

**Required information:**
- **Product/Feature name**: Full name as it appears in docs (e.g., "[Product Name]", "[Connector Name]")
- **Version number**: The version being released (format varies by product: "2.1.0", "v10.18", "January 2024")
- **Release date**: When this release goes out (format: "January 15, 2024" or "2024-01-15")

If the user is adding to an existing file, also ask for the file path or name.

#### Step 1.3: Load Existing File (if applicable)

If adding to an existing file:
1. Read the file to understand its structure
2. Identify the existing release format and version pattern
3. Determine where to insert the new release (typically at the top, most recent first)
4. Note any product-specific conventions (e.g., custom headings, special sections)

### Phase 2: Collect Release Items

#### Step 2.1: Ask How Items Will Be Provided

Use `AskUserQuestion` with question "How will you provide the release information?" and these options:

- **Work item numbers** — Fetch ticket details from your work item tracker
- **Docs PR link** — Analyze the PR to identify changes
- **Engineering notes/changelog** — Provide raw changelog or engineering notes
- **Structured list** — Provide items in a structured format (e.g., "Feature: X, Fix: Y")
- **Mix of the above** — Combination of work items, PRs, and notes

#### Step 2.2: Collect the Data

Based on the chosen method:

**For work items:**
- Use your work item tracker to fetch ticket details
- Extract: title, description, type (Bug/Story/Investigation), status, priority
- Ask if any tickets are missing or if additional context is needed

**For docs PRs:**
- Fetch the PR using `gh pr view <pr-number> --json title,body,files`
- Analyze changed files to identify what was documented
- **Extract xref information** from the changed files (see Step 2.2a below)
- Ask the writer to clarify what the changes represent (new feature, bug fix, enhancement)

#### Step 2.2a: Extract Xrefs from Docs PRs (Automation)

When the writer provides a docs PR link, attempt to automatically generate xrefs:

1. **Identify the product documentation repository** from the PR
   - This becomes the component in the xref

2. **For each changed .adoc file** in the PR:
   - Extract the file path relative to `modules/ROOT/pages/`
   - Example: `modules/ROOT/pages/about-feature.adoc` → `about-feature.adoc`
   - Generate the xref format: `xref:<component>::<path>.adoc[]`
   - Example: `xref:product-docs::about-feature.adoc[]`

3. **Match changed files to release note items:**
   - If a file is named after a feature (e.g., `oauth-authentication.adoc`), suggest it for the OAuth authentication release item
   - If the PR changes an existing topic, that's likely the xref target

4. **Ask the writer to confirm xrefs:**
   - Show the generated xrefs: "I found these documentation changes. Should I link to them?"
   - Let the writer adjust or add custom link text if needed

5. **Note cross-repo xrefs:**
   - Release notes live in the release notes repository
   - Product docs live in their own repos
   - The xref format `xref:<component>::<path>` handles cross-repo linking automatically
   - Antora resolves these at build time

**Example:**

If the writer provides PR `https://github.com/org/docs-product/pull/456` that changes:
- `modules/ROOT/pages/about-feature.adoc`
- `modules/ROOT/pages/error-concept.adoc`

Generate:
```asciidoc
* [Product] now supports enhanced error handling.
+
For more information, see xref:product-docs::about-feature.adoc[].
```

**If xref extraction fails or is ambiguous:**
- Add a TODO comment for the writer to add xrefs manually
- Remind them to merge doc PRs before the release notes PR

**For pasted content:**
- Accept the raw text
- Ask clarifying questions about items that are unclear

**For structured lists:**
- Accept the formatted input
- Validate that each item has enough information (what changed, why it matters)

#### Step 2.3: Clarify Ambiguous Items

For each item that isn't clearly a feature or bug fix, ask:
- Is this a new feature, enhancement, bug fix, or something else?
- Does this have a work item ticket number?
- Is this user-facing or internal-only?
- Any specific customer benefit or use case?

### Phase 3: Categorize and Structure Items

#### Step 3.1: Automatic Categorization

For each item, determine where it belongs:

**What's New section (no ticket number):**
- New features (functionality that didn't exist before)
- Enhancements (improvements to existing features)
- Changes (behavior changes, default changes)
- Deprecations (features being phased out)
- Security fixes (without ticket numbers, or in addition to Fixed Issues entry)
- Efficiency improvements (without ticket numbers, or in addition to Fixed Issues entry)
- Dependency/library upgrades (without ticket numbers, or in addition to Fixed Issues entry)

**Fixed Issues section (with ticket number):**
- Bug fixes that resolve specific problems
- Error message fixes
- Behavior corrections
- Security fixes (also needs What's New entry without ticket)
- Efficiency improvements with significant user impact (also needs What's New entry without ticket)
- Library upgrades that address security or have significant user impact (also needs What's New entry without ticket)

**Both sections (cross-section items):**
- Security fixes with ticket numbers (always appear in both)
- Efficiency improvements with significant user impact and ticket numbers
- Library/dependency upgrades that address security vulnerabilities or have significant user benefits
- Default behavior changes (always appear in both)
- Deprecations (when they affect existing workflows or change default behavior)
- New components created to fix issues (when they represent significant features)

**Note:** Not all library upgrades or bug fixes need What's New entries. Only include in What's New if:
- Security vulnerabilities are addressed
- Significant user benefit or impact (performance improvement, new functionality enabled, etc.)
- PM specifically requests highlighting the change

#### Step 3.2: Auto-Generate Cross-Section Entries

When an item needs to appear in both sections, automatically generate both versions and ask for confirmation:

**Detection**: If an item has a ticket number AND meets any of these criteria:

- Security fix (library upgrade to address CVE/vulnerabilities)
- Default behavior change (changes existing behavior)
- Significant efficiency improvement
- Library upgrade with major user impact
- Deprecation

**Action**: Generate both versions:

1. **Create What's New version** (without ticket number):
   - Focus on user benefit
   - Use What's New patterns
   - No ticket number

2. **Create Fixed Issues version** (with ticket number):
   - Describe the fix
   - Use Fixed Issues patterns
   - Include ticket number

3. **Show both to user for confirmation** using Markdown:

```markdown
🚨 **Cross-Section Item Detected**: [Security Fix | Behavior Change | etc.]

**What's New version** (no ticket):
[Generated description following What's New patterns]

**Fixed Issues version** (with ticket TICKET-XXXXXXXX):
[Generated description following Fixed Issues patterns]

I've automatically generated both versions. Both will be included in the release notes.
If you'd like to modify either version, let me know.
```

**Add both entries** to their respective sections automatically (user can request modifications if needed)

#### Step 3.3: Organize Within Sections

**For What's New**, decide whether to use subsections:

**Use subsections (====) when:**
- There are many items (typically 5+ items total)
- Items span multiple categories (features AND enhancements AND changes)
- Organization improves readability

**Don't use subsections when:**
- There are only a few items (1-4 items)
- All items are the same type (e.g., all features, no enhancements)
- A simple bulleted list under "What's New" is clearer

**If using subsections, include only the ones you need:**
1. Features (remove if no features)
2. Enhancements (remove if no enhancements)
3. Changes (remove if no changes)
4. Deprecations (remove if no deprecations)
5. Bundled Components (remove if no library/component updates)

**Example - No subsections (3 features):**
```asciidoc
include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+2]

* You can now authenticate with OAuth 2.0.
* DataGraph now supports batch operations.
* Query performance is improved by up to 40%.
```

**Example - With subsections (mixed types):**
```asciidoc
include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+2]

==== Features

* You can now authenticate with OAuth 2.0.
* DataGraph now supports batch operations.

==== Enhancements

* Query performance is improved by up to 40%.
* Error messages now include request IDs.

==== Changes

* The default timeout is now 60 seconds, instead of 30 seconds.
```

**For Fixed Issues**, order by:
1. Priority/impact (if known)
2. Alphabetical by component/area
3. Order provided by PM/engineering

#### Step 3.4: Handle Known Issues Separately

**Known Issues (KIs) are NOT the same as Fixed Issues or limitations.**

A known issue is:
- A bug that disrupts normal workflow for many users
- Found too late to fix for the current release
- Intended to be fixed in a later release
- Something users should know before upgrading

**How to handle Known Issues:**

**If fix is planned for next two years:**
- Ask PM to request Support add it to the known issues site
- Contact the Known Issues team
- Do NOT include in release notes (users will find it on the known issues site)

**If fix isn't planned and affects most customers:**
- Add to product documentation (not release notes)
- Add to Troubleshooting topic with workaround
- Or add to relevant task where users encounter it

**If fix isn't planned and affects few customers:**
- Ask PM to request Support create a Knowledge Article

**For beta/pilot releases only:**
- Temporarily include KIs in release notes
- When product releases: Remove KIs from final RNs
- Ensure remaining KIs follow guidance above

**Always add Known Issues link to See Also (Critical):**

**For all release notes**, the See Also section **must always include** the Known Issues link partial, regardless of whether the product has any Known Issues:

**Step 1**: Check if the See Also section exists
- If adding to an existing file, look for the See Also heading
- If not found, add it at the end of the release section

**Step 2**: Add the Known Issues See Also link partial
```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

This partial is **required in every release notes file**, even if:
- The product has no Known Issues
- There's no Known Issues section in the release notes
- It's a new product

**If release notes include existing Known Issues section:**

When working with existing Known Issues sections, include a note to the writer:

```markdown
⚠️ **Known Issues Section Maintenance Reminder:**

Please review the Known Issues in this release notes file:

- Check if any KIs have been added to the official known issues site
  - If so, consider removing them from the release notes (users will find them on the known issues site)
- Check if any KIs have been fixed
  - If so, move them to the Fixed Issues section with their ticket numbers
- Ensure the Known Issues section includes this partial for the link:
  `include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesLink]`

Note: The `knownIssuesLink` partial appears in the Known Issues section body, while `knownIssuesSeeAlsoLink` always goes in the See Also section.
```

**Important**: You cannot remove items from the Known Issues site - that's managed by Support. This reminder is about cleaning up the Known Issues section *in the release notes*.

#### Known Issues vs. Limitations and Troubleshooting

Include this reminder to the writer:

```markdown
📝 **Known Issues vs. Limitations Reminder:**

- **Known Issues** are bugs that disrupt normal workflow and are planned to be fixed
  - Should generally be on the official known issues site, not in release notes
  - Exception: Beta/pilot releases can temporarily include KIs in release notes

- **Product Limitations** are permanent constraints or boundaries
  - Document limitations in context within the product documentation, not in release notes
  - Add to relevant task topics or feature pages where users will encounter them

- **Troubleshooting Topics** (V2MOM Measure)
  - If the product has Troubleshooting topics, consider linking to them in the See Also section
  - Example: `* xref:troubleshooting.adoc[Troubleshooting <Product Name>]`
  - This helps users quickly find solutions to common issues
```

### Phase 4: Apply Writing Patterns and Transform Content

For each item, transform engineering/technical language into customer-facing descriptions following these patterns:

#### 4.1: What's New Patterns

**New Features** use:
- `You can now <action> with/using <existing component>.`
- `<new component> <action>.`
- `<new component> can now <action>.`
- `<product> now <actions>.`
- `<product> now supports <object or process>.`

**Transform examples:**
- Engineering: "Added OAuth 2.0 support to DataGraph API"
- Customer-facing: "DataGraph now supports authentication with OAuth 2.0 Client Credentials."

**Enhancements** use:
- `<product> now includes improved <object> to|for <result>.`
- `<feature> performance is improved.`

**Transform examples:**
- Engineering: "Optimized query engine for faster response times"
- Customer-facing: "Query performance is improved, reducing API response times by up to 40%."

**Behavior Changes** use:
- `<Feature> now <new behavior>, instead of <old behavior>.`

**Transform examples:**
- Engineering: "Changed default timeout from 30s to 60s"
- Customer-facing: "The default connection timeout is now 60 seconds, instead of 30 seconds. Applications that relied on the previous 30-second timeout might need to explicitly configure the timeout value."

**Security/Library Updates** use:
- `The <library> is upgraded to <version> to address reported security vulnerabilities.`
- `The <library> is upgraded to <version>.`

**Transform examples:**
- Engineering: "Updated Jackson to 2.13.2.2 for CVE-2022-XXXX"
- Customer-facing: "The com.fasterxml.jackson.core library is upgraded to 2.13.2.2 to address reported security vulnerabilities."

#### 4.2: Fixed Issues Patterns

**Error Message Fixes** use:
- `<error-message> errors no longer occur when <action>.`

**Transform examples:**
- Engineering: "Fixed NPE when using HTTP Connector in XML SDK"
- Customer-facing: "`NullPointerException` errors no longer occur when using HTTP Connector inside a connector built with an XML SDK. | W-12345678"

**Behavior Fixes** use:
- `<feature> now <correct behavior> when <condition>.`
- `<feature> no longer <incorrect behavior> due to <condition>.`

**Transform examples:**
- Engineering: "Fixed app hanging when flow reference is invalid"
- Customer-facing: "Applications now continue to run correctly when a dynamic flow reference resolves to a nonexistent flow. | W-12345678"

**New Component Fixes** use:
- `The new <component> <behavior>.`
- `You can now <action> by using <component>.`

**Transform examples:**
- Engineering: "Added Throw Exception When Limit Exceeded parameter"
- Customer-facing: "The new `Throw Exception When Organization Daily Limit Exceeded` advanced parameter directs the connector to throw an exception when the daily API limit is exceeded. | W-12345678"

#### 4.3: Remove These Patterns

**Don't include:**
- "Fixed an issue where..."
- "Resolved a problem in which..."
- "This release includes the following features..."
- Technical implementation details ("refactored the cache layer", "updated the backend API")
- Internal-only changes that don't affect users
- Vague benefits ("improved performance" without context)

**Always include:**
- User benefit first
- Present tense, active voice
- Specific, concrete descriptions
- What users can now do or what now works correctly

### Phase 5: Generate AsciiDoc Output

#### Step 5.1: Determine Which Template Structure to Use

**For new release notes files**, choose the appropriate template structure:

**Multi-release template** (most common) - Use when:

- Multiple releases will be documented in one file
- Versioning follows major.minor.patch pattern
- Product has ongoing releases (connectors, runtimes, etc.)

**One-file template** - Use when:

- Each release gets its own separate file
- Product releases infrequently
- PM/team preference for separate files

**Important:** The actual templates are located in the **_rn-templates** folder of the release notes repository.

The structures shown below follow the template format. For complete template files with all guidance, refer to the repository.

For template details and examples, see [Use the Release Notes Templates](references/Use%20the%20Release%20Notes%20Templates.md).

#### Step 5.2: Structure for New File (Multi-Release)

For a new multi-release file:

```asciidoc
= <Product Name> Release Notes
:page-revdate: <Month DD, YYYY>

<Short description of the product>

== <Version>

*<Release Date>*

include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+2]

<Content for What's New section>

<Note: Use subsections only if there are many items (5+) or mixed types.
 If only a few items, list directly under What's New without subsections.
 Remove any subsection that doesn't apply to this release.>

<If you have features>
==== Features

* You can now <feature 1>.
+
For more information, see xref:<path-to-doc>.adoc[].

* <Product> now supports <feature 2>.
+
For more information, see xref:<path-to-doc>.adoc[].

<If you have enhancements>
==== Enhancements

* <Enhancement 1>.
* <Enhancement 2>.

<If you have behavior changes>
==== Changes

* <Change 1>.
* <Change 2>.

<If you have deprecations>
==== Deprecations

* <Deprecation notice>.

<If you have library/component upgrades>
==== Bundled Components

* The <library> is upgraded to <version>.

include::partial$release-notes/rn-headings.adoc[tag=fixedIssues,leveloffset=+2]

[%header%autowidth.spread]
|===
|Issue Resolution|ID
|<description>.|W-12345678
|<description>.|W-87654321
|===

<If historical Known Issues section exists>
include::partial$release-notes/rn-headings.adoc[tag=knownIssues,leveloffset=+2]

include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesLink]

include::partial$release-notes/rn-headings.adoc[tag=seeAlso,leveloffset=+2]

* xref:<path-to-related-doc>.adoc[]
* include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

**Important Notes:**

- Use `leveloffset=+2` for multi-release files where version is `==` (level 2 heading)
- The See Also section with the Known Issues link (`knownIssuesSeeAlsoLink`) is **required in every release notes file**, even if there are no Known Issues

#### Step 5.2a: Structure for New File (One-File)

For a new one-file release:

```asciidoc
= <Product Name> <Version> Release Notes
:page-revdate: <Month DD, YYYY>

<Short description of the product>

*<Release Date>*

include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+1]

<Content for What's New section - same structure as multi-release>

include::partial$release-notes/rn-headings.adoc[tag=fixedIssues,leveloffset=+1]

<Content for Fixed Issues section - same structure as multi-release>

include::partial$release-notes/rn-headings.adoc[tag=seeAlso,leveloffset=+1]

* xref:<path-to-related-doc>.adoc[]
* include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

**Important Notes:**

- Use `leveloffset=+1` for one-file releases where the heading level starts at `==` (level 2)
- The See Also section with the Known Issues link (`knownIssuesSeeAlsoLink`) is **required in every release notes file**, even if there are no Known Issues

#### Step 5.2b: Structure for Adding to Existing File

When adding to an existing file:

1. **Insert the new release section at the top** (after the product description, before older releases)
2. **Match the heading level** of existing releases (usually `==`)
3. **Use the same include pattern** as previous releases
4. **Match the leveloffset** (typically `+2` for multi-release files)
5. **Follow the same subsection structure** as previous releases
6. **Maintain consistent formatting and style**
7. **Verify See Also section exists** with the Known Issues link partial:

   - Check if the release already has a See Also section
   - If missing, add: `include::partial$release-notes/rn-headings.adoc[tag=seeAlso,leveloffset=+2]`
   - Ensure it includes: `include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]`
   - This link is **required in all release notes**, even if there are no Known Issues

Example for adding a new release:

```asciidoc
= Product Name Release Notes
:page-revdate: <Update to new release date>

Product description stays the same.

== <New Version>  <-- Insert new release here

*<New Release Date>*

include::partial$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+2]

<New release content>

== <Previous Version>  <-- Existing releases stay below

*<Previous Date>*

...
```

#### Step 5.3: Add page-revdate Attribute (Critical for Latest Releases)

**When to add `:page-revdate:`:**

Add the `:page-revdate:` attribute at the top of the release notes file if the release meets any of these criteria:

**Always include if:**
- The release has a **What's New section**
- Brand new products
- Big version updates (e.g., major/minor version milestones)
- Significant feature releases (especially customer ideas)
- Connector releases with .0 at end (minor/major versions)

**Note about connector patches:** Sometimes a release may have a patch-like version number (e.g., 2.2.5) due to deployment issues but still represents a significant release with a What's New section. If the release has What's New content, include `:page-revdate:` regardless of the version number format.

**Format:** `:page-revdate: <Month DD, YYYY>`
- Example: `:page-revdate: January 15, 2024`
- Use long month format (January, not Jan)
- Must be valid date (deployment system validates)

**Why this matters:**
The `:page-revdate:` attribute makes the release eligible to appear in the **Latest Releases section** on the docs landing page. Pages are ranked by date (newest first), then alphabetically. Only the top X pages are shown.

**Testing the date format:**
To verify your date is valid, test at https://playcode.io/javascript:
```javascript
console.log(new Date('January 15, 2024'))
```
If it shows "Invalid Date", fix the format.

**Where to place it:**
```asciidoc
= Product Name Release Notes
:page-revdate: January 15, 2024

[%header,cols="20a,80a"]
|===
...
```

**For existing files with new releases:**
Update the `:page-revdate:` to the new release date at the top of the file (not per release section).

**Important notes:**
- Don't add deprecated/superseded versions to Latest Releases
- If you have a What's New section, you should also draft a doc announcement
- When in doubt about whether to add `:page-revdate:`, ask your manager or Pod Leader

For detailed information about adding release notes to Latest Releases, see [Adding RNs to Latest Landing Page](references/Adding%20RNs%20to%20Latest%20Landing%20Page.md).

#### Step 5.4: Add Placeholder Notes

Include these reminders in comments or notes to the writer:

**If xrefs were auto-generated from docs PR (Step 2.2a):**
```asciidoc
// NOTE: Xrefs were generated from the docs PR. Please verify they're correct.
// TODO: Verify all ticket numbers
// TODO: Verify include partials are correct for this repo
// TODO: Run /review-release-notes before finalizing
// TODO: Update :page-revdate: if this should appear in Latest Releases
// TODO: Update quick-refs/by-date-index.adoc after merging
// TODO: Draft doc announcement if What's New section exists
```

**If xrefs were NOT auto-generated (no docs PR provided):**
```asciidoc
// TODO: Add xrefs to documentation (merge doc PRs first!)
//       Use format: xref:<component>::<path>.adoc[]
//       Example: xref:[component]::about-events.adoc[]
// TODO: Verify all ticket numbers
// TODO: Verify include partials are correct for this repo
// TODO: Run /review-release-notes before finalizing
// TODO: Update :page-revdate: if this should appear in Latest Releases
// TODO: Update quick-refs/by-date-index.adoc after merging
// TODO: Draft doc announcement if What's New section exists
```

**About Cross-Repo Xrefs:**
Release notes live in the release notes repository, but they link to product documentation in other repositories. Antora's xref format handles this automatically:

- `xref:<component>::<path>.adoc[]` — cross-repo link
- The `<component>` is the product docs repo component name
- The `<path>` is relative to `modules/ROOT/pages/` in that repo
- Example: `xref:product-docs::about-feature.adoc[]`

**Important Note About Templates:**
The structure above uses `include::partial$release-notes/rn-headings.adoc` which is the standard for the release notes repository.

Some product-specific repositories may use a different partial path. For example:

```asciidoc
include::_partials$release-notes/rn-headings.adoc[tag=whatsNew,leveloffset=+3]
```

Note the differences:

- Uses `_partials$` instead of `partial$`
- Uses `leveloffset=+3` instead of `+2` (for H3 headings)

When creating release notes, check which repository you're working in and adjust the include paths accordingly. See [Use the Release Notes Templates](references/Use%20the%20Release%20Notes%20Templates.md) for details on repo-specific setup.

### Phase 6: Write or Update File

#### Step 6.1: Write the Content

**Before writing - Check release notes architecture:**

Include this reminder to the writer:

```markdown
**Release Notes Architecture Check:**

Some products store release notes content in **partials** that get included in both:
- The `docs-release-notes` repository
- The product documentation repository

**Please confirm:**
- Does your product use partials for release notes?
- Or are release notes standalone files in the docs-release-notes repo?

If using partials:
- The actual RN content goes in: `modules/ROOT/pages/partials/release-notes/<product>-rn-<version>.adoc`
- The docs-release-notes repo includes it with: `include::partial$release-notes/<product>-rn-<version>.adoc[]`
- The product docs repo also includes it to show RNs in-product

If standalone (most common):
- Create the file directly in docs-release-notes repo
- File location: `modules/ROOT/pages/<product>/<product>-release-notes.adoc`
```

**For new files (standalone approach):**
- Use the Write tool to create the .adoc file
- Suggest a filename following documentation conventions (e.g., `<product>-release-notes.adoc`)
- Typical location: `modules/ROOT/pages/<product>/<product>-release-notes.adoc`

**For new files (partials approach):**
- Ask the writer where the partial should be created
- Create the partial with RN content
- Create or update the include file in docs-release-notes
- Remind the writer to add the include in the product docs repo as well

**For existing files:**
- Use the Edit tool to insert the new release section at the appropriate location
- Preserve all existing content
- Maintain consistent formatting
- **Check if See Also section exists** — if missing, add it with the Known Issues link partial (always required)

#### Step 6.2: Provide Summary

After writing, provide a summary:

```markdown
## Release Notes Created

### What Was Generated

**Product**: <name>
**Version**: <version>
**Date**: <date>

**What's New**: <count> items
- <count> Features
- <count> Enhancements
- <count> Changes
- <count> Deprecations

**Fixed Issues**: <count> items

**Cross-Section Items**: <count> items flagged

### Next Steps

1. Review the generated content
2. Add xref links to documentation (merge doc PRs first!)
3. Verify all ticket numbers
4. Run `/review-release-notes` to validate quality (see Step 6.3 for auto-review option)
5. Create the PR and share in the team announcements channel
6. Update quick-refs/by-date-index.adoc after merging (see Phase 7)
```

#### Step 6.3: Offer Immediate Review

After providing the summary, ask the user if they want to review immediately:

Use `AskUserQuestion` with question "Would you like me to review the new release now?" and these options:

- **Yes, review now (Recommended)** — Run `/review-release-notes` to check user benefit focus, correct patterns, cross-section items, Known Issues handling, and `:page-revdate:` attribute
- **No, I'll review it later** — Skip the automatic review (you can run `/review-release-notes` manually later)

**If user chooses "Yes, review now":**

1. Automatically invoke the `/review-release-notes` skill using the Skill tool
2. The review skill will detect the newly created release (same session)
3. It will automatically scope to only review that new release section
4. The review results will be provided in the same conversation

**If user chooses "No":**

1. Continue to Phase 7 (by-date index reminder)
2. User can run `/review-release-notes` manually when ready

### Phase 7: Remind About By-Date Index Update

After the release notes are created, remind the writer about the by-date index update process:

```markdown
## Don't Forget: Update By-Date Index

After merging your release notes PR, you need to update `quick-refs/by-date-index.adoc`:

### If No By-Date PR Exists Yet Today:
1. Fetch origin for the release notes repo
2. Create branch off latest
3. Add your release to `by-date-index.adoc` (alphabetical order)
   - Format: `xref:<path>.adoc[<Product> <version>]`
   - Example: `xref:product-connector/product-connector-release-notes.adoc[[Connector] 10.18]`
   - **Don't include** "release notes", "release", or "version" in link text
4. Commit, create PR, assign yourself
5. Post the PR link in the team channel so others can add their releases
6. Merge at end of day after peer review

### If By-Date PR Already Exists:
1. Check out that branch (check the team channel for the link)
2. Fetch origin for that branch
3. Add your release to `by-date-index.adoc` (alphabetical order)
4. Commit and push
5. Run link checker and local build
6. The PR creator will merge at end of day

**Note**: Don't add deprecated/superseded RN versions to by-date-index.
```

## Examples

### Example 1: Simple Feature from Work Item

**Input:**
- Ticket TICKET-12345678: "Add OAuth 2.0 support to [Product]"
- Type: Story
- Description: "Implement OAuth 2.0 Client Credentials authentication"

**Output (What's New):**
```asciidoc
* [Product] now supports authentication with OAuth 2.0 Client Credentials.
+
For more information, see xref:product-docs::authentication.adoc[].
```

---

### Example 2: Bug Fix (Fixed Issues Only)

**Input:**
- Ticket TICKET-87654321: "NPE when using HTTP Connector in XML SDK connector"
- Type: Bug
- Description: "NullPointerException thrown when HTTP Connector used inside XML SDK"

**Output (Fixed Issues):**
```asciidoc
|`NullPointerException` errors no longer occur when using HTTP Connector inside a connector built with an XML SDK.|TICKET-87654321
```

---

### Example 3: Security Fix (Cross-Section)

**Input:**
- Ticket TICKET-11111111: "Upgrade Jackson to 2.13.2.2 for CVE-2022-XXXX"
- Type: Security Bug
- Description: "Update Jackson Databind to fix security vulnerabilities"

**Output:**

**What's New:**
```asciidoc
* The com.fasterxml.jackson.core library is upgraded to 2.13.2.2 to address reported security vulnerabilities.
```

**Fixed Issues:**
```asciidoc
|The Jackson Databind library is updated to com.fasterxml.jackson.core:jackson-databind:2.13.2.2 to fix reported security vulnerabilities.|TICKET-11111111
```

**Note to writer:** 🚨 This is a cross-section item - appears in both What's New and Fixed Issues.

---

### Example 4: Behavior Change (Cross-Section)

**Input:**
- Docs PR shows timeout default changed from 30s to 60s
- Engineering note: "For better reliability in high-latency environments"

**Output:**

**What's New:**
```asciidoc
==== Changes

* The default connection timeout is now 60 seconds, instead of 30 seconds. This change improves reliability in high-latency environments. If your application depends on the 30-second timeout, you must explicitly configure this value.
```

**Fixed Issues:**
```asciidoc
|The default connection timeout is now 60 seconds, instead of 30 seconds. Applications that relied on the previous 30-second timeout behavior might need to explicitly configure the timeout value.|TICKET-22222222
```

**Note to writer:** 🚨 Behavior change - needs both sections.

## Do NOT

- Don't include technical implementation details ("refactored code", "updated backend")
- Don't use "Fixed an issue..." preambles
- Don't write vague benefits without context
- Don't include internal-only changes that don't affect users
- Don't add ticket numbers to What's New section
- Don't forget to flag cross-section items
- Don't skip asking about work item access if tickets are provided
- Don't generate content that doesn't follow documentation patterns
- Don't forget to remind about documentation xrefs
- Don't forget to remind about by-date-index.adoc update

## References

Use these reference materials for detailed guidance on creating release notes:

### Writing Patterns and Content Guidelines

Use these when drafting release note content:

- **[What's New Guidelines](references/What_s%20New%20Guidelines.md)**
  - When to use: Writing features, enhancements, behavior changes, deprecations
  - Contains: Approved sentence patterns, user benefit focus, examples

- **[Fixed Issue Descriptions](references/Fixed%20Issue%20Descriptions.md)**
  - When to use: Writing bug fix descriptions with ticket numbers
  - Contains: Error message patterns, behavior fix patterns, what to avoid

- **[Known Issues Guidelines](references/Known%20Issues%20Guidelines.md)**
  - When to use: Deciding if something is a Known Issue vs limitation
  - Contains: When to use Known Issues site, beta/pilot rules, partial usage

### Structure and Templates

Use these when setting up release notes structure:

- **[Release Notes Style Guidelines](references/Release%20Notes%20Style%20Guidelines.md)**
  - When to use: Overall file structure decisions, section ordering, version formatting
  - Contains: General requirements, heading levels, organization rules

- **[Use the Release Notes Templates](references/Use%20the%20Release%20Notes%20Templates.md)**
  - When to use: Creating new RN files, understanding include partials
  - Contains: Multi-release vs one-file templates, Composer-specific setup, template locations

### Publication Process

Use these after creating release notes:

- **[Adding RNs to Latest Landing Page](references/Adding%20RNs%20to%20Latest%20Landing%20Page.md)**
  - When to use: Adding `:page-revdate:` attribute, getting RNs on landing page
  - Contains: Criteria for Latest Releases, date format testing, troubleshooting

- **[Release Notes by Month](references/Release%20Notes%20by%20Month.md)**
  - When to use: After merging your RN PR, updating by-date index
  - Contains: By-date index update process, PR workflow, branch management

### Related Skills

- **`/review-release-notes`** — Review completed release notes for quality and compliance
- **`/help-topic-review`** — Comprehensive style and grammar check against documentation standards
