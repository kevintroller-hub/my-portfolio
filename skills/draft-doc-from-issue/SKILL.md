---
name: draft-doc-from-issue
author: ktroller
description: >
  Turn a GitHub issue doc request (issue number) into a docs PR: analyze the
  issue, gather missing details from related issues and Slack, draft in your
  house style, cite sources, then commit, push, and open a PR.
---

# Draft a Doc Change from a GitHub Issue

Take a GitHub issue (a doc request asking for a documentation change) and carry it all the
way to an open pull request: understand the request, gather the real content from wherever it
lives (the issue, related issues, or Slack), draft the change in your house style, show the
writer where every detail came from, and open the PR.

The goal is a trustworthy draft. Never invent product behavior. If the details that would make the
change accurate aren't written down anywhere, say so and stop — a wrong doc is worse than a missing
one.

## When to Use

- A writer shares a GitHub issue number that requests a documentation change or update
- A writer says "draft the doc change for #1234" or "the dev filed a doc bug, can you write it"
- A writer wants a doc PR opened from a tracked GitHub issue

## What You Need from the Writer

Confirm you have these before starting. Ask for anything missing.

1. **The GitHub issue number** of the doc request (for example, `#1234`).
2. **The docs repo and the target page(s)** — which `.adoc` file(s) the change lands in. If the
   issue names the page, use it; otherwise ask.
3. **The branch to work on.** If the writer is already on a working branch, use it. If they're on
   `main`/`master`, create a descriptive branch (for example `issue-1234-doc-update`) rather than
   committing to the trunk.

## Workflow

### Step 1 — Analyze the doc request

Read the GitHub issue and understand what's actually being asked: which product/page, what is
changing (new feature, corrected behavior, deprecation, added step), and who requested it.

Fetch the issue using the `gh` CLI:

```bash
gh issue view ISSUE_NUMBER --json number,title,body,assignees,labels
```

If `gh` isn't authenticated, run `gh auth login` and retry.

Write down, in your own words, the specific change the docs need. That statement is what you'll try
to substantiate in the next step.

### Step 2 — Find the content to draft with

Decide whether the issue already contains enough concrete detail to write an accurate change
(exact behavior, field names, steps, limits, versions), then gather from more sources only if
needed:

1. **The issue itself.** If the proposed change and its supporting detail are already in the
   issue, use that and skip ahead to drafting. Don't go hunting for information you already have.

2. **Related GitHub issues.** If the issue is thin, look for other issues that describe the same
   change — the parent epic's issues, issues with the same label, and anything linked or referenced
   (related URLs, "blocked by", the implementing issue behind a doc bug). Search by feature keywords
   and by milestone.

   ```bash
   # Issues with the same label
   gh issue list --label "LABEL_NAME" --state all

   # Keyword search across issues
   gh issue list --search "feature keyword" --state all
   ```

3. **Slack threads.** Search the relevant product/docs channels for the feature or issue number.
   Use the Slack tools (`slack_search_public`/`slack_search_public_and_private`, then
   `slack_read_thread`) to pull the discussion where engineers describe how the feature actually
   works. Keep the permalink of any thread you rely on.

4. **Nowhere.** If, after checking the issue, related issues, and Slack, the details still aren't
   written down anywhere, don't guess. Tell the writer the change can't be drafted accurately yet
   and that the details need to be confirmed with the developer team — name the specific open
   questions (for example: exact field name, whether the limit is per-org or per-user, the minimum
   runtime version). Then stop.

Track the source of every fact as you gather it — you'll cite these in Step 4.

### Step 3 — Draft the change

Draft the documentation change against the target `.adoc` page. Match the surrounding page's
structure and AsciiDoc conventions. Write in your house style:

- **Active voice.** "The connector retries the request", not "The request is retried by the
  connector."
- **Use contractions for negatives.** Write "don't" and "doesn't", never "do not" or "does not".
- **Don't write "the following."** Use "this" or "these" for whatever the sentence points to —
  "Configure these properties" or "Run this command", not "Configure the following properties."
- **Present tense, second person** for instructions ("Select **Deploy**"), consistent with the
  existing page.

Show the writer the draft as a diff or a clearly marked before/after of the affected section so
they can see exactly what changes.

### Step 4 — Present the analysis (always)

