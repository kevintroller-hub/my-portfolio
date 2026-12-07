---
name: cx-ui-text-json-review
description: Reviews English UI text strings in a JSON labels file in any source code repo, applying CX style standards, voice and tone guidelines, and the pre-approved patterns library. Commits reviewed strings to a new CX branch and opens a PR. Use when a writer wants to CX-review UI text strings that live in source code JSON (not a review doc). Trigger on phrases like "review the json labels", "CX review the UI strings", "review en.json", "run the json UI text review", or /cx-ui-text-json-review.
---

# CX UI Text JSON Review

Reviews English UI text strings in a JSON labels file in any source code repository, applying CX style standards, voice and tone guidelines, and the pre-approved patterns pre-approved patterns library. Writes reviewed strings back to the file, commits to a new CX branch with the required flags, and opens a PR targeting the engineering branch.

## References

All reference material for this skill should be in a `references/` folder alongside this skill file, or in a location configured by your team.

Files (read all five before processing the first string):
- `voice-and-tone-guidelines.md` — read in full
- `ui-text-standards-index.md` — read in full
- `ui-text-standards.md` — read only the section matching each string's inferred UI element type
- `patterns-library.csv` — pre-approved UI patterns; read in full (columns: `Global Strings`, `Mode 1`)
- `section-taxonomy.md` — read in full

If the reference files are unavailable, ask the writer where the UI text standards and pre-approved patterns library are located before proceeding.

## Startup Sequence

### Step 1 — Choose review mode

Ask the writer:

> How would you like to scope this review?
>
> **A — PR mode** (recommended): provide an engineering PR number. I'll check it out, extract only the new or changed label strings from the diff, and review those — nothing else.
>
> **B — File/section mode**: I'll search the workspace for JSON label files and ask which file and section to review.

Wait for the writer to reply before proceeding.

---

#### Step 1A — PR mode

Ask:

> What is the engineering PR number (or URL)?

Then run the following to gather context:

```bash
# Inspect the PR — captures base branch, head branch, and repo
gh pr view <PR> --json baseRefName,headRefName,number,title,url
```

Record:
- **Engineering base branch** = `baseRefName` from the PR (used as the CX PR target later)
- **Engineering head branch** = `headRefName`

Check out the PR's head branch:

```bash
gh pr checkout <PR>
```

Extract added and modified string values from the diff, scoped to JSON label files only:

```bash
gh pr diff <PR> -- '*.json' | grep -E "^(\+\+\+ |\+)" | grep -v "^+++"
```

From the diff output:
- Note every file path from `+++ b/<path>` lines.
- For each `+` line (added/changed), extract the raw string value — everything after the `:` and between quotes, e.g. `"My new label"`.
- Discard `+` lines that are JSON keys (no string value after `:`), structural punctuation only, or contain `locales`/`labels` in the path only if there are zero `+` lines in that file.

Then read each changed JSON file in full so you can:
1. Resolve the full key path for each changed string (e.g. `createNotification.title`).
2. Apply file-modification rules precisely against the real file.

> If `gh` is not available or not authenticated, ask the writer to run `gh pr checkout <PR>` manually, then provide the base branch name, and proceed as if the checkout succeeded.

**Scope for processing:** only the key paths identified from the diff `+` lines. Skip every other key in the file, even if it is in the same section.

> **What counts as "new or changed"**: any JSON string value on a `+` line in the diff. Removed lines (`-`) are ignored — they no longer exist in the file and cannot be revised.

---

#### Step 1B — File/section mode

Search the current workspace for all `*.json` files whose path contains `locales` or `labels`:

```bash
find . -type f -name "*.json" | grep -E "(locales|labels)" | grep -v node_modules | sort
```

Present the results as a numbered list, then ask:

> Which JSON file should I review?
>
> 1. [file 1]
> 2. [file 2]
> ...
> N. Enter a path manually
>
> And which **section** should I review? (e.g. `createNotification`, `tourSteps`)
> Leave blank to review the entire file.

Wait for the writer to reply with both answers before proceeding. If the writer provides a section name, only strings within that section are reviewed. If left blank, the entire file is reviewed.

Record the current branch as the **engineering base branch** (used as the PR target later).

