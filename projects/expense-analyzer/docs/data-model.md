# Data Model

This document describes the structure and purpose of every data file in the system.

---

## Configuration Files (`_config/`)

These files are global — they apply to all years and are never modified by the pipeline. They are the only files a user ever needs to edit manually.

---

### `_config/color_palette.json`

Defines the canonical color for each spending category. These colors are used in every chart across every generated HTML file.

**Schema:**
```json
{
  "version": "string",
  "description": "string",
  "colors": {
    "<category_name>": "<hex_color>"
  }
}
```

**Example:**
```json
{
  "version": "1.0",
  "description": "Canonical colors per category — no two categories share a color",
  "colors": {
    "Travel & Accommodation": "#3a0ca3",
    "Groceries":              "#43aa8b",
    "Delivery":               "#ff9770"
  }
}
```

**Design note:** Colors are intentionally distinct across all 14 categories — not just visually different, but different enough that no two are easily confused when charts appear side by side. The palette was designed to work consistently in both light and dark browser themes.

---

### `_config/savings_tips.json`

Contains one recommendation text per category and an estimated savings percentage. The pipeline uses `savings_pct` to calculate a projected annual savings figure shown in the annual dashboard's overview block.

**Schema:**
```json
{
  "version": "string",
  "description": "string",
  "tips": {
    "<category_name>": {
      "text": "string (may contain <em> tags for emphasis)",
      "savings_pct": "float (0.0–1.0)"
    }
  }
}
```

**Example:**
```json
{
  "version": "1.0",
  "tips": {
    "Delivery": {
      "text": "Reducing to twice a week can lower this category by <em>~30%</em>.",
      "savings_pct": 0.30
    },
    "Streaming & Subscriptions": {
      "text": "Review which subscriptions you actually use. Canceling 1–2 can free up <em>$20–40/month</em>.",
      "savings_pct": 0.30
    }
  }
}
```

**Not all categories have tips.** Categories like Insurance or Installments are typically fixed obligations — a savings recommendation wouldn't be meaningful, so they're omitted from this file.

---

### `_config/categorization_rules.json`

Keyword matching rules applied to raw transaction descriptions. Rules are evaluated in order; the first match wins.

**Schema:**
```json
{
  "version": "string",
  "description": "string",
  "rules": [
    {
      "comment": "string",
      "match_contains": ["string", ...],
      "assign_category": "string"
    }
  ],
  "manual_overrides": {
    "comment": "string",
    "overrides": {
      "<exact_description>": "<category>"
    }
  }
}
```

**Example:**
```json
{
  "version": "1.0",
  "rules": [
    {
      "comment": "Supermarkets",
      "match_contains": ["whole foods", "trader joe", "walmart", "costco"],
      "assign_category": "Groceries"
    },
    {
      "comment": "Delivery apps",
      "match_contains": ["doordash", "uber eats", "instacart"],
      "assign_category": "Delivery"
    }
  ],
  "manual_overrides": {
    "comment": "Specific merchants that always map to a fixed category",
    "overrides": {
      "BODEGA ORESTES 2":  "Dining Out",
      "FARMACIA SOL SNTA": "Pharmacy"
    }
  }
}
```

**Matching is case-insensitive.** The pipeline lowercases both the rule keyword and the transaction description before comparing.

---

## Runtime Data Files (`<YEAR>/Data/`)

These files are written and updated by the pipeline. They should not be edited manually.

---

### `pipeline_state.json`

The pipeline's memory across runs. It tracks which months have been processed and records any errors encountered.

**Schema:**
```json
{
  "version": "string",
  "year": "integer",
  "last_run": "ISO 8601 timestamp | null",
  "processed_months": {
    "VISA": ["string", ...],
    "AMEX": ["string", ...]
  },
  "dashboard_generated": "boolean",
  "errors": [
    {
      "timestamp": "ISO 8601 timestamp",
      "card": "VISA | AMEX",
      "month": "string",
      "file": "string",
      "error": "string"
    }
  ],
  "notes": "string"
}
```

