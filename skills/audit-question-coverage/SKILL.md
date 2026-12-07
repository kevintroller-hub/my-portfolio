---
name: audit-question-coverage
author: ktroller
description: Audits product docs against the questions, tasks, and terms users and AI agents actually search. Use for question banks, doc gaps, keywords, terminology, findability, agent readiness, or rewrites.
---

# Question Coverage Audit

Find out what people actually ask about a topic, in their own words, then measure the docs against that demand.

## When to use this

The frontmatter description is capped at 200 characters, so it carries only the strongest triggers. Treat any of these as in scope:

| The user asks about | Examples |
| --- | --- |
| Questions and demand | "what are users asking about X", "question bank", "user language", "doc gaps from real questions" |
| Tasks and search | "what tasks do users search for", "what are people trying to do with X", "search terms", "why doesn't this page rank", "SEO" |
| Words | "what do people call X", "vocabulary mismatch", "is this term findable" |
| Metadata | "what keywords should this page carry", "keywords audit", "metadata audit" |
| Complaints | "what are customers complaining about in the docs", "what doc gaps has Support reported" |
| AI readers | "agent readiness", "what do AI agents consume from these pages", "what does an agent retrieve for X", "llms.txt" |
| Timing | Before rewriting, moving, renaming, or retitling anything |

## What "scope" can mean

The scope is whatever the user names. All four are valid, and the report format is the same for each — only the number of groups changes.

| Scope | Example request | What changes |
| --- | --- | --- |
| **Doc set / product section** | "the on-premises runtime docs" | The full run. One question group per page, plus new-page and cross-cutting groups. |
| **A few pages** | "our three clustering pages" | Same, narrowed. Cross-cutting groups still apply. |
| **A single page** | "is `hardware-and-software-requirements` answering what people ask?" | One page group. Keep the keywords audit — on a single page it is often the main finding. |
| **A term, feature, or error message** | "what do people call [your product]?", "what do users ask about `amc_setup`?" | Groups are organised by the pages that *should* own the term. Expect `NEW PAGE CANDIDATE` and `CROSS-CUTTING` groups to dominate, and the terminology map to carry most of the value. |

**Term-scoped runs work differently in one way.** You are not auditing pages against questions; you are asking whether a term is findable at all and what people say instead. Lead with the terminology map, and let the coverage audit answer "which page, if any, owns this term?" A term with real search demand and no owning page is the finding.

If the user's request is ambiguous — "look at hybrid" could be a doc set or a term — ask which before running. The phases are the same either way, but the shape of the output differs enough to be worth thirty seconds.

## Scope boundary

This skill is **outside-in**: it starts from user demand (support cases, utterances, forums, search) and works back to the docs.

Use `create-content-audit` instead for **inside-out** analysis: structure, verbose language, admonition density, page length, See Also coverage, and AI readability scoring of the content as written.

Run both for a full picture. This skill answers "are we answering what people ask, in their words?" — not "is our prose good?"

## Core principles

**Verbatim or nothing.** Never paraphrase a user question. Preserve typos, bad grammar, and wrong terminology — the mismatch between their words and ours *is* the finding. Tag every item `[V]` verbatim or `[D]` derived, and never blur the two.

**Weight evidence by how close it sits to a real user.** A dated, attributed, permalinked quote from a support engineer outranks a blog post. Named internal work items outrank inference. Say which tier each finding came from.

**Calibrate before claiming a doc problem.** A published analysis found only **~1.7%** of utterances showed a clear need for doc improvement, and retrieval scores for cited chunks sat around 0.7 (high-relevance band). Most docs are retrieved fine. Do not extrapolate a broad documentation failure from a handful of loud forum threads. Missing content is the strong signal; poorly-worded existing content is the weak one.

**Show your sources.** Every run opens with a table of what was searched and what each source produced, specific enough to re-run.

**One shape, repeated.** Every section opens with a sentence of purpose. All analysis uses the same two labels — **What we found** and **What to do** — in findings, in actions, and anywhere else the report explains something then recommends something. Tables carry anything with repeating fields. A reader learns the shape once and reads the rest on autopilot.

