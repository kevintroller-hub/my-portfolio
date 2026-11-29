# Docs UI Mockup — AI Workflow

> Back to the [skills index](../README.md)

Generate a self-contained shareable HTML preview of any AsciiDoc documentation page, styled with the Antora documentation UI (custom fonts, tabs, TOC, full navigation).

## Who This Is For

Any [your product] tech writer who needs to share a page preview with stakeholders, PMs, or colleagues — without requiring them to have Antora or any local tooling installed.

## What You Need

- Claude Code (CLI, VS Code extension, Cursor, or any editor with Claude Code)
- Your local clone of the `docs-site-playbook` repo with a working `test-playbook.yml`
- Python 3 (pre-installed on macOS)

## How to Use

1. Open Claude Code in your project
2. Ask:
   > "Generate a mockup for `/path/to/my-page.adoc` using my playbook at `/path/to/docs-site-playbook`"
3. Claude will build the site and package the page
4. Find the output on your Desktop as `<page-name>-mockup.html`
5. Open in any browser — works fully offline, share as an attachment

## Folder Structure

```
Docs UI Mockup/
├── SKILL.md           Skill instructions for Claude Code
├── CLAUDE.md          Configuration and developer notes
├── README.md          This file
├── build_mockup.py    Packager script (run by Claude, not manually)
├── antora-ui/         Antora documentation UI assets (not included, see below)
│   ├── css/           Stylesheet
│   ├── font/          custom fonts
│   └── js/            Site JS + vendor dependencies
└── Output/            Optional local output folder
```

> **Note:** The `antora-ui/` assets (CSS, JS, and licensed fonts) aren't included in this repo. Copy them from your own Antora build into `antora-ui/` before you run the skill. `CLAUDE.md` has the copy commands.

## Troubleshooting

**"test-playbook.yml not pointing to my local repo"**
Open `test-playbook.yml` in your playbook repo and update the `url` for your docs repo to use a local filesystem path instead of a GitHub URL. See your team's local build documentation.

**"Built HTML not found after Antora build"**
Your page may not be included in the active playbook sources. Check that your component's entry in `test-playbook.yml` is uncommented and points to the right branch.

**"Fonts or tabs not working in the output"**
The `antora-ui/` assets may be out of date. Ask your team lead to refresh them from a recent Antora build (see `CLAUDE.md` for instructions).
