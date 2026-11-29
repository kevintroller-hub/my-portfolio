# create-release-notes

> Back to the [skills index](../README.md)

Creates or updates customer-facing release notes in AsciiDoc from work items, docs PRs, or engineering notes.

## What it does

- Asks whether you're creating a new release notes file or adding a release to an existing one.
- Gathers the release metadata: product, version, and date.
- Sorts each item into **What's New** or **Fixed Issues**, and flags items that belong in both.
- Rewrites items to focus on user benefit, using the approved writing patterns.
- Generates AsciiDoc that follows the release notes templates, and reminds you to update the by-date index.

## How to use

```
Create release notes for [product] 2.4.0 from these work items: ...
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Step-by-step instructions the agent follows |
| `references/` | Style guidelines, templates, What's New, Fixed Issues, and Known Issues guidelines |
| `evals/evals.json` | Test prompts for the skill |

## Related skills

- [review-release-notes](../review-release-notes/) checks the output before you publish.
- [process-rn-intake](../process-rn-intake/) handles release notes that arrive as intake requests.
