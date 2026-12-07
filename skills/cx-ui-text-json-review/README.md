# cx-ui-text-json-review

> Back to the [skills index](../README.md)

Reviews English UI text strings in a JSON labels file (for example, `en.json`) in any source code repo, then commits the reviewed strings and opens a PR.

## What it does

- Lets you scope the review to an engineering PR (recommended) or to a whole file.
- Reads the voice and tone guidelines, UI text standards, section taxonomy, and pre-approved patterns library before the first string.
- Infers each string's UI element type and applies the matching standard.
- Writes the reviewed strings back to the file, commits them to a new CX branch, and opens a PR against the engineering branch.

## How to use

```
CX review the UI strings in en.json
```

## Requirements

Your team's UI text references in a `references/` folder next to `SKILL.md`: `voice-and-tone-guidelines.md`, `ui-text-standards-index.md`, `ui-text-standards.md`, `patterns-library.csv`, and `section-taxonomy.md`.

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Review workflow, modes, and commit rules |
