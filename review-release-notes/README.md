# review-release-notes

> Back to the [skills index](../README.md)

Reviews release notes for quality, correct writing patterns, and guideline compliance, and returns one report organized by section.

## What it does

- Decides the review scope: only the release you just created, or the releases you choose.
- Detects which sections are present: What's New, Fixed Issues, and Known Issues.
- Checks each section against its own guidelines, including user-benefit focus and structure.
- Finds fixed issues that also need a What's New entry.
- Checks that Known Issues follow the Known Issues guidelines.

## How to use

```
Review the release notes in modules/ROOT/pages/release-notes.adoc
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Review instructions and report format |
| `references/` | The same guideline set used by [create-release-notes](../create-release-notes/) |
| `evals/evals.json` | Test prompts for the skill |
