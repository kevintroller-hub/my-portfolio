# Content Audit Skill for Cursor

> Back to the [create-content-audit](../README.md) overview · [skills index](../../README.md)

A Cursor Agent Skill that performs comprehensive content strategy and quality audits on AsciiDoc documentation repositories. It analyzes structure, content quality, SEO, user journey coverage, link health, AI readability, and generates prioritized action items — all presented in an interactive Cursor Canvas.

## What It Does

When invoked, this skill instructs the Cursor agent to:

1. **Discover** the repository structure (Antora config, nav file, page inventory)
2. **Audit structure** against the Big Bucket Framework (JTBD approach)
3. **Assess content quality** (verbose language, admonition density, page length)
4. **Evaluate SEO** (titles, short descriptions, heading conformance)
5. **Identify content gaps** mapped to user journey phases
6. **Analyze reuse & links** (overlaps, broken refs, partial opportunities)
7. **Score AI readability** (structured data, metadata, code example coverage)
8. **Generate action items** with priorities, effort estimates, and owner suggestions

Results are presented as an interactive **Cursor Canvas** with filterable tabs.

## Installation

### Option A: Personal Skill (Available Across All Projects)

Copy the `content-audit` folder into your personal Cursor skills directory:

```bash
cp -r content-audit ~/.cursor/skills/content-audit
```

### Option B: Project Skill (Shared via Repository)

Copy the `content-audit` folder into your project's `.cursor/skills/` directory:

```bash
cp -r content-audit /path/to/your/repo/.cursor/skills/content-audit
```

Then commit it so all collaborators benefit from the skill.

### Verify Installation

After copying, the directory structure should look like:

```
~/.cursor/skills/content-audit/     # (or .cursor/skills/content-audit/)
├── SKILL.md                        # Main skill instructions
├── README.md                       # This file
├── Assests/
│   └── audit-checklist.md          # Detailed reference checklist
└── Reports/                        # Saved audit Canvas files (not included in this repo)
```

## Usage

Open any Antora-based AsciiDoc documentation repository in Cursor and ask the agent:

```
Perform a content audit on this repository
```

Or more specifically:

```
Run a content quality audit on the docs in this workspace
```

```
Analyze the documentation structure and identify content gaps
```

```
Audit this doc set for AI readability
```

The agent will automatically recognize the skill trigger and follow the 7-phase audit workflow.

## Trigger Phrases

The skill activates when you mention:
- "content audit"
- "content review"
- "docs quality"
- "content strategy"
- "audit documentation"
- "find content gaps"

## Output

The audit produces a Cursor Canvas (`.canvas.tsx` file) with 8 interactive tabs:

| Tab | Contents |
|-----|----------|
| **Overview** | Summary stats — total pages, thin pages, nesting depth, verbose phrases |
| **Structure** | Navigation assessment against Big Bucket Framework |
| **Quality** | Verbose language hotspots, admonition density, page length distribution |
| **SEO & Titles** | Title issues, missing descriptions, heading conformance |
| **Content Gaps** | User journey coverage mapped to JTBD phases |
| **Reuse & Links** | Content overlaps, link quality, partial reuse opportunities |
| **AI Readability** | Structured data scoring, metadata quality, code example coverage |
| **Action Items** | Prioritized task list (P1/P2/P3) with effort estimates and owners |

## Requirements

- **Cursor IDE** with Agent mode enabled
- **Repository format**: Antora-based AsciiDoc documentation with:
  - `antora.yml` at the root
  - `modules/ROOT/nav.adoc` for navigation
  - `modules/ROOT/pages/*.adoc` for content pages

## Customization

### Adjusting Audit Criteria

Edit `audit-checklist.md` to modify the checklist items for your team's standards. The agent uses this file as reference during detailed assessments.

### Changing Priority Thresholds

In `audit-checklist.md`, update the Prioritization Framework table to match your team's definition of critical vs. backlog items.

### Adapting for Non-Antora Repositories

Edit `SKILL.md` Phase 1 (Repository Discovery) to match your documentation framework's structure. The quality checks in Phases 3-7 work with any AsciiDoc content regardless of the build system.

## License

MIT — use freely, modify as needed.
