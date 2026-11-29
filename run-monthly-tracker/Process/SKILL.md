---
name: github-monthly-tracker
author: ktroller
description: >-
  Generates a documentation work tracker from GitHub issues — by calendar month
  (YYYY-MM) or milestone name. Reads all assigned closed issues, follows GitHub
  PR links, extracts updated docs page URLs, and publishes a label-grouped Google
  Doc ready to share with a manager.
  Use this skill whenever the user mentions "monthly doc tracker", "monthly doc
  report", "doc tracker", "what docs did I work on", "GitHub issues report",
  "documentation summary", or asks to report on documentation updates for a
  month or milestone.
---

# GitHub Monthly Tracker

A multi-agent workflow that turns GitHub issues into a ready-to-share monthly documentation tracker published as a Google Doc.

## How to invoke

**By month** (recommended) — all issues closed in a calendar month:

```
Run the GitHub monthly tracker for 2026-06
```

**By milestone name:**

```
Run the GitHub monthly tracker for milestone "June 2026"
```

**By milestone number:**

```
Run the GitHub monthly tracker for milestone 42
```

### Resolving ambiguous input

- If the user says **"last month"** or **"previous month"** without a `YYYY-MM`, infer the previous calendar month from today's date, state the inferred month to the user ("Running for June 2026 — is that correct?"), and proceed once confirmed.
- If the user says **"last milestone"** or **"previous milestone"** without a name or number, ask them to provide the milestone name or number — the workflow cannot resolve a milestone without an explicit identifier.

## What you need

- `gh` CLI authenticated to GitHub (`gh auth login`)
- Google connected via AI Expert Suite (with write permissions)
- A month (`YYYY-MM`), a GitHub milestone name, or a milestone number

## Output

A Google Doc titled `<Milestone or Month Name> — Doc Tracker` is created and a shareable link is returned. The doc contains:

```markdown
# June 2026 — Documentation Updates

9 documentation updates across 4 categories.

## [product name]

- **#12345678** – Updated [product name] release notes with June 2026 maintenance window details. [View update](https://docs.example.com/[product]/latest/[page])

## [product name]

- **#22483844** – Added container registry URLs to install docs. [View update](https://docs.example.com/[product]/latest/install#required-parameters)
```

## Workflow file

The workflow script lives at `~/Desktop/AI Workflows - External/github-monthly-tracker/Process/scripts/sprint-doc-tracker.js`.

To invoke it directly:

```
Run the Workflow at "~/Desktop/AI Workflows - External/github-monthly-tracker/Process/scripts/sprint-doc-tracker.js"
with args: { "month": "2026-06" }
```

```
Run the Workflow at "~/Desktop/AI Workflows - External/github-monthly-tracker/Process/scripts/sprint-doc-tracker.js"
with args: { "milestone": "June 2026" }
```

## Error handling

- **GitHub auth fails:** Re-authenticate with `gh auth login`, then re-run.
- **No issues found:** The workflow stops and reports that no closed issues were found — no Google Doc is created. Common causes: (1) GitHub auth has expired — re-run `gh auth login`; (2) issues were closed with a label or status not matching the query — check GitHub directly; (3) the month or milestone range is correct but no work was assigned to you in that period.
- **GitHub PRs inaccessible:** Issues with unresolvable PR links are still included using the issue title and body; a note is added for those issues.
- **Google Docs write fails:** Re-authenticate via AI Expert Suite and confirm the Google plugin is connected, then re-run.

## Supported category labels

The workflow uses GitHub issue labels to group documentation work:

| Label | Category |
|---|---|
| docs | Docs |
| api | API |
| tutorials | Tutorials |
| release-notes | Release Notes |
| developer-guide | Developer Guide |

Issues that don't match any label are grouped under **Other**.

## Do NOT

- Pass both `month` and `milestone` args — pick one. Month mode takes priority if both are present.
- Use this skill to query issues assigned to other users; it always resolves the currently authenticated GitHub user.
- Expect the Google Doc to include issues that are not in `closed` state — only closed items are included in month mode.
- Run this skill without `gh` CLI auth — the workflow will fail silently at the data-fetch phase.

## Sharing with your team

1. Share the `github-monthly-tracker/Process/` folder.
2. Have them tell Claude: `Load the skill at <path>/Process/SKILL.md`.