**The report is short by design.** Fixed sections, tables over prose, and no callouts or commentary after the question tables. If a finding doesn't change what someone edits, it goes in your message to the user or in a work item — not in the file.

**Absence is a finding.** A term with zero occurrences in scope is more actionable than one that appears awkwardly. On a term-scoped run this is usually the headline.

## Workflow

Copy this checklist and track progress:

```
- [ ] Phase 1: Establish scope
- [ ] Phase 2: Internal work-tracking data
- [ ] Phase 3: Internal chatter (Slack)
- [ ] Phase 4: External proxy data (KB, forums, search)
- [ ] Phase 5: Coverage + vocabulary audit of the repo
- [ ] Phase 6: Agent-readiness check
- [ ] Phase 7: Assemble the report to the fixed format
- [ ] Optional: render the HTML export and offer it
```

Read [where-to-search.md](references/where-to-search.md) for the exact queries in Phases 2–4. Read [output-template.md](references/output-template.md) before Phase 7.

### Phase 1: Establish scope

First settle **which kind of scope** you were given — doc set, several pages, one page, or a term. Ask if it's ambiguous. Everything downstream keys off this.

1. Read `antora.yml` for component name and version; read `modules/ROOT/nav.adoc` for the section in scope.
2. List the in-scope `.adoc` files and record the current H1 and `:keywords:` of each — both are reported later, and both must be quoted verbatim rather than remembered:
   ```bash
   for f in modules/ROOT/pages/*.adoc; do
     printf '%s\n' "--- $f"
     grep -m1 "^= " "$f"
     grep -m1 "^:keywords:" "$f" || echo "  (no keywords)"
   done
   ```
3. Confirm the version branches or folders in scope. Version-specific facts must stay version-specific.

**For a term-scoped run**, there is no file list to start from — derive one. Grep the whole component for the term and its likely synonyms; the pages that match, plus the pages that *should* match but don't, become your scope:

```bash
rg -il "<term>|<synonym>" modules/ROOT/pages/ | sort
```

Zero matches is a valid and often decisive result: the term has demand and no page owns it.

### Phase 2: Internal work-tracking data

Highest-value phase. Do not skip it because the public web is easier.

1. Query your work tracker for existing doc-gap work items on this product — including **closed** ones, which tell you what already shipped and stop you re-proposing it.
2. Look for work items derived from real customer cases. These carry a case number as evidence.
3. Record **in-flight and recently shipped** work so the output can flag overlap with other people's projects.

See [where-to-search.md](references/where-to-search.md) for verified queries.

**Scope boundary:** this skill does not request or depend on internal utterance datasets or another team's analysis pipeline. Those efforts run in parallel; findings here must stand on independently gathered sources. See [where-to-search.md](references/where-to-search.md), *Calibration baseline*, for the one published figure used as context.

### Phase 3: Internal chatter

Search Slack for documentation complaints and recurring customer questions about the scope. Verbatim complaints from support engineers are high value because they come from case volume.

**Read-only. Never post, reply, or react.**

### Phase 4: External proxy data

Mine, in descending order of value:

1. **Support KB article titles** — written in customer symptom language, not docs taxonomy. Best public proxy for case language.
2. **Stack Overflow question titles** — self-service search language; dates reveal which problems recur for years.
3. **Community and forum question posts** — customers in their own words, including explicit docs complaints.
4. **Search autocomplete** — real query strings, ordered by popularity.
5. **Third-party blogs and AI-generated tutorials** — reveal what's ranking, and often what's factually wrong out there.

Capture exact error strings and log lines. Agents and search engines match on literal exception text.

### Phase 5: Coverage and vocabulary audit

Build a term list from Phases 2–4, then test the repo against it:

```bash
for t in "on-prem" "standalone" "heap" "sizing" "systemd" "RHEL"; do
  printf "%-14s %s\n" "$t" "$(grep -ril "$t" modules/ROOT/pages/*.adoc | tr '\n' ' ')"
done
```

