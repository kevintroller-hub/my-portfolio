# create-content-audit

> Back to the [skills index](../README.md)

Runs a comprehensive content strategy and quality audit on an AsciiDoc documentation repo and produces prioritized action items.

## Seven audit phases

1. **Discovery**: Antora config, navigation, and page inventory
2. **Structure**: navigation checked against the Big Bucket (jobs-to-be-done) framework
3. **Content quality**: verbose language, admonition density, and page length
4. **SEO**: titles, short descriptions, and heading conformance
5. **Content gaps**: mapped to user journey phases
6. **Reuse and links**: overlaps, broken references, and partial opportunities
7. **AI readability**: structured data, metadata, and code example coverage

## Two versions

| Version | Output |
| --- | --- |
| [Content Audit - Claude](Content%20Audit%20-%20Claude/) | HTML audit reports, with separate quality, strategy, accessibility, and AI-readability audits |
| [Content Audit - Cursor](Content%20Audit%20-%20Cursor/) | An interactive Cursor Canvas with filterable tabs (see its [README](Content%20Audit%20-%20Cursor/README.md)) |

Each version has a `SKILL.md` and an `Assests/` folder with the audit checklists and frameworks. The skill saves its audits to a `Reports/` folder, which isn't included in this repo.

## Impact

An audit of a full documentation repository takes **10–15 minutes**, compared with about **48 hours** of reviewing page by page. Time varies with the size of the repo.

## Example output

[Runtime Platform content audit](https://kevintroller-hub.github.io/my-portfolio/skills/create-content-audit/examples/runtime-platform-content-audit.html) is a full audit of an 86-page doc set. It covers all seven phases in tabs, with summary cards, findings tables, and 25 prioritized action items. Product names are replaced with placeholders.

## How to use

```
Run a content audit on the docs-[product] repo
```
