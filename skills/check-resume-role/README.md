# Resume & Role Analysis

> Back to the [skills index](../README.md)

A workflow for comparing job descriptions against your resume, generating tailored resumes, skill gap reports, and a visual dashboard.

## Folder Structure

```
Resume/
├── README.md                  ← this file
├── skills-inventory.md        ← full skills inventory
│
├── source/                    ← master resume PDF
├── Roles/                     ← job description PDFs (one per role)
│
└── Workflow/                  ← generated outputs (updated each run)
    ├── index.html             ← interactive web dashboard (open in browser)
    ├── roles-comparison.md    ← full role comparison table and analysis
    ├── Resume Skills/         ← skill gap analysis per role
    ├── Updated Resume/        ← tailored resume per role
    └── Site Comparison/       ← rendered HTML site with resumes and skills pages
```

> **Note:** The master resume, the job description PDFs, and the generated `Workflow/` outputs are private and aren't included in this repo. Add your own resume to `source/` and job descriptions to `Roles/` to run the skill.

## How to Use

1. **Add a new role** — drop the job description PDF into `Roles/`.
2. **Run the workflow** — the agent compares the JD against your resume and generates a skill gap file in `Resume Skills/`, a tailored resume in `Updated Resume/`, and updates `roles-comparison.md` and `index.html`.
3. **Review results** — open `Workflow/index.html` in a browser for the full visual dashboard, or read `Workflow/roles-comparison.md` for the detailed written analysis.
4. **Apply** — use the matching file in `Workflow/Updated Resume/` as your application base, and `Workflow/Resume Skills/` to identify gaps to close before applying.

