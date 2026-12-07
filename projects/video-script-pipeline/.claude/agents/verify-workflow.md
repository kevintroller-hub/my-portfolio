---
name: verify-workflow
author: [your-name]
description: >
  Verify script file count matches CSV entries and flagged reports exist when needed.
  Run after batch-generate and before generate-completion-report, or when the user asks
  to verify it.
---

# Verify Workflow Skill

Post-execution verification: confirm data integrity across all generated outputs so the completion report reflects reality, not intent.

## Usage

```
/verify-workflow [repo-name] [skill-folder-path] [analysis-results]
```

**Parameters:**
- `repo-name`: Repository name (e.g., "docs-product-a") or "all" for multiple repos
- `skill-folder-path`: Full path to this workflow folder (used to resolve all relative paths)
- `analysis-results`: JSON object with analysis and generation results

**Returns:** JSON object with verification results:
```json
{
  "csv_verification": {
    "status": "pass|fail",
    "generated_scripts": 42,
    "csv_entries": 42,
    "discrepancies": []
  },
  "flagged_report_verification": {
    "status": "pass|fail",
    "flagged_files": 8,
    "report_exists": true,
    "report_path": "[skill-folder]/Video Logs/docs-product-a/flagged-report-2026-04-10.csv"
  },
  "completion_report_verification": {
    "status": "pass|fail",
    "data_prepared": true,
    "required_sections": 12
  },
  "overall_status": "pass|fail",
  "issues": []
}
```

---

## Verification Steps

### Step 1: CSV Completeness Verification

**Purpose:** Ensure the number of generated script files matches the number of CSV entries with "Script created" status.

**Process:**

1. **Count generated script entries:**
   - Read `[skill-folder]/Video Logs/[repo-folder]/video-script-tracker.csv`
   - Count rows with status "Script created" that have a non-empty Script file path in column E
   - Record count

2. **Count CSV entries:**
   - Count all rows with status "Script created"
   - Record count

3. **Compare counts:**
   - If counts match: verification passes ✅
   - If counts do not match: identify discrepancy ❌

4. **Handle discrepancies:**

   **Scenario A: Missing CSV entries (scripts generated but not logged)**
   - Identify generated script files without corresponding CSV entries
   - For each missing entry, log a warning — the orchestrator must re-run the CSV logger with the missing metadata
   - Log action: "Found X generated scripts missing from CSV"

   **Scenario B: Orphaned CSV entries (CSV entries without a script file path)**
   - Identify CSV entries where the Script file path column is empty or invalid
   - Log these as warnings for manual correction
   - Log action: "Found X CSV entries missing script file path"

5. **Re-verify after corrections:**
   - Re-count published scripts and CSV entries
   - Confirm counts now match
   - If still mismatched, log as workflow failure

**CSV Entry Format:**
```csv
Docs repo folder,adoc file name,Video name,Short description,Script file path,Status,Date logged
docs-product-a,deploy-app.adoc,Deploy Application,[team-name] how to deploy applications,/path/to/Video Scripts/docs-product-a/[team-name] - Product A - deploy-app-video-script.md,Script created,2026-04-10
```

**Required Columns:**
1. Docs repo folder (repository name)
2. adoc file name (source file name only)
3. Video name (descriptive title)
4. Short description (1-2 sentences)
5. Script file path (full local path to the approved .md script file)
6. Status ("Script created" for published scripts, "No video" for skipped files)
7. Date logged (YYYY-MM-DD format)

---

### Step 2: Flagged Report Verification

**Purpose:** If ANY files were flagged during analysis, ensure the flagged report exists and contains all flagged files.

**Process:**

1. **Check analysis results:**
   - If `flagged_files` count > 0, flagged report is REQUIRED
   - If `flagged_files` count = 0, skip this verification (report not needed)

2. **Verify report exists:**
   - Check for file at `[skill-folder]/Video Logs/[repo-name]/flagged-report-[YYYY-MM-DD].csv`
   - If file does not exist: verification fails ❌
   - If file exists: proceed to content verification

3. **Verify report content:**
   - Read flagged report CSV
   - Count entries (excluding header row)
   - Compare count to `flagged_files` count from analysis
   - Verify CSV has required columns: `.adoc file | Path | Reason`

4. **Handle missing report:**
   - If report is missing but files were flagged:
     - Create flagged report immediately
     - Retrieve list of flagged files from analysis results
     - Write CSV with header row and all flagged entries
     - Save to `[skill-folder]/Video Logs/[repo-name]/flagged-report-[YYYY-MM-DD].csv`
     - Log action: "Created missing flagged report with X entries"