Record **terms with zero occurrences** — these are the highest-confidence gaps.

Check retrieval metadata on every in-scope page:

```bash
for f in modules/ROOT/pages/*.adoc; do
  echo "--- $f"; sed -n '1,12p' "$f" | grep -E "^:" || echo "  (no attributes block)"
done
```

Flag pages whose `:keywords:` are stale, describe the wrong topic, or are missing entirely.

**Then check search demand against mandated terminology — do not skip this.** Before recommending any retitle, find out whether the product or brand team has a canonical term for the topic (check Phase 3 Slack results and any terminology canvas). The term with the most search demand is frequently *not* the approved term, and the approved term often has near-zero search demand because nobody says it yet.

When they conflict, do not pick a side and do not average them:

- Canonical term → titles, canonical prose, anything contractual.
- High-demand terms → `:keywords:`, synonym lines, redirects.
- **Mark the retitle as blocked** until the decision's status and owner are confirmed. Retitling twice is worse than retitling late, and retitling to a zero-demand term without synonym coverage makes findability actively worse.

Synonym coverage is safe to ship under either outcome; sequence it first so the retitle carries less risk.

**Adjudicating a terminology conflict.** A single message from a senior person is not a style decision. Before treating a term as mandated, find the **owning artifact** — a style guide, terminology canvas, or approved TOC — and compare dates. A canvas published *after* the message, by the team that owns docs style, is the ruling artifact even when the message came from a more senior person in another org. Record which artifact won and why; the conflict will resurface otherwise.

Watch for a term that is banned in visible text but still carries the search demand, and for one word meaning **different things to different teams** (e.g. a name reserved for a distribution that the field uses for a deployment model). Both are real findings, not bookkeeping: the first splits across surfaces, the second belongs in a disambiguation block.

**Verify the root cause of any incident cited as terminology damage.** High-stakes anecdotes ("this wording cost us a contract") attract terminology explanations because a rename feels like a cheap fix. Read the actual thread. The cause is often a **missing table or unstated limitation** — entitlements, support matrices, negative facts — that no rename would have prevented. Adopting the wrong fix is worse than adopting none: it burns the incident's credibility on a change that can't work. Report the root cause you can evidence, and say plainly if it differs from how the incident is being characterized internally.

### Phase 6: Agent-readiness check

[Your product] publishes an LLM retrieval surface. Verify how the scope appears in it:

```bash
curl -sSL https://docs.example.com/llms.txt | grep -i "<product>"
curl -sSL https://docs.example.com/<product>/llms.txt | grep -iE "<page-slugs>"
```

Known properties to check and report (see [where-to-search.md](references/where-to-search.md) for detail):

- Per-product indexes list pages as **bare titles with no descriptions**, so a page title is the only index-level signal an agent gets. Titles must be self-describing without surrounding nav.
- Indexes cover **`latest` only**; versioned `llms.txt` files return 404 even though versioned `.md` pages exist. Version-specific facts must be anchored in the prose itself.
- Products get a description sentence in the root index; individual pages do not.

### Phase 7: Assemble

Produce the report per [output-template.md](references/output-template.md), following its skeleton exactly. Map every question to a target page and assess coverage as Covered, Partial, or Missing — then list only the Partial and Missing ones, and state in the section intro how many Covered questions you left out.

**Actions must be complete.** A writer should be able to work from that section alone and touch everything the audit found. Walk back through the report and confirm each new-page candidate, cross-cutting group, keyword recommendation, terminology action, and agent finding has become an action. An audit that identifies gaps without a worklist gets read once and shelved.

**Cut hard.** Research produces far more material than belongs in the file. Anything that does not help a writer decide what to change on a page gets dropped or moved into your message to the user. Length is not thoroughness; the report is read by someone deciding what to edit next.

For gaps backed by a real case number, file work items using the work tracker item template in [output-template.md](references/output-template.md). Case evidence goes in the work item, not the report.

