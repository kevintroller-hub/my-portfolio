# Content Audit Detailed Checklist

Reference material for the content-audit skill. Consult when performing detailed assessments.

## Structure Checklist

- [ ] TOC follows Big Bucket Framework (Overview, Release Notes, Getting Started, Setup, JTBD, Monitoring, Troubleshooting, Reference)
- [ ] Nav depth is max 3 levels (3 clicks to content)
- [ ] No single-child subheadings
- [ ] H-levels are consecutive (no skipping H2 to H4)
- [ ] Every heading has content beneath it
- [ ] Logical grouping — related content is proximal

## Titles & SEO Checklist

- [ ] Page titles include product context in first 55 characters
- [ ] Page titles are unique across the doc set
- [ ] H1 task pages use gerund format ("Configuring X")
- [ ] H2 task headings use imperative format ("Configure X")
- [ ] Every page has a short description paragraph
- [ ] Short descriptions provide value beyond the title
- [ ] TOC titles may be shortened but page titles are complete

## Content Quality Checklist

- [ ] No excessive "you can" / "you want" / "have the option to" / "it is possible to"
- [ ] Active voice preferred over passive voice
- [ ] Admonitions are necessary and don't appear consecutively
- [ ] No unnecessary content documenting obvious UI behavior
- [ ] No inline documentation of third-party procedures (link instead)
- [ ] No redundant descriptions of other products in the same ecosystem (link instead)
- [ ] Bold used only for UI elements and CLI input, not emphasis
- [ ] Contractions used for conversational tone
- [ ] No self-referential language ("this section", "this topic")

## Tables & Lists Checklist

- [ ] Tables have no single-entry columns
- [ ] Column headings use title capitalization
- [ ] Table entries are grammatically parallel
- [ ] Bullet lists limited to 3 nesting levels
- [ ] List items are parallel (all nouns, all verb phrases, etc.)
- [ ] Numbered lists used only when order matters
- [ ] Only user-actions are numbered steps (responses are indented paragraphs)

## Supporting Content Checklist

- [ ] Task pages include examples/code samples where applicable
- [ ] Code samples are verified/tested
- [ ] Long code samples use `[%collapsible]`
- [ ] All images have alt text (non-decorative: descriptive; decorative: empty quotes)
- [ ] Screenshots are future-proof (no dates, versions unless necessary)
- [ ] Overview includes product spotlight video if available

## Links Checklist

- [ ] See Also sections have max 4 links
- [ ] xrefs use empty brackets `[]` for auto-title where possible
- [ ] Anchor links have specifically defined IDs
- [ ] All xrefs resolve (no broken links)
- [ ] External links include the external link icon marker

## Reuse Checklist

- [ ] Common steps/patterns use partials
- [ ] No substantial content duplication across pages
- [ ] Content referenced from multiple nav locations uses xref (not duplication)
- [ ] Shared concepts link to canonical sources

## AI Readability Checklist

- [ ] Structured data (tables, lists) preferred over dense paragraphs
- [ ] Each task page clearly states prerequisites and expected outcomes
- [ ] Code examples present for all CLI and configuration tasks
- [ ] Consistent templates used across similar page types
- [ ] Metadata is explicit (page purpose, audience, difficulty level)

## Prioritization Framework

When generating recommendations, assign priority based on:

| Priority | Criteria | Timeline |
|----------|----------|----------|
| P1 Critical | Missing journey phases, content causing support issues, content > 1000 lines needing split | Immediate |
| P2 Important | SEO gaps, thin content, navigation issues, verbose language cleanup | Next sprint |
| P3 Backlog | Link cleanup, partial creation, AI optimization, style conformance | Ongoing |
