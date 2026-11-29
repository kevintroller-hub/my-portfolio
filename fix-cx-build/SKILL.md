---
name: fix-cx-build
author: [your-initials]
description: >
  Fix documentation site build errors, warnings, and info. Use when the writer
  says fix the build, fix build errors, fix antora errors, or clean the build log.
compatibility: >
  Requires git, GitHub CLI (gh), and read access to the Build Log Google Sheet
  and Common Build Issues Google Doc. Works in Cursor, Claude Code, VS Code,
  Windsurf, or any agent that can read those Google files and run git/gh.
  Does not depend on a specific AI vendor plugin.
metadata:
  author: [your-initials]
  category: build-deliver
---

# Fix CX Build

Clear Antora build errors, warnings, and info across Antora `docs-*` repositories using the live Build Log sheet and the Common Build Issues playbook.

Default scope: every repo in the Build Log; Level `error`, `warn`, and `info`; work item optional. Open Issues Ready to Fix pull requests as soon as the writer says yes. Add later fixes for that same repo and sheet branch onto those open pull requests.

## Instructions

### 0. Prerequisites

Show this list first, then fill Status.

```
Prerequisites this run will check:

1. Work item (optional)
   - Writer provides a work item ID (optional)
   - Used to name local branches and pull requests: [WORK-ITEM-ID]-fix-description-{writer-initials}

2. Google access
   - Can read the Build Log sheet and Common Build Issues doc
   - Your Google account has access to those files

3. GitHub (github.com/[your-org])
   - git and gh can view [your-org]/docs-[product-name]

4. GitHub (github.com/[your-org])
   - git and gh can view [your-org]/docs-[product-name]
```

Then show:

```
Prerequisite checks

| # | Check | What it proves | Status |
| --- | --- | --- | --- |
| 1 | Work item | Branch and PR names use the work item ID (optional) | Pass — [WORK-ITEM-ID] / Skip — no work item provided |
| 2 | Google access | Can read the live Build Log sheet | Pass / Fail — how to fix |
| 3 | GitHub | Can open github.com/[your-org] docs repos | Pass / Fail — how to fix |
| 4 | GitHub (second org) | Can open github.com/[your-org] docs repos | Pass / Fail — how to fix |

Next: read the Build Log  |  Stopped: <failed check>
```

Read [references/github-and-sources.md](references/github-and-sources.md) for how to probe Google and GitHub without a vendor-specific plugin.

