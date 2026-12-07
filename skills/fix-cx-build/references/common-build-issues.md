# Common Build Issues — operational playbook

Live writer doc (re-read every run; it wins if this file disagrees):

https://docs.google.com/document/d/1YRJoDqZDTxQO9Fe5xQmK7A5R_YriLM70zc08iZdkPjc/edit

Match the **Message** column with `contains` / prefix, not a full-string equals. Example messages in the log are instances; the type is the prefix before the first specific filename or id.

If a row is listed under **False Positives** in the live doc, skip it.

Do not change product meaning. Prefer the smallest AsciiDoc edit that makes the logger stop.

---

## error: target of xref not found: TARGET

**Cause:** Missing file, wrong path, or a malformed / not-fully-qualified xref (especially from a partial or another component).

**Do this:**

1. Open the source file from **File Location**. Find every `xref:` (and `<< >>`) that could resolve to TARGET.
2. Parse TARGET:
   - `page.adoc` or `page.adoc#anchor`
   - `component::page.adoc`
   - `component:module:page.adoc`
3. Search for the destination page **on GitHub** (sheet branch or the target component's default/version branch):
   - Same repo first (`git ls-tree -r origin/<branch>` or `gh api .../contents`)
   - If TARGET has a `component::` prefix, find the GitHub `docs-*` repo whose `antora.yml` `name:` equals that component (`gh search code "name: <component>" --filename antora.yml --owner [your-org]`)
   - If not found, `gh search code "filename:<basename>" --owner [your-org]`
4. If the page exists:
   - Point the xref at the current path
   - From a **partial** or **other component**, use a fully qualified xref (`component::file.adoc` or `component:module:file.adoc#anchor`)
   - Keep existing link text if it is already specific; do not switch to generic "click here"
5. If the page was renamed, update the xref to the new filename (confirm with git history or a unique heading).
6. If the page was deleted and no replacement exists, **skip**. Do not delete the sentence or invent a destination.
7. `#anchor` targets: confirm `[[anchor]]` or `[#anchor]` exists in the destination. Antora does not treat a block-id sitting *above* a list item as the list item's id; use an inline anchor on the list item (`* [[anchor]]Item text`). Prefer dashes in new anchors, not underbars.

**Do not:** rewrite the paragraph, retarget to a vaguely related page, or add `component::` without verifying `antora.yml` `name:`.

---

## error: target of image not found: TARGET

**Cause:** Image not fully qualified in a partial used from another repo; image moved or removed.

**Do this:**

1. Find `image::` / `image:` macros that match TARGET in the source file (and in partials that file includes).
2. Search that GitHub ref's `modules/**/images/` (and `assets/`) via `git ls-tree -r origin/<branch>`.
3. If TARGET looks like `component::file.png`, search that component's repo the same way.
4. If found: qualify the image (`component:module:file.png` as required by Antora) or update the filename/path.
5. If missing: `git log --all --full-history -- '*filename.png'` in likely repos. Restore only if history shows an accidental delete **and** the image is still the right screenshot. Otherwise skip; do not drop the image macro just to silence the log.

---

## error: dropping cells from incomplete row detected end of table

**Cause:** Malformed table — column count mismatch, missing `|===`, extra `|`. Line number in the log is often wrong.

**Do this:**

1. Open the file. If a line hint exists, start there, then scan every `\|===` table in the file.
2. For each table: count header cells; every body row must have the same cell count; the table must close with `|===`.
3. Fix only structure: add missing `|===`, add empty cells, remove a stray `|`, or split a row that was accidentally concatenated.
4. Do not rewrite cell prose, add/remove columns of meaning, or "simplify" the table.

---

## error: h1 error: h1 missing in PATH

**Cause:** Page has no `= Title`, or the H1 is commented out.

**Do this:**

1. Open the page. If the H1 is commented out (`////` or `// = Title`), uncomment it when that title is still the page title.
2. If truly missing, add `= Title` matching `nav.adoc` link text for that file (or the only existing H2 if nav has no title). One H1 only, first heading in the file.
3. **Skip** (do not delete) pages that look like unpublished WIP, stubs, or files the writer may still need. Never delete a file unless the writer explicitly asked.

---

## error: section title out of sequence: expected level N, got level M

**Cause:** Heading skip (H2 then H4). Common with partials and wrong `leveloffset`. Avoid adding headings to partials when possible.

**Do this:**

1. In the source file, find the out-of-sequence heading (and any `include::` just above it).
2. Prefer fixing `leveloffset` on the include over rewriting customer-facing heading text.
3. If the file includes release-notes heading partials, use:

   `include::partial$release-notes/rn-headings.adoc[tag=whatsNewIndiscreet,leveloffset=+2]`

   when that is the documented workaround in the live Common Build Issues doc.
4. Do not collapse unrelated sections or change heading wording except to restore a legal sequence (for example `====` → `===` when that heading is clearly a child of the previous H2).

Writer reference: Headings in Partials (linked from the live Common Build Issues doc).

---

## warn: id assigned to section already in use: ID

In default scope (error + warn + info).

**Cause:** Copied a previous release and left the old `[[id]]`.

**Do this:** Find duplicate `[[id]]` / `[#id]` in that file (and included partials). Give the later section a unique id that matches its heading (dashes, not underbars). Update xrefs in-repo that pointed at the old duplicate. Do not change the first (canonical) id if other pages already link to it.

---

## info: possible invalid reference: TARGET

In default scope (error + warn + info). The live Common Build Issues doc lists this Type as `info` (missing anchors, and underbar ids such as `_migrating_from_upstream_uri`).

**Cause:** Anchor missing, or an AI-generated underbar id that does not match the heading. Some of these still resolve; still fix when the missing/wrong anchor is confirmed.

**Do this:** Confirm the destination anchor. Add or rename to a dashed id. Do not "fix" a working xref by inventing a new anchor name.

---

## Types not in the live doc

If the prefix is obvious (typo in a local filename that exists under a slightly different name), apply a conservative path-only fix.

Otherwise skip and list: message, file, why it is blocked. Optionally tell the writer to add it to Common Build Issues.

---

## Cross-repo search cheatsheet

Search **GitHub on the relevant ref**, not the writer's `~/Documents/GitHub` checkout.

```bash
# Does this branch exist on GitHub?
git ls-remote --heads git@github.com:[your-org]/<repo>.git <branch>

# File on that branch
gh api "repos/[your-org]/<repo>/contents/<path>?ref=<branch>" --jq .content | base64 --decode

# Basename search in one repo on a branch (after fetch)
git -C <fetch-cache> ls-tree -r --name-only origin/<branch> | rg 'the-page.adoc$'

# Code search across your org's docs (GitHub)
gh search code "filename:the-page.adoc" --owner [your-org] --limit 20
```

Xref forms:

- Same module: `xref:page.adoc#anchor[Link text]`
- Other component: `xref:component::page.adoc#anchor[Link text]`
- Other module: `xref:component:module:page.adoc#anchor[Link text]`
