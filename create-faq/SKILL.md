---
name: create-faq
description: 'Create, convert, update, or extract FAQ topics in Asciidoc. Handles standalone pages and embedded sections: draft, convert to compliant Asciidoc, correct, or extract Q&A from other docs.'
---

# Create FAQ

Creates FAQ content — either a **standalone FAQ page** or an **embedded FAQ section** — for a developer/admin audience. Also **converts existing FAQ drafts** (Markdown, plain text, knowledge article exports) to compliant Antora Asciidoc. Output is **Asciidoc only** (Antora-flavored, with `NOTE:`, `IMPORTANT:`, `TIP:`, and `WARNING:` admonitions; xref conventions; and module-relative image paths).

The skill supports two structural shapes:

- **Standalone FAQ page** — the entire page is a Q&A list. Questions are H2 headings; a short intro precedes the first question.
- **Embedded FAQ section** — a `== FAQ` section appended to a larger reference or policy page. Questions are H3 headings under the H2 `== FAQ`.

The skill operates in four modes:
- **Create mode** — generates new FAQ content from source material (PRDs, support tickets, utterances, notes).
- **Convert mode** — takes an existing draft and converts it to compliant Asciidoc, preserving the writer's answers and only fixing structure, phrasing, mechanics, and style.
- **Update mode** — applies writer-supplied corrections to an existing compliant Asciidoc file, keeping everything else untouched.
- **Extract mode** — reads a non-FAQ doc (reference page, concept topic, API doc) and derives a FAQ from it: infers the questions a reader would ask, generates answers drawn strictly from the doc's content, and surfaces the proposed question list for writer approval before generating.

The skill never starts generating until the writer has answered the setup questions.

## When to use

Trigger when the writer says any of:

- "Draft a FAQ page for [product/feature]."
- "Create FAQ content from these support tickets / utterances / notes."
- "Add a FAQ section to this doc."
- "Turn these common questions into a FAQ."
- "Write an FAQ for [connector / policy / service]."
- "Convert this FAQ draft to Asciidoc."
- "Make this FAQ compliant with our standards."
- "Clean up / fix this FAQ."
- "Turn this knowledge article into a doc FAQ."
- "Apply these corrections to the FAQ."
- "Update this FAQ with new information."
- "This answer is outdated — here's what it should say."
- "Here's a bug fix / change request for the FAQ."
- "Extract a FAQ from this doc."
- "Turn this reference page into a FAQ."
- "What questions does this doc answer? Make a FAQ from it."
- "Generate a FAQ based on this page."
- "Derive questions from this content."

Do NOT trigger for:
- General concept or task topics — use `dev-doc-create` or `help-topic-create`.
- Troubleshooting guides — those are task-type with numbered resolution steps, not Q&A format.

## Workflow

### Phase 1 — Setup questions (do NOT start generating)

Answer all questions before producing any output. Use `AskUserQuestion` for enumerated choices.

**Question 1 — Source material.**

If the writer already pasted content or pointed at a file, skip this. Otherwise ask:
`AskUserQuestion`: "Where's the source material?"

- **Paste questions/answers** — paste Q&A pairs, support tickets, utterances, or notes directly in chat.
- **File name or path** — a file on disk; I'll read it.
- **Google Doc link** — share the URL; I'll fetch via Google MCP.
- **Slack thread link** — share the URL; I'll fetch via Slack MCP.
- **No formal source — let me describe the product** — the writer dictates the product context and common questions in chat.

**Question 2 — FAQ shape.**

`AskUserQuestion`: "Standalone page or embedded section?"

- **Standalone FAQ page** *(Recommended for products with 8+ questions)* — a dedicated `.adoc` file whose entire content is the FAQ. H2 headings for questions; short intro para before the first question. Title pattern: "FAQ: [Product Name]" or "[Product Name] FAQ".
- **Embedded FAQ section** — a `== FAQ` block appended to an existing page. H3 headings for questions. Use when the FAQ is 3–7 questions and belongs conceptually alongside other reference content on the same page.

**Question 3 — Category grouping.**

`AskUserQuestion`: "Should questions be grouped by category?"

- **No grouping — flat list** *(Recommended for ≤10 questions)* — all questions at the same heading level, ordered from most common to most specific.
- **Group by category** — H2 category headings (standalone) or H3 category headings + H4 question headings (embedded). Use when the question set spans clearly distinct topics (e.g., Access, Limits, Billing) as seen in the Access Management FAQ.