Every run ends with the same structured analysis so the writer can review provenance and decisions
at a glance before anything is committed. This matters because the writer needs to trust the draft
and know exactly where each fact came from and what you decided on their behalf. Always present the
draft as a diff or before/after, and alongside it report this analysis:

1. **Issue and branch** — the issue number, its title, and the branch you're working on.

2. **Requested change vs. what you did** — a table mapping each thing the issue asks for to what
   you drafted and where it landed (file and section). Include anything the issue asked for that
   was **already documented**, and say you intentionally didn't duplicate it rather than silently
   skipping it.

   | Issue request | Status |
   |---|---|
   | WAF/DDoS statement | Added to `ch2-networking-guide.adoc` under *Firewall Rules and Port Access* |
   | Restart windows | Already documented on `ch2-understand-app-restart.adoc` — clarified, not duplicated |

3. **Style applied** — one line confirming active voice, contractions, and no "the following", plus
   any local-consistency choices you made (matching the page's capitalization, reusing an existing
   link instead of a new one).

4. **Sources** — where each fact came from, so the writer can verify it. Never present a Slack- or
   issue-sourced claim as if it were common knowledge.

   ```
   ## Sources
   - GitHub issue #1234 — "Subject of the issue" (the doc request)
   - GitHub issue #1237 — implementing issue, behavior details in body
   - Slack #product-channel — thread from @dev-name, <permalink>
   ```

   If everything came straight from the request issue, say so plainly ("All detail came from the
   request issue #1234"). Distinguish facts you actively gathered from evidence merely referenced
   inside the issue.

5. **Open decisions** — any judgment calls the writer should confirm (for example, which page a
   note belongs on when the issue is ambiguous), or, when information was missing, the specific open
   questions to confirm with the developer team.

### Step 5 — Commit, push, and open the PR

Once the writer has seen the Step 4 analysis and is happy with the draft, land it:

1. Make the edit to the `.adoc` file(s).
2. Commit on the working branch with a message that references the issue, for example
   `docs: <short summary> (#1234)`.
3. Push the branch to the remote.
4. Open the PR with `gh pr create`. Title it with the change summary; in the body, reuse the Step 4
   analysis — summarize the change, link the GitHub issue, and include the same **Sources** list so
   reviewers can trace every detail.

If `gh pr create` fails with an Enterprise Managed User error ("As an Enterprise Managed User, you
cannot access this content"), the active GitHub account can't open PRs on the org. Check
`gh auth status` for another authenticated account that can (`gh auth switch --user <name>`), create
the PR, then switch back. If no account works, push still succeeded — give the writer the compare
URL (`https://github.com/<org>/<repo>/compare/<base>...<branch>?expand=1`) to open it manually.

Follow normal git safety: don't touch git config, don't force-push, and only commit the doc files
relevant to this change. Return the PR URL to the writer.

## Do NOT

- **Don't invent product behavior.** If the detail isn't in the issue, a related issue, or Slack,
  escalate to the dev team instead of guessing.
- **Don't drop citations.** A drafted fact without a source the writer can check isn't done.
- **Don't commit to `main`/`master`.** Work on a branch and open a PR.
- **Don't rewrite unrelated parts of the page.** Keep the change scoped to what the request asks
  for.
- **Don't use "do not"/"does not" or "the following"** in the drafted prose — they violate the
  style the writer expects.

## Example

**Input:** "Draft the doc change for #1102931 — it's a doc bug on the log integration page."

**Flow:**
1. Read issue #1102931. Body says "log forwarding now supports Splunk HEC" but gives no config steps.
2. The request issue is thin, so search GitHub: related issues under the same milestone have one
   with the exact token field and endpoint format. Search Slack `#product-channel` and find a thread
   from the feature dev confirming the minimum runtime version.
3. Draft the new "Forward logs to Splunk" section on the target `.adoc` page in active voice, using
   contractions and "this/these" — no "the following".
4. Present the analysis: the draft as a before/after, a request-vs-done table, the style line, and a
   Sources list (issue #1102931, related issue #1103044, the Slack permalink), plus any open decisions.
5. On the writer's OK: commit `docs: add Splunk HEC log forwarding (#1102931)`, push, and open the
   PR reusing that analysis.

## Notes

- This skill assumes an AsciiDoc (`.adoc`) docs repo. The style rules (active voice, contractions,
  no "the following") are the writer's house style and apply to the drafted prose, not to this file.