> **Best practice**: the Engineering team should check out the correct branch and open the repository in the IDE before the writer runs the skill. This makes the file list accurate and the review scoped to the right code.
>
> **Finding a section name**: if the writer is not sure of the section key, they can look at the UI in staging or a demo environment, identify a unique-ish string, and search for it in the JSON file. The parent key of that string is the section name.

### Step 2 — Collect PR metadata

Ask in a single prompt (do not split into multiple questions):

> Before I start the review, I need a couple of details for the PR:
>
> 1. **Work item ID** — e.g. `TICKET-12345`
> 2. **Short description** (optional) — a few words describing the UI area, e.g. `providers-page`. Leave blank to omit.
> 3. **Your initials** — required for branch naming (e.g. `LDS`, `JAB`).

Derive:
- **Branch name**: `<ticket-id>/cx-ui-text-review-<description>-<INITIALS>` (description slug omitted if blank; initials uppercased)
  - Example: `TICKET-12345/cx-ui-text-review-providers-page-LDS`
  - Example (no description): `TICKET-12345/cx-ui-text-review-LDS`
- **Commit message**: `<ticket-id> UI text: apply standards to <description or section name>`
  - Example: `TICKET-12345 UI text: apply standards to Providers page`
- **PR title**: `<ticket-id> CX UI Text Review — <description or section name>`
  - Example: `TICKET-12345 CX UI Text Review — Providers page`

Show the writer the derived branch name, commit message, and PR title. Ask *"Look right? Yes / Let me adjust."* Wait for confirmation before proceeding.

### Step 3 — Branch setup

The CX review must always happen on its own branch, branched off the engineering branch. Never commit directly to the engineering branch.

1. Record the current branch as the **engineering base branch** (used as the PR target later).
2. Create and check out the new CX branch from the current HEAD:
   ```bash
   git checkout -b <ticket-id>/cx-ui-text-review-<description>-<INITIALS>
   ```

The engineering branch is now untouched. All changes go on the CX branch only.

> If the current branch is `master` or `main`, confirm with the writer before using it as the PR base — this is expected if the Eng team works directly on trunk.

### Step 4 — Required disclaimer

Confirm this disclaimer will appear in the PR description before any strings are modified:

> Writers are responsible for the accuracy and alignment to standards for all content they create, including content generated with AI tools. A second human review may also be required. This includes pre-approved labels, which should still be looked over for UI element alignment, overall style and product consistency, and accuracy.

## Processing Rules

### What gets reviewed

- Only the **named section** (or entire file if no section was given), within the JSON file selected in Step 1.
- Only **leaf string values** visible to end users: labels, button text, headings, descriptions, error messages, status text, confirmations, empty states, tooltips.
- Skip: internal identifiers, wire-format values (e.g. `"active"`, `"Conformant"`), AI prompt strings, JSON keys.

### Variable patterns

Leave ICU variable patterns untouched: `{count, plural, one {# item} other {# items}}`, `{name}`, `{status}`. Flag singular/plural/empty assumptions. Do not simplify or rewrite ICU structure.

### Infer UI element type

Use the JSON key path to infer the UI element type for the standards lookup:

| Key path contains | Inferred UI element type |
|---|---|
| `action`, `button`, `cta` | Button |
| `heading`, `title` | Heading |
| `label` | Label |
| `description`, `subtitle` | Body / Description |
| `error`, `errors` | Error message |
| `status` | Status label |
| `placeholder` | Placeholder |
| `tooltip`, `hint` | Tooltip / Help text |
| `empty`, `emptyState` | Empty state |
| `confirmation`, `confirm` | Confirmation |
| `success` | Success message |
| `section`, `nav` | Navigation label |

If no key-path signal matches, treat as Label and flag: `[Flag] Element type inferred as Label — verify`.

### pre-approved patterns lookup

For each string:
1. Scope pre-approved patterns candidates by inferred UI element type using the `Global Strings` prefix column.
2. Match the source string against `Mode 1` by exact match (case-insensitive) or semantic equivalence.

Match found → use the pre-approved label verbatim; note `[Pre-approved]`.
No match → apply standards + voice-and-tone.

### Per-string decision

```
1. pre-approved patterns lookup
2. Standards check for the inferred element type
3. Apply mandatory checks (below)
4. Decide: keep as-is | revise | pre-approved substitution
```

