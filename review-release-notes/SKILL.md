---
name: review-release-notes
description: >
  Review release notes for quality, correct patterns, and guideline compliance.
  Reviews What's New and Fixed Issues sections. Use when reviewing release notes files.
---

# Release Notes Review

Reviews release notes for adherence to documentation guidelines. Automatically detects and reviews What's New and Fixed Issues sections, checking for user benefit focus, correct writing patterns, proper structure, and cross-section requirements (items that need to appear in both sections).

## When to Use This Skill

Use this skill when:
- Reviewing or validating release notes
- The user asks to "review release notes" or "check the release notes"
- Working with files containing What's New and/or Fixed Issues sections
- Verifying release notes follow guidelines before publishing

## How This Skill Works

The skill automatically:

1. **Determines review scope** — reviews only the new release if you just created it, or asks which release(s) to review
2. **Detects which sections are present** (What's New, Fixed Issues, Known Issues, or combination)
3. **Reviews each section** according to its specific guidelines
4. **Detects cross-section items** — fixed issues that also need What's New entries
5. **Validates Known Issues handling** — ensures KIs follow proper guidelines
6. **Provides one comprehensive report** organized by section

You don't need to specify which section to review — the skill handles all sections within the scoped release(s) automatically.

## Instructions

### Phase 1: Determine Review Scope and Identify Sections

#### Step 1.1: Determine Review Scope

**Before starting the review, determine what to review:**

1. **If the user just created a new release** (same conversation/session):
   - Review ONLY that newly created release section
   - Example: User runs `/create-release-notes` then immediately runs `/review-release-notes` → review only the new section

2. **If the user provides a specific release date or version**:
   - Review only that specific release
   - Example: "Review the June 11, 2026 release" → review only June 11, 2026 section

3. **If the user asks to review "the file" or "all releases"**:
   - Review the entire file with all release sections
   - Example: "Review all releases in this file" → review every release section

4. **If unclear, ask the user using AskUserQuestion**:

   Use `AskUserQuestion` with question "Which release(s) would you like me to review?" and these options:

   - **Only the most recent release** — Review just the newest release section at the top of the file
   - **A specific release** — Review a particular release (you'll specify the date/version)
   - **All releases in the file** — Review every release section in the entire file

**Default behavior**: If the user just created a release in the same session, review only that new release. Otherwise, if there's any ambiguity, ask for clarification.

#### Step 1.2: Identify Sections and Structure

Scan the release notes file (or the specific release section based on scope) to identify:

- **What's New section** (may include subsections: Features, Enhancements, Changes, Deprecations, Bundled Components)
- **Fixed Issues section** (should be formatted as a table with Issue Resolution | ID columns)
- **Known Issues section** (if present, check if it follows KI guidelines)
- **See Also section** (should include Known Issues link partial)

### Phase 2: Review What's New Section (if present)

For each What's New item, check:

#### 2.1 User Benefit Focus

**User Benefit First**: The description leads with how the user benefits, not technical implementation details.

Bad: "Updated the backend API to use new authentication framework"
Good: "You can now configure an external identity provider as a client provider"

**Concise Length**: Keep descriptions to 1-4 lines when possible.

**Present Tense, Active Voice**: Write as if describing current capability.

#### 2.2 Pattern Compliance

Verify each item follows the appropriate pattern:

**New Product Features** use one of:
- `You can now <action> with/using <existing component>.`
- `<new component> <action>.`
- `<new component> can now <action>.`
- `<product> now <actions>.`
- `<product> now supports <object or process>.`
- `<product> now includes improved <object of improvement> to|for <improvement result>.`

**Examples:**
- "You can now secure HTTP and HTTPS endpoints using API Manager"
- "Virtual Private Clouds can now attach to your AWS Transit Gateways"
- "[Product] now supports authentication with OAuth 2.0 Client Credentials"

**Security Fixes** use:
- `The <library> is upgraded to <version> to address reported security vulnerabilities.`
- Or for multiple: `These libraries are upgraded to address reported security vulnerabilities: [list]`

**Note**: Security fixes appear in What's New WITHOUT ticket numbers. If they have ticket numbers, they also belong in Fixed Issues.

**Efficiency Improvements** use:
- `<feature> performance is improved.`
- `The overall stability and performance of <component> are improved.`
- `Reported security vulnerabilities are now fixed.`

**Dependency Upgrades** use:
- `The <dependency name> is upgraded to <version>.`
- `Several dependency libraries are updated for the connector.`

#### 2.3 Documentation Links

Each feature or enhancement should include a link to detailed documentation:

Correct:
```
[Product] now supports enhanced error handling for improved troubleshooting.
For more information, see xref:product::about-error-handling.adoc[].
```

**Note about cross-repo xrefs:**
Release notes live in the release notes repo but link to product docs in other repos. Use the format: `xref:<component>::<path>.adoc[]`

**Remind the writer**: Merge product doc changes BEFORE merging the release notes PR.

#### 2.4 Behavior Changes (Critical)

**Must be included** if:
- Default behavior changed
- Users upgrading will experience different behavior without changing configuration
- Existing workflows or outputs are affected

**When defaults must change**: Explicitly state both previous and new behavior.

Bad: "Timeout is now 60 seconds" (doesn't mention previous default)
Good: "The default connection timeout is now 60 seconds, instead of 30 seconds"

#### 2.5 Structure and Organization

Check that:
- Items are listed in order of importance (if possible)
- Subsections are used appropriately for large releases
- Subsections appear in this order: Features → Enhancements → Changes → Deprecations → Bundled Components
- NO ticket numbers appear in What's New (those belong in Fixed Issues only)
- Verbose introductions are removed (no "The following new features..." preambles)

#### 2.6 `:page-revdate:` Attribute (Critical for Latest Releases)

**If the release notes include a What's New section**, verify the `:page-revdate:` attribute is present and correct:

Check that:

1. **Attribute exists** at the top of the file (in the document header)
   - Format: `:page-revdate: <Month DD, YYYY>`
   - Example: `:page-revdate: January 15, 2024`

2. **Date format is valid:**
   - Use long month format (January, not Jan)
   - Format: Month DD, YYYY (e.g., January 15, 2024)
   - Must be valid date (deployment system validates)
   - To verify format is valid, test at <https://playcode.io/javascript>:

     ```javascript
     console.log(new Date('January 15, 2024'))
     ```

   - If it shows "Invalid Date", flag for correction

3. **Attribute should be present if:**
   - The release has a **What's New section**
   - Brand new products
   - Big version updates
   - Significant feature releases (especially customer ideas)
   - Connector releases with `.0` at end (minor/major versions)

**Note about connector patches:** Sometimes a release may have a patch-like version number (e.g., 2.2.5) due to deployment issues but still represents a significant release with a What's New section. If the release has What's New content, verify `:page-revdate:` is present regardless of the version number format.

**Why this matters:** The `:page-revdate:` attribute makes the release eligible to appear in the **Latest Releases section** on the docs landing page. Pages are ranked by date (newest first), then alphabetically.

**If missing:** Flag as high priority issue and remind writer to add it.

### Phase 3: Review Fixed Issues Section (if present)

For each fixed issue, check:

#### 3.1 User Experience Focus

**Describe how the user experienced the problem**, not back-end technical changes.

Bad: "Fixed error propagation with cluster setups when the error was not serializable"
Good: "The error propagation mechanism now works correctly in clusters when an error is unserializable"

**Present Tense, Active Voice**: Describe the fix as current correct behavior.

**No "Fixed" Preamble**: Remove phrases like "Fixed an issue in which..." or "Fixed an issue where..."

Bad: "Fixed an issue that raised `NoSuchBeanDefinitionException` errors when deploying policies"
Good: "`NoSuchBeanDefinitionException` errors no longer occur when you deploy policies"

**No Implementation Details**: Don't describe HOW the fix was implemented.

#### 3.2 Pattern Compliance

Verify each item follows the appropriate pattern:

**Pattern 1: Error Message Fixes**
`<error-message> errors no longer occur when <action> and <optional condition>.`

Examples:
- "`NoSuchBeanDefinitionException` errors no longer occur when you deploy policies with extensions that are also used by targeted applications."
- "`NullPointerException` errors no longer occur when using HTTP Connector inside a connector built with an XML SDK."

**Pattern 2A: Incorrect Behavior Fixes**
`<feature> now <behavior> when <condition>.`

Examples:
- "Applications now continue to run correctly when a dynamic flow reference resolves to a nonexistent flow."
- "Object Store now correctly honors the time to live (TTL) configured in the app cache scope."

**Pattern 2B: Incorrect Behavior Fixes (negative form)**
`<Feature> no longer <behavior> due to <condition>.`

Examples:
- "Scheduler jobs no longer stop due to a parallel concurrency condition."
- "The connector no longer throws a `NumberFormatException` error when proxy-related system properties include empty strings."

**Pattern 2C: Default Behavior Changes**
`<Feature> now <behavior>, instead of <previous behavior>.`

Examples:
- "The default connection timeout is now 60 seconds, instead of 30 seconds. Applications that relied on the previous 30-second timeout behavior might need to explicitly configure the timeout value."

**⚠️ CRITICAL**: Pattern 2C items (default behavior changes) likely need to appear in What's New section too!

**Pattern 3A: New Component Fixes**
`The new <component> <behavior>.`

Examples:
- "The new `Throw Exception When Organization Daily Limit Exceeded` advanced parameter directs the connector to throw an exception when the daily API limit is exceeded."

**Pattern 3B: New Component Fixes (alternative)**
`You can now <behavior> by using <component>.`

Examples:
- "You can now configure a timeout for login requests by using the new Login Request Timeout field."

**Pattern 4: Deprecation Fixes**
Describe the new component replacing the deprecated one, and why.

Examples:
- "The new Query Xml Stream operation replaces the Query operation, which was deprecated because it didn't map the response correctly."

**⚠️ CRITICAL**: Deprecations usually belong in What's New section too!

**Pattern 5: Security Fixes**
`The <library name> is upgraded to <version number>.`

Example:
- "The Jackson Databind library is upgraded to com.fasterxml.jackson.core:jackson-databind:2.13.2.2. | W-10920464"

**⚠️ CRITICAL**: Security fixes with ticket numbers MUST also appear in What's New (without the ticket number)!

**Pattern 6: Library Updates**
`The <library name> is upgraded to <version number>.`

Example:
- "The Amazon SDK for Java dependency is upgraded to 1.11.969. | W-12345678"

**Note**: If the library upgrade addresses security vulnerabilities or has significant user impact, it should also appear in What's New.

**Important Pattern Consistency:**
- **Fixed Issues section**: Use "upgraded" for all library updates (including security fixes)
- **What's New section**: Also use "upgraded" - maintains consistency across both sections
- Do NOT use "updated" for library changes - always use "upgraded"

#### 3.3 Table Format and Structure

Check that:
- All items use the correct AsciiDoc table format:
```
[%header%autowidth.spread]
|===
|Issue Resolution|ID
|<description>|W-12345678
|===
```
- Each row has Issue Resolution description in column 1
- Each row has ticket number (W-XXXXXXXX format) in column 2
- Ticket numbers are NOT hyperlinked
- Items are listed in order of importance (if possible)
- No back-end changes that don't affect users are included

### Phase 4: Cross-Section Detection (Critical)

**The following fixed issues MUST also appear in What's New:**

1. **Security fixes** with ticket numbers
2. **Efficiency improvements** with ticket numbers
3. **Library/dependency upgrades** with ticket numbers
4. **Default behavior changes** (Pattern 2C)
5. **Deprecations**
6. **New components** that represent significant features

When you detect a cross-section item:

**Step 1**: Flag it clearly in your review:
```markdown
**Cross-Section Alert**: This item needs a What's New entry!

**Type**: [Security Fix | Efficiency Improvement | Behavior Change | Deprecation | New Component]

**Fixed Issues entry** (with ticket number):
[current text]

**Suggested What's New entry** (without ticket number):
[generate the What's New version following What's New patterns]
```

**Step 2**: Offer to add it to What's New:
"Would you like me to add this entry to the What's New section?"

**Step 3**: If confirmed, add the entry to the What's New section following What's New patterns (no ticket number).

### Phase 5: Review Known Issues Section (if present)

**Known Issues (KIs) are different from Fixed Issues and limitations.**

Check if Known Issues are handled correctly:

#### 5.1: Validate Known Issues Belong in Release Notes

**Known Issues should generally NOT be in release notes** unless:

- It's a beta/pilot release (temporarily include KIs)
- Legacy release notes already have a Known Issues section

**If Known Issues section exists, verify:**

- Issues are truly disruptive bugs affecting many users
- Issues are planned to be fixed (not permanent limitations)
- Issues haven't already been added to your company's Known Issues site

**Flag for removal if:**

- Issue is a product limitation (should be in docs, not release notes)
- Issue is already on the Known Issues site (remove from release notes)
- Issue is fixed (move to Fixed Issues section)
- Fix isn't planned and affects most customers (should be in Troubleshooting topic)
- Fix isn't planned and affects few customers (should be Knowledge Article)

**If release notes include existing Known Issues section:**

Include this reminder in your review report:

```markdown
⚠️ **Known Issues Section Maintenance Reminder:**

Please review the Known Issues in this release notes file:

- Check if any KIs have been added to the official Known Issues site
  - If so, consider removing them from the release notes (users will find them on the KI site)
- Check if any KIs have been fixed
  - If so, move them to the Fixed Issues section with their ticket numbers
- Ensure the Known Issues section includes the appropriate partial for the KI link
```

**Important**: You cannot remove items from the Known Issues site — that's managed by Support. This reminder is about cleaning up the Known Issues section *in the release notes*.

#### 5.2: Check for Required Known Issues Link (Critical)

**The See Also section must always include the Known Issues link partial**, regardless of whether the product has any Known Issues:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesSeeAlsoLink]
```

**This partial is required in every release notes file**, even if:

- The product has no Known Issues
- There's no Known Issues section in the release notes
- It's a new product

**If missing:** Flag this as high priority issue.

**Important**: The `knownIssuesSeeAlsoLink` partial goes in the See Also section, while `knownIssuesLink` appears in the Known Issues section body (if that section exists).

#### 5.3: Validate Known Issues Partial Usage

If Known Issues section exists, verify it uses the correct partial:

```asciidoc
include::partial$release-notes/rn-known-issues.adoc[tag=knownIssuesLink]
```

#### 5.4: Known Issues vs. Limitations and Troubleshooting

Include this reminder in your review report:

```markdown
**Known Issues vs. Limitations Reminder:**

- **Known Issues** are bugs that disrupt normal workflow and are planned to be fixed
  - Should generally be on the official Known Issues site, not in release notes
  - Exception: Beta/pilot releases can temporarily include KIs in release notes

- **Product Limitations** are permanent constraints or boundaries
  - Document limitations in context within the product documentation, not in release notes
  - Add to relevant task topics or feature pages where users will encounter them

- **Troubleshooting Topics**
  - If the product has Troubleshooting topics, verify they're linked in the See Also section
  - Example: `* xref:troubleshooting.adoc[Troubleshooting <Product Name>]`
  - This helps users quickly find solutions to common issues
```

#### 5.5: Check Beta/Pilot Handling

If this is a beta or pilot release:

- Known Issues can be temporarily in release notes
- Add note: "When product releases, remove KIs from final release notes"

#### 5.6: Provide KI-Specific Feedback

Include in your review report:

```markdown
### Known Issues Section Review

**Status**: [Present | Not Present | Partially Present]

#### Issues Found:
- [ ] KI #1 should be on Known Issues site, not in release notes
- [ ] KI #2 is a limitation, should be in product docs
- [ ] KI #3 has been fixed, move to Fixed Issues
- [ ] Missing See Also link to Known Issues site

#### Recommendations:
- Ask PM to submit KI #1 to Known Issues site
- Document KI #2 limitation in [relevant doc topic]
- Always include Known Issues See Also link, even if no current KIs
```

### Phase 6: Provide Comprehensive Review Report

Present your findings in this structure:

```markdown
## Release Notes Review

### Sections Found
- [x] What's New
- [x] Fixed Issues
- [ ] Known Issues
- [x] See Also (includes Known Issues link)

---

### What's New Section Review

#### Strengths
[List what's done well]

#### 🔧 Issues Found

##### High Priority
[Items that don't follow patterns, missing user benefit, behavior changes not called out]

##### Medium Priority
[Missing documentation links, verbose wording, ordering issues]

##### Low Priority
[Minor wording improvements, formatting tweaks]

#### 📝 Suggested Revisions
[Provide before/after examples for each issue]

---

### Fixed Issues Section Review

#### Strengths
[List what's done well]

#### Cross-Section Alerts
[List any items that need What's New entries, with suggested text]

#### Issues Found

##### High Priority
[Items that don't follow patterns, include "Fixed" preamble, describe implementation]

##### Medium Priority
[Missing user context, incorrect patterns, unclear descriptions]

##### Low Priority
[Minor wording improvements, table formatting tweaks]

#### Suggested Revisions
[Provide before/after examples for each issue]

---

### Known Issues Section Review

**Status**: [Present | Not Present]

#### If Present - What's Correct
[List any items handled properly]

#### Issues Found
- [ ] KI should be on Known Issues site, not in release notes
- [ ] KI is actually a limitation (belongs in docs)
- [ ] KI has been fixed (move to Fixed Issues)
- [ ] Missing Known Issues link partial in Known Issues section
- [ ] Missing Known Issues See Also link

#### Recommendations
[Specific actions: PM requests, doc updates, section removals]

---

### Summary & Next Steps

**Review Checklist:**
- [ ] All What's New items lead with user benefit
- [ ] Correct patterns used in What's New
- [ ] Documentation links included
- [ ] Behavior changes explicitly stated
- [ ] No ticket numbers in What's New
- [ ] `:page-revdate:` attribute present (if What's New section exists)
- [ ] `:page-revdate:` date format is valid
- [ ] All Fixed Issues describe user experience
- [ ] No "Fixed an issue..." preambles
- [ ] Correct patterns used in Fixed Issues
- [ ] Table format correct
- [ ] Cross-section items identified and added to What's New
- [ ] Known Issues (if present) belong in release notes or should be elsewhere
- [ ] See Also includes Known Issues link partial (required for all release notes)
- [ ] Known Issues section (if present) includes knownIssuesLink partial
- [ ] Legacy Known Issues reviewed for staleness (moved to KI site, fixed, or outdated)

**Recommended Next Steps:**
1. Apply high-priority content fixes
2. Review and apply cross-section additions to What's New
3. Add xref links to documentation (merge doc PRs first!)
4. Run your style guide review skill for comprehensive style checking
5. Apply style fixes
6. Final review before publishing
7. Update the by-date index after merging (see by-date index guidance)
8. Draft doc announcement if What's New section exists
```

## Additional Style Review

After completing this content-focused review, consider running a comprehensive style check using your team's style guide review tool to check for:
- Active voice vs. passive voice
- Sentence length and readability
- Wordiness patterns ("in order to", "as well as", etc.)
- Terminology consistency
- Inclusive language
- UI element terminology
- Punctuation and capitalization
- Third-party product names

This skill focuses on **release notes content patterns and structure**. A style review skill provides **comprehensive style and grammar checking**. Running both gives you complete coverage.

## Examples

### Example 1: What's New - Feature with Good User Benefit

**Original:**
"[Product] now supports authentication with OAuth 2.0 Client Credentials. For information, see Supported Authentication Methods."

**Review:** Follows pattern, leads with user benefit, includes doc link

---

### Example 2: What's New - Feature Missing User Benefit

**Original:**
"Updated the backend caching mechanism to use Redis"

**Issue:** Technical implementation detail, no user benefit

**Suggested revision:**
"Cache performance is improved with the new Redis-based caching mechanism, reducing API response times by up to 40%."

---

### Example 3: What's New - Behavior Change Missing Context

**Original:**
"Auto-retry is now enabled by default."

**Issue:** Doesn't explain previous behavior or impact on existing implementations

**Suggested revision:**
"Auto-retry is now enabled by default, instead of being disabled. If your application handles retries at a higher level, you must explicitly disable this feature to avoid duplicate retry logic."

---

### Example 4: Fixed Issues - Error Message Fix

**Original:**
"Fixed an issue that raised `NoSuchBeanDefinitionException` errors when deploying policies with extensions that were also used by the targeted application."

**Issue:** Uses "Fixed an issue" preamble

**Suggested revision:**
"`NoSuchBeanDefinitionException` errors no longer occur when you deploy policies with extensions that are also used by targeted applications."

---

### Example 5: Cross-Section Alert - Security Fix

**Fixed Issues entry:**
"The Jackson Databind library is upgraded to com.fasterxml.jackson.core:jackson-databind:2.13.2.2 to fix reported security vulnerabilities. | W-10920464"

**Review:** Follows correct pattern for Fixed Issues

**Cross-Section Alert**: This security fix has a ticket number and MUST also appear in What's New!

**Suggested What's New entry** (no ticket number):
"The com.fasterxml.jackson.core library is upgraded to 2.13.2.2 to address reported security vulnerabilities."

---

### Example 6: Cross-Section Alert - Behavior Change

**Fixed Issues entry:**
"The default connection timeout is now 60 seconds, instead of 30 seconds. Applications that relied on the previous 30-second timeout behavior might need to explicitly configure the timeout value. | W-12345678"

**Review:** Follows Pattern 2C correctly

**Cross-Section Alert**: This is a default behavior change and MUST appear in What's New!

**Suggested What's New entry:**
"The default connection timeout is now 60 seconds, instead of 30 seconds. This change improves reliability in high-latency environments. If your application depends on the 30-second timeout, you must explicitly configure this value."

## Do NOT

### What's New Section
- Don't approve items that describe technical implementation instead of user benefit
- Don't allow behavior changes without explicit before/after statements
- Don't let ticket numbers appear in What's New section
- Don't approve verbose introductions like "This release includes the following features..."
- Don't allow vague descriptions like "improved performance" without context
- Don't skip checking for documentation links
- Don't let security/efficiency items with bug numbers appear ONLY in What's New (they need Fixed Issues too)

### Fixed Issues Section
- Don't approve "Fixed an issue..." preambles — remove them
- Don't allow back-end technical changes that don't affect users
- Don't let implementation details (how it was fixed) appear in descriptions
- Don't approve past tense or passive voice descriptions
- Don't allow missing ticket numbers
- Don't let security fixes, behavior changes, or deprecations exist ONLY in Fixed Issues without alerting about What's New
- Don't approve vague descriptions that don't explain the user experience
- Don't let hyperlinked ticket numbers pass (should be plain text)
- Don't approve table format errors

## Internal Fixes Note

If asked to include "internal fixes" (non-user-impacting changes), use this AsciiDoc partial instead of a table:

```
include::partial$release-notes/rn-internal-fix.adoc[tag=fixInternal]
```

This renders as: "This release includes only non-user-impacting changes."

## By-Date Index Reminder

When reviewing release notes, remind the writer about the by-date index update process:

```markdown
## Don't Forget: Update By-Date Index

After merging your release notes PR, you need to update `quick-refs/by-date-index.adoc`:

### If No By-Date PR Exists Yet Today:
1. Fetch origin for the release notes repo
2. Create branch off latest
3. Add your release to `by-date-index.adoc` (alphabetical order)
   - Format: `xref:<path>.adoc[<Product> <version>]`
   - **Don't include** "release notes", "release", or "version" in link text
4. Commit, create PR, assign yourself
5. Notify the team so others can add their releases
6. Merge at end of day after peer review

### If By-Date PR Already Exists:
1. Check out that branch
2. Fetch origin for that branch
3. Add your release to `by-date-index.adoc` (alphabetical order)
4. Commit and push
5. Run link checker and local build
6. The PR creator will merge at end of day

**Note**: Don't add deprecated/superseded release note versions to by-date-index.
```

## References

Use these reference materials for detailed guidance on reviewing release notes:

### Writing Patterns and Content Guidelines

Use these to verify content follows approved patterns:

- **[What's New Guidelines](references/What_s%20New%20Guidelines.md)**
  - When to use: Reviewing features, enhancements, behavior changes, deprecations
  - Contains: Approved sentence patterns, user benefit focus, examples

- **[Fixed Issue Descriptions](references/Fixed%20Issue%20Descriptions.md)**
  - When to use: Reviewing bug fix descriptions with ticket numbers
  - Contains: Error message patterns, behavior fix patterns, what to avoid

- **[Known Issues Guidelines](references/Known%20Issues%20Guidelines.md)**
  - When to use: Verifying Known Issues are handled correctly
  - Contains: When to use Known Issues site, beta/pilot rules, partial usage

### Structure and Templates

Use these to verify file structure and formatting:

- **[Release Notes Style Guidelines](references/Release%20Notes%20Style%20Guidelines.md)**
  - When to use: Checking overall file structure, section ordering, version formatting
  - Contains: General requirements, heading levels, organization rules

- **[Use the Release Notes Templates](references/Use%20the%20Release%20Notes%20Templates.md)**
  - When to use: Verifying include partials and template structure
  - Contains: Multi-release vs one-file templates, template locations

### Publication Process

Reference these for post-review guidance:

- **[Adding RNs to Latest Landing Page](references/Adding%20RNs%20to%20Latest%20Landing%20Page.md)**
  - When to use: Verifying `:page-revdate:` attribute is correct
  - Contains: Criteria for Latest Releases, date format testing, troubleshooting

- **[Release Notes by Month](references/Release%20Notes%20by%20Month.md)**
  - When to use: Reminding writer about by-date index update
  - Contains: By-date index update process, PR workflow, branch management

### Related Skills

- **`/create-release-notes`** — Create new release notes from work items, PRs, or notes
- **`/style-guide-review`** — Comprehensive style and grammar check
