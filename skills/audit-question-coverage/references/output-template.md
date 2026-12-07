# Output format — MANDATORY

**One markdown file: `<Scope>-Question-Coverage-Audit-<YYYY-MM-DD>.md`.** Written outside the docs repo unless the user says otherwise, so it never lands in a PR.

**The skeleton in this file is exact.** Same four sections, same order, same headings, same table columns, every run. Do not add sections, do not reorder, do not rename. A reader who has seen one of these reports must be able to navigate the next one without reading it first.

On a re-run, write a **new dated file** and keep the previous one — never overwrite. See `SKILL.md` → Output.

## Contents

Read *The skeleton* before writing, and *Closing checklist* before returning. The rest answers specific questions as they come up.

| Section | What it covers |
| --- | --- |
| [Deliberately excluded](#deliberately-excluded) | Content removed on purpose — do not reintroduce it |
| [Formatting conventions](#formatting-conventions) | The three rules that make every section look alike |
| [Tagging rules](#tagging-rules) | `[V]` versus `[D]`, and which coverage values get listed |
| [The skeleton](#the-skeleton) | **The copyable outline** — four sections, in order, with every table |
| [Section rules](#section-rules) | Per-section constraints and the reasoning behind them |
| [No callouts after the tables](#no-callouts-after-the-tables) | Why groups end at their tables, and where that material goes |
| [Work tracker item template](#work-tracker-item-template) | Filing gaps backed by a real case number |
| [Closing checklist](#closing-checklist) | Run before returning the report |

## Deliberately excluded

Do not reintroduce these. They were removed because they padded the file without changing what anyone does next:

- Zero-hit source lists, "not available" inventories, and calibration essays. *Sources searched* states what was searched and what it produced — nothing more.
- Program-context narrative: whether the topic is under-represented internally, what related work already shipped, what a content plan settles.
- Priority rankings and open-items lists. *Actions* is the only recommendation output.
- Long analytical prose anywhere, and callouts of any kind after the question tables. The tables carry the data and *Actions* carries the instruction.

Findings that belong in a conversation with the user, or in a work item, do not belong in this file.

---

## Formatting conventions

Every section looks the same, so a reader learns the shape once. Three rules cover the whole report.

**1. One or two sentences of purpose under every heading — never more.** Section or subsection, no exceptions, and never open with a bare table. This is a hard cap, including the intro under the title: a writer skims these to find where to work, so a third sentence costs more than it explains. If a definition won't fit, put it in a table row instead of another paragraph.

**2. Two labels carry all analysis, everywhere they appear:**

```
**What we found.** <the observation, and the evidence for it>
**What to do.** <the instruction that follows from it>
```

Use them in agent-consumption findings, in every *Actions* subsection, and anywhere else the report explains something and then recommends something. Do not invent variants — no "Analysis", "Recommendation", "Possible solution", "Impact". Same two labels, same order, every time.

**3. Tables carry data; prose carries only what a table cannot.** If content has repeating fields — pages, terms, sources, actions with reasons — it is a table. Keep cells to one clause where possible. A table with a `What we found` and a `What to do` column is the compact form of rule 2, and is preferred once there are more than three items.

**Plain language throughout.** Short sentences. Name things concretely: "nine of 11 pages carry no on-premises term", not "keyword coverage is suboptimal". Skip hedging, and skip adjectives that do not change what someone does.

## Tagging rules

Every question carries exactly one tag, inline, at the start of the Question cell:

- **`[V]`** — verbatim. Quoted exactly as written, including typos, bad grammar, and wrong terminology. Never clean it up.
- **`[D]`** — derived. Synthesized from a cluster of verbatim sources.

Coverage is exactly one of: **Covered** / **Partial** / **Missing**.

**Only Partial and Missing questions are listed.** Assess all three, then leave the Covered ones out and state their number in the section intro instead. A row confirming the page already works is not work, and the bank exists to be worked through — so every row a writer reads should be something to fix.

Never present `[D]` as `[V]`. The mismatch between user wording and docs wording is the primary finding, so altering wording destroys the data.

---

## The skeleton

````markdown
# <Scope>: Question Coverage Audit

<Intro, always present. One or two sentences: what the audit collects and from
whom, and what it does NOT cover (prose quality, structure, readability — that is
`create-content-audit`). Name the scope in plain words, not as a file list.>

**Compiled:** <date>
**Scope:** <the pages, product area, or term in scope>

## Changes since <YYYY-MM-DD>
<Re-runs only. Omit entirely on a first run.>

**Closed:** <gaps now covered, and what fixed them>
**Still open:** <present in both runs; flag anything open across 3+ runs>
**New:** <first appearance>
**Reversed:** <previously covered but regressed, or a recommendation the evidence now contradicts>

## 1. Audit results

<Intro, one or two sentences: everything the audit found about the doc set as a
whole, in five measures, and that per-page detail lives in the next section.>

### 1.1 Terminology

<Intro, one or two sentences: name the approved term and whether it also carries
the demand, then say where the gap actually is — usually `:keywords:` rather than
prose. Cite the style authority that approved the term.>

| Surface | Use | Never write |
| --- | --- | --- |
| Titles, headings, prose | <approved term and the other visible-text rules> | <banned spellings and bare ambiguous words> |
| `:keywords:` and redirects | `<paste-ready keyword string of the informal terms users type>` | — |

<One or two sentences of evidence for the keyword string: the occurrence counts
for the top informal spellings against the approved term, and which candidate
terms carry too little demand to index. This is the only place counts appear.>

**Terms that mislead unless qualified.** <One line: every row is a word a reader
will take the wrong way if it stands alone.>

| Term | What to do |
| --- | --- |
| `<term>` | <the instruction, and the collision or trap that makes it necessary> |

### 1.2 Vocabulary gaps

<One sentence: terms users or support engineers use regularly that appear zero
times across the pages in scope.>

`<term>` · `<term>` · `<term>`

<One sentence naming which of these is the largest gap and why.>

### 1.3 Metadata gaps

<One sentence: the state of `:keywords:` across the set as a whole.>

<Set-wide patterns only — never a per-page table. Per-page values and fixes live
in the page groups in the next section and must not be repeated here. Report the
aggregate facts a reader cannot see from a dozen separate tables:>

1. **<How many pages lack the scope's core term, and the exceptions.>**
2. **<Pages with no attributes block at all.>**
3. **<Pages sharing an identical keyword string, and what that mis-indexes.>**
4. **<Terms absent from every page in the set.>**

### 1.4 Question patterns

<One or two sentences: the recurring shapes behind every question in the report,
and that headings should be written to match them because a heading is the chunk
boundary an agent retrieves on.>

| Question shape | Example from the corpus | Source |
| --- | --- | --- |
| "<shape>" | <verbatim example where possible> | Community / Slack / KB |

<One sentence calling out shapes that appear in internal sources but not public
ones, and what that implies.>

### 1.5 Agent readiness

<One or two sentences: how the content behaves when an AI assistant is the
reader, that this comes from inspecting the published retrieval surface directly,
and that the fixes are in *Actions*.>

| What we found | What to do |
| --- | --- |
| <the problem, with the evidence that proves it — the file fetched, the search run, the quote> | <the concrete change that fixes it> |

## 2. User questions and coverage

<Intro, one or two sentences: what people ask, grouped under the page that should
answer it, and that only unanswered questions are listed — state how many the
pages already answer and were left out, so every row below is work.>

<One table defines every piece of notation used below. Do not split it into
separate label, coverage, and group-type tables.>

| Notation | Meaning |
| --- | --- |
| **[V]** | Verbatim. Quoted exactly as written, typos and wrong product names included, because the wording is the evidence. |
| **[D]** | Derived. Summarises a cluster of similar questions circling the same missing fact. |
| **Partial** | The page touches the topic, but the reader still has to infer the answer. |
| **Missing** | Nothing in scope answers it. |
| `` `file.adoc` — Title `` | An existing page. Fix it: add the answers, update the keywords. |
| **NEW PAGE CANDIDATE** | Real questions no existing page could reasonably own. Decide whether to create it. |
| **CROSS-CUTTING** | Questions spanning several pages. Decide where the content lives first — these often need an owner outside this doc set. |

### 2.N → `<file>.adoc` — <exact current H1 of the page>

| `:keywords:` | Terms |
| --- | --- |
| In the page today | `<verbatim from the .adoc>` or *(no attributes block)* |
| What users and agents type | `<term>` · `<term>` · `<term>` |
| **Add** | `<the exact keyword string to write>` |

| # | Question | Coverage |
| --- | --- | --- |
| 1 | **[V]** "<exact user wording>" | Missing |
| 2 | **[D]** <derived question> | Partial |

### 2.N → NEW PAGE CANDIDATE: <topic>
<Same two tables. "In the page today" reads *(page does not exist)*.>

### 2.N → CROSS-CUTTING: <topic>
<Question table only — omit the keywords block, since no single page owns the cluster.>

## 3. Actions

<Intro, one or two sentences: the complete worklist, and that nothing here is new
analysis — every item traces back to a finding above.>

<Each subsection below uses the same two labels as the findings, with the
"What to do" part as a table.>

### 3.1 Create new pages

**What we found.** <Question clusters with no page to own them.>

**What to do.**

| Create | Must cover | Evidence |
| --- | --- | --- |

### 3.2 Fill the gaps in existing pages

**What we found.** <That every page has questions it does not answer.>

**What to do.**

| Page | Add |
| --- | --- |

### 3.3 Resolve the cross-cutting gaps

**What we found.** <Gaps belonging to no single page.>

**What to do.**

| Gap | Action | Likely owner |
| --- | --- | --- |

### 3.4 Fix titles, keywords, and terminology

**What we found.** <The set-wide metadata and naming state, in numbers, including whether any page carries a literal error string.>

**What to do.**

| Action | Why |
| --- | --- |

<If the scope has failure modes, close this subsection with the run of literal
error strings absent from the pages. They belong here rather than with the agent
work: an exception string is what a reader pastes into a search box, so it is
findability data, and it sits next to the keyword actions that share that job.>

**Error strings absent from our docs today:** `<exact string>` · `<exact string>`

### 3.5 Make the content work for AI agents

**What we found.** <That each agent finding has a fix.>

**What to do.**

| Action | Why |
| --- | --- |

## 4. Sources searched

<Intro, one or two sentences: where every question came from, and that each row is
specific enough to trace a finding back or re-run the search.>

| # | Source | Scope / what was run | Yield |
| --- | --- | --- | --- |
| 1 | Slack | <channels searched, number of searches> | <what it produced> |
| 2 | Work tracker | <filters, queries, work items read> | <what it produced> |
| 3 | Community forums | <keyword sweeps run> | <what it produced> |
| 4 | Help KB | <what was searched> | <what it produced> |
| 5 | Stack Overflow | <what was searched> | <what it produced> |
| 6 | Repo greps | <what was tested> | <what it produced> |
| 7 | `llms.txt` surfaces | <what was fetched> | <what it produced> |
````

---

## Section rules

**The title is fixed: `<Scope>: Question Coverage Audit`.** `<Scope>` is the plain-language name of what was audited — not a filename or a path.

**An intro follows the title, before the metadata.** One or two sentences: what the audit collects and what it deliberately does not cover. A reader who opens the file cold should not have to infer the purpose from the headings.

**Every section and subsection opens with one or two sentences.** Never more, and never a bare table. A writer skims these to find where to work, so a third sentence costs more than it explains.

**Sources searched comes last.** It is provenance, not analysis, and nobody rewriting a page needs it before the findings. One table, one row per source, and "Scope / what was run" must be specific enough to re-run: name the channels, the query filters, the keyword sweeps. No confidence column, no zero-hit list, no unavailable list, no calibration.

**Terminology is a decision, not a word census.** Two tables and nothing else: the surface table saying what to write and what never to write, and the *terms that mislead* table where each row is an instruction. It used to be a 19-row table of every term with its occurrence count, which read as research rather than guidance — a writer had to work out the rule for themselves from the ranking.

**Counts survive only as evidence for the keyword string.** One or two sentences naming the occurrence counts for the top informal spellings against the approved term, and which candidates carry too little demand to index. Never a `Count` column, and never qualitative stand-ins like "common" or "active". Readers reliably assume counts are search volume, so say plainly what they measure.

**Every cell in both tables is actionable.** The surface table's cells are lists of terms; the *terms that mislead* cells start with a verb the writer can act on — Disambiguate, Define, Spell out, Name, Distinguish. "Most common informal form" is an observation and does not belong anywhere in this subsection. Keep the verbs parallel so the column can be scanned without reading every cell. No history of how a term was decided and no quoted debate — if a style authority mandates a term, cite it once in the intro and move on.

**Audit results.** Exactly five subsections, in order: *Terminology*, *Vocabulary gaps*, *Metadata gaps*, *Question patterns*, *Agent readiness*. This is the whole summary layer, and the only part of the report a writer must read before touching a page — so keep every subsection to its tables plus one or two sentences. Zero-occurrence terms go in a single delimited run, never a table; keyword patterns go in a short numbered list.

Keep the five subsection titles as short parallel noun phrases. They are scanned as a set, so a long descriptive title on one of them breaks the pattern the reader is using to navigate.

*Terminology* leads because every other subsection depends on knowing which words are the right ones. It was previously its own top-level section, which split the summary in two and made the report look like it had two beginnings.

**Keyword data appears in exactly one place.** Per-page current values and their replacements belong to the page groups in *User questions and coverage*, next to the questions that justify each change. *Metadata gaps* carries only what a reader cannot get by scanning those groups: counts, exceptions, and cross-page collisions such as two pages sharing one keyword string. Never print a per-page keyword table in both sections — a reader who spots the same values twice stops trusting that the two agree, and on a re-run they will drift apart.

**Notation is defined once, in one table.** The tags, the coverage values, and the three group types share a single `Notation | Meaning` table under the section intro. Three separate tables for seven rows is the padding this format exists to prevent. Define only the values that appear: with Covered questions left out, the table has no Covered row.

**User questions and coverage.** The most valuable section; give it the most room. Every group uses the **identical** three-column question table and one of the three heading forms above. Never vary columns between groups. Order groups to match the nav order of the pages in scope, with `NEW PAGE CANDIDATE` then `CROSS-CUTTING` groups last. On a term-scoped run, expect those last two categories to carry most of the questions.

Page and new-page groups also carry the `:keywords:` audit table, placed **before** the questions so the metadata fix sits next to the evidence justifying it. Read the current value out of the `.adoc` — never from memory or from *Metadata gaps* — and quote it verbatim, including *(no attributes block)* when there is none. The "Add" row is a paste-ready keyword string, not a description of one. Use each page's **exact current H1** in the heading so the retitle recommendation in *Actions* has a stated starting point.

Cross-cutting groups omit the keywords block: they belong to no single page, so there is nothing to fix.

**Agent readiness.** One table, one row per finding, with the evidence in the *What we found* cell — the file fetched, the search run, the quote. It used to be a section of titled subsections, which duplicated every fix already listed in *Actions*; the table is the compact form.

Lead each *What we found* cell with the **problem**, not the topic: "a title is all an agent chooses by", not "page titles". A reader scanning the left column alone should learn what is wrong.

Apply a bar to what counts as a finding. It must be **verifiable** (you fetched the file, ran the search, read the quote), it must **change what someone does**, and it must have a plausible solution. Observations about how a decision was reached, who disagreed, or how the team has discussed something are not findings — fold the useful evidence into a real finding and drop the rest. If you cannot write the *What to do* line, it is not a finding.

**Question patterns.** A subsection of *Audit results*, not of the question bank. It is a synthesis of every question in the report, but it belongs in the summary layer up front: writers drafting headings go straight to it, and should not have to scroll past 20 groups to reach it. Draw shapes from **all** sources, not just public forums: internal support conversations surface lifecycle, entitlement, and end-of-support shapes that customers never post publicly, because they ask their account teams instead. Label each row's source, and say explicitly when a shape appears only internally.

**Actions.** Its own section, last, and the only recommendation output in the report. Uses the same **What we found** / **What to do** pattern as the findings, with each *What to do* as a table.

**It must be complete.** A writer should be able to work from this section alone and touch everything the audit found. Before finishing, walk back through the report and confirm every one of these has become an action:

| Source | Must appear in Actions as |
| --- | --- |
| Each `NEW PAGE CANDIDATE` group | A page to create, with what it must cover |
| Each page group's questions (all Partial or Missing) | Content to add to that page |
| Each `CROSS-CUTTING` group | A gap to resolve, with its likely owner |
| Each page's `:keywords:` recommendation | Metadata work |
| *Terminology*'s two tables | Naming rules to apply, and the keyword string to write |
| Each *Agent readiness* row | Its *What to do*, restated as an instruction |

The five subsections above are how that coverage is organised; keep them even when one is short. **Do not introduce new analysis here** — an action a reader cannot trace back to an earlier section means either the action is unfounded or the earlier section is incomplete. Fix whichever it is.

**Cross-references — never use `§`.** Do not write `§2`, `§3.13`, or `§4.3` anywhere in the report. Section-symbol references are unreadable to anyone who hasn't memorised the numbering, and they break silently when groups are reordered on a re-run. Refer to sections and groups **by name**:

| Instead of | Write |
| --- | --- |
| "see §1" | "see the terminology map" |
| "see §3.13" | "see *Obtaining the software*" |
| "per §4.3 action 6" | "per the \"state negative facts explicitly\" action" |

Numbered headings stay — they aid scanning. It is only the in-text `§` shorthand that is banned.

---

## No callouts after the tables

**A question group is its tables and nothing else.** Do not add a blockquote, a note, or a paragraph of commentary after the question table — not for a misconception, not for a quoted docs complaint, not for a load-bearing fact you want to highlight. The same applies to the section intro: no callout between the notation table and the first group.

These used to be required, one per group, and they were the single largest source of bulk in the report: 23 blocks and 81 lines, restating in prose what the tables already carried and what *Actions* already instructed. A writer reading a group wants the questions and the keyword fix, then the worklist.

**Where that material goes instead:**

| What you wanted to say in a callout | Where it belongs |
| --- | --- |
| A misconception users act on | *Actions*, as content to add to the page that should correct it |
| A negative fact — something the product does not do | *Actions*, as a sentence to write, since agents cannot infer absence |
| A load-bearing fact that is missing | *Actions*, in the `Add` cell for that page or gap |
| An explicit docs complaint, quoted | The question table itself, as a `[V]` row — the quote *is* the question |
| A literal error string | The error-string run closing *Fix titles, keywords, and terminology* |
| A caveat about who owns the fix | The `Likely owner` column in *Resolve the cross-cutting gaps* |
| Something worth verifying, or a process note | Your message to the user, or a work item |

**If a fact has nowhere to go under that table, the gap is in *Actions*, not in the format.** Add the action. A fact that survives only in a callout is a fact no writer will ever act on, because nobody works from the middle of the question bank.

---

## Work tracker item template

Findings backed by a real case number are filed as work items — they do not go in the report.

- **Product tag:** `<your-product-docs-tag>`
- **Type:** `User Story` (or equivalent in your work tracker)
- **Subject:** `Docs gap: <n>. <one-line statement of the correct fact>`

Body:

```
<n>. <One-line statement of the correct fact>  <ACTION-TAG>

- Target doc page: <page title and URL>
- Action: <ADD | CORRECT-ERROR | CLARIFY>
- Exact change:
  - KEEP / make explicit (correct half): <what is right and should be stated plainly>
  - REMOVE the false claim: <what is wrong and must not be stated>
- Why: <the customer consequence — what they believe, and what it costs them>
- Evidence: Case <number>: <case URL>
- Report that identifies this issue: <report URL>
```

Use `ACTION-TAG` values `CORRECT-ERROR`, `ADD`, or `CLARIFY` so the report can group them.

**Before filing:** search your work tracker for an existing item on the same page and topic, show the user a preview, and get confirmation. Never file without confirmation.

---

## Closing checklist

- [ ] Title reads `<Scope>: Question Coverage Audit`
- [ ] Intro sits between the title and the metadata, is one or two sentences, and states what the audit does not cover
- [ ] Exactly four numbered sections, in order, none added or renamed: Audit results, User questions and coverage, Actions, Sources searched
- [ ] Every section and subsection opens with **one or two sentences** — never three, never a bare table
- [ ] All analysis uses **What we found** / **What to do** — no other label variants anywhere
- [ ] `[V]`, `[D]`, the coverage values in use, and the three group types are defined in the report itself, in **one** notation table
- [ ] `Changes since` present on re-runs, absent on first runs
- [ ] *Sources searched* is the **last** section, one table, with no Confidence column and no zero-hit, unavailable, or calibration subsections
- [ ] *Terminology* is two tables only — the surface table and *terms that mislead* — with no Count column anywhere
- [ ] Counts appear only as a sentence justifying the keyword string, and say plainly they are not search volume
- [ ] Every *terms that mislead* cell starts with an imperative verb
- [ ] *Audit results* has exactly five subsections — Terminology, Vocabulary gaps, Metadata gaps, Question patterns, Agent readiness — titled as short parallel noun phrases
- [ ] *Metadata gaps* holds set-wide patterns only — **no per-page keyword table**
- [ ] Per-page keyword values appear only in the page groups, never in two sections
- [ ] *User questions and coverage* uses the identical three-column question table for **every** group
- [ ] Every page and new-page group carries the `:keywords:` audit table, read verbatim from the `.adoc`
- [ ] Cross-cutting groups omit the keywords block
- [ ] **No blockquotes or commentary paragraphs anywhere in the question bank** — groups end at their tables
- [ ] Every question tagged `[V]` or `[D]`, and every question is Partial or Missing
- [ ] No Covered questions are listed, and the section intro states how many were left out
- [ ] Every coverage cell **starts** with Partial or Missing, with nuance after an em dash — no other value
- [ ] *Agent readiness* is one table whose *What we found* cells lead with the problem and name their evidence
- [ ] No finding is an observation about process, opinion, or internal disagreement
- [ ] *Question patterns* sits in *Audit results*, not at the end of the question bank
- [ ] *Actions* has the five fixed subsections, and is followed only by *Sources searched*
- [ ] Literal error strings, if any, close *Fix titles, keywords, and terminology* — not the agent subsection
- [ ] Every new-page candidate, cross-cutting group, keyword recommendation, and agent finding has a corresponding action
- [ ] No action introduces analysis absent from the earlier sections
- [ ] Question shapes include internal sources, with each row's source labelled
- [ ] **No `§` anywhere in the file** — every cross-reference names its section or group
- [ ] No priority ranking, no open-items list, no program-context narrative
- [ ] Every quote carries speaker, date, channel or URL, and permalink where one exists
