---
name: create-content-audit
author: ktroller
description: Runs a 7-phase content audit on AsciiDoc repos — quality, structure, SEO, gaps, AI readability. Use for 'content audit', 'docs quality', 'content review', 'content strategy', or any docs-* audit.
---

# Documentation Content Audit

Perform comprehensive content audits on AsciiDoc documentation repositories following the Content Quality and Content Strategy Audit frameworks.

## Audit Workflow

### Phase 1: Repository Discovery

1. Locate the `antora.yml` to identify the component name and version
2. Read `modules/ROOT/nav.adoc` to understand the TOC structure
3. List all `.adoc` files under `modules/ROOT/pages/`
4. Count total pages and get line counts to identify thin/oversized pages

Use the `Bash` tool to run shell commands (e.g., `find`, `wc -l`, `grep`) and the `Read` tool to read individual files.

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
```bash
grep -ric "you can\|you want\|have the option to\|it is possible to" modules/ROOT/pages/
```

**Admonition density** — count per file:
```bash
grep -rc "\[NOTE\]\|\[IMPORTANT\]\|\[WARNING\]\|\[TIP\]\|\[CAUTION\]" modules/ROOT/pages/
```

**Page length analysis:**
```bash
wc -l modules/ROOT/pages/*.adoc | sort -n
```
- Flag pages under 20 lines (thin content)
- Flag pages over 400 lines (candidates for splitting)

**Heading depth:**
```bash
grep -rn "^=====" modules/ROOT/pages/   # H5 — too deep
grep -rn "^====" modules/ROOT/pages/    # H4 — review necessity
```

**Image accessibility:**
```bash
grep -rn "image::.*\[\]" modules/ROOT/pages/   # missing alt text — not OK
```

### Phase 4: SEO & Titles

```bash
grep -rn "^= " modules/ROOT/pages/    # extract all H1 titles
```

Check for:
- Titles with fewer than 3 words (too generic)
- Titles missing product/feature context
- Inconsistent gerund vs imperative format
- Title uniqueness (no duplicates)
- Pages missing short descriptions (first paragraph after H1)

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
```bash
grep -rn "xref:.*\[\]" modules/ROOT/pages/   # auto-title xrefs (good)
grep -rn "xref:.*\[.\]" modules/ROOT/pages/  # hard-coded titles (review)
```

**See Also coverage:**
```bash
grep -rn "^== See Also" modules/ROOT/pages/
```
Note percentage of pages with See Also sections.

**Content overlap:**
- Identify pages referenced from multiple nav locations
- Flag content that appears substantially similar across pages

**Reuse opportunities:**
- Look for repeated patterns (prerequisites, common steps)
- Check for existing partials: `grep -rn "include::" modules/ROOT/pages/`

### Phase 7: AI Readability

Before scoring, read the AI optimization framework from the local copy at `Assests/ai-content-optimization.md`. Do not skip this step — all Phase 7 criteria and the final checklist come from this file.

Assess how well the content works for AI agent consumption using these criteria:

**Section sizing** — check if sections fall in the 150–380 word target range:
```bash
# Count words per .adoc file as a proxy
wc -w modules/ROOT/pages/*.adoc | sort -n
```

**Self-contained sections** — scan for cross-references that break retrieval:
```bash
grep -rn "see above\|see below\|as mentioned\|in the previous\|in the next\|the following section" modules/ROOT/pages/
```

**Orphaned pronouns and demonstratives** — flag ambiguous lead sentences:
```bash
grep -rn "^This \|^That \|^These \|^Those \|^It " modules/ROOT/pages/
```

**Generic link text** — flag non-descriptive links:
```bash
grep -rn "\bclick here\b\|this article\|learn more\|read more" modules/ROOT/pages/
```

**Short descriptions** — check that every page has a lead paragraph after the H1:
```bash
# Pages where the first non-blank line after = Title is another heading
grep -rln "^= " modules/ROOT/pages/ | xargs -I{} awk '/^= /{found=1; next} found && /^[^ ]/{if(/^=/) print FILENAME; exit}' {}
```

**Alt text on images** — already checked in Phase 3; cross-reference findings here.

**Code sample quality** — for pages with code blocks, check if a descriptive lead sentence precedes each block:
```bash
grep -B1 "^\[source" modules/ROOT/pages/*.adoc | grep -v "^\[source" | grep -v "^--$"
```

**Parent page completeness** — for nav sections with child pages, verify parent pages have substantive content beyond a child link list.

Score each criterion ✅ / ⚠️ / ❌ in the AI Readability tab of the report. Use the checklist in `Assests/ai-content-optimization.md` as the final gate before closing this phase.

