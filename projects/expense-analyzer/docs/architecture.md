# Architecture

This document describes the structural design of the Expense Analyzer — how the components fit together and why they're organized the way they are.

---

## System Overview

The Expense Analyzer has three distinct layers:

```
┌─────────────────────────────────────────────────┐
│  INPUT LAYER                                    │
│  Raw bank statements (PDF, XLSX)                │
│  Dropped manually into Statements/ folders      │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  PROCESSING LAYER                               │
│  Claude scheduled task + expense-pipeline skill │
│  Reads config → parses → categorizes → renders  │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│  OUTPUT LAYER                                   │
│  Self-contained HTML files                      │
│  Monthly analyses + annual dashboard            │
└─────────────────────────────────────────────────┘
```

The processing layer is stateless between runs — it reads all its instructions from `_config/` and all its data state from `Data/pipeline_state.json`. This means it can be re-run safely at any time without side effects.

---

## Folder Design

### Why `_config/` lives at the root, not inside a year folder

Configuration (category colors, recommendation texts, matching rules) doesn't change year-to-year. If the color for "Groceries" changes, that change should apply consistently across 2026, 2027, and future years without touching year-specific folders.

Keeping config at the root also makes it easy to audit: everything that controls the system's behavior is in one place.

### Why each year gets its own folder

Credit card statements are inherently yearly — they reset in January, and the annual analysis covers exactly one calendar year. Separating by year:

- Keeps the folder size manageable
- Makes it obvious which files belong to which reporting period
- Allows the previous year's data to remain untouched when January processing begins

### Why `Statements/` and `Analysis/` are separate subfolders

`Statements/` contains **inputs** — files that the user places there and the system reads but never modifies. `Analysis/` contains **outputs** — files that the system generates and the user reads but never modifies manually.

This separation makes the data flow immediately legible: if something is in `Statements/`, it's raw; if it's in `Analysis/`, it's processed.

---

## Configuration Files

### `_config/color_palette.json`

Defines the canonical color for each of the 14 spending categories. This is the single source of truth — the pipeline reads it at the start of every run, and all generated charts use these values.

Having a canonical palette solves a problem that arises in systems that assign colors dynamically: if two months happen to rank categories in different orders, the same category ends up with different colors in different charts, making visual comparison impossible.

### `_config/savings_tips.json`

Contains the recommendation text shown per category in monthly reports, along with an estimated savings percentage used to calculate projected annual savings. Separating this from the pipeline code means updating a tip text requires no code change.

### `_config/categorization_rules.json`

Keyword-based matching rules applied to raw transaction descriptions. Rules are ordered — the first match wins. This file is the place to add a new merchant, correct a miscategorization, or handle bank-specific description formats.

---

## Data Files

### `Data/pipeline_state.json`

Tracks which months have already been processed for each card. The pipeline reads this at the start of every run to determine what's new. It's also the place where processing errors are logged (for example, a PDF that couldn't be parsed).

### `Data/visa_data.json` and `Data/amex_data.json`

Accumulated transaction records for the year, organized by month. The pipeline appends new months to these files; it never rewrites historical months unless the user explicitly requests a reprocess.

### `Data/annual_data.json`

Aggregated statistics derived from the two card data files: annual totals, per-category rankings, monthly evolution, and fixed vs. variable spend split. Regenerated every time a new month is processed.

---

## Output Files

### Monthly HTML (`Analysis/<Month>_<YEAR>.html`)

Each file is a self-contained document that includes:

- An embedded Chart.js pie chart showing spending by category for that month
- A diagnostic overview block with the top categories, amounts, comparison to monthly average, and savings recommendations
- An itemized transaction list grouped by category

The file has no external dependencies — it loads Chart.js from a CDN but can be served from any location, opened from a local filesystem, or emailed as an attachment.

### Annual Dashboard (`Dashboard_<YEAR>.html`)

A richer dashboard that aggregates all processed months. Sections include:

1. **Summary cards** — annual total, variable spend, top category
2. **Annual Snapshot** — top 5 categories with savings recommendations and projected annual savings
3. **Fixed vs. Variable** — pie charts splitting spend by type
4. **Monthly Evolution** — line/bar charts showing USD spend per month
5. **Annual by Category** — ranked table with per-month breakdown on click
6. **Top Categories** — visual ranking
7. **Detail by Month** — table linking to individual monthly analyses
8. **Savings Simulator** — adjustable sliders to project spend scenarios

---

## Processing Pipeline

See [pipeline.md](pipeline.md) for the step-by-step flow.

---

## Key Implementation Constraints

**DOM ordering rule:** `<script>` blocks that reference a `<canvas>` element must appear after that element in the document. Any section reordering must respect this — extracting the script block separately before moving sections is mandatory.

**Color consistency across files:** Colors are never computed or assigned dynamically at render time. They're read from `color_palette.json` during generation and written as static hex values into the HTML. This ensures a category always has the same color in every chart in every file.

**No stray closing tags:** A `</body></html>` embedded mid-document causes browsers to stop parsing before the main script, resulting in charts that silently fail to render. The pipeline verifies that exactly one `</body>` and one `</html>` appear in each generated file, both at the end.
