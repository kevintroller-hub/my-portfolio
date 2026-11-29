# AI-Discoverable Docs

Make documentation discoverable and citable by web-crawling AI assistants (ChatGPT/Gemini-class tools) via machine-readable structure, a curated `llms.txt`, and stable deep-link anchors. Apply when authoring or reviewing public docs pages, site structure, or page templates. Use when checking whether docs can be parsed, mapped, and reliably cited by AI crawlers.

AI assistants that crawl the web (ChatGPT/Gemini-class tools) parse, map, and cite documentation. Docs that only read well to humans get guessed at or skipped. Three additions make a page machine-readable and durably citable. Apply this when authoring or reviewing public docs pages, site structure, or templates.

## 1. Structured data (JSON-LD HowTo / FAQ schema)

Tag a page's content in a machine-readable format so crawlers parse the steps/answers directly instead of inferring them from prose.

- Mark up procedural pages with **HowTo** schema (steps as discrete items).
- Mark up Q&A content with **FAQPage** schema (each question paired with its answer).
- Embed as JSON-LD; keep it in sync with the visible page content.

## 2. An `llms.txt` at the domain root

Add a plain-text `llms.txt` at the site root — an emerging convention (like `robots.txt`) that gives AI assistants a curated map of the key pages and content.

- Place it at the domain root (`/llms.txt`).
- List and link the most important docs, grouped and briefly described.
- Curate it: point to canonical entry points, not every page.

## 3. Stable deep-link anchors

Give sections durable, unchanging URL fragments (e.g. `#section-name`) so a link an AI assistant cites still resolves to the right spot after a page redesign.

- Assign explicit, meaningful anchor IDs to sections — don't rely on auto-generated IDs that shift when headings change.
- Keep anchors stable across edits and redesigns; if one must change, redirect or alias the old fragment.
- Prefer descriptive slugs (`#configure-connectivity`) over positional or numeric ones.

## Why this matters

When docs are machine-readable and stably addressable, AI assistants retrieve the right page, extract the actual steps or answer, and cite a link that keeps working. Without it, crawlers guess from prose, miss curated entry points, and cite fragile links that break — so the docs go unfound or misquoted.

## Review checklist

- [ ] Procedural pages carry HowTo JSON-LD; Q&A pages carry FAQPage JSON-LD.
- [ ] Structured data matches the visible content.
- [ ] An `llms.txt` exists at the domain root and is curated, not exhaustive.
- [ ] Sections have explicit, descriptive, stable anchor IDs.
- [ ] Cited/deep-linked anchors survive page redesigns (or are redirected).

## Scope note

Some of these changes (site-root `llms.txt`, JSON-LD embedded by the site template, redirect rules for anchors) are platform- or template-level, not single-file edits. When optimizing one doc file, apply the anchor-stability and structure guidance you can, and flag the platform-level items as recommendations for the writer or site owner rather than editing infrastructure you weren't given.
