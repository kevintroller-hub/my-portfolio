# Writer-facing output format

Read this before showing tables. Use these titles, descriptions, and columns on every run. Do not rename tables. Do not drop columns.

Forbidden titles and columns: Ready for PRs, Skipped, Logged issue, Why, What changed, Proposed solution (singular).

If a table has no rows, still show the title, the description, and `None this run.`

Never use HTML in writer-facing output (`<br>`, `<br/>`, `<ul>`, `<li>`). Chat markdown shows those tags as literal text.

## Issues Ready to Fix

One Build Log row → one table row. Repeat Repo and Branch when a repo has more than one issue. Do not merge Issues or Fix into one cell.

```
### Issues Ready to Fix

These rows have confirmed AsciiDoc fixes on local branches and are ready to open as pull requests.

| Repo | Branch | Issues | Fix |
| --- | --- | --- | --- |
| `docs-[product-name]` | `[WORK-ITEM-ID]-fix-xref-[initials]` | xref target does not exist (`configure-features-headers-stop.adoc` Line 142) | Updated the xrefs in configure-features-headers-stop.adoc to point at the correct pages. |
| `docs-[product-name]` | `[WORK-ITEM-ID]-fix-xref-[initials]` | duplicate section id (`request-compression.adoc` Line 18) | Removed the duplicate anchors in the request-compression topic to stop duplicate section ids. |
```

Branch names use this run's writer initials ([writer-name] → [initials]). Do not hardcode initials.

## Issues to Check for Fixing

One Build Log row → one table row. Put each proposed solution on its own markdown list **under** that table, still inside this section. Do not put A/B options, bullets, or “reply with the topic filename” inside a table cell.

```
### Issues to Check for Fixing

These rows could not be fixed automatically because the target is missing, ambiguous, or needs a writer decision. After you answer the question about the Issues Ready to Fix table, I will ask about each row here. If you say yes, those pull requests open before these questions. A later fix in a repo that already has a pull request is added to that pull request.

| Repo | Issues | Proposed solutions |
| --- | --- | --- |
| `docs-[product-name]` | xref target does not exist (`get-started.adoc` Line 88) | See options below |

**`docs-[product-name]`** — xref target does not exist (`get-started.adoc` Line 88)

- (A) Create the missing setup-third-party-providers topic in docs-[product-name] to resolve the xref from get-started.adoc.
- (B) Retarget the xref in get-started.adoc to point at the correct page.
```

The table cell for Proposed solutions is always `See options below`. The real options are the markdown list that follows. One option → one list item with no letter. Two or more → `(A)` / `(B)` labels. Do not write `or` between options. Do not use `a.` / `b.` labels.

## Closing question (verbatim)

```
Do you want me to create pull requests for the fixes in the Issues Ready to Fix table?

Reply yes or no.
```

Do not mention what happens on no. Do not start Issues to Check for Fixing questions yet. Do not commit, push, or open PRs in the same turn as this question. A yes answer opens the Issues Ready to Fix pull requests before the first per-row question.

## Issues column (both tables)

Describe the Build Log Message type, not a count (`1 error`). Always append the source location as `` (`{basename}` Line {line}) ``. Write the word `Line` before the number. Do not use `file.adoc:473`.

| Spreadsheet Message prefix | Issues phrase |
| --- | --- |
| `target of xref not found` | xref target does not exist |
| `dropping cells from incomplete row` | incorrect table format |
| `id assigned to section already in use` | duplicate section id |
| `possible invalid reference` | possible invalid reference |
| `target of image not found` | image target does not exist |
| `h1 error: h1 missing` | missing H1 |
| `section title out of sequence` | section title out of sequence |

Pattern: `{phrase} (`{file.adoc}` Line {line})`

Examples:

- `xref target does not exist (`get-started.adoc` Line 88)`
- `incorrect table format (`formats-flatfile-config.adoc` Line 41)`
- `xref target does not exist (`policies-included-a2a-v1-bedrock-guardrails.adoc` Line 473)`

`{file.adoc}` is the File Location basename (not the full path). `{line}` is the place in that file to inspect:

