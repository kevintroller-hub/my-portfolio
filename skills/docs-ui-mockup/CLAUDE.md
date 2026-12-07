# Docs UI Mockup — Claude Code Configuration

This directory contains the **Docs UI Mockup** skill for Claude Code. It generates a fully self-contained HTML preview of any AsciiDoc page, rendered with the Antora UI.

## Skill

The skill is defined in `SKILL.md`. Trigger it by asking Claude to generate a mockup or shareable HTML for a `.adoc` file.

**Example prompts:**
- "Generate a mockup for this .adoc file"
- "Create a shareable HTML preview of my-page.adoc"
- "Make a mockup I can share with the PMs"

## Assets

```
antora-ui/
  css/site.css          Antora stylesheet
  font/*.woff2          custom fonts
  js/site.js            Antora UI JavaScript (tabs, TOC, nav)
  js/vendor/tippy.js    Tooltip library (required by site.js)
  js/vendor/icondefs.js SVG icon definitions (required by site.js)
  js/vendor/lume.js     Lume utility (required by site.js)

build_mockup.py         Packager script — inlines all assets into a single HTML
Output/                 Optional local output folder
```

## How It Works

1. Writer provides the path to their `.adoc` file and their local `docs-site-playbook` repo
2. Claude verifies the `test-playbook.yml` is correctly pointed at the writer's local branch
3. Claude runs `npx antora --clean --fetch test-playbook.yml` to build the site
4. Claude finds the built `.html` file in `build/site/`
5. Claude runs `build_mockup.py` to package it into a self-contained file
6. The output is saved to the writer's Desktop

## Requirements

- Python 3 (pre-installed on macOS)
- Node.js + Antora installed in the site-playbook repo (`node_modules/` present)
- A working `test-playbook.yml` with the writer's local repo as a source

## Updating the Assets

The `antora-ui/` assets were copied from a local Antora build on **2026-06-05**. If the Antora UI is updated (new fonts, new site.js), refresh the assets by copying from a fresh build:

```bash
BASE="<playbook_repo>/build/site/_"
DEST="<this_folder>/antora-ui"

cp "$BASE/css/site.css"           "$DEST/css/site.css"
cp "$BASE/font/"*.woff2           "$DEST/font/"
cp "$BASE/js/site.js"             "$DEST/js/site.js"
cp "$BASE/js/vendor/tippy.js"     "$DEST/js/vendor/tippy.js"
cp "$BASE/js/vendor/icondefs.js"  "$DEST/js/vendor/icondefs.js"
cp "$BASE/js/vendor/lume.js"      "$DEST/js/vendor/lume.js"
```