## Output

**One markdown file** — `<Scope>-Question-Coverage-Audit-<YYYY-MM-DD>.md` — with these four fixed sections. **Same sections, same order, same table columns, every run.**

| # | Section | Contents |
| --- | --- | --- |
| 1 | Audit results | The whole summary layer, in five subsections: *Terminology* (what to write, what to index, which words mislead), *Vocabulary gaps* (terms absent from every page), *Metadata gaps* (set-wide `:keywords:` patterns), *Question patterns* (the shapes to write headings against), *Agent readiness* (one row per retrieval finding) |
| 2 | **User questions and coverage** | Per page: a `:keywords:` audit (current vs. what users type vs. what to add), then the unanswered questions, tagged `[V]`/`[D]` and marked Partial or Missing |
| 3 | Actions | The complete worklist: new pages, content to add per page, cross-cutting gaps, metadata and terminology, agent fixes. Every finding above must land here |
| 4 | Sources searched | One table: each source, what was run, what it produced. No confidence column |

**The questions-and-coverage section is the evidence base.** Give it the most room and use the identical three-column table for every group. **List only Partial and Missing questions** — assess all three, then leave the Covered ones out and state their number in the section intro. A row confirming a page already works is not work.

**Two sections carry the reading load.** *Audit results* is what someone reads to understand the state of the doc set, and *Actions* is what they work from. The question bank in between is the evidence behind both, and sources sit last because provenance is not analysis.

**One or two sentences under every heading, hard cap.** Including the intro under the title. Writers skim these to find where to work, so a third sentence costs more than it explains — if a definition won't fit, make it a table row.

**Do not add sections.** No priority ranking, no open items, no program-context narrative, no zero-hit or unavailable source lists, no calibration essay. These were removed deliberately — they lengthened the file without changing what anyone does next. Findings that matter but don't fit belong in your message to the user or in a work item, not in the file.

**Every finding is traceable.** Quotes carry speaker, date, channel or URL, and permalink where one exists. Derived claims name their basis.

[output-template.md](references/output-template.md) holds the exact skeleton. Read it before writing, and run its closing checklist before returning.

Write it **outside any git repo** if it contains internal case numbers, customer names, or Slack quotes. Say where you saved it and why.

### Optional: HTML export

The markdown file is the deliverable. When someone needs to work through the questions interactively or share the report with people who won't open a repo, render it:

```bash
# run from wherever the report lives; the script path is inside this skill folder
python3 <skill-folder>/scripts/render-html.py <Scope>-Question-Coverage-Audit-<YYYY-MM-DD>.md
```

This produces a self-contained HTML file beside the markdown — no external dependencies, no network calls — with a sticky table of contents, a live search box, coverage filters, collapsible page groups, and a counts summary. **Offer it, don't assume it.** Re-run it after any edit to the markdown; the HTML is generated output and is never edited by hand.

The renderer depends on the format being followed exactly. Two rules matter most:

- **Coverage cells must start with Partial or Missing** — the filters read that first word, and only render a chip for values actually present. Put nuance after an em dash (`**Partial** — contradictory: docs tell users to set it, a support answer says not to`). Never invent another value.
- **Question tables must use the `#` / `Question` / `Coverage` header**, and per-page keyword tables must keep `:keywords:` in the first header cell. The renderer finds both by their headers.

Run the export before returning so format violations surface as missing badges rather than reaching the reader. If the reported question count is lower than the number in the report, a table drifted from the skeleton.

### Re-running a scope you have audited before

**Never overwrite the previous file.** Write a new dated one and keep the old, so the pair shows movement over time.

First, look for prior runs (`*-Question-Coverage-Audit-*.md` for this scope). If one exists, read it and open the new file with a **Changes since `<previous date>`** section, placed after the title and before *Audit results*:

