# 💳 Expense Analyzer

> A personal finance automation system that turns raw credit card statements into interactive visual dashboards and provides savings recommendations.

![Annual expense dashboard demo with fictional data: yearly totals, top spending categories with savings tips, and fixed versus variable spend charts](docs/assets/demo-preview.gif)

---

## Automates Monthly Expense Analysis

Every month, two credit card statements land in a folder. **Expense Analyzer** picks them up, reads every transaction, categorizes them using a rule-based engine, and produces:

- **A monthly breakdown** per card — pie chart, top categories, itemized list, and savings recommendations
- **An annual spending dashboard** — evolution over time, fixed vs. variable spend, category rankings, and a simulator to project yearly totals

The whole pipeline runs automatically on the 5th of each month via a Claude scheduled task. No manual steps required after dropping the PDF.

---

## Key Features

- **Config-driven categorization** — rules, colors, and recommendation texts live in JSON files, not in code. Changing a category color means editing one line.
- **14 spending categories** with canonical colors that stay consistent across every chart and every file
- **Savings tips per category** — each monthly report suggests concrete ways to reduce spend in that category
- **Year-over-year structure** — each year gets its own folder; the system creates the next year's scaffold automatically in January
- **Fully local** — all data stays on your machine. No cloud storage, no third-party APIs beyond the AI processing step.
- **Zero-dependency output** — the generated HTML files are self-contained and open in any browser with no server needed

---

## Pipeline Overview

```
You drop a PDF into:
  Expenses/2027/VISA/Statements/

              ↓  (5th of the month, 9 AM)

Claude scheduled task fires
  → Detects unprocessed statements
  → Reads and parses transactions from the PDF
  → Applies categorization rules
  → Generates monthly HTML analysis
  → Updates annual spending dashboard
  → Sends push notification: "January analysis ready ✓"
```

For a detailed breakdown, see [docs/pipeline.md](docs/pipeline.md).

---

## Project Structure

```
expense-analyzer/
│
├── _config/                        # Global configuration — edit here, not in code
│   ├── color_palette.json          # Canonical color per category (14 categories)
│   ├── savings_tips.json           # Recommendation texts + estimated savings %
│   └── categorization_rules.json  # Keyword matching rules for transaction parsing
│
├── <YEAR>/                         # One folder per year (created automatically)
│   ├── VISA/
│   │   ├── Statements/             # Input: raw PDFs/XLSX from the bank
│   │   └── Analysis/               # Output: generated monthly HTML files
│   ├── AMEX/
│   │   ├── Statements/
│   │   └── Analysis/
│   ├── Data/
│   │   ├── visa_data.json          # Accumulated transaction data
│   │   ├── amex_data.json
│   │   ├── annual_data.json        # Aggregated stats for the annual view
│   │   └── pipeline_state.json     # Tracks which months have been processed
│   └── Dashboard_<YEAR>.html       # Annual spending dashboard
│
├── demo/                           # Sample files with fictional data
│   ├── sample_data.json
│   ├── January_2027_demo.html      # January monthly analysis (demo)
│   ├── August_2027_demo.html       # August monthly analysis (demo)
│   └── Annual_2027_demo.html       # Annual dashboard (demo)
│
└── docs/
    ├── architecture.md
    ├── pipeline.md
    └── data-model.md
```

---

## Tech Stack

| Layer | Tool |
|---|---|
| AI processing engine | Claude (Anthropic) — reads PDFs, categorizes transactions, generates HTML |
| Automation trigger | Claude scheduled task (cron, runs on local machine via desktop app) |
| Output format | Self-contained HTML + Chart.js (no build step) |
| Config format | JSON |
| Data persistence | JSON files on local filesystem |
| Languages | Python (data processing scripts), HTML/CSS/JS (output) |

---

## Design Decisions

**Why not a database?** The data volume (12 months × ~200 transactions) doesn't justify the overhead. JSON files are readable, diffable, and easy to back up.

**Why HTML output instead of a web app?** The files need to be openable without a running server, shareable by email, and permanent. A self-contained HTML file satisfies all three.

**Why config files instead of hardcoded values?** Colors, tip texts, and categorization rules change more often than the pipeline logic. Separating them means updating a rule doesn't require touching the code.

**Why a scheduled task instead of a file-watcher?** File-watchers require a persistent background process. A scheduled task fires, does its work, and exits — simpler, more reliable, and doesn't consume resources when idle.

---

## Explore the Demo

The `demo/` folder contains sample files generated with fictional transaction data. Open them live in your browser:

- [Annual dashboard (2027 demo)](https://kevintroller-hub.github.io/my-portfolio/projects/expense-analyzer/demo/Annual_2027_demo.html)
- [January monthly analysis (demo)](https://kevintroller-hub.github.io/my-portfolio/projects/expense-analyzer/demo/January_2027_demo.html)
- [August monthly analysis (demo)](https://kevintroller-hub.github.io/my-portfolio/projects/expense-analyzer/demo/August_2027_demo.html)

---

## Status

This is a personal project built for my own use. It is not packaged as a general-purpose tool.

**Working:** Full pipeline for VISA and AMEX statements in PDF and XLSX format, annual spending dashboard, monthly automated processing, push notifications.

**Planned:** Month-vs-previous-month comparison view, budget targets per category, multi-currency normalization improvements.

---

## Author

Built by Kevin — Staff Technical Writer. This project sits at the intersection of my technical writing work (documentation, structured information design) and personal interest in AI-assisted automation.