**Mandatory checks:**
- [ ] Active voice unless standards specify otherwise
- [ ] No "please" unless inconvenience or system fault
- [ ] No "sorry" unless data loss, blocked usage, or support contact
- [ ] No exclamation points in errors, confirmations, or instructions
- [ ] No directional words ("above", "below", "following")
- [ ] Negative phrasing rephrased to positive where natural
- [ ] No idioms about sports, money, or animals
- [ ] Sentence case for descriptions, error messages, and help text
- [ ] ICU variable patterns preserved exactly

**Write-once rule**: if a string already passes all checks, keep it as-is.

### Comment grammar (for PR body)

| Tag | Meaning |
|---|---|
| `[Pre-approved]` | Matched pre-approved patterns library — kept or substituted verbatim |
| `[Revised]` | String rewritten to meet standards |
| `[Kept]` | String passed all checks unchanged |
| `[Flag]` | Needs writer attention — cannot be resolved automatically |
| `[Issue•high]` | Clear standards violation, high confidence |
| `[Issue•med]` | Standards principle applied to context |
| `[Issue•low]` | Judgment call, low confidence |

Every `[Revised]` entry in the PR body:
```
Original: "<original string>"
Revised:  "<new string>"
WHY: <one sentence — user impact or rule rationale>
SOURCE: <reference section path>
```

## File Modification Rules

- Modify only **leaf string values within the named section** (or entire file if no section given).
- Do not modify any other section.
- Do not add, remove, or reorder keys.
- Do not change indentation style or formatting.
- Preserve all ICU syntax exactly.
- If a string cannot be confidently reviewed, keep it as-is and flag it in the PR body.

## Commit and PR

### Commit

After all revisions are written:

```bash
git add <path/to/labels-file.json>
git commit -m "<ticket-id> UI text: apply standards to <description or section name>"
```

> If the repo requires signed commits, add `-S` to GPG-sign: `git commit -S -m "..."`.
>
> If the repo uses pre-commit hooks that slow down local commits, add `--no-verify` to bypass them. The build still runs on the PR.

### PR

Open the PR targeting the engineering base branch. Use `gh pr create` if `gh` is authenticated against the repo's host. If not (e.g. for internal GitHub Enterprise instances), provide the writer with the manual PR creation URL:

```
https://<repo-host>/<org>/<repo>/compare/<engineering-base-branch>...<ticket-id>/cx-ui-text-review-<description>-<INITIALS>
```

**PR body structure:**

```markdown
## Summary

CX UI text review — `<section>` section of `<filename>`.
<!-- In PR mode, replace the line above with: -->
<!-- CX UI text review of new/changed strings in PR #<N> (`<engineering-head-branch>`). -->

- Strings reviewed: N
- Strings revised: N
- Pre-approved (pre-approved patterns match): N
- Strings kept unchanged: N
- Flagged for writer/engineering review: N

> Writers are responsible for the accuracy and alignment to standards for all content they create, including content generated with AI tools. A second human review may also be required. This includes pre-approved labels, which should still be looked over for UI element alignment, overall style and product consistency, and accuracy.

## Revisions

<one block per revised string>

## Flags

<one line per flagged string: key path + flag note>

## Pre-approved matches

<list of key paths matched to pre-approved patterns library>
```

Return the PR URL (or manual creation link) to the writer.

## What this skill never does

- Modifies any section other than the one named in Step 1B (file/section mode)
- In PR mode: modifies any string not on a `+` line in the PR diff
- Modifies locale files other than the one(s) touched by the PR or selected in Step 1B
- Adds, removes, or reorders JSON keys
- Rewrites ICU variable syntax
- Commits directly to the engineering branch
- Omits `-S` or `--no-verify` from the commit command
- Force-pushes or amends published commits without explicit writer confirmation
- Proceeds past Step 2 without work item ID confirmation
- Opens a PR without writer confirming the branch name, commit message, and PR title first

## Build caveats

- Committing to some repos triggers a full build on the PR, which takes a long time.
- Some repos check that strings in the JSON file match strings in unit tests. If a revised string is asserted in a test, the build will fail. Flag any string found in test files rather than revising it: `[Flag] String appears in unit tests — coordinate with Engineering before changing.`
- `--no-verify` bypasses pre-commit hooks locally but does not skip the PR build.

## Handoff

The writer reviews the PR diff, accepts or edits suggestions, and remains responsible for the final UI text. Engineering reviews and merges the CX branch and updates any affected unit tests before merging.
