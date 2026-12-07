# Video Script Generator — Project Guidelines

## Project overview

This project automates the creation of video scripts from AsciiDoc (`.adoc`) documentation files. An orchestrator agent scans documentation repositories, identifies content that would benefit from a video (specifically UI procedures), and delegates to specialist subagents that write, review, and log each script. All scripts are saved as local `.md` files and tracked in a central `video-script-tracker.csv` file. Scripts can optionally be uploaded to Google Docs manually.

The workflow supports three modes of operation:
- **All repositories:** Process all documentation repositories in one run
- **Specific repositories:** Process a user-selected subset of repositories
- **Single repository:** Process one repository (ideal for testing or focused updates)

The goal is to produce high-quality, on-brand video scripts at scale, following established video and writing guidelines, without manual triage of every documentation file.

---

## Skill folder path

The **skill folder** is the folder containing this `CLAUDE.md` file and the `.claude/` directory. At runtime, the orchestrator determines this path and passes it to every subagent as `skill-folder-path`. All relative paths in this workflow (e.g., `[skill-folder]/references/`, `[skill-folder]/Video Scripts/`, `[skill-folder]/Video Logs/`) are resolved against this folder.

This design makes the workflow portable: any user can clone or copy this folder to any location and the workflow will find all its reference files and write all outputs correctly.

---

## GitHub folder configuration

Use the `/setup-github` skill to automatically detect or configure the GitHub folder path, discover documentation repositories, and prompt for repository selection.

**Skill:** `/setup-github`  
**Returns:** GitHub folder path, discovered repositories list, user selection (All/Specific/Single)

**Summary:** The skill uses an automatic detection strategy that:
1. Checks for saved configuration in `[skill-folder]/.config` file
2. Searches common locations (macOS/Linux/Windows)
3. Validates candidates (must have ≥3 `docs-*` repos)
4. Presents detection results and prompts for confirmation
5. Discovers all `docs-*` repositories (excluding 4 excluded folders)
6. Prompts for selection mode: All (A) | Specific (B) | Single (C)
7. Optionally saves path to `[skill-folder]/.config` for future runs

**Excluded folders (never processed):**
- `docs-internal-tools`
- `docs-sandbox`
- `docs-site-playbook`
- `docs-release-notes`

See `.claude/agents/setup-github.md` for complete documentation.

---

## Folder structure

### Documentation repositories

All documentation repositories are cloned locally under a single GitHub parent folder. The exact path varies by user and is configured at runtime.

**Structure example:**
```
[GitHub-folder]/
  ├── docs-product-d/
  ├── docs-product-b/
  └── [other docs-* folders...]
      └── **/*.adoc
```

**Repository pattern:** `docs-*` (e.g., `docs-product-a`, `docs-product-b`)  
**Discovery:** Orchestrator scans GitHub folder for `docs-*` directories at runtime

### Excluded folders

The following folder patterns must **never** be scanned or processed, even if they exist in the GitHub folder:

**Excluded by name (exact match):**
- `docs-internal-tools`
- `docs-sandbox`
- `docs-site-playbook`
- `docs-release-notes`

**Why excluded:** These folders do not contain documentation content relevant to video script generation.

**Implementation:**
1. When discovering repositories, skip any folder that matches the excluded list
2. When Option A (All repositories) is selected, process all discovered `docs-*` repositories except these 4
3. These excluded folders should never appear in the selection list presented to the user
4. If a user explicitly requests an excluded repository (Option C), warn them it's excluded and prompt for a different selection

### Reference files and outputs

All reference materials and generated outputs are organized as follows:

```
[skill-folder]/                                # This workflow folder (portable location)
  ├── CLAUDE.md                                # This file — project rules
  ├── .claude/                                 # Agents and skills
  │     └── agents/
  │           ├── orchestrator.md
  │           ├── script-writer.md
  │           ├── peer-reviewer.md
  │           ├── csv-logger.md
  │           ├── setup-github.md
  │           ├── analyze-docs.md
  │           ├── write-script.md
  │           ├── batch-generate.md
  │           ├── verify-workflow.md
  │           └── generate-completion-report.md
  ├── tests/                                   # Evals for all agents
  │     ├── setup-github-evals.json
  │     ├── analyze-docs-evals.json
  │     ├── write-script-evals.json
  │     ├── batch-generate-evals.json
  │     ├── verify-workflow-evals.json
  │     └── generate-completion-report-evals.json
  ├── references/                              # Reference materials (read-only)
  │     ├── video-guidelines.md
  │     ├── video-script-template.md
  │     ├── video-script-samples.md
  │     ├── cx-writing-guidelines.md
  │     └── video-script-prompt.md
  ├── Video Scripts/                           # Generated video scripts (permanent deliverables)
  │     ├── docs-product-d/
  │     ├── docs-product-b/
  │     └── [one folder per processed repository...]
  │           └── [team-name] - [repo-name] - [topic]-video-script.md
  └── Video Logs/                              # Tracking files organized by repository
        ├── docs-product-d/
        │     ├── video-script-tracker.csv
        │     └── flagged-report-[date].csv
        ├── docs-product-a/
        │     ├── video-script-tracker.csv
        │     └── flagged-report-[date].csv
        └── [one folder per processed repository...]
```

