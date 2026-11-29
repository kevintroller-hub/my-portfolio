# run-monthly-tracker

> Back to the [skills index](../README.md)

A multi-agent workflow that turns GitHub issues into a ready-to-share monthly documentation tracker, published as a Google Doc.

## What it does

1. Reads every closed issue assigned to you for a calendar month or milestone.
2. Follows the linked PRs and extracts the URLs of the docs pages that changed.
3. Groups the work by label.
4. Publishes a Google Doc you can send to your manager.

## How to use

```
Run the GitHub monthly tracker for 2026-06
Run the GitHub monthly tracker for milestone "June 2026"
```

If you say "last month", the skill works out the month and confirms it with you first.

## Requirements

- `gh` CLI authenticated to GitHub
- A Google connection with write access

## What's in this folder

| Path | Purpose |
| --- | --- |
| [`Process/SKILL.md`](Process/SKILL.md) | Skill instructions |
| `Process/scripts/sprint-doc-tracker.js` | Helper script |
| `Process/evals/evals.json` | Test prompts for the skill |