5. **Report format:**
   ```csv
   .adoc file,Path,Reason
   mixed-content.adoc,/path/to/repo/modules/ROOT/pages/mixed-content.adoc,Mixed content - unclear if focused video possible (10 paragraphs concept + 2 UI steps)
   short-procedure.adoc,/path/to/repo/modules/ROOT/pages/short-procedure.adoc,Very short procedure (only 2 steps) - may not justify full video
   ```

A missing flagged report when files were flagged means human reviewers won't know what needs their attention — treat it as a workflow failure and create the report before continuing.

---

### Step 3: Completion Report Data Preparation

**Purpose:** Verify all data needed for the completion report is available and prepared before generation.

**Process:**

1. **Confirm Video Logs folder structure exists:**
   - Check `[skill-folder]/Video Logs/[repo-name]/` exists
   - If not, create directory structure
   - Log action if created

2. **Prepare report data:**
   - Gather all statistics (files analyzed, scripts published, flagged, skipped)
   - Calculate execution time (end_time - start_time)
   - Collect all file counts and script file paths
   - Compile performance metrics (analysis time, generation time, review time, publishing time)
   - Calculate percentages and averages

3. **Validate all required sections have data:**
   - Section 1: Header (date, time, timestamp) ✅
   - Section 2: Configuration (GitHub folder, mode, repos, user) ✅
   - Section 3: Execution Summary (start, end, duration) ✅
   - Section 4: Repositories Processed (count, list) ✅
   - Section 5: Analysis Results (statistics, breakdown) ✅
   - Section 6: Verification Status (CSV match, flagged reports) ✅
   - Section 7: Script Quality Metrics (format, word counts) ✅
   - Section 8: Output Summary (generated scripts, local file paths) ✅
   - Section 9: Next Steps (actions) ✅
   - Section 10: Issues and Warnings (list or "No issues") ✅
   - Section 11: Workflow Statistics (performance, batches) ✅
   - Section 12: Report Metadata (version, model, config) ✅

4. **Flag any missing data:**
   - If any required data is missing, log warning
   - Attempt to calculate or infer missing values
   - If critical data unavailable, mark verification as failed

---

## Verification Matrix

| Check | Pass Criteria | Fail Criteria | Action on Fail |
|-------|---------------|---------------|----------------|
| CSV Completeness | Published script count = CSV entry count | Counts mismatch | Log missing entries for re-run |
| Script file paths | All "Script created" entries have valid file paths | Empty or invalid path | Log as warning for manual correction |
| Flagged Report Exists | Report exists if files flagged | Report missing when files flagged | Create report with all flagged files |
| Flagged Report Content | Entry count matches flagged count | Entry count mismatch | Regenerate report with correct entries |
| Completion Data Prepared | All 12 sections have data | Missing critical data | Attempt to calculate/infer; log warning if impossible |
| Folder Structure | Video Logs/[repo]/ exists | Directory missing | Create directory structure |

---

## Output Format

Return structured JSON with detailed verification results:

```json
{
  "csv_verification": {
    "status": "pass",
    "generated_scripts": 42,
    "csv_entries": 42,
    "discrepancies": [],
    "actions_taken": []
  },
  "flagged_report_verification": {
    "status": "pass",
    "flagged_files": 8,
    "report_exists": true,
    "report_path": "[skill-folder]/Video Logs/docs-product-a/flagged-report-2026-04-10.csv",
    "entry_count": 8,
    "actions_taken": []
  },
  "completion_report_verification": {
    "status": "pass",
    "data_prepared": true,
    "required_sections": 12,
    "missing_data": [],
    "folder_structure_verified": true
  },
  "overall_status": "pass",
  "issues": [],
  "warnings": [],
  "actions_taken": [
    "Verified CSV completeness: 42 published scripts = 42 CSV entries",
    "Verified flagged report exists with 8 entries",
    "Prepared completion report data for 12 sections"
  ]
}
```

---

## Error Handling

### Critical Failures (Workflow Failure)

- CSV completeness check fails and cannot be corrected
- Flagged report missing when files were flagged and cannot be created
- Completion report data cannot be prepared (missing critical data)

### Non-Critical Issues (Warnings)

- Missing script file paths on individual entries (manual correction needed)
- Minor data discrepancies that can be automatically corrected
- Missing optional metadata
- Performance metrics unavailable

### Automatic Corrections

The verification skill should automatically correct:
- Missing flagged report (create it)
- Missing folder structure (create directories)

Only fail verification if automatic correction is impossible. If you can fix it, fix it and log what you did.

---

## Do NOT

- Skip creating the flagged report just because it's missing — create it from the analysis results and log the action
- Mark verification as failed for issues you can automatically correct (missing folders, missing flagged report when analysis data is available)
- Report a count match as passing if any "Script created" CSV entries have an empty or invalid script file path — those are orphaned entries that need correction
