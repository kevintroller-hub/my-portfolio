# fix-cx-build

> Back to the [skills index](../README.md)

Clears Antora build errors, warnings, and info across `docs-*` repositories, using a live Build Log sheet and a Common Build Issues playbook.

## What it does

1. Checks its prerequisites first and shows a pass/fail table: work item (optional), Google access, and GitHub access.
2. Reads the Build Log and matches each issue to a known fix in the playbook.
3. Fixes the issues on a branch per repo and opens pull requests once you approve.
4. Adds later fixes for the same repo to the PR that's already open.

It never force-pushes, skips hooks, or commits secrets.

## How to use

```
Fix the build errors
```

## Requirements

`git`, the GitHub CLI (`gh`), and read access to the Build Log sheet and Common Build Issues doc. Works in Claude Code, Cursor, VS Code, Windsurf, or any agent that can read Google files and run `git`.

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Prerequisites and fix workflow |
| `references/common-build-issues.md` | Known build issues and their fixes |
| `references/github-and-sources.md` | How to reach the repos and source files |
| `references/output-format.md` | Report format |
| `evals/evals.json` | Test prompts for the skill |
