# Skills

> Back to the [portfolio home](../README.md)

AI agent skills that turn recurring documentation tasks (release notes, content audits, build fixes, comms) into repeatable, reviewable processes. They run in Claude Code, Cursor, or a similar AI agent.

Every skill lives in its own folder with a `SKILL.md` (the instructions the agent follows) and a `README.md` that explains the skill in detail. Click any skill name below to open its folder.

> **Note:** Product names, repos, and internal identifiers are replaced with placeholders such as `[your-product]` or `[your-org]`. Adapt them to your own team before you use a skill.

## Skills index

### ✍️ Create content

| Skill | Summary | Impact | Example |
| --- | --- | --- | --- |
| [create-release-notes](create-release-notes/) | Drafts AsciiDoc release notes from work items, docs PRs, or engineering notes. Sorts items into What's New and Fixed Issues and applies approved writing patterns. | — | — |
| [create-faq](create-faq/) | Creates, converts, updates, or extracts FAQ topics in Antora AsciiDoc, as a standalone page or an embedded FAQ section. | — | — |
| [create-video-script](create-video-script/) | Turns a single AsciiDoc page into a three-column video script (narration, visuals, notes) after checking that the topic suits video. | 5 min per first draft (vs. ~1 h by hand) | [Video script](create-video-script/examples/alerts-in-management-console-video-script.md) |
| [create-integration-diagram](create-integration-diagram/) | Drafts an integration architecture diagram as Graphviz DOT for OmniGraffle, with a consistent shape, color, and layer for every component. | — | — |
| [create-comms](create-comms/) | Drafts a ready-to-post Slack announcement for a documentation release, within 75–125 words. Includes a Slackbot version. | — | — |
| [draft-doc-from-issue](draft-doc-from-issue/) | Takes a GitHub issue that requests a doc change all the way to an open pull request, with every detail traced to its source. | 3–7 min per draft | — |
| [process-rn-intake](process-rn-intake/) | Turns a release notes intake request into a docs pull request, a work item update, and a review request. | — | — |

### 🔍 Review & audit

| Skill | Summary | Impact | Example |
| --- | --- | --- | --- |
| [review-release-notes](review-release-notes/) | Reviews release notes for guideline compliance, user-benefit focus, and items that belong in more than one section. | — | — |
| [create-content-audit](create-content-audit/) | Runs a seven-phase content audit on an AsciiDoc docs repo: structure, quality, SEO, gaps, reuse, AI readability, and action items. Versions for Claude and Cursor. | 10–15 min per repo (vs. ~48 h by hand) | [Content audit](https://kevintroller-hub.github.io/my-portfolio/skills/create-content-audit/examples/runtime-platform-content-audit.html) |
| [audit-question-coverage](audit-question-coverage/) | Measures docs against the questions, tasks, and terms that users and AI agents actually search, and reports the gaps. | 3–5 min per page (vs. 4–6 h by hand) | [Coverage audit (demo)](https://kevintroller-hub.github.io/my-portfolio/skills/audit-question-coverage/examples/webhook-retries-question-coverage-audit-demo.html) |
| [cx-content-ai-optimize](cx-content-ai-optimize/) | Makes an existing doc AI-ready, section by section, so RAG systems, doc MCP servers, and web assistants retrieve and cite it well. | — | — |
| [cx-ui-text-json-review](cx-ui-text-json-review/) | Reviews UI text strings in a JSON labels file against style and voice standards, then commits the changes and opens a PR. | — | — |

### 🛠️ Build & tooling

| Skill | Summary | Impact | Example |
| --- | --- | --- | --- |
| [fix-cx-build](fix-cx-build/) | Clears Antora build errors, warnings, and info across docs repos, using a live build log and a common-issues playbook. | — | — |
| [docs-ui-mockup](docs-ui-mockup/) | Generates a self-contained, shareable HTML preview of an AsciiDoc page styled with the Antora docs UI. | — | — |

### 📊 Reporting & career

| Skill | Summary | Impact | Example |
| --- | --- | --- | --- |
| [run-monthly-tracker](run-monthly-tracker/) | Builds a monthly documentation work tracker from closed GitHub issues and their PRs, published as a Google Doc. | — | — |
| [check-resume-role](check-resume-role/) | Compares a job description with a master resume and produces a skill gap analysis, a tailored resume, and a comparison dashboard. | — | — |
| [create-portfolio-case](create-portfolio-case/) | Writes a recruiter-level portfolio case for a doc change, with the judgment in prose and stacked before-and-after outlines. | — | — |

## How to use a skill

1. Copy the skill folder into your agent's skills directory, for example `~/.claude/skills/<skill-name>/` for Claude Code or `~/.cursor/skills/<skill-name>/` for Cursor.
2. Open the skill's `README.md` for its inputs, requirements, and an example prompt.
3. Ask your agent to run it in plain language (for example, "review the release notes in this file") or invoke it by name (for example, `/create-comms`).

## Folder structure

```
skills/
├── README.md                  ← you are here (skills index)
└── <skill-name>/
    ├── README.md              ← detailed explanation of the skill
    ├── SKILL.md               ← instructions the agent follows
    ├── references/            ← style guides, templates, and samples the skill reads
    ├── evals/                 ← test prompts used to check the skill
    └── scripts/               ← helper scripts (when the skill needs them)
```
