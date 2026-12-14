# video-script-pipeline

> Back to the [projects index](../README.md) · [portfolio home](../../README.md)

A multi-agent Claude Code pipeline that scans whole documentation repositories, finds the pages that would work well as videos, and writes, reviews, and logs a video script for each one.

Where the [create-video-script](../../skills/create-video-script/) skill writes one script for one page, this pipeline does the same work in bulk, across one, several, or all of your `docs-*` repositories.

## What it does

1. **Sets up the run.** Detects your GitHub folder, discovers the `docs-*` repositories, and asks which ones to process: all, a selection, or a single repo.
2. **Loads the references.** Reads the video guidelines, script template, samples, writing guidelines, and script prompt before any writing.
3. **Analyzes every `.adoc` file** and sorts it into one of three groups:
   - `VIDEO_NEEDED`: a UI procedure with three or more steps
   - `FLAGGED`: mixed content, very short procedures, or possible PII, saved to a dated report for human review
   - `SKIP`: concepts, API references, CLI-only content, or pages already processed
4. **Writes and reviews scripts in parallel.** Script writers draft each script and peer reviewers check it against the format and writing guidelines.
5. **Logs everything** to a tracker CSV for each repository, so there's a full audit trail.
6. **Verifies the run** by checking that the number of scripts matches the tracker entries, and fixes any mismatch.
7. **Saves a completion report** with execution time, results, and next steps.

## Impact

In its first full run, the pipeline analyzed **151 files** and produced **29 complete scripts in 25 minutes**. The same work took **more than 3 weeks** by hand, a **99% reduction** in time. Every script follows the same centralized writing guidelines, because the peer-review agent checks each one against them.

## Script format

Every script uses the same three-column table so the video production team gets a consistent handoff:

| Section | Voice over | Action on screen |
| --- | --- | --- |
| Introduction | Opening narration | Standard CX intro |
| 1, 2, 3… | One step per row | UI instructions for the recording |
| Outro | "Thank you for watching and see you in the next video." | Standard CX outro |

Scripts run 300–400 words, in a conversational, second-person voice, and never include PII.

## Example output

[Creating Alerts in Management Console](examples/alerts-in-management-console-video-script.md) is a script the pipeline generated from a UI procedure, with an introduction, 11 numbered steps, and an outro. Product names are replaced with placeholders.

## How to use

1. Copy this folder anywhere on your computer. The pipeline finds its own references and output folders at runtime.
2. Open the folder in Claude Code.
3. Ask Claude to run the orchestrator:

   ```
   Run the video script pipeline for docs-[product]
   ```

4. Find the results in your copy of the folder:
   - `Video Scripts/[repo-name]/`: the scripts, as `.md` files
   - `Video Logs/[repo-name]/`: the tracker CSV, flagged report, and completion report

## Agents

| Agent | Role |
| --- | --- |
| [`orchestrator`](.claude/agents/orchestrator.md) | Runs the workflow from start to finish and delegates to the other agents |
| [`setup-github`](.claude/agents/setup-github.md) | Detects the GitHub folder, discovers repositories, and asks which to process |
| [`analyze-docs`](.claude/agents/analyze-docs.md) | Classifies each `.adoc` file as `VIDEO_NEEDED`, `FLAGGED`, or `SKIP` |
| [`batch-generate`](.claude/agents/batch-generate.md) | Runs the writing, review, and logging phases in parallel batches |
| [`script-writer`](.claude/agents/script-writer.md) / [`write-script`](.claude/agents/write-script.md) | Write a script from one `.adoc` file |
| [`peer-reviewer`](.claude/agents/peer-reviewer.md) | Checks format and writing guidelines, and edits the script in place |
| [`csv-logger`](.claude/agents/csv-logger.md) | Adds one tracker row for each reviewed script |
| [`verify-workflow`](.claude/agents/verify-workflow.md) | Checks that scripts and tracker entries match |
| [`generate-completion-report`](.claude/agents/generate-completion-report.md) | Writes the end-of-run report |

## What's in this folder

| Path | Purpose |
| --- | --- |
| [`CLAUDE.md`](CLAUDE.md) | Project rules the pipeline follows: workflow steps, detection criteria, and output formats |
| `.claude/agents/` | The 10 agent definitions |
| `references/` | Video guidelines, script template, samples, writing guidelines, and script prompt |
| `tests/` | Evals for each agent |
| `examples/` | A sample script the pipeline generated |
| `Video Scripts/` and `Video Logs/` | Empty output folders. Generated scripts and logs stay on your computer and aren't committed |

## Requirements

- Claude Code
- Your documentation repositories cloned locally under one GitHub folder, named `docs-*`
