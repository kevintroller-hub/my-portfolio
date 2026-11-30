---
name: generate-completion-report
author: [your-name]
description: >
  Generate the completion report for a workflow run and save it as a local .md file.
  Run at the end of every run after verify-workflow, or when the user asks for a
  summary of what happened.
---

# Generate Completion Report Skill

Generate a completion report at the end of every workflow run and save it as a local `.md` file.

## Usage

```
/generate-completion-report [run-data] [skill-folder-path] [mode]
```

**Parameters:**
- `run-data`: JSON object containing all workflow execution data
- `skill-folder-path`: Full path to this workflow folder (used to resolve all relative paths)
- `mode`: Report mode ("single" or "multiple")

**Returns:** Local file path of the saved completion report

---

## Report Output

### Single Repository Run
- **File name:** `completion-report-[repo-name]-[YYYY-MM-DD-HHMM].md`
- **Saved to:** `[skill-folder]/Video Logs/[repo-name]/completion-report-[YYYY-MM-DD-HHMM].md`

### Multiple Repository Run
- **Summary file:** `[skill-folder]/Video Logs/completion-report-[YYYY-MM-DD-HHMM].md`
- **Per-repo files:** `[skill-folder]/Video Logs/[repo-name]/completion-report-[YYYY-MM-DD-HHMM].md`

> Users can optionally upload these `.md` files to Google Docs manually if needed.

---

## Required Report Structure

Every completion report MUST include these sections in exact order:

### 1. Header
```markdown
# Video Script Workflow - Completion Report

**Run Date:** 2026-04-10  
**Run Time:** 14:30:00  
**Report Generated:** 2026-04-10 15:45:23
```

### 2. Configuration
```markdown
## Configuration

**GitHub Folder:** /Users/username/Documents/GitHub/  
**Workflow Mode:** Single Repository  
**Repository:** docs-product-a  
**User:** [username]
```

### 3. Execution Summary
```markdown
## Execution Summary

**Start Time:** 2026-04-10 14:30:00  
**End Time:** 2026-04-10 15:45:00  
**Total Execution Time:** 1 hour, 15 minutes, 0 seconds
```

### 4. Repositories Processed
```markdown
## Repositories Processed

**Total Repositories:** 1

- docs-product-a
```

### 5. Analysis Results

#### Overall Statistics Table
```markdown
## Analysis Results

### Overall Statistics

| Metric | Count | Percentage |
|--------|-------|------------|
| Total Files Analyzed | 152 | 100.0% |
| Scripts Published | 42 | 27.6% |
| Files Flagged | 8 | 5.3% |
| Files Skipped | 102 | 67.1% |
```

#### Per-Repository Breakdown
```markdown
### Per-Repository Breakdown

#### docs-product-a

| Metric | Count |
|--------|-------|
| Files Analyzed | 152 |
| Scripts Published | 42 |
| Files Flagged | 8 |
| Files Skipped | 102 |

**Output Locations:**
- Tracker CSV: `[skill-folder]/Video Logs/docs-product-a/video-script-tracker.csv`
- Flagged: `[skill-folder]/Video Logs/docs-product-a/flagged-report-2026-04-10.csv`
```

### 6. Verification Status

```markdown
## Verification Status

### Published Scripts vs CSV Entries

| Repository | Scripts Generated | CSV Entries | Status |
|------------|------------------|-------------|--------|
| docs-product-a | 42 | 42 | ✅ Match |

### Flagged Reports

| Repository | Flagged Files | Report Exists | Status |
|------------|---------------|---------------|--------|
| docs-product-a | 8 | Yes | ✅ Created |
```

### 7. Script Quality Metrics

```markdown
## Script Quality Metrics

### Format Compliance

- ✅ All scripts use 3-column table format
- ✅ All scripts have Introduction → numbered rows → Outro
- ✅ All scripts use Standard CX intro/outro
- ✅ All Voice over columns contain 300-400 words
- ✅ All Action on screen columns have UI instructions
- ✅ All Outro Voice over text is exactly: "Thank you for watching and see you in the next video."

### Word Count Distribution

| Word Count Range | Scripts | Percentage |
|------------------|---------|------------|
| 250-299 words | 5 | 11.9% |
| 300-349 words | 18 | 42.9% |
| 350-400 words | 16 | 38.1% |
| 401+ words | 3 | 7.1% |

**Average word count:** 347 words
```

### 8. Output Summary

```markdown
## Output Summary

### Generated Scripts

**Video Scripts Generated:** 42  
**Flagged Reports:** 1 file  
**Tracker CSV:** 1 file (152 entries)  
**Completion Report:** 1 file

### Script File Locations

| Video Script | Local File Path |
|---|---|
| [team-name] - Product A - deploy-application | [skill-folder]/Video Scripts/docs-product-a/[team-name] - Product A - deploy-application-video-script.md |
| ... | ... |
```

### 9. Next Steps

```markdown
## Next Steps

### Immediate Actions

- [ ] Review 8 flagged files in `[skill-folder]/Video Logs/docs-product-a/flagged-report-2026-04-10.csv`
- [ ] Verify script quality for 3 scripts over 400 words
- [ ] Review published scripts via the Google Doc links in Section 8

### Recommended Actions

- [ ] Share local script files with video production team (or upload to Google Docs manually)
- [ ] Update tracker CSV with production status
- [ ] Schedule video recording sessions
- [ ] Archive completion report for workflow records
```

