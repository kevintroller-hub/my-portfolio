# Pipeline

This document describes the end-to-end automation flow — from a new bank statement landing in a folder to a finished HTML analysis being written to disk.

---

## Trigger

The pipeline runs on a **cron schedule**: the 5th of each month at 9:00 AM local time. This date is chosen because most credit card statements close in the last days of the previous month and are available within the first few days of the new month.

The trigger is a Claude scheduled task configured to run on the local machine (requires the Claude desktop app to be running). It fires even if no new files are present — Step 1 handles that case.

The pipeline can also be run manually at any time by invoking the `expense-pipeline` skill directly in a Claude session.

---

## Step 1 — Detect What Needs Processing

```
Load pipeline_state.json
  → state.processed_months.VISA   = ["January", "February", ...]
  → state.processed_months.AMEX   = ["January", "February", ...]

List files in VISA/Statements/ and AMEX/Statements/
  → derive month name from each filename
     ("1. January 2027.pdf" → "January", "February_2027.xlsx" → "February")

For each file:
  - Is the month already in processed_months? → skip
  - Does a corresponding HTML already exist in Analysis/? → skip
  - Neither? → add to processing queue

If queue is empty → push notification: "No new statements found." → stop
```

**Why check both conditions?** The state file is the primary record, but checking for the HTML file as well provides a safety net in case the state file gets out of sync (for example, if a previous run was interrupted after generating the HTML but before updating the state).

---

## Step 2 — Process Each Statement

Statements are processed in order: VISA first, then AMEX. Within each card, months are processed chronologically.

### 2a. Load Configuration

```
Read _config/color_palette.json    → CAT_COLORS
Read _config/savings_tips.json     → SAVINGS_TIPS
Read _config/categorization_rules.json → RULES
```

Configuration is loaded once per run, not once per file.

### 2b. Stage the Input File

The raw PDF or XLSX is copied from the user's local filesystem into the processing environment.

### 2c. Parse Transactions

**For PDF statements:**
The PDF is read page by page. The transaction table is identified by its header row (typically: Date, Description, Amount). Each data row is extracted as a record.

**For XLSX statements:**
The file is read with a spreadsheet library. The header row is detected automatically (the pipeline looks for a row containing "Date" or "Fecha"). Data rows below the header are extracted.

**Output of parsing (before categorization):**
```json
[
  { "date": "2027-01-15", "desc": "WHOLE FOODS MARKET", "ars": 143750, "usd": 115.00 },
  { "date": "2027-01-16", "desc": "NETFLIX.COM",        "ars":  22500, "usd":  18.00 }
]
```

### 2d. Categorize Transactions

Each transaction description is matched against the rules in `categorization_rules.json`, using case-insensitive substring matching. The first rule that matches determines the category. If no rule matches, the transaction is assigned to **Other**.

```
"WHOLE FOODS MARKET" → matches "whole foods" → Groceries
"NETFLIX.COM"        → matches "netflix"     → Streaming & Subscriptions
"PURCHASE 203847"    → no match              → Other
```

**Corrections:** If a `corrections.json` file exists (exported from the UI's "move to" feature), those overrides are applied after the automatic categorization step, before any statistics are computed.

### 2e. Update the Data Files

The new month's categorized transactions are appended to `visa_data.json` or `amex_data.json`. These files accumulate the full year — they are never truncated, only extended.

After appending, the following are recomputed for all months in the file:
- Per-category totals per month
- Running monthly averages per category
- Year-to-date totals

### 2f. Generate the Monthly HTML

The monthly HTML is built from the processed data:

```
1. Build the pie chart data block:
   const D = { labels: [...], values: [...], colors: [...] }
   Colors come from CAT_COLORS — never assigned dynamically.

2. Compute stat card values:
   - Total USD for the month
   - Delta vs. monthly average (up/down badge)
   - Top category name and amount

3. Build the monthly overview block:
   - Top 5 categories by spend
   - Savings tip for each (from SAVINGS_TIPS, skipped if category has none)

4. Build category blocks:
   - One block per category with spend
   - Itemized transaction list inside each block

5. Write to: <YEAR>/VISA/Analysis/<Month>_<YEAR>.html
```

**Validation after generation:**
- Exactly one `</body>` and one `</html>` in the file
- All `<canvas>` elements appear before the inline `<script>` block
- Monthly overview block is present

### 2g. Mark as Processed

```
state.processed_months.VISA.append("January")
state.last_run = "2027-01-05T09:03:21Z"
Write pipeline_state.json
```

---

## Step 3 — Regenerate the Annual Dashboard

After all new statements are processed, the annual dashboard is regenerated from scratch using the full accumulated data in `visa_data.json` and `amex_data.json`.

The dashboard is not updated incrementally — it's always rebuilt from the complete data set. This ensures it's always internally consistent, even if a previous month's data was corrected.

**Sections rebuilt:**
- Summary stat cards
- Annual Snapshot block (top 5 categories annually + projected savings)
- Fixed vs. variable pie charts
- Monthly evolution charts (all processed months)
- Annual-by-category table
- Detail-by-month table (with links to individual monthly HTMLs)
- Savings simulator data

**Section order in the DOM:**
```
1. Annual Snapshot
2. Fixed vs. Variable Breakdown
3. Monthly Evolution — USD
4. Annual by Category
5. Top Categories
6. Detail by Month
7. Savings Simulator
```

The inline `<script>` block is always placed at the end of the document, after all section `<div>`s. This is enforced structurally during generation, not by post-processing.

---

## Step 4 — Commit Outputs

All generated and updated files are written back to the user's local filesystem:

- New monthly HTML files (one per processed statement)
- Updated `Dashboard_<YEAR>.html`
- Updated `visa_data.json` and/or `amex_data.json`
- Updated `annual_data.json`
- Updated `pipeline_state.json`

---

## Step 5 — Push Notification

A push notification is sent to the user's device summarizing the run:

```
✅ Expenses 2027: processed January VISA + January AMEX
Month total: $1,840 — top category: Travel & Accommodation
Annual dashboard updated.
```

If only one card had a new statement, the notification reflects that. If the run found nothing to process, the notification says so and exits without further action.

---

## Error Handling

| Situation | Behavior |
|---|---|
| PDF cannot be parsed (scanned image, corrupt file) | Log error to `pipeline_state.json` under `errors[]`. Skip that file. Notify: "Couldn't read [filename] — please attach it manually." |
| AMEX statement missing, VISA present | Process VISA only. AMEX will be picked up on the next scheduled run or manual trigger. |
| Existing HTML found for a month | Skip by default. User can force reprocess by deleting the HTML or passing a `--reprocess` flag. |
| Desktop app not running / folder not accessible | Notify: "Couldn't access Expenses folder. Open Claude Desktop to continue." |

---

## New Year Initialization

When the pipeline runs in January and the new year's folder doesn't exist yet:

```
Create ~/Desktop/Expenses/2027/
Create ~/Desktop/Expenses/2027/VISA/Statements/
Create ~/Desktop/Expenses/2027/VISA/Analysis/
Create ~/Desktop/Expenses/2027/AMEX/Statements/
Create ~/Desktop/Expenses/2027/AMEX/Analysis/
Create ~/Desktop/Expenses/2027/Data/
Write fresh pipeline_state.json (empty processed_months)
```

The previous year's folder is left untouched. The new dashboard will be `Dashboard_2027.html`.