**Note:** The `Video Scripts/` folder contains the permanent script `.md` files. The local file path is logged in the tracker CSV. Users can optionally upload scripts to Google Docs manually.

> **Important:** Before starting any run, the orchestrator must load all five reference files from `[skill-folder]/references/` into its context. The `Video Scripts/` and `Video Logs/[repo-name]/` folders are created automatically on the first run for each repository.

---

## Workflow steps

The orchestrator follows these steps in order for every run:

0. **Configure GitHub folder path and discover repositories.**

   Invoke `/setup-github` skill to:
   - Auto-detect or configure GitHub folder path
   - Discover all `docs-*` repositories (excluding 4 excluded folders)
   - Prompt user for repository selection (All/Specific/Single)
   
   Skill returns:
   - GitHub folder path
   - List of discovered repositories
   - User-selected repositories
   - Selection mode (all/specific/single)

**IMPORTANT:** Do not proceed with any file scanning or processing until the user provides their selection. This step is mandatory for every run.

**TIME TRACKING:** Record the start time (timestamp) immediately after the user confirms their repository selection. This will be used to calculate total execution time in step 8.

1. **Load reference files.** Read all five reference files from `[skill-folder]/references/` into context:
   - `video-guidelines.md`
   - `video-script-template.md`
   - `video-script-samples.md`
   - `cx-writing-guidelines.md`
   - `video-script-prompt.md`

2. **Scan documentation repositories.** Based on the user's selection from step 0, recursively walk every `.adoc` file in the selected repository/repositories. Build a queue of all files found.

3. **Analyse each file (Parallel).** Invoke `/analyze-docs [repo-name] [github-folder-path]` to classify all .adoc files. Skill applies video detection criteria and returns three categorized lists:
   - `VIDEO_NEEDED` — clear UI procedure detected, meets video guidelines
   - `FLAGGED` — content is ambiguous; needs human review before proceeding
   - `SKIP` — no video warranted

4. **Handle flagged files.** If ANY files are flagged, you MUST create a flagged report:
   - **Mandatory:** Save all `FLAGGED` files to a dated CSV report at `[skill-folder]/Video Logs/[repo-name]/flagged-report-[YYYY-MM-DD].csv`
   - CSV format with three columns: `.adoc file` | `Path` | `Reason`
   - `.adoc file` column contains just the filename
   - `Path` column contains the full file path
   - `Reason` column contains the flagging reason with any relevant metrics
   - Include a header row
   - This report is REQUIRED even if only 1 file is flagged
   - After creating the report, continue processing `VIDEO_NEEDED` files without waiting for human review

5. **Delegate confirmed video files.** Invoke `/batch-generate [video-needed-files-list] [repo-name] [skill-folder-path] [phase]` to process VIDEO_NEEDED files through four parallel phases:
   
   - **Phase A:** Script generation (4-8 agents per batch) — writes local `.md` files for peer review
   - **Phase B:** Peer review (6-10 agents per batch) — reviews and edits `.md` files in place
   - **Phase C:** CSV logging — logs each approved script with its local file path
   
   Skill handles all batching, parallel execution, and verification. Returns completion status with counts.

6. **Log skipped files.** Add a row to `[skill-folder]/Video Logs/[repo-name]/video-script-tracker.csv` for every `SKIP` file with status "No video" so the full audit trail is maintained.

7. **Verify workflow completeness.** Invoke `/verify-workflow [repo-name] [skill-folder-path] [analysis-results]` to ensure:
   - CSV completeness: Generated script file count matches CSV entry count
   - All "Script created" entries have a valid script file path
   - Flagged reports exist if files were flagged
   - Completion report data is prepared
   
   Skill automatically corrects discrepancies. Returns verification status (pass/fail) with details.

8. **Generate and save completion report.** Invoke `/generate-completion-report [run-data] [skill-folder-path] [mode]` to create a comprehensive completion report with all 12 required sections. Skill saves the report as a local `.md` file.

---

## Completion report format

**MANDATORY:** At workflow completion, generate a comprehensive report using `/generate-completion-report` skill.

**Skill:** `/generate-completion-report [run-data] [skill-folder-path] [mode]`  
**Returns:** Local file path of the saved completion report