**Work item ID (optional):** look in this conversation for a work item ID. If provided, include it in branch and PR names:
`[WORK-ITEM-ID]-fix-description-{writer-initials}`
(writer-initials come from this writer's name, for example [writer-name] → [initials])

Do not invent a work item ID. Do not hardcode another writer's initials.

**Branch and PR title:** `{WORK_ITEM_ID}-fix-{short-description}-{writer-initials}`

- `{short-description}` — lowercase slug of the primary fix (`xref`, `table`, `duplicate-id`, or `build` when mixed)
- `{writer-initials}` — lowercase initials from `git config user.name` or the GitHub account name ([writer-name] → [initials]). Never change git config.

If the same git repo needs more than one branch this run, insert the sheet branch: `[WORK-ITEM-ID]-fix-table-v4.12-[initials]`.

### 1. Read the Build Log

Read only the **Build Log** tab. Keep rows where Level is `error`, `warn`, or `info`. Skip empty rows and False Positives from the live Common Build Issues doc.

Row 1 is `Last updated: …`. Row 2 is headers. Data starts at row 3. Parse File Location as a path plus optional ` (line N)`. Use the path to find the file. Put `{basename} Line {N}` in the Issues column. Write the word `Line` before the number. Do not write `file.adoc:473`. Do not strip a line number that is already on the sheet. When the sheet has no ` (line N)`, find the line in that file where the logged problem occurs and include it. For an xref, that is the line of the xref macro whose target matches the Message. See [references/output-format.md](references/output-format.md).

### 2. Read Common Build Issues

Read the live Google Doc, then [references/common-build-issues.md](references/common-build-issues.md). If they disagree, follow the live doc.

### 3. Intake summary

Group remaining rows by `(git_repo, branch)`. Show the sheet timestamp, error/warn/info counts, repo count, message kinds, and False Positives skipped. Then start fixing. Do not wait for OK to edit files.

### 4. Fix from GitHub remotes

GitHub on the sheet branch is the source of truth. Do not use the writer's local checkout to decide whether a file or branch exists.

For each group:

1. Resolve host and branch using [references/github-and-sources.md](references/github-and-sources.md).
2. Fetch the remote SHA and add a worktree so the writer's clone stays untouched:

   ```bash
   git fetch origin refs/heads/<branch>:refs/remotes/origin/<branch>
   git worktree add -b {WORK_ITEM_ID}-fix-{short-description}-{writer-initials} /tmp/cx-build-fix/<git_repo>-<branch> origin/<branch>
   ```

   A local clone may be a fetch cache only. If it is single-branch, fetch the sheet branch by full refspec. Do not skip because the working tree is dirty. Do not check out the sheet branch in the writer's clone.
3. Apply [references/common-build-issues.md](references/common-build-issues.md). Put unconfirmed rows in Issues to Check for Fixing.

### 5. Show both tables and ask

Read [references/output-format.md](references/output-format.md) and show **Issues Ready to Fix** then **Issues to Check for Fixing**, then the yes/no question. Stop. Each Build Log row is its own table row. Issues includes `file.adoc` Line N when a line is on the sheet or can be found in the file.

- **Yes** — open pull requests for the Issues Ready to Fix diffs now. Go to step 7 for those repos only, show the Pull requests created table, then go to step 6. Do not wait for Issues to Check for Fixing.
- **No** — leave first-table diffs out of pull requests. Go to step 6.

### 6. Walk Issues to Check for Fixing

Start this step only after step 5's yes/no answer. If the writer said yes, the first-table pull requests already exist.

Ask one row at a time using the shape in [references/output-format.md](references/output-format.md). The Issue line names the missing target and the source file separately. Apply agreed edits locally. Do not open a new pull request in this step.

- **(A)** or **(B)** with any required filename — apply that fix, then ask the next row
- **(C)** with instructions — follow those instructions only, then ask the next row
- One reply may cover every remaining row the writer names. Apply each named fix, then ask the next row that is still unanswered.
- Skip — go to the next row without editing

If they send a letter without required input, ask for that input before editing. Do not invent a filename or product behavior.

### 7. Open pull requests

One pull request per `(git_repo, sheet-branch)`.

**After yes in step 5**, open pull requests for Issues Ready to Fix only. Show the Pull requests created table for those pull requests, then start step 6.

**After the last Issues to Check for Fixing row:**

- If that repo and sheet branch already has a pull request from this run, commit the new edits and push them onto that same branch. Do not open a second pull request. Update the existing pull request body so the summary table includes the new rows and still uses the body below.
- If that repo has no pull request yet, open one for the agreed second-table edits.
- Leave first-table diffs out when the writer said no in step 5.

```bash
git add -- <changed files only>
git commit -m "$(cat <<'EOF'
{WORK_ITEM_ID}: Fix Antora build errors, warnings, and info on <sheet-branch>

<one sentence: what kinds of issues and how many files>
EOF
)"
git push -u origin HEAD
gh pr create --title "{WORK_ITEM_ID}-fix-{short-description}-{writer-initials}" --body "$(cat <<'EOF'
## Summary
- Work item: `{WORK_ITEM_ID}`
- Fixes from the [Build Log]([YOUR-BUILD-LOG-SHEET-URL]) (`Last updated: <timestamp>`).

| File | Level | Logged message | Fix |
| --- | --- | --- | --- |
| `<path>` | error/warn/info | `<message>` | `<what changed>` |

## Test plan
- [ ] These Build Log rows are resolved for this repo/branch
- [ ] No unrelated content rewrites in the diff
EOF
)"
```

Use that body for every pull request. Do not add, drop, or rename the Summary bullets, the table columns, or the Test plan. One Build Log row is one table row. `<path>` is the repo-relative file path in backticks. Level is the sheet Level. Logged message is the sheet Message. Fix is one sentence.

When new commits land on an existing pull request, edit that body with `gh pr edit` so the same table lists every row fixed on that pull request.

If `gh pr create` fails because of a GitHub org mismatch, switch the `gh` account, create the PR, then switch back. Never change git config.

After the first-table pull requests, show the **Pull requests created** table for those pull requests. After the last second-table row is pushed, show that table again with every pull request opened in this run, including the first-table pull requests. One row per pull request. Use the same URL when later commits were added to an existing pull request. If there is nothing to open, say so. Do not create empty PRs.

## Examples

**Example 1**

Input: `Fix the cx build`

Output: Prerequisite table, then both issue tables, then `Do you want me to create pull requests for the fixes in the Issues Ready to Fix table?` No PRs yet. No second-table questions yet.

**Example 2**

Input: `Yes` (after the first-table question)

Output: Open the Issues Ready to Fix pull requests now and show the Pull requests created table. Then ask the first Issues to Check for Fixing row with (A), (B), and (C). The Issue line names the missing target and the source file, for example `xref target (`apps-not-showing-sidebar.adoc`) does not exist in `am-faq.adoc` Line 347`. (B) asks for a topic filename if retargeting.

**Example 3**

Input: `A` on the last second-table row, after the writer also said yes to the first table

Output: Push that repo's new edits onto the pull request already opened for it. Open a new pull request only for a repo that does not have one yet. Then show the Pull requests created table with every pull request URL from both tables.

## Do NOT

- Invent product behavior, xref targets, filenames, or a work item ID
- Drop a line number from the Issues column when the sheet has one, or when the line can be found in the file
- Write the source file as if it were the missing xref target
- Use HTML (`<br>`, `<ul>`) in writer-facing tables or lists; use markdown `- ` lists under the second table
- Treat the writer's local clone as proof a branch or file exists or is missing
- Open Issues Ready to Fix pull requests before the writer answers yes
- Wait to open those pull requests until Issues to Check for Fixing is finished
- Open a second pull request for a repo and sheet branch that already has one from this run
- Open second-table pull requests before every Issues to Check for Fixing row has an answer
- Force-push, skip hooks, amend an already-pushed commit, or commit secrets
- Edit `latest` / version base branches directly
- Delete pages or comment out files to silence the log unless the writer asked
- Depend on Cursor MCP, Claude MCP, or any other vendor-only tool; use git, gh, and whatever Google access this environment has
