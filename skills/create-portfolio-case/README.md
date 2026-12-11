# create-portfolio-case

> Back to the [skills index](../README.md)

Writes a short portfolio case for a documentation change, the kind a recruiter or hiring manager can read in a few minutes. The prose explains the judgment and stacked before-and-after outlines show the structure.

I used this skill to write the [documentation cases](../../cases/) in this portfolio.

## What it does

1. Starts from the facts you provide: the pages, the before and after outlines, and your decisions. If any are missing, it asks and stops instead of inventing a case.
2. Writes at recruiter altitude, covering situation, constraints, decisions, and result, without repeating the outline in prose.
3. Opens with up to three "What this shows" sentences (information architecture, AI-augmented writing, complex technical content), and includes only the ones that are true for the change.
4. Draws **Before** and **After** outlines as separate stacked trees, so they don't break in a narrow window.
5. Links to the published pages instead of copying them, because the company owns that text.

It never invents analytics, quotes, or an AI workflow. If there's no traffic or ticket data, it says the result is structural.

## How to use

```
Write a portfolio case for my ingress docs restructure. Here are the before and after outlines and my decisions: ...
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Workflow, rules, and examples |
| `references/case-template.md` | The section order every case follows |
| `evals/evals.json` | Test prompts for the skill |
