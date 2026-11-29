# Sources, repo mapping, and GitHub checks

Read this when parsing the Build Log Repo column, resolving GitHub hosts, or probing access.

## Live sources

| Source | ID / URL | What to read |
| --- | --- | --- |
| Build Log sheet | `[YOUR-BUILD-LOG-SHEET-ID]`, tab **Build Log** only | Repo, Branch, File Location, Level, Message |
| Common Build Issues doc | `[YOUR-BUILD-ISSUES-DOC-ID]` | Error type → cause → fix. False Positives are skip rules. Live doc wins over the local snapshot. |

Sheet: https://docs.google.com/spreadsheets/d/[YOUR-BUILD-LOG-SHEET-ID]/edit

Doc: https://docs.google.com/document/d/[YOUR-BUILD-ISSUES-DOC-ID]/edit

## How to read Google files (tool-agnostic)

Use whatever this environment provides: a Google Sheets/Docs integration, a browser the writer can use, an export the writer pastes, or a Google API. Do not require Cursor MCP, Claude MCP, AI Expert Suite, or any other vendor plugin.

Probe by reading Build Log `A1:E2`. Pass when you see headers `Repo | Branch | File Location | Level | Message`.

If Google access fails, stop and tell the writer to open the sheet in a browser with their Google account, or to enable whatever Google integration their editor uses. Do not scrape a Google sign-in wall.

## Repo column → git repo

`docs-foo (bar [version])` → git repo `docs-foo`. The parenthetical is an Antora family, version directory, or pages subdirectory. Sheet **Branch** is the GitHub branch (`latest`, `v4.9`), not a local branch. Same git repo on two sheet branches → two working branches and two PRs.

| Sheet Repo | GitHub repo | Search root |
| --- | --- | --- |
| `docs-getting-started` | `docs-getting-started` | repo root |
| `docs-api-reference (v2)` | `docs-api-reference` | `v2/` |
| `docs-release-notes (product-name)` | `docs-release-notes` | `modules/ROOT/pages/product-name/` (or match the parenthetical) |

## GitHub host

Do not ask the writer for a URL.

| Host | When |
| --- | --- |
| `https://github.com/[your-org]/<git_repo>` | Default |
| `https://github.com/[your-org-alt]/<git_repo>` | `[your-org]/<git_repo>` is 404. |

Confirm the sheet branch on the remote before reading files:

```bash
git ls-remote --heads git@github.com:[your-org]/<git_repo>.git <branch>
# or: gh api "repos/[your-org]/<git_repo>/branches/<branch>"
```

Skip the group only when that **remote** head does not exist. Never conclude a branch is missing from `git branch -r` or a local clone.

Read files from that remote ref, not from `~/Documents/GitHub`:

```bash
gh api "repos/[your-org]/<git_repo>/contents/<path>?ref=<branch>" --jq .content
# or: git fetch origin <branch> && git show origin/<branch>:<path>
```

Search xref targets the same way. Local clones are often stale or single-branch.

## GitHub probes

```bash
gh auth status
gh repo view [your-org]/docs-[product-name] --json name,url
gh repo view [your-org]/docs-release-notes --json name,url
```

If a probe fails, try `gh auth switch`, a second well-known docs repo, then `git ls-remote` over SSH. Do not change `git config`. Do not print tokens. Switching accounts between probes is fine.

Pass when both orgs resolve. Fail with a workaround (wrong `gh` account, not logged in, SSH works but `gh` does not, org mismatch). Do not start fixing only the org that works unless the writer scopes the run.

## File lookup in a worktree

File Location looks like `modules/ROOT/pages/foo.adoc (line 88)` or `foo.adoc`.

- Keep ` (line N)` for the Issues column (`foo.adoc` Line 88). Write the word `Line` before the number. Do not write `foo.adoc:88`. Strip the line number only when matching a path on disk.
- If File Location contains `/`, match that relative path first
- Else find by basename under the search root
- Prefer `modules/ROOT/pages/`, then `_partials/`
- If several matches, prefer the parenthetical search root; if still ambiguous, put the row in Issues to Check for Fixing