**Report output:**
- Saved as a local `.md` file (users can optionally upload to Google Docs manually)
- Single repo: `[skill-folder]/Video Logs/[repo-name]/completion-report-[YYYY-MM-DD-HHMM].md`
- Multiple repos: `[skill-folder]/Video Logs/completion-report-[YYYY-MM-DD-HHMM].md` (summary) + per-repo files

**Report structure:** 12 required sections including Header, Configuration, Execution Summary, Analysis Results, Verification Status, Script Quality Metrics, Output Summary, Next Steps, Issues/Warnings, Workflow Statistics, and Report Metadata.

See `.claude/agents/generate-completion-report.md` for complete format specification and all 12 required sections.

---

## Video detection criteria

Use the `/analyze-docs` skill to classify .adoc files as VIDEO_NEEDED, FLAGGED, or SKIP.

**Skill:** `/analyze-docs [repo-name] [github-folder-path]`  
**Returns:** JSON with three categorized lists (VIDEO_NEEDED, FLAGGED, SKIP)

**Summary:** Files are classified based on:
- **VIDEO_NEEDED:** UI procedures with 3+ steps, task topics, visible UI elements
- **FLAGGED:** Mixed content, very short procedures (1-2 steps), potential PII
- **SKIP:** Conceptual content, API references, CLI-only, already processed

See `.claude/agents/analyze-docs.md` for complete detection criteria and parallel execution strategy.

---

## Subagent roster

The orchestrator delegates to three specialist subagents. Their definition files live in `.claude/agents/`.

### `script-writer`
**Responsibility:** Generates a complete video script for a given `.adoc` file.
**Inputs:** The `.adoc` file content, the video brief from the orchestrator, the skill folder path, and reference files from `[skill-folder]/references/`.
**Output:** A fully formatted video script saved as a local `.md` file under `[skill-folder]/Video Scripts/[repo-folder]/`. This is the permanent deliverable.
**Rules:** 
- Must follow video length guidelines (300-400 words)
- Must follow the exact template format (see "Required script format" section below)
- Must follow CX writing guidelines
- Must not include PII or sensitive product data
- All scripts must use the same 3-column table structure consistently
### `peer-reviewer`
**Responsibility:** Reviews the draft script `.md` file against the CX writing guidelines and validates format compliance. Edits the file in place.
**Inputs:** The local `.md` file path from the script writer, the skill folder path, the CX writing guidelines, the required script format specification.
**Output:** Edits applied directly to the `.md` file; a brief review summary returned to the orchestrator confirming format compliance.
**Rules:** 
- **Format validation (CRITICAL):** Verify script uses exact 3-column table format: `Section | Voice over | Action on screen`
- Check Section column has: `Introduction` → numbered rows → `Outro`
- Verify Action on screen column has: `Standard CX intro` (first row) and `Standard CX outro` (last row)
- Check tone, clarity, sentence length, active voice, and terminology consistency per CX guidelines
- Must not rewrite content that already complies
- If format is incorrect, restructure the entire script to match the template
- Return summary including format validation status
### `csv-logger`
**Responsibility:** Appends one row to `[skill-folder]/Video Logs/[repo-name]/video-script-tracker.csv` after each script is written and reviewed.
**Inputs:** Repo folder name, `.adoc` file name, video name, short description, script file path, status, skill folder path.
**Output:** One new row in the repository-specific `video-script-tracker.csv` with all seven columns populated.
**Rules:**
- Each repository has its own tracker CSV file in `[skill-folder]/Video Logs/[repo-name]/`
- Create the repository folder if it doesn't exist
- Never overwrite existing rows
- **Before logging:** Verify that the script file path is present for any entry with status "Script created". If no path is provided, do not create the CSV entry
- If the CSV file is unreachable, save the row data to a local pending log and retry on the next run

---

## Parallel execution strategy

Use the `/batch-generate` skill to process VIDEO_NEEDED files through three parallel execution phases:
- **Phase A:** Script generation (4-8 agents per batch) — local `.md` files
- **Phase B:** Peer review (6-10 agents per batch) — in-place edits
- **Phase C:** CSV logging (batch operation) — logs local script file paths

**Skill:** `/batch-generate [video-needed-files-list] [repo-name] [skill-folder-path] [phase]`  
**Returns:** JSON with completion status and counts

**Performance:**
- Sequential: ~3-5 hours for 40+ scripts
- Parallel: ~30-40 min (80-90% faster)

See `.claude/agents/batch-generate.md` for complete implementation details and batching strategies.

---

## Required script format

**CRITICAL:** All video scripts MUST use the exact 3-column table format. See `/write-script` skill for complete format specification.

**Skill:** `/write-script [adoc-file-path] [output-path] [repo-name]`  
**Returns:** Confirmation message with script file path and word count

