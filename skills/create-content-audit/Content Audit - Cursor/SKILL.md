---
name: content-audit
description: Perform a content strategy and quality audit on AsciiDoc documentation repositories. Use when the user asks to audit documentation, review content quality, analyze a doc set, perform content strategy analysis, or find content gaps in a docs-* repository.
---

# Documentation Content Audit

Perform comprehensive content audits on AsciiDoc documentation repositories following the Content Quality and Content Strategy Audit frameworks.

## When to Use

- User asks to audit a documentation repository
- User wants to assess content quality, structure, or gaps
- User asks for content recommendations on a docs-* repository
- User mentions "content audit", "content review", "docs quality", or "content strategy"

## Audit Workflow

### Phase 1: Repository Discovery

1. Locate the `antora.yml` to identify the component name and version
2. Read `modules/ROOT/nav.adoc` to understand the TOC structure
3. List all `.adoc` files under `modules/ROOT/pages/`
4. Count total pages and get line counts to identify thin/oversized pages

### Phase 2: Structure Audit

Evaluate the navigation against the Big Bucket Framework:

**Required top-level sections (JTBD approach):**
- Overview (index.adoc as first topic)
- Release Notes
- Getting Started
- Setting Up/Installing (if applicable)
- Top Jobs to Be Done sections
- Monitoring (if applicable)
- Troubleshooting
- Reference (if applicable)

**Check for:**
- Nav depth exceeding 3 levels (three clicks to reach content)
- Reasonable number of topics at each hierarchical level
- Logical grouping — related content appears proximally
- Duplicate nav entries pointing to same pages

### Phase 3: Content Quality Audit

Run these searches against all `.adoc` files under `modules/ROOT/pages/`:

**Verbose language** — count occurrences per file:
```
pattern: (you can|you want|have the option to|it is possible to)
flags: case-insensitive
```

**Admonition density** — count per file:
```
pattern: \[NOTE\]|NOTE:|^\[IMPORTANT\]|IMPORTANT:|^\[WARNING\]|WARNING:|^\[TIP\]|TIP:|^\[CAUTION\]|CAUTION:
```

**Page length analysis:**
- Run `wc -l` on all pages
- Flag pages under 20 lines (thin content)
- Flag pages over 400 lines (candidates for splitting)

**Heading depth:**
```
pattern: ^===== (H5 — too deep)
pattern: ^==== (H4 — review necessity)
```

**Image accessibility:**
```
pattern: image::.*\[\]  (missing alt text — not OK)
pattern: image::.*\[""\]  (decorative — OK)
```

### Phase 4: SEO & Titles

1. Extract all H1 titles: `grep "^= " pages/*.adoc`
2. Check for:
   - Titles with fewer than 3 words (too generic)
   - Titles missing product/feature context
   - Inconsistent gerund vs imperative format
   - Title uniqueness (no duplicates)
3. Identify pages missing short descriptions (first paragraph after H1)

### Phase 5: Content Gaps (User Journey)

Map content to these user journey phases:
- **Overview** — product value, benefits, use cases
- **Onboarding/Getting Started** — first-time user path
- **Install/Setup** — installation and configuration
- **Top JTBD** — primary jobs the user needs to accomplish
- **Troubleshooting** — error resolution, common problems
- **Reference** — CLI reference, API reference, config reference

Flag any phase with zero or minimal coverage.

### Phase 6: Reuse & Links

**Link quality:**
```
pattern: xref:.*\[\]  (empty brackets — good, auto-title)
```
Count hard-coded vs auto-title xrefs.

**See Also coverage:**
```
pattern: ^== See Also
```
Note percentage of pages with See Also sections.

**Content overlap:**
- Identify pages referenced from multiple nav locations
- Flag content that appears substantially similar across pages

**Reuse opportunities:**
- Look for repeated patterns (prerequisites, common steps)
- Check for existing partials (`include::` directives)

### Phase 7: AI Readability

Assess how well the content works for AI agent consumption:
- Structured data (tables, lists) vs dense paragraphs
- Clear prerequisites and outcomes for task pages
- Code examples present for CLI/config tasks
- Consistent page templates across similar content types

## Output Format

Present results as a **canvas** (`content-audit.canvas.tsx`) with filterable tabs:

1. **Overview** — summary stats (total pages, thin pages, deep-nesting count, verbose phrases)
2. **Structure** — nav assessment with table of top-level sections
3. **Quality** — verbose language hotspots, admonition density, page length distribution
4. **SEO & Titles** — title issues, missing descriptions, heading conformance
5. **Content Gaps** — user journey coverage table with gap/opportunity column
6. **Reuse & Links** — overlap issues, link quality, reuse opportunities
7. **AI Readability** — structured data assessment, metadata quality, code example coverage, template consistency, and specific recommendations for optimizing content for AI agent and LLM consumption
8. **Action Items** — consolidated, prioritized task list with owner assignment columns, effort estimates, and status tracking. Split into Priority 1 (critical/immediate), Priority 2 (important/next sprint), Priority 3 (backlog). Each item should be specific and actionable with a clear definition of done.

Use `Pill` components for category filtering. Use `Stat` for key metrics. Use `Table` with `rowTone` for status indicators. Use `Callout` for critical findings.

## Saving Reports

After completing the audit, save the Canvas file in the `Reports/` folder inside this skill directory. Use the naming convention:

```
Reports/[component-name]-audit-[YYYY-MM-DD].canvas.tsx
```

Example: `Reports/product-docs-audit-2026-06-01.canvas.tsx`

Confirm the save location to the user when done.

## Reference

For the full audit criteria checklist, see [audit-checklist.md](Assests/audit-checklist.md).
