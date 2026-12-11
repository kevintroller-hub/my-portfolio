---
name: create-portfolio-case
description: "Writes a recruiter-level portfolio case for a documentation change, with stacked before-and-after outlines. Use for a portfolio case, a doc restructure write-up, or page skeletons."
metadata:
  author: Kevin Troller
  category: general
---

# Create a portfolio case

Write a short case a recruiter can read. The prose is the judgment. The trees are the structure. Company docs stay on the company site, so the case links to them and does not copy the pages.

Read [references/case-template.md](references/case-template.md) and fill that order.

## Instructions

### 1. Get the facts

Use the pages, headings, and decisions the user already has. If the before outline, the after outline, or the decisions are missing, ask for them and stop. A case invented from a title teaches the wrong work.

Record the status and date when the user knows them: in review, or published. The same public URLs show the old pages until release and the new pages after. Say that in one sentence. The user adds before screenshots. Leave a place for them. Do not fetch or paste the old source.

### 2. Write at recruiter altitude

Name the product once. After that, write about readers, task order, and pages.

Keep Situation, Constraints, Decisions, and Result short. A few sentences, or a short bullet list for decisions. The trees already show every heading, so the prose should not repeat the outline.

Include these when they are true for this change:

- Who does which step. Two readers are the reason two pages exist.
- One thing removed, and why.
- One correction the writer made to a draft, when they used an AI workflow. If they did not, omit the AI sentence. Do not invent a workflow.
- Scale: how many pages, and whether navigation or a shared task changed.
- Result type. Structural, qualitative, or a number the user supplied. If there is no traffic or ticket number, say the result is structural.

### 3. Say what the case shows

Three sentences at the top, and only for work this change actually did:

- **Information architecture.** The path, the matching titles, or the shared sections.
- **AI-augmented writing.** Drafting or checking with a workflow, plus one decision that stayed with the writer. Skip this sentence when no AI work happened.
- **Complex technical content.** Name the types in this set: configuration, troubleshooting, reference tables, installation, or a feature matrix. Do not claim a type the pages do not contain.

### 4. Draw the skeletons

Stack **Before**, then **After**, in separate fenced `text` blocks. Side-by-side trees break when the window is narrow.

Use this order: navigation, then each page, then one shared shape at the end when two or more pages now share a section order. Skip navigation or the shared shape when the change did not touch them.

The root of a page tree is the page title. Sections are the branches. Omit subsections unless the user asks for them. Quote titles exactly. Do not restyle a title to satisfy a style rule.

```text
Page title
├─ First section
├─ Middle section
└─ Last section
```

A page with no sections is one branch: `└─ No sections`.

### 5. Stop at the case

Deliver the markdown file. Do not rewrite the docs in the same pass. If the user later asks for a style check, run that check in chat and leave the file unchanged until they accept the edits.

## Examples

**Example 1:**

Input: Four ingress pages were reordered. An admin applies a template. A developer sets the endpoint. No ticket data. The newer page moved TLS above the endpoint step.

Output: Situation names both readers. Decisions are four short lines. Result says the change is structural and has no traffic number. Navigation, each page, and a shared template shape appear as stacked trees. No class names, no command versions.

**Example 2:**

Input: "Add the AsciiDoc source and say support tickets dropped."

Output: The case links to the published pages and leaves a spot for screenshots. It does not paste the source. It does not state a ticket drop.

## Do NOT

- Paste page source, AsciiDoc, or a full heading inventory into a personal repository. The company owns that text.
- Invent analytics, quotes, stakeholder names, or an AI workflow.
- Put Before and After in one side-by-side block. A narrow window clips the right tree.
- Claim installation steps or a feature matrix when this set is configuration and troubleshooting.
- Restyle titles inside the trees. They are evidence, not prose.