**Example:**
```json
{
  "version": "1.0",
  "year": 2027,
  "last_run": "2027-02-05T09:04:12Z",
  "processed_months": {
    "VISA": ["January", "February"],
    "AMEX": ["January"]
  },
  "dashboard_generated": true,
  "errors": [
    {
      "timestamp": "2027-02-05T09:03:58Z",
      "card": "AMEX",
      "month": "February",
      "file": "2. February.pdf",
      "error": "Could not locate transaction table in PDF. Possibly a scanned image."
    }
  ],
  "notes": ""
}
```

---

### `visa_data.json` and `amex_data.json`

Accumulated transaction records for the year, organized by month. The pipeline appends new months to these files; it never removes or modifies historical months.

**Schema:**
```json
{
  "year": "integer",
  "card": "VISA | AMEX",
  "months": {
    "<month_name>": {
      "transactions": [
        {
          "date": "YYYY-MM-DD | null",
          "desc": "string",
          "ars": "float",
          "usd": "float",
          "cat": "string"
        }
      ],
      "totals_by_cat": {
        "<category>": {
          "usd": "float",
          "ars": "float",
          "count": "integer"
        }
      },
      "total_usd": "float",
      "total_ars": "float"
    }
  },
  "annual_totals_by_cat": {
    "<category>": {
      "usd": "float",
      "ars": "float",
      "count": "integer"
    }
  },
  "grand_total_usd": "float",
  "monthly_avg_usd": "float"
}
```

**Example (abbreviated):**
```json
{
  "year": 2027,
  "card": "VISA",
  "months": {
    "January": {
      "transactions": [
        { "date": "2027-01-09", "desc": "WHOLE FOODS MARKET", "ars": 118750, "usd": 95.00, "cat": "Groceries" },
        { "date": "2027-01-11", "desc": "NETFLIX SUBSCRIPTION", "ars": 22500, "usd": 18.00, "cat": "Streaming & Subscriptions" }
      ],
      "totals_by_cat": {
        "Groceries":                 { "usd": 320.00, "ars": 400000, "count": 3 },
        "Streaming & Subscriptions": { "usd":  45.00, "ars":  56250, "count": 3 }
      },
      "total_usd": 1850.00,
      "total_ars": 2312500
    }
  },
  "grand_total_usd": 1850.00,
  "monthly_avg_usd": 1850.00
}
```

---

### `annual_data.json`

Aggregated statistics derived from both card data files. This file powers the annual dashboard and is regenerated from scratch every time the pipeline runs.

**Key fields:**
```json
{
  "year": "integer",
  "grand_total_usd": "float",
  "monthly_avg_usd": "float",
  "cat_colors": { "<category>": "<hex>" },
  "cats_ranked": ["string", ...],
  "cat_annual": { "<category>": "float" },
  "cat_avg": { "<category>": "float" },
  "cat_monthly_vals": {
    "<category>": {
      "<month>": "float"
    }
  },
  "fixed_categories": ["string", ...],
  "variable_categories": ["string", ...],
  "months_processed": {
    "VISA": ["string", ...],
    "AMEX": ["string", ...]
  }
}
```

---

## Output Files (`<YEAR>/<CARD>/Analysis/`)

HTML files generated by the pipeline. These are outputs — they should not be edited manually. If a correction is needed, apply it via the UI's "Move to" export feature and re-run the pipeline with the resulting `corrections.json`.

Each file is a self-contained document: all CSS is inline, Chart.js is loaded from a CDN, and no server is required to open it.

---

## Corrections Flow

The annual dashboard UI includes a "Move to" feature that lets users reassign individual transactions to a different category. When used, it exports a `corrections.json` file:

```json
[
  {
    "card":    "VISA",
    "month":   "January",
    "date":    "2027-01-14",
    "desc":    "PURCHASE 384920",
    "usd":     45.00,
    "ars":     56250,
    "oldCat":  "Other",
    "newCat":  "Clothing & Shopping"
  }
]
```

The pipeline applies these corrections before recomputing any statistics. The match key is `(date, desc, round(usd, 2), round(ars, 2))`. After applying corrections, all affected monthly HTMLs and the annual dashboard are regenerated.