1. Use the integer from ` (line N)` on the sheet when that cell has one. Do not replace a sheet line number with a different line.
2. When the sheet has no ` (line N)`, open the file on the sheet branch and use the line where the logged problem occurs. For `target of xref not found: TARGET`, use the line of the xref macro whose target is TARGET. Example: `a2a-proxy.adoc` is missing from `policies-included-a2a-v1-bedrock-guardrails.adoc` Line 473, so the Issues cell is `xref target does not exist (`policies-included-a2a-v1-bedrock-guardrails.adoc` Line 473)`.
3. If the target occurs more than once, use the line that matches the logged message. If several lines match and the sheet did not give one, put each Build Log row on its own table row with that occurrence's line.
4. If no line can be found, use `` (`{file.adoc}`) `` with no `Line` number.

Do not drop a line number that the sheet or the file provides.

## Fix column (Issues Ready to Fix)

Past tense, one sentence:

`{Action verb} {what} in {topic-or-file} to {why}`

Examples:

- Escaped the pipe character in troubleshooting-plugin.adoc to fix table rendering.
- Updated the PDK 1.10 xrefs in policies-pdk-configure-features-headers-stop.adoc to point at the Gateway environment-variable pages.

Name the topic or `.adoc` file. Say what the change achieves. One spreadsheet row → one sentence. Never join two fixes with HTML or `•`.

## Proposed solutions (Issues to Check for Fixing)

Imperative, one sentence per option:

`{Action} {what} in {topic-or-file} to {why}`

These are alternatives, not a sequence. Use a markdown list (`- `), not `•` and not HTML:

```
- (A) Create the missing setup-third-party-providers topic in docs-general to resolve the xref from get-started.adoc.
- (B) Retarget the xref in get-started.adoc to point at the govern-APIs page.
```

Name the source topic. Do not put “If you choose B, reply with the topic filename to use” in the table or in this list. That sentence belongs only in the per-row question.

## Per-row question (after the first-table pull requests, or after no)

Ask one Issues to Check for Fixing row at a time. Always add `(C)` for a writer-specified fix. If an option needs a filename or path, ask for it on that same list item. Use markdown `- ` lists.

The Issue line names two different files when an xref is broken. The missing target comes from the Build Log Message. The source file is the File Location, with the line from the Issues column. Do not write the source file as if it were the missing target.

```
Repository: docs-[product-name] (docs-[product-name], branch latest)
Issue: xref target (`apps-not-showing-sidebar.adoc`) does not exist in `am-faq.adoc` Line 347
Proposed solutions:

- (A) <first option>
- (B) <second option>. If you choose B, reply with the topic filename to use.
- (C) A different solution you want applied. If you choose C, reply with the instructions.

Reply A, B, or C.
```

Pattern for an xref: `xref target (`{missing-target}`) does not exist in `{source-file.adoc}` Line {line}`

Pattern for any other issue: `{phrase} in `{source-file.adoc}` Line {line}`

Example of the xref pattern filled in: `xref target (`a2a-proxy.adoc`) does not exist in `policies-included-a2a-v1-bedrock-guardrails.adoc` Line 473`

Write `Line` before the number. Do not write `file.adoc:473`. Omit `Line {line}` only when no line can be found. Keep “If you choose B…” on the (B) item. Do not insert it between (A) and (B).

## Pull requests created

Show this table twice when the writer says yes:

1. Immediately after the Issues Ready to Fix pull requests are opened, before the first per-row question. Description: these are the Issues Ready to Fix pull requests. Issues to Check for Fixing continues next.
2. After every Issues to Check for Fixing row is answered and its commits are pushed. Description: these are every pull request opened in this run, from both tables.

```
### Pull requests created

These pull requests include every agreed fix from Issues Ready to Fix and Issues to Check for Fixing.

| Repo | Branch | Pull request |
| --- | --- | --- |
| `docs-[product-name]` | `[WORK-ITEM-ID]-fix-xref-[initials]` | https://github.com/[your-org]/docs-[product-name]/pull/123 |
```

Use the full PR URL. One row per pull request. When later commits were added to an existing pull request, list that URL once. If a PR failed, put the error in the Pull request cell. If the writer said no, the final table lists only pull requests opened for agreed Issues to Check for Fixing rows.
