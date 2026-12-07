# process-rn-intake

> Back to the [skills index](../README.md)

Processes a documentation support intake that asks for release notes, and produces three things: a docs pull request, a work item update, and a review request.

## What it does

1. Asks for the work item before it reads anything.
2. Reads the work item and the linked draft.
3. Creates a branch and drafts the release notes in the right repo, then opens a PR.
4. Adds "The PR is available on GitHub at [URL]" to the work item description.
5. Returns a review request for the requester.

If the intake asks for anything other than release notes, the skill stops and says it needs more information.

## How to use

```
Process this release notes intake: [work item number or URL]
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Prompt template and workflow |