```markdown
## Changes since <YYYY-MM-DD>

**Closed:** <gaps now covered — name the page and what fixed it, e.g. shipped in W-#####>
**Still open:** <gaps present in both runs — flag anything open across 3+ runs as escalation-worthy>
**New:** <gaps appearing for the first time, and whether they are new problems or newly found>
**Reversed:** <anything previously marked covered that regressed, or a recommendation the
evidence now contradicts — state the correction plainly and say what changed your mind>
```

Then carry forward, rather than re-deriving:

- Keep prior `[V]` quotes that still apply; a question recurring across runs is **stronger** evidence, so note the span of dates.
- Change a group's coverage from Missing to Covered rather than dropping the question. The question is the record of why the page exists.

The delta is often the most useful part of the file: it shows whether documentation work is closing real gaps or the same ones keep resurfacing.

See [output-template.md](references/output-template.md) for the section-by-section skeleton and the closing checklist.

## Examples

**Example 1 — a whole doc set, before a move:**
Input: "What are users asking about the on-premises runtime docs?"
Output: The four-section report — audit results, user questions grouped by target page, actions, and the sources table.

**Example 2 — a single page:**
Input: "Is `hardware-and-software-requirements` answering what people actually ask?"
Output: The same four sections with one page group. The keywords audit and the vocabulary gaps usually carry the finding.

**Example 3 — a term:**
Input: "What do people call [your product], and do our docs use their words?"
Output: *Terminology* leads, with the keyword string covering common informal terms against `[your product name]`. The rest of *Audit results* answers which page owns the term; the questions group under the pages that *should* own it. A term with demand and no owning page is the headline.

**Example 4 — an error message:**
Input: "What do users ask when they hit `Unsupported class file major version 61`?"
Output: Verbatim questions carrying that string, the pages that should surface it, and an error-string index recommendation.

**Example 5 — scoped to vocabulary only:**
Input: "Do our [your product] page titles match what people search for?"
Output: Runs Phases 4–6; returns *Terminology*, the keywords audit, and title recommendations.

**Example 6 — internal evidence only:**
Input: "What doc gaps has Support already reported for [your product]?"
Output: Runs Phase 2; returns work items with case-number evidence and the exact-change instructions already written.

**Example 7 — tasks rather than topics:**
Input: "What tasks do users search for around installing the runtime?"
Output: *Question patterns* carries the answer, so lead with it: the recurring task shapes, each with a verbatim example. The question bank then groups those tasks under the page that should own each one, and the actions are mostly headings rewritten to match the shapes.

**Example 8 — what agents consume:**
Input: "What do AI agents actually consume from the clustering pages?"
Output: Runs Phases 1 and 6 only. Returns *Agent readiness* with the retrieval surface inspected directly — which titles appear in the index, whether versioned indexes resolve, what description text exists — plus the title and version-anchoring actions. Skip the question bank unless the user also asks what people are asking.

## Do NOT

- Paraphrase a user question, or present a derived question as verbatim.
- Claim a documentation problem from forum volume alone. See the calibration note in [where-to-search.md](references/where-to-search.md).
- **Add, rename, or reorder sections.** The format is fixed so reports stay comparable across runs and scopes.
- **Use `§` cross-references in the report.** Name the section or group instead — see [output-template.md](references/output-template.md).
- **Pad the report.** No priority rankings, open-items lists, program-context narrative, or analytical prose. If it doesn't change what someone edits, it goes in your message to the user.
- Post, reply, or react in Slack. This skill is read-only on Slack.
- Commit a report containing customer names, case numbers, or internal URLs into a docs repo.
- Duplicate `create-content-audit`. If the finding is about prose quality, structure, or admonition density, it belongs there.
- Assume the version dropdown protects agent readers. It does not — see Phase 6.

## Reference

- [where-to-search.md](references/where-to-search.md) — verified queries and access notes for your work tracker, Slack, KB, forums, and search
- [output-template.md](references/output-template.md) — **the mandatory output skeleton**, tagging rules, section rules, closing checklist, and the work tracker item template
- [render-html.py](scripts/render-html.py) — optional renderer turning the finished markdown into a self-contained interactive HTML file
