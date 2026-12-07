---
name: create-comms
author: [your-name]
description: >
  Draft a Slack announcement post for a documentation release.
  Invoke when the user provides release notes or a doc link and asks to write,
  draft, or create a Slack post or comms announcement.
---

# Create Comms Skill

Draft a ready-to-post Slack announcement for a documentation release. The post follows your team's comms format: a short heading, 2–3 sentence intro, 3–4 bullet highlights, and a Learn more section with doc links — all within 75–125 words.

## Usage

```
/create-comms [release notes or technical content] [documentation link(s)]
```

**Parameters:**
- Release notes or technical content to base the post on
- One or more documentation links to include in the Learn more section

**Returns:** A ready-to-post Slack message, formatted and within word count

---

## Step 1: Accept input

Ask the user for:
1. The release notes or technical content to base the post on
2. One or more documentation links for the features covered

If either is missing, prompt: "Please share the release notes or technical content, and the documentation link(s) you'd like me to include."

If the user provides a URL without a page title, use web search to find the page title. If web search returns no clear result, infer a readable title from the URL slug (e.g., `[your-product]-release-notes` → "[Your Product] Release Notes"). Never display a raw URL — always render it as a named hyperlink.

---

## Step 2: Load reference files

Before drafting, read both reference files from the `references/` folder inside this skill's folder:

- `create-comms/references/comms-prompt.md` — formatting rules, structure, and tone guidelines
- `create-comms/references/comms-samples.md` — completed example posts to calibrate style

These files define the exact output format. Follow them precisely.

---

## Step 3: Draft the post

Generate a Slack post following these rules exactly:

**Total length:** 75–125 words (entire post, including heading and Learn more section).

**Structure — exactly three sections:**

1. **Heading** — Short, action-oriented title using `###` and a relevant emoji. The prefix before the colon must reflect the nature of the update, with both words capitalized. Examples: `New Docs:`, `Docs Update:`, `Now Available:`, `GA Release:`. Match the tone and context of the release.

2. **Horizontal rule** — Add `---` immediately after the heading.

3. **Body** — Three sub-parts in this order:
   - **Intro:** 2–3 sentences max. Write in your own words — never copy or lightly paraphrase the user's raw input. Must include the word "documentation" or "docs" and reference the documentation update directly. Vary the opener — do not always start with "We've released new documentation." Add a blank line after the intro before the bullet list.
   - **Key Documentation Highlights:** Exactly 3 or 4 bullets. Each bullet is a single short sentence starting with a bolded action verb. Bold key product names, versions, and the first word of each bullet.
   - **Learn more:** Add a blank line before this section.
     - One link: `:arrow_right: Learn more: [Page Title](url)`
     - Multiple links: `:arrow_right: Learn more:` followed by a bulleted list of named links

---

## Step 4: Self-review before output

Verify every item before delivering the post:

- [ ] Total post is 75–125 words
- [ ] Heading uses `###`, an emoji, and a capitalized two-word prefix before the colon
- [ ] Horizontal rule appears after the heading
- [ ] Intro is written in original language — not copied or paraphrased from the user's input
- [ ] Intro contains "documentation" or "docs"
- [ ] Exactly 3–4 bullets, each starting with a bolded action verb
- [ ] Key product names and versions are bolded throughout
- [ ] Blank line between intro and bullet list
- [ ] Blank line before Learn more section
- [ ] All links rendered as named hyperlinks — no raw URLs

If anything fails, revise before outputting.

---

## Step 5: Deliver the post

Output the final, ready-to-post Slack message. No preamble, no commentary — just the post. It must be immediately copy-pasteable into Slack with no edits needed.

---

## Do NOT

- Copy or lightly paraphrase the user's raw input in the intro — always synthesize and reframe from a documentation perspective
- Display raw URLs — always render documentation links as named hyperlinks using the page title as link text
- Use more than 4 or fewer than 3 bullets in the Key Documentation Highlights section
- Exceed 125 words or fall below 75 words in the total post
- Use lowercase in the heading prefix (e.g., never "New docs:" — always "New Docs:")
- Start every intro with the same phrase — vary the opener based on context
