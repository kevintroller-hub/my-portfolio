# audit-question-coverage

> Back to the [skills index](../README.md)

Finds out what people actually ask about a topic, in their own words, and measures the docs against that demand.

## What it does

- Builds a question bank from real user and AI-agent demand: questions, tasks, search terms, and complaints.
- Checks whether the docs answer each question, and whether they use the words people search for.
- Reviews keywords, metadata, terminology, and agent readiness (what an agent retrieves for a question).
- Produces a report with one question group per page, plus groups for new pages and cross-cutting gaps.

Use it before you rewrite, move, rename, or retitle docs.

## Scope

The scope can be a whole doc set, a few pages, or a single page. The report format stays the same; only the number of groups changes.

## Impact

An audit of one page or section takes **3–5 minutes**, compared with **4–6 hours** by hand. Most of that saving comes from searching the other sources (support channels, forums, autocomplete, and retrieval indexes) in one pass.

## Example output

[Webhook Retries question coverage audit (demo)](https://kevintroller-hub.github.io/my-portfolio/skills/audit-question-coverage/examples/webhook-retries-question-coverage-audit-demo.html) shows the report format: summary stats, a search box and coverage filters, terminology and vocabulary gaps, question patterns, agent readiness, questions grouped by page with Partial and Missing badges, a keywords line to paste, a full action list, and the sources searched. The product, questions, and sources are fictional.

## How to use

```
What are users asking about the on-premises runtime docs, and where are the gaps?
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Audit method and scope rules |
| `references/output-template.md` | Report template |
| `references/where-to-search.md` | Sources to mine for real questions |
| `scripts/render-html.py` | Renders the report as HTML |
| `examples/` | A demo report with fictional data |
| `evals/evals.json` | Test prompts for the skill |
