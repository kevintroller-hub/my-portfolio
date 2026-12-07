---
name: docs-ui-mockup
description: Generate a self-contained shareable HTML mockup from an AsciiDoc file using the Antora documentation UI. Use when a writer asks to generate a mockup, preview, or shareable HTML for a .adoc file. Requires the writer to provide the path to their Antora site-playbook repo and the .adoc file path.
---

# Docs UI Mockup Generator

Generate a fully self-contained HTML file from any `.adoc` page, rendered with the Antora documentation UI (custom fonts, tabs, TOC, full styling). The output can be shared with anyone — no Antora install or server needed.

## When to Use

- Writer asks to "generate a mockup" or "create a shareable HTML" for a `.adoc` file
- Writer wants to share a preview of a page with stakeholders or PMs
- Writer says "make this page shareable" or "create a preview HTML"

## What You Need from the Writer

Before starting, confirm you have:

1. **Path to the `.adoc` file** — the source file to preview
   Example: `/Users/jane/Documents/GitHub/docs-hosting/[product]/modules/ROOT/pages/my-page.adoc`

2. **Path to the Antora site-playbook repo** — where `test-playbook.yml` lives and where builds go
   Example: `/Users/jane/Documents/GitHub/docs-site-playbook`

If either is missing, ask the writer before proceeding.

## Workflow

### Step 1 — Validate inputs

Check both paths exist:
```bash
ls "<adoc_file_path>"
ls "<playbook_repo_path>/test-playbook.yml"
```

If either is missing, tell the writer and stop.

### Step 2 — Check test-playbook.yml for the correct branch

Read `<playbook_repo_path>/test-playbook.yml` and find the `sources` entry for the repo containing the `.adoc` file. Verify:
- The `url` points to the writer's local clone (a filesystem path, not a GitHub URL)
- The `branches` value matches the writer's current branch

To get the writer's current branch:
```bash
git -C "<repo_root>" rev-parse --abbrev-ref HEAD
```

Where `<repo_root>` is the root of the repo containing the `.adoc` file (walk up from the file path to find the directory containing `.git`).

If the playbook entry uses a GitHub URL or wrong branch, tell the writer what to change in their `test-playbook.yml` and stop — do not attempt to edit the playbook yourself.

### Step 3 — Run the Antora build

```bash
cd "<playbook_repo_path>" && npx antora --clean --fetch test-playbook.yml 2>&1 | tail -5
```

This may take 1–3 minutes. The `--fetch` flag ensures the latest content is pulled.

If the build fails with errors beyond pre-existing h1/duplicate warnings, report the error to the writer and stop.

### Step 4 — Locate the built HTML file

The Antora build outputs to `<playbook_repo_path>/build/site/`. The `.adoc` filename maps directly to an `.html` filename in the component subfolder.

To find it:
```bash
find "<playbook_repo_path>/build/site" -name "<adoc_filename_without_extension>.html"
```

If not found, the page may not be included in the playbook sources. Tell the writer.

### Step 5 — Run the packager

The packager script lives next to this skill file. Run it with:
```bash
python3 "<skill_dir>/build_mockup.py" "<built_html_path>" "/Users/<writer_username>/Desktop/<adoc_stem>-mockup.html"
```

Where:
- `<skill_dir>` is the directory containing this SKILL.md file
- `<built_html_path>` is the path found in Step 4
- `<adoc_stem>` is the `.adoc` filename without the extension
- `<writer_username>` is the macOS username (get with `whoami`)

The script prints `OK:<output_path>:<size>KB` on success, or an error to stderr.

### Step 6 — Confirm to the writer

Tell the writer:
- The full path to the output file on their Desktop
- The file size
- That they can open it in any browser and share it as an attachment

## Notes

- The `antora-ui/` folder next to this skill contains the Antora CSS, fonts, and JS. Do not delete or move it.
- The `Output/` folder is available for optional local copies, but the skill always saves to the writer's Desktop.
- If the writer's test-playbook.yml is not set up correctly, this skill cannot run the build — refer them to the team's Antora local build documentation.
- The packager embeds custom fonts as base64 data URIs so the file looks correct on any machine.