**Mandatory structure:**
- Markdown table: `Section | Voice over | Action on screen`
- Section column: `Introduction` → numbered rows (`1`, `2`, `3`...) → `Outro`
- Action on screen: `Standard CX intro` (first row), UI instructions (middle rows), `Standard CX outro` (last row)
- Voice over: 300-400 words total, conversational tone, second person ("you")
- Outro Voice over text must be exactly: "Thank you for watching and see you in the next video."

**File naming:** `[team-name] - [PRODUCT] - [topic]-video-script.md`

See `.claude/agents/write-script.md` for complete format specification, validation checklist, and quality requirements.

---

## Output file configuration

### Video scripts (local — permanent deliverable)
- **Location:** `[skill-folder]/Video Scripts/[repo-folder]/`
- **Format:** `.md` (markdown file)
- **File naming:** `[team-name] - [PRODUCT] - [topic]-video-script.md`
- **Content structure:** 3-column table format (Section | Voice over | Action on screen)
- **Note:** Users can optionally upload these `.md` files to Google Docs manually.

### Tracking files

**Video script tracker (CSV):**
- **Location:** `[skill-folder]/Video Logs/[repo-folder]/video-script-tracker.csv`
- **Frequency:** One per repository
- **Columns:** `Docs repo folder` | `adoc file name` | `Video name` | `Short description` | `Script file path` | `Status` | `Date logged`
- **Purpose:** Complete audit trail of all analyzed files and generated scripts

**Flagged report (CSV):**
- **Location:** `[skill-folder]/Video Logs/[repo-folder]/flagged-report-[YYYY-MM-DD].csv`
- **Frequency:** One per repository per run (only if files are flagged)
- **Columns:** `.adoc file` | `Path` | `Reason`
- **Purpose:** List of files requiring human review before video decision

**Completion report:**
- **Saved to:** Local `.md` file (users can optionally upload to Google Docs manually)
- **Single repo:** `[skill-folder]/Video Logs/[repo-folder]/completion-report-[YYYY-MM-DD-HHMM].md`
- **Multiple repos:** `[skill-folder]/Video Logs/completion-report-[YYYY-MM-DD-HHMM].md` (summary) + per-repo files
- **Frequency:** One per workflow run
- **Format:** Structured markdown following exact template (see "Completion report format" section)
- **Purpose:** Comprehensive summary of workflow execution, results, and verification status

---

## Important rules for all agents

- **Script format compliance (CRITICAL):** Every script MUST use the exact 3-column table format from video-script-template.md. No exceptions. No variations. Format consistency is mandatory for handoff to video production team. See "Required script format" section for complete specification.
- **GitHub folder path:** Always use the auto-detected or user-confirmed GitHub folder path from step 0a. Never hardcode a specific path. The workflow must be portable across different user systems.
- **Skill folder path:** Always use the runtime-determined skill folder path for all reference files and output locations. Never hardcode `~/Desktop/Video Workflow/` or any other absolute path.
- **Repository discovery:** Dynamically discover `docs-*` repositories in the detected/configured GitHub folder. Never rely on a hardcoded list. The number and names of repositories will vary by user.
- **Exclusion enforcement:** Always exclude the 4 specified folders (docs-internal-tools, docs-sandbox, docs-site-playbook, docs-release-notes) from discovery and processing, regardless of the user's GitHub folder content.
- **Repository scope:** Always honor the user's repository selection from step 0c. Never scan or process repositories that were not selected. When Option C (single repository) is chosen, all outputs must be scoped to that repository only.
- **Time tracking:** Record the start time immediately after the user confirms repository selection (step 0c) and calculate the elapsed time when generating the final completion report (step 8). Always report execution time in the final summary to help users understand workflow performance.
- Always read the reference files before taking any action. Never rely on assumptions about the guidelines.
- Never create a script file or CSV row for a file with `SKIP` status (except the audit log row).
- Never include customer names, email addresses, account IDs, or any PII in a script.
- If a file write fails, log the error and continue to the next file. Do not halt the entire run.
- Prefer short, focused scripts over comprehensive ones. One video per distinct procedure.
- If a single `.adoc` file contains multiple distinct UI procedures, create one script per procedure and log each separately.
- **CSV integrity rule:** Never log a CSV entry before verifying the script file was successfully saved to disk. The CSV is an audit trail — entries must reflect actual generated files, not intended ones.
- **Mandatory verification:** After all script generation completes, verify that generated script file count matches CSV entry count for each repo folder. If counts mismatch, investigate and correct before considering the workflow complete.
- **Flagged report requirement:** If ANY files are flagged during analysis, you MUST create a dated flagged report file (`flagged-report-[YYYY-MM-DD].csv`). This is not optional. Verify the report exists before completing the workflow. A missing flagged report is a workflow failure.
- **Completion report requirement (MANDATORY):** At the end of every workflow run, you MUST generate and save a completion report as a local `.md` file. A missing completion report is a workflow failure.
