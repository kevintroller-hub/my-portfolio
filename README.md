# My Skills — Technical Writing & Docs Automation Portfolio

Hi, I'm **Kevin Troller**, a technical writer who builds AI agent skills to automate documentation work. This repository collects the skills and workflows I created during 2026. Each one turns a recurring docs task (release notes, content audits, build fixes, drift detection, comms) into a repeatable, reviewable process that runs in Claude Code, Cursor, or a similar AI agent.

Every skill lives in its own folder with a `SKILL.md` (the instructions the agent follows) and a `README.md` that explains the skill in detail. Click any skill name below to open its folder.

> **Note:** Product names, repos, and internal identifiers are replaced with placeholders such as `[your-product]` or `[your-org]`. Adapt them to your own team before you use a skill.

## Skills index

### ✍️ Create content

| Skill | Summary |
| --- | --- |
| [create-release-notes](create-release-notes/) | Drafts AsciiDoc release notes from work items, docs PRs, or engineering notes. Sorts items into What's New and Fixed Issues and applies approved writing patterns. |
| [create-faq](create-faq/) | Creates, converts, updates, or extracts FAQ topics in Antora AsciiDoc, as a standalone page or an embedded FAQ section. |
| [create-video-script](create-video-script/) | Turns a single AsciiDoc page into a three-column video script (narration, visuals, notes) after checking that the topic suits video. |
| [video-script-pipeline](video-script-pipeline/) | A multi-agent Claude Code pipeline that scans whole docs repos, finds pages that suit video, and writes, reviews, and logs a script for each one. |
| [create-comms](create-comms/) | Drafts a ready-to-post Slack announcement for a documentation release, within 75–125 words. Includes a Slackbot version. |
| [draft-doc-from-issue](draft-doc-from-issue/) | Takes a GitHub issue that requests a doc change all the way to an open pull request, with every detail traced to its source. |
| [process-rn-intake](process-rn-intake/) | Turns a release notes intake request into a docs pull request, a work item update, and a review request. |

### 🔍 Review & audit

| Skill | Summary |
| --- | --- |
| [review-release-notes](review-release-notes/) | Reviews release notes for guideline compliance, user-benefit focus, and items that belong in more than one section. |
| [create-content-audit](create-content-audit/) | Runs a seven-phase content audit on an AsciiDoc docs repo: structure, quality, SEO, gaps, reuse, AI readability, and action items. Versions for Claude and Cursor. |
| [audit-question-coverage](audit-question-coverage/) | Measures docs against the questions, tasks, and terms that users and AI agents actually search, and reports the gaps. |
| [cx-content-ai-optimize](cx-content-ai-optimize/) | Makes an existing doc AI-ready, section by section, so RAG systems, doc MCP servers, and web assistants retrieve and cite it well. |
| [cx-ui-text-json-review](cx-ui-text-json-review/) | Reviews UI text strings in a JSON labels file against style and voice standards, then commits the changes and opens a PR. |

### 🛠️ Build & tooling

| Skill | Summary |
| --- | --- |
| [fix-cx-build](fix-cx-build/) | Clears Antora build errors, warnings, and info across docs repos, using a live build log and a common-issues playbook. |
| [docs-ui-mockup](docs-ui-mockup/) | Generates a self-contained, shareable HTML preview of an AsciiDoc page styled with the Antora docs UI. |

### 📊 Reporting & career

| Skill | Summary |
| --- | --- |
| [run-monthly-tracker](run-monthly-tracker/) | Builds a monthly documentation work tracker from closed GitHub issues and their PRs, published as a Google Doc. |
| [check-resume-role](check-resume-role/) | Compares a job description with a master resume and produces a skill gap analysis, a tailored resume, and a comparison dashboard. |

## How to use a skill

1. Copy the skill folder into your agent's skills directory, for example `~/.claude/skills/<skill-name>/` for Claude Code or `~/.cursor/skills/<skill-name>/` for Cursor.
2. Open the skill's `README.md` for its inputs, requirements, and an example prompt.
3. Ask your agent to run it in plain language (for example, "review the release notes in this file") or invoke it by name (for example, `/create-comms`).

## Repository structure

```
my-skills/
├── README.md                  ← you are here (skills index)
└── <skill-name>/
    ├── README.md              ← detailed explanation of the skill
    ├── SKILL.md               ← instructions the agent follows
    ├── references/            ← style guides, templates, and samples the skill reads
    ├── evals/                 ← test prompts used to check the skill
    └── scripts/               ← helper scripts (when the skill needs them)
```

## Contact

Find me on GitHub at [@kevintroller-hub](https://github.com/kevintroller-hub).