## Output Format

Generate a **self-contained HTML report** — a single `.html` file with all CSS and JavaScript inline. No external dependencies. The user opens it in any browser.

### HTML Structure

Build the file with the following layout and behavior:

**Header**
- Component name as the page title
- Audit date and total page count as a subtitle line

**Stat bar**
- Row of stat cards showing key metrics: Total Pages, Thin Pages (<20 lines), Oversized Pages (>400 lines), Verbose Phrase Hits, Pages Missing Short Description, Pages with H5 headings

**Tab navigation**
- Clickable tabs: Overview · Structure · Quality · SEO & Titles · Content Gaps · Reuse & Links · AI Readability · Action Items
- Active tab highlighted; only that tab's panel is visible

**Tab panels — content requirements:**
- **Overview**: stat cards repeated + a summary paragraph of the most critical findings
- **Structure**: table of top-level nav sections — columns: Section · Present (✅/❌) · Depth · Notes
- **Quality**: three sub-tables — verbose language hits per file, admonition density per file, page length distribution (flag thin/oversized rows)
- **SEO & Titles**: table — File · Title · Issue · Recommendation
- **Content Gaps**: table — Journey Phase · Coverage (✅ Good / ⚠️ Thin / ❌ Missing) · Gap / Opportunity
- **Reuse & Links**: table — File/Pattern · Issue Type · Recommendation
- **AI Readability**: table — Criterion · Score (✅/⚠️/❌) · Notes; followed by a recommendations list
- **Action Items**: three priority sections (P1 Critical · P2 Important · P3 Backlog), each as a filterable table — # · Task · File(s) · Effort · Owner. Include a filter pill bar at the top of this tab to filter by priority.

**Styling requirements:**
- Clean, professional sans-serif font (system-ui or Inter)
- Neutral background (#f5f5f5), white cards, subtle box shadows
- Tab bar with active state (border-bottom accent color)
- Stat cards in a flex row with a bold number and label beneath
- Table rows: red-tinted for P1/critical findings, yellow-tinted for P2/warnings, green-tinted for passing checks
- Filter pills: rounded buttons that toggle row visibility by priority on click
- Responsive: readable on a laptop screen at full width

## Saving Reports

After completing the audit, save the HTML file in the `Reports/` folder inside this skill directory. Use the naming convention:

```
Reports/[component-name]-audit-[YYYY-MM-DD].html
```

Example: `Reports/product-docs-audit-2026-06-01.html`

Use the `Write` tool to save the file, then tell the user the full path so they can open it in a browser.

## Examples

**Example 1 — full audit by repo path:**
Input: "Run a content audit on the docs-[product] repo"
Output: HTML report at `Reports/[product]-audit-2026-07-03.html` covering all 7 phases — structure, quality, SEO, gaps, reuse, and AI readability — with color-coded tables and prioritized action items.

**Example 2 — targeted quality check:**
Input: "Audit the [product] docs for thin pages and verbose language"
Output: Runs Phases 3 and 4 only; reports pages under 20 lines and files with the most verbose-phrase hits; saves a scoped HTML report.

**Example 3 — AI readability focus:**
Input: "How well is this doc set optimized for AI retrieval?"
Output: Runs Phase 7 only; scores all AI readability criteria and returns a prioritized list of improvements per the `ai-content-optimization.md` checklist.

## Do NOT

- Audit repositories that are not AsciiDoc-based docs-* repos — this skill's shell commands are calibrated for the Antora `modules/ROOT/pages/` structure.
- Skip fetching the AI optimization framework before Phase 7 — the scoring criteria come from that file. Always try the remote URL first; only use the local copy as a fallback.
- Save the HTML report anywhere other than `Reports/` inside this skill directory.
- Generate a partial report without clearly labeling which phases were run — the reader needs to know what's in scope.
- Invent content gap findings not supported by the actual file list and nav structure — base every gap finding on evidence from the repo.

## Reference

- [audit-checklist.md](Assests/audit-checklist.md) — full audit criteria checklist and prioritization framework
- [ai-content-optimization.md](Assests/ai-content-optimization.md) — best practices for optimizing content for AI retrieval (RAG, MCP, web-scale assistants); read at runtime for Phase 7
- [content-quality-audit.md](Assests/content-quality-audit.md) — comprehensive content quality audit checklist: structure, SEO, style, accessibility, links, and common writing errors
- [content-strategy-audit.md](Assests/content-strategy-audit.md) — content strategy audit process: user journey mapping, gap identification, SME review, and planning