### 10. Issues and Warnings

```markdown
## Issues and Warnings

✅ No issues detected

OR

⚠️ **Warnings:**
- 3 scripts exceed 400-word limit (see Word Count Distribution)
- 8 files require human review (see Flagged Reports)

❌ **Errors:**
- None
```

### 11. Workflow Statistics

```markdown
## Workflow Statistics

### Performance Metrics

**Analysis Phase:** 2 minutes, 30 seconds  
**Script Generation Phase:** 18 minutes, 15 seconds  
**Peer Review Phase:** 12 minutes, 40 seconds  
**CSV Logging Phase:** 45 seconds  
**Verification Phase:** 1 minute, 10 seconds

### Batch Execution

**Script Generation Batches:** 6  
**Scripts per Batch (avg):** 7  
**Peer Review Batches:** 5  
**Scripts per Batch (avg):** 8.4
```

### 12. Report Metadata

```markdown
## Report Metadata

**Generated by:** Claude Code Video Workflow Orchestrator  
**Workflow Version:** 3.0  
**Claude Model:** Sonnet 4.6  
**Skills Used:** `/setup-github`, `/analyze-docs`, `/write-script`, `/batch-generate`, `/verify-workflow`
```

---

## Formatting Requirements

### Markdown Structure
- Use `#` for main heading
- Use `##` for section headings
- Use `###` for subsection headings
- Use `####` for repository names in breakdowns

### Tables
- Use markdown table syntax with proper alignment
- Include header row
- Use consistent column widths

### Lists
- Use bullet points (`-`) for unordered lists
- Use checkboxes (`- [ ]`) for action items
- Use numbered lists for sequential steps

### Status Emojis
- ✅ for success/completion
- ❌ for failure/error
- ⚠️ for warning/attention needed
- 🔄 for in-progress/pending

### Date/Time Format
- **Dates:** YYYY-MM-DD
- **Times:** HH:MM:SS (24-hour format)
- **Durations:** "X hours, Y minutes, Z seconds" (human-readable)

### Numbers and Units
- Show actual values (no placeholders like "TBD" or "N/A")
- Include units for file sizes (KB, MB)
- Show percentages to 1 decimal place (e.g., 27.6%)

---

## Per-Repository Reports

For multiple repository runs, generate per-repository reports with:
- Same structure as above, scoped to single repository
- Omit "Per-Repository Breakdown" section (redundant)
- Focus on repository-specific metrics and Google Doc links
- Publish each as a separate Google Doc

---

## Input Data Structure

The `run-data` parameter must be a JSON object containing:

```json
{
  "configuration": {
    "github_folder": "/path/to/GitHub/",
    "mode": "single|specific|all",
    "repositories": ["docs-product-a"],
    "user": "username"
  },
  "execution": {
    "start_time": "2026-04-10T14:30:00",
    "end_time": "2026-04-10T15:45:00",
    "duration_seconds": 4500
  },
  "analysis": {
    "total_files": 152,
    "video_needed": 42,
    "flagged": 8,
    "skipped": 102,
    "excluded": 0
  },
  "generation": {
    "scripts_created": 42,
    "scripts_reviewed": 42,
    "csv_entries_logged": 42,
    "batches_write": 6,
    "batches_review": 5
  },
  "verification": {
    "published_scripts": 42,
    "csv_entries": 42,
    "flagged_report_exists": true,
    "discrepancies": []
  },
  "performance": {
    "analysis_seconds": 150,
    "generation_seconds": 1095,
    "review_seconds": 760,
    "publishing_seconds": 250,
    "logging_seconds": 45,
    "verification_seconds": 70
  },
  "outputs": {
    "tracker_file": "[skill-folder]/Video Logs/docs-product-a/video-script-tracker.csv",
    "flagged_file": "[skill-folder]/Video Logs/docs-product-a/flagged-report-2026-04-10.csv",
    "script_file_paths": [
      {"title": "[team-name] - Product A - deploy-application", "path": "[skill-folder]/Video Scripts/docs-product-a/[team-name] - Product A - deploy-application-video-script.md"}
    ]
  }
}
```

---

## Report Generation Process

1. **Gather all workflow data** — Collect statistics, timestamps, file counts, script file paths
2. **Calculate metrics** — Percentages, averages, durations, distributions
3. **Validate completeness** — Ensure all 12 sections have data
4. **Generate markdown** — Follow exact format structure above
5. **Save to local file** — Write the `.md` report to `[skill-folder]/Video Logs/[repo-name]/completion-report-[YYYY-MM-DD-HHMM].md`
6. **Display to user** — Print the local file path and a summary to the terminal
7. **Return file path** — Provide the local path for user reference

---

## Error Handling

If the file cannot be saved, log the error, display the full report content in the terminal so the user can copy it manually, and return an error status.

---

## Do NOT

- Leave any section blank or use placeholder text (TBD, N/A, etc.) — all 12 sections must contain real values calculated from actual run data
- Generate the report before verify-workflow has confirmed data integrity — the report should reflect verified reality, not unvalidated counts