**Question 4 — Audience.**

`AskUserQuestion`: "Who's the primary reader?"

- **Developer / integration builder** *(default)* — assumes platform and product familiarity. Technical precision over hand-holding. Voice: direct, second-person ("you"), active.
- **Admin / organization owner** — assumes account management knowledge. Focuses on provisioning, limits, access. Voice: conversational but professional.

**Question 5 — Mode (only ask if not already obvious from the request).**

`AskUserQuestion`: "Create from scratch or convert an existing draft?"

- **Create** — generate new FAQ content from the source material. Answers will be drafted from the source; thin coverage is flagged as gaps.
- **Convert** *(Recommended when writer has an existing draft)* — take the existing draft as-is and convert it to compliant Asciidoc. Preserves the writer's answers; only fixes structure, question phrasing, admonition misuse, product names, and Asciidoc mechanics. Does not rewrite or expand answers.
- **Update** *(Recommended when writer has corrections for an existing Asciidoc file)* — apply specific content corrections to a file that is already in Asciidoc. Touches only the entries the writer identifies; leaves everything else unchanged.
- **Extract** *(Recommended when writer has a reference, concept, or API doc that isn't organized as Q&A)* — read the source doc, infer the questions a reader would ask, generate answers drawn strictly from the doc's content, and surface the proposed question list for writer approval before generating. Does not fabricate answers — if the doc doesn't cover something, it's flagged as a gap.

If the source material is clearly an existing FAQ draft (has questions + answers already written), default to Convert and confirm rather than asking.
If the writer provides an existing `.adoc` file plus correction notes, default to Update and confirm.
If the source material is a reference, concept, or API doc with no Q&A structure, default to Extract and confirm.

**Question 6 — Review workflow.**

`AskUserQuestion`: "How would you like to review style-guide suggestions before they're applied?"

- **Chat-first review** *(Recommended if you're not in VS Code or JetBrains)* — Phase 5 shows a before/after table of all suggested changes in chat. You confirm or reject each one, then the skill applies only the approved changes and writes the file.
- **Suggestions file** — Phase 5 writes the changed version to `[filename]-suggested.adoc` alongside the original. Diff the two files using any tool you prefer, then replace or discard.

**STOP.** Don't generate until all questions are answered.

### Phase 2 — Load references

Read the following before generating. These are the authoritative style sources for this skill.

**Always load:**

- [references/asciidoc-conventions.md](references/asciidoc-conventions.md) — Antora Asciidoc rules: heading levels, admonition syntax, xref patterns, attribute usage, table syntax, code block delimiters with callouts.
- [references/writing-guidelines.md](references/writing-guidelines.md) — voice, person, active voice, modal verbs, sentence construction.
- [references/faq-patterns.md](references/faq-patterns.md) — question phrasing rules, answer length targets, See Also conventions, inline formatting patterns.
- [references/product-names.md](references/product-names.md) — product names, trademark forms, and capitalization conventions.

**Load when source includes code or configuration:**

- [references/code-formatting.md](references/code-formatting.md) — source block language IDs, callout conventions, XML/JSON/YAML formatting rules.

**Style-guide pass — delegated.** Word- and sentence-level style checks (voice, modal verbs, wordiness, inclusive language, capitalization, UI element naming, third-party names) are owned by the **style-guide-check** skill and run on the finished draft in Phase 5. Don't load `sg-*` digests here.

### Phase 3 — Question set curation (run before generating, always)

Before drafting, curate the raw source material into a clean question set. This step is not optional — the raw source (support tickets, utterances) is almost never directly usable.

1. **Deduplicate.** Merge questions that ask the same thing differently. Keep the phrasing that matches the patterns in `faq-patterns.md`.
2. **Prioritize.** Order questions from highest user impact / most frequently asked to most specific. Within a category, use the same order.
3. **Normalize phrasing.** Apply the question-phrasing rules from `faq-patterns.md` to every question:
   - Full interrogative sentence ending with `?`
   - Start with "What," "Where," "How," "Why," "Can I," "Does," "Is," or "When" — never verb-first imperatives ("Configure X" is a task heading, not a FAQ question)
   - Include the product name in the question when it's a standalone page and the question would be ambiguous in isolation
   - Avoid yes/no questions that have one-word answers — expand to "Does X support Y, and if so, how?"
4. **Flag thin answers.** If the source doesn't contain enough detail to write a complete answer, mark the question for the Phase 6 gap report rather than fabricating content.
5. **Surface the curated list to the writer** before generating the full doc: show the ordered list of normalized questions and ask for confirmation or edits. Wait for a go-ahead. **Exception — Convert mode:** skip this step. The writer already knows the questions; surfacing them for approval adds unnecessary friction. Proceed directly to Phase 4.

### Phase 4 — Generate

#### Update mode (Q5 = Update)

Update mode applies writer-supplied corrections to a specific entry or entries in an existing Asciidoc file. Everything not touched by a correction stays exactly as-is — no opportunistic reformatting, no reordering, no structural changes.

1. **Identify the target entries.** Match each correction to the question heading(s) it affects. If the correction touches an entry that doesn't yet exist, treat it as a new entry to add (see step 6).

2. **Apply content corrections faithfully.** Use the writer's proposed language as the authoritative substance. Edit for house style per `writing-guidelines.md` (remove "please," fix passive voice where the subject is clear, sentence case headings, etc.) but do not change meaning, omit facts, or reorder points.

3. **Split merged entries if the correction warrants it.** If the writer's correction reveals that a single Q&A entry conflates two distinct scenarios, split it into two separate H2 entries with distinct question headings. Preserve all content from the original entry that still applies.

4. **Rewrite the question heading if the correction changes scope.** If the correction changes what the question covers (e.g., the old heading was "Can I delete logs?" but the corrected answer now covers a platform-executed deletion process), update the heading to match the new scope.

5. **Add required admonitions.** If the correction includes a warning (e.g., deletion is irreversible, the deleted range may exceed what was requested), add an `IMPORTANT:` or `WARNING:` admonition after the relevant prose. The prose answer must still stand on its own — the admonition supplements it.

6. **Add new entries.** If the correction introduces entirely new Q&A content, add it as a new `==` heading at the most logical position in the file (near related entries). Do not append blindly at the end.

7. **Update See Also if needed.** If the correction references new docs pages not already in See Also, add them.

8. **Do not touch unaffected entries.** No reformatting, no reordering, no phrasing changes to entries the writer didn't flag.

After updating, run Phase 5 validation only on the changed entries.

#### Extract mode (Q5 = Extract)

Extract mode reads a non-FAQ doc and derives a FAQ from it. Answers are drawn strictly from the source doc — never fabricated.

1. **Read the source doc(s) in full.** If the writer provided a file path, read it. If they provided a URL, fetch it. Don't skim — the full content is needed to surface both obvious and less-obvious questions.

   If the writer provides two or more source docs, read all of them before proceeding. Treat the combined content as a single source pool for question extraction — but track which doc each answer comes from, because the same topic covered in two docs requires a deduplication and conflict check before generating.

   **Multi-source deduplication (run before Phase 3 curation when more than one source is provided):**
   - For each topic covered in more than one source doc, compare the treatments: do they say the same thing, do they add complementary detail, or do they contradict each other?
   - *Same content* — merge into one FAQ entry, drawing on the most complete version. Note the merge in the Phase 6 summary.
   - *Complementary detail* — combine into one enriched entry, attributing no specific source (the FAQ is the single source of truth going forward). Note what was combined.
   - *Conflict* — do not silently pick one. Surface the conflict explicitly: generate the entry using the more authoritative or recent source, add a `NOTE:` flagging the discrepancy, and report the conflict in the Phase 6 summary with both treatments quoted so the writer can resolve it with an SME.
   - *Different behaviors for the same trigger* — do not merge. Keep as separate entries with clearly distinct question headings (e.g., "What happens to *log data* when I change my subscription?" vs. "What happens to *metrics data* when I downgrade?"). Flag this in the Phase 6 summary as a deliberate split.

2. **Identify the reader's likely questions.** Ask: what would someone reading this doc for the first time want to know? Apply these lenses:
   - **Capability questions** — "Can I do X?" or "Does this support Y?" — where the doc describes a feature or limit.
   - **How-it-works questions** — "How does X work?" — where the doc explains a mechanism, process, or architecture.
   - **Limits and constraints** — "What are the limits for X?" — where the doc states quotas, caps, or thresholds.
   - **Prerequisite and access questions** — "What do I need to use X?" — where the doc states subscription requirements or setup steps.
   - **Error and edge-case questions** — "What happens if X?" — where the doc describes failure modes, fallbacks, or exceptional behavior.
   - **Comparison questions** — "What's the difference between X and Y?" — where the doc contrasts two options or behaviors.
   - Don't invent questions for information the doc doesn't contain. If a likely question has no answer in the doc, add it to the Phase 3 gap list.

3. **Draft answers from the doc only.** For each question, pull the relevant sentences, numbers, and examples directly from the source. Paraphrase for FAQ answer format (2–6 sentences, active voice, second person) but don't add detail that isn't in the doc.

4. **Apply Phase 3 curation rules.** Deduplicate, prioritize, normalize question phrasing, and surface the proposed question list to the writer for approval before generating the full draft.

5. **Flag content in the source doc that is NOT captured in the FAQ.** After generating, note any substantial sections of the source doc that weren't turned into FAQ entries and explain why (e.g., "The performance tuning section wasn't included — it contains procedural steps better suited to a task topic than a FAQ answer"). This helps the writer decide whether to expand the FAQ or leave that content where it is.

After extracting, continue with Phase 5 validation exactly as in Create mode.

#### Convert mode (Q5 = Convert)

Convert mode preserves the writer's answers. Do not rewrite, expand, or summarize answer content. Fix only:

1. **Strip non-doc metadata.** Remove KB article wrappers (publish dates, "Description / Resolution" field labels, article numbers, feedback prompts, trailing disclaimers like "subject to change"). These belong in the source system, not in published docs.

2. **Apply the chosen shape.** Emit the Asciidoc structure for the chosen shape (standalone page or embedded section) with the correct heading levels. Don't invent structure the writer didn't choose.

3. **Normalize question headings.** Apply phrasing rules from `faq-patterns.md` — full interrogative sentence, correct capitalization (sentence case), ends with `?`. Fix passive or awkward constructions (e.g. "Is it possible to delete logs for specific applications and dates by a customer?" → "Can I delete logs for specific applications and dates?") while preserving the meaning.

4. **Fix voice and tone in answers.** Per `writing-guidelines.md`: remove "Please" from all instructions; replace "we will be unable to" with "we can't"; replace passive constructions where the subject is clear; remove editorializing ("Unfortunately,", "conveniently"). Don't change the substance.

5. **Fix product names.** Apply `product-names.md` corrections throughout to ensure correct capitalization and spelling.

6. **Convert bare URLs to descriptive links.** Replace every bare URL with `link:URL[Descriptive text]` or `xref:` if the target is a page within your docs site. Use the page title or a short description as the link text.

7. **Fix list and admonition formatting.** Convert Markdown bullets (`-`, `*`) to Asciidoc (`*`). Convert inline "Note:" or "Note," paragraphs to proper `NOTE:` admonitions. Ensure admonitions supplement prose, not replace it — if a NOTE is the entire answer, add a plain-prose sentence before it.

8. **Convert code to source blocks.** Any property key, code snippet, or command in the draft gets a proper `[source,...]` block with a language ID.

9. **Deduplicate.** If the draft contains the same question twice (common in KB article exports), merge them — keep the more complete answer.

10. **Reorder if clearly wrong.** Only reorder questions if the draft has an obvious grouping problem (e.g., a deletion question buried between two subscription questions). Otherwise keep the writer's ordering. If using category grouping (Q3), sort questions into the agreed categories.

After converting, run Phase 5 validation on the output exactly as in create mode.

#### Standalone FAQ page

**Flat (no category grouping):**

```asciidoc
= FAQ: [Product Name]
:page-aliases: [optional]
:page-tags: [comma-separated tags]

[brief intro — 1–2 sentences max. State what this page answers and optionally link to the full doc index.]

[[anchor-slug]]
== [Question as full sentence?]

[Answer. 2–6 sentences for simple factual answers; up to 3 short paragraphs for answers that require explanation. Use lists when an answer has 3+ parallel items. Use a NOTE or IMPORTANT admonition when there's a critical caveat the reader must not miss. Use code blocks for any configuration examples.]

[[next-anchor-slug]]
== [Next question?]

...

== See Also

* xref:related-topic.adoc[Descriptive link text]
* xref:another-topic.adoc[Descriptive link text]
```

**Grouped by category:**

```asciidoc
= FAQ: [Product Name]
:page-aliases: [optional]
:page-tags: [comma-separated tags]

[brief intro — 1–2 sentences max.]

== [Category Name]

[1–2 sentence intro describing what the questions in this category cover.]

* <<anchor-slug-1,Question one?>>
* <<anchor-slug-2,Question two?>>

[[anchor-slug-1]]
=== [Question one?]

[Answer.]

[[anchor-slug-2]]
=== [Question two?]

[Answer.]

== [Next Category]

[1–2 sentence category intro.]

* <<anchor-slug-3,Question three?>>

[[anchor-slug-3]]
=== [Question three?]

[Answer.]

== See Also

* xref:related-topic.adoc[Descriptive link text]
* xref:another-topic.adoc[Descriptive link text]
```

**Heading level rules for standalone pages:**
- Page title: `=` (H1)
- Each question (flat): `==` (H2) — never nest questions under H2 categories unless Q3 = "Group by category"
- If grouped: category headings `==` (H2), questions `===` (H3)

**Anchor and section TOC rules (apply to all standalone pages):**
- Every question heading must be preceded by a `[[anchor-slug]]` on the line immediately above it. Use lowercase kebab-case derived from the question (e.g., `[[log-line-length]]` for "What is the maximum length for a single log line?").
- For grouped pages, include a bullet list of `<<anchor-slug,Question text?>>` links immediately after the category intro sentence, before the first question in that category. This gives readers a scannable TOC within each section.
- For flat pages, anchors are still required on every question — they enable direct linking and cross-referencing from other topics.

**Intro text rules:**
- 1–2 sentences only. Don't restate the page title.
- Link to the product's main doc index when the product has one: `For the full documentation, see xref:index.adoc[Product Name].`
- Don't use a blockquote or admonition for the intro — plain paragraph.

**Category intro rules (grouped pages only):**
- Include 1–2 sentences under each `==` category heading before the section TOC bullet list.
- State what the questions in that category cover — don't just restate the category name.
- Example: "These questions cover what the logging feature does and which subscriptions include it." ✅ "Overview." ❌

#### Embedded FAQ section

```asciidoc
== FAQ

=== [Question as full sentence?]

[Answer.]

=== [Next question?]

[Answer.]
```

**Heading level rules for embedded sections:**
- Section heading: `==` (H2), matching the page's other H2 sections
- Each question: `===` (H3)
- If grouped within the embedded section: category `===` (H3), questions `====` (H4) — use sparingly; prefer flat list for embedded sections

#### Answer formatting rules

Apply these consistently regardless of shape:

- **Length**: 2–6 sentences for factual answers. Up to 3 short paragraphs when context is genuinely needed. Single-sentence answers are acceptable for yes/no questions that were expanded per Phase 3 (the expansion is the second sentence). Never pad.
- **Lists**: Use an unordered list (`*`) when an answer has 3+ parallel items. Use an ordered list only for sequential steps — but if an answer needs numbered steps, reconsider whether it should be a FAQ entry at all (it may belong in a task topic).
- **Tables**: Use when comparing regional availability, version support matrices, or TPS limits across plans. Match the table patterns in `asciidoc-conventions.md`.
- **Code blocks**: Use `[source,xml]`, `[source,json]`, `[source,yaml]`, or `[source,text]` blocks for any configuration snippet. Don't inline multi-line config in prose.
- **Admonitions**:
  - `NOTE:` — important contextual information the reader should know but won't cause harm if missed.
  - `IMPORTANT:` — something that will break the integration or produce unexpected behavior if missed.
  - `WARNING:` — irreversible or destructive consequences (data loss, account lockout, billing impact).
  - `TIP:` — a shortcut or optimization worth knowing. Use sparingly — one TIP per page max.
  - Don't use admonitions as answer substitutes. The answer stands on its own; the admonition supplements it.
- **Cross-references**: Use `xref:` for links to other pages within the docs site. Use full URLs for external links. Never use bare URLs as prose — wrap in a descriptive link: `link:https://example.com[Descriptive text]`.
- **Product names**: Check every occurrence against `product-names.md` to ensure names follow your team's capitalization conventions.

#### Stylistic best-practice notes

These resolve common inconsistencies found across FAQ pages:

| Pattern observed | Recommended practice | Reason |
|---|---|---|
| Some pages use `NOTE:` admonitions as the full answer | Don't — write the answer as prose, then add `NOTE:` for caveats | Admonitions are supplements, not containers |
| Some pages have no intro at all | Always include 1–2 sentence intro on standalone pages | Helps readers orient, especially via search landing |
| Some questions start with verb ("Configure X...") | Use interrogative form only ("How do I configure X?") | Consistent with standard FAQ conventions |
| Answer length varies widely (1 sentence to 5 paragraphs) | Target 2–6 sentences; use lists to compress long prose | Consistency aids scannability |
| "See Also" sometimes inline, sometimes at page end | Standalone pages: single `== See Also` at the end. Embedded sections: no See Also (the parent page handles that) | Prevents duplicate navigation |
| Some pages group by category with H2, others are flat H2 questions | Decide at Q3 and apply consistently — never mix flat and grouped on the same page | Mixed heading depth breaks navigation and TOC |

### Phase 5 — Self-validate and apply

Validate the generated draft and **apply corrections in place**. The file that lands is clean, finished content — no `// VALIDATION:` comments, no accept/reject homework for the writer.

**Style-guide pass — delegate to style-guide-check (three passes).** Run the **style-guide-check** skill on the generated draft. Pass a content-conventions note to each pass: e.g., "Product names are intentional per product-names.md; xref: links are placeholders pending actual doc paths; admonition usage follows Antora conventions."

Run all three passes and collect the full findings list before applying anything. Then apply based on the Q6 answer:

- **Pass 1 — Base pass (sg-* digests + writing-guidelines + formatting):** the default style-guide-check run.
- **Pass 2 — Voice and tone:** opt in to `voice-and-tone-guidelines.md`.
- **Pass 3 — AI content optimization:** opt in to `ai-content-optimization.md`, focusing especially on firm findings (table facts restated in prose, orphaned demonstratives).

**If Q6 = Chat-first review:**

Present a consolidated before/after table in chat covering all three passes — one row per finding, with columns: `#`, `Before`, `After`, `Rule`, `Confidence`. Mark `firm` findings clearly. Wait for the writer to confirm or reject each item (they can say "apply all firm", "reject #3 and #7", etc.). Apply only the approved findings, then write the file. Report the tally (approved / rejected / advisory not applied) in the Phase 6 summary.

**If Q6 = Suggestions file:**

Apply all `firm` findings plus any `advisory` findings that are clearly better. Write the result to `[filename]-suggested.adoc` alongside the original. Tell the writer the two paths to diff. Report a combined tally in the Phase 6 summary.

In both cases, discard the raw findings lists after processing — never paste them into the draft or the suggestions file.

**Checks this skill owns — fix in place:**

- **Question phrasing** — every H2/H3 question heading must be a full interrogative sentence ending with `?`. No verb-first phrases.
- **Answer length** — flag answers shorter than 1 sentence or longer than 3 paragraphs (excluding code blocks and tables). Trim or expand with a note in the Phase 6 summary.
- **Admonition misuse** — admonitions must supplement a prose answer, not replace it. If an answer is only an admonition, add a prose sentence before it.
- **Product names** — check every product name against `product-names.md`.
- **Asciidoc mechanics** — heading level consistency, no skipped heading levels, source block language IDs present, xref syntax correct.
- **See Also placement** — standalone pages: one `== See Also` at the end. Embedded sections: no See Also block.

### Phase 6 — Output and next steps

1. Write the file when a path is in scope:
   - If the writer specified a path, write there.
   - Otherwise suggest a filename: `[product-slug]-faq.adoc` for standalone pages (e.g., `product-name-faq.adoc`), or tell the writer the section block to paste into their existing file for embedded sections.
   - For pasted-only sessions or no path provided, emit the content in a code block in chat.

2. Report in chat after the draft:
   - **Information gaps** — questions flagged in Phase 3 as having thin answers, with the specific information needed (e.g., "Q: Does X support Y? — needs confirmation of supported versions from PM").
   - **Style pass applied** — brief tally of changes (e.g., "4 product-name corrections, 2 question-phrasing rewrites, 1 answer expanded").
   - **Judgment calls** — ordering choices, category groupings used, any questions moved to a "suggested additions" list rather than included.
   - **TOC / nav nudge** — *"This skill doesn't modify the Antora nav or site.yml. Register this page in the appropriate `nav.adoc` or `antora.yml` before publishing. The file alone won't appear in the docs navigation until it's wired in."*
   - **Suggested next step** — *"Have a subject-matter expert review the answers for technical accuracy before publishing. FAQ pages draw from support patterns; the answers should be confirmed against product behavior."*

## Examples

### Create a FAQ from source material

> "Draft a FAQ page for [Product]. Here's the product brief."

The skill asks setup questions (shape, grouping, audience), curates questions from the brief, shows you the normalized list for approval, then generates a compliant standalone `.adoc` file.

---

> "Write a FAQ section to add to the spike-control policy page. These are the common questions we get in support."

The skill generates an embedded `== FAQ` section with H3 question headings, ready to paste into the existing page.

---

### Convert an existing draft

> "Convert this knowledge article to Asciidoc: /Users/me/Downloads/Product-Log-FAQ.md"

The skill reads the file, strips KB metadata (publish dates, article numbers, feedback prompts), normalizes question headings to interrogative form, converts bare URLs to `xref:` or `link:` syntax, fixes product names, and outputs a clean `.adoc` file. Your answers are preserved as-is.

---

> "Make this FAQ compliant. Here's the draft." _(paste Markdown or plain text)_

Same as above, from pasted content rather than a file.

---

### Apply corrections to an existing Asciidoc file

> "Update product-log-faq.adoc with this change request." _(paste correction notes or a bug report)_

The skill identifies which entry the correction targets, applies the changes (splitting entries if needed, adding admonitions for warnings), and leaves everything else untouched.

---

> "This answer is outdated — here's what it should say now." _(point at a file + paste new content)_

Same as above. The skill rewrites only the identified entry and flags any downstream xrefs that may also need updating.

## Guardrails

- **Always ask setup questions before generating.** Even when the writer's request implies answers — confirm explicitly.
- **Never fabricate answers.** If the source doesn't contain enough detail, mark the question as a gap in Phase 3 and report it in Phase 6. A visible gap is better than a confident guess.
- **Never use admonitions as the entire answer.** Every FAQ entry must have at least one prose sentence.
- **Interrogative questions only.** Verb-first headings ("Configure X", "Set up Y") are task headings, not FAQ questions. Rewrite them.
- **Don't mix heading depths.** If a page starts with flat H2 questions, every question is H2. If the page is grouped, every question is H3 under an H2 category. Never mix on the same page.
- **Don't create task content disguised as FAQ answers.** If an answer requires 4+ ordered steps, the question probably belongs in a task topic, not the FAQ. Recommend this to the writer rather than writing multi-step procedures in answer blocks.
- **Convert mode preserves answers.** In convert mode, do not rewrite, expand, or summarize the writer's answers — only fix structure, phrasing, mechanics, style, and formatting. If an answer seems factually wrong, flag it in the Phase 6 gap report rather than changing it.
- **Asciidoc only.** No Markdown, no DITA. This skill outputs Antora Asciidoc for use on Antora-based doc sites.
- **Apply validation fixes per Q6.** Chat-first: show findings, wait for approval, apply only confirmed items. Suggestions file: write `[filename]-suggested.adoc`, leave the original untouched. Never paste raw findings lists into the draft or suggestions file.
- **Don't modify nav files.** TOC/nav registration is the writer's responsibility.

## References

- [references/asciidoc-conventions.md](references/asciidoc-conventions.md) — Antora Asciidoc syntax rules.
- [references/writing-guidelines.md](references/writing-guidelines.md) — voice, person, active voice, sentence construction.
- [references/faq-patterns.md](references/faq-patterns.md) — question phrasing, answer length, See Also, admonition use in FAQs.
- [references/product-names.md](references/product-names.md) — product names and capitalization conventions.
- [references/code-formatting.md](references/code-formatting.md) — source block language IDs, callout conventions (loaded when source includes code).

The word- and sentence-level style-guide (`sg-*`) digests aren't listed here — the **style-guide-check** skill owns them and runs that pass on the finished draft (Phase 5).

## Common FAQ structural patterns

These structural patterns appear across well-formed FAQ pages and are summarized here for reference when generating:

**Standalone pages:**
- H1 title in "FAQ: [Product]" or "[Product] FAQ" form
- Short intro (1–2 sentences, sometimes just a link to the full doc index)
- H2 questions, flat or loosely categorical
- Answers range from 1 sentence (capability confirmations) to multi-paragraph with tables or code blocks for technical detail
- `== See Also` at the end with 4–12 cross-references

**Categorized standalone:**
- H1 title
- H2 categories (e.g., Access and Administration, Limits, Accounts)
- H3 questions under each category
- NOTE: admonitions used within answers for caveats
- `== See Also` at the end

**Embedded sections:**
- `== FAQ` as the last H2 section on the page
- H3 questions
- Concise prose answers (2–4 sentences)
- No `See Also` in embedded sections (the parent page handles navigation)
