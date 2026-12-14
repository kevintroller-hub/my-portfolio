# create-video-script

> Back to the [skills index](../README.md)

Turns a single AsciiDoc documentation page into a video script, written as a three-column Markdown table.

## What it does

1. Reads the `.adoc` file and identifies its topic, type (concept or procedure), and UI interactions.
2. Checks whether the topic suits video: complex concepts, multi-step or cross-product procedures, or long but simple topics. If it doesn't, the skill explains why and stops.
3. Reads the script prompt, template, samples, and writing guidelines.
4. Writes the script and saves it to `Video Scripts/`.

## How to use

```
Create a video script for /path/to/your-file.adoc
```

## Impact

A first draft of a script takes **5 minutes**, compared with about **1 hour** by hand.

## Example output

[Creating Alerts in Management Console](examples/alerts-in-management-console-video-script.md) shows the three-column format: an introduction, 11 numbered steps with narration and on-screen actions, and an outro. Product names are replaced with placeholders.

## What's in this folder

The skill itself lives in [`create-video-script/`](create-video-script/):

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Script workflow and eligibility check |
| `CLAUDE.md` | Project notes for Claude Code |
| `references/` | Video guidelines, script template, prompt, and samples |
| `Video Assets/` | Working copies of the templates and prompt |
| `Video Scripts/` | Example output script |
| `examples/` | A sample generated script |
| `evals/evals.json` | Test prompts for the skill |

## Related skills

- The [video-script-pipeline](../../projects/video-script-pipeline/) project does the same work in bulk, across whole documentation repositories.
