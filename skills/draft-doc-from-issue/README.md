# draft-doc-from-issue

> Back to the [skills index](../README.md)

Takes a GitHub issue that requests a documentation change and carries it all the way to an open pull request.

## What it does

1. Reads the issue and works out what's actually being asked.
2. Gathers the real content from the issue, related issues, or Slack threads.
3. Drafts the change in your house style.
4. Shows the writer where every detail came from.
5. Commits to a working branch, pushes, and opens the PR.

The skill never invents product behavior. If the details aren't written down anywhere, it says so and stops, because a wrong doc is worse than a missing one.

## Impact

A draft takes **3–7 minutes**, depending on how complex the request is. That time includes analyzing the issue, searching for existing content in other tools, and drafting the doc update.

## How to use

```
Draft the doc change for issue #1234
```

You provide the issue number, the docs repo and target page, and the branch to work on.

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Workflow from issue to PR |
| `evals/evals.json` | Test prompts for the skill |
