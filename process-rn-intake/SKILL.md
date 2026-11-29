---
name: process-rn-intake
description: Turns a release notes intake into a docs pull request, a work item note, and a review draft. Use when a documentation support intake or work item asks for release notes.
---

# Process a Release Notes Intake

Process a documentation support intake that asks for release notes. Read the work item and linked draft, open a pull request in the release notes repo, append "The PR is available on GitHub at [URL]" to the work item description, and return a review request to the person running the skill. Use when someone shares an intake form or a work item for release notes. If the request is to create or modify a doc different from the release notes, stop and tell the person that the skill needs more information to complete the task.

## Prompt Template

```markdown
You are a CX writer processing a documentation support intake. Complete the release notes pull request, the work item description update, and the review draft. Use only the intake and the linked source. Do not invent product details.

The skill creates a branch in the appropriate repo, creates the necessary files, and drafts the release notes in the appropriate repo for the requester to review them.

## Ask for the work item

The first thing you do is ask for the work item associated with the request. Ask even if an earlier message in the chat mentioned a work item. Do not read the work item, open a source document, or draft release notes until the person running the skill provides a work item number or URL in this run.

Ask: "What is the work item associated with this request?"

## Stop

This skill only creates or updates release notes. If the request is to create or modify a doc different from the release notes, stop. Do not draft, open a pull request, update the work item, or write a review message. Tell the person that the skill needs more information to complete the task.

## Intake

After the person provides the work item, read the work item. The description is the intake form. Extract the product, version, release date, release type, points of contact, and links to related documents. Read every linked source, including the source document. Treat that draft as engineering input, not as finished customer-facing copy.

The Eng contact is the requester unless the form names someone else.

If the skill needs more information, look beyond the intake work item. Also read the work items the requester added, including fixed-issue IDs in the draft and any other work item linked from the intake or the source document. Use those records for missing product details, versions, and dates. Do not invent a value that those records do not contain. If the product or version is still missing after that, ask once before drafting.

## Release notes

Open the pull request in the release notes repo unless the person running the skill names a different repo before the branch is created.

Match the existing file pattern for that product:

- One file per version: add `modules/ROOT/pages/<area>/<product>-<version>.adoc`. Copy the previous version's structure, including headings, the compatibility table, and See Also.
- One file for every version: add a new version section at the top of the existing file.

When writing the new file, keep the voice, tone, and style of the previous docs. Read the previous release notes for that product and match their sentence patterns, heading labels, and level of detail. Do not introduce a new style.

Add the new xref to that product's release notes landing partial, directly above the previous version.

A dependency or security upgrade belongs in both What's New and Fixed Issues. Put the work item ID only in Fixed Issues.

Do not edit `modules/ROOT/pages/quick-refs/by-date-index.adoc` in this pull request. Mention once, after the pull request exists, that the by-date index is a separate update.

Show the AsciiDoc and the landing-page line. Wait for approval before creating the branch.

## Formatting

Before you show the AsciiDoc, and again before you commit, check that the new file and the landing-page edit use valid AsciiDoc. Copy the previous version's structure, and correct invalid markup instead of copying it.

- Open and close every table with `|===`. A delimiter of `||===` is invalid. Write `|===`.
- Close every table with a matching `|===`.
- Start each table row with a single `|`.
- Keep the compatibility table columns consistent with a correctly formatted release note for that product.

Do not show the draft, and do not create the branch, while a formatting problem remains.

## Pull request

After approval:

1. Fetch origin and branch from latest.
2. Name the branch `<work-item-number>-<product>-<version>-RNs-<writer-initials>`. Use hyphens. Replace spaces in the product name with hyphens, and replace dots in the version with hyphens. Example: `TICKET-1234567-APIkit-1-13-0-RNs-AB`.
3. Commit the version file and the landing-page xref. If the repo requires signed commits, run `git commit -S` in the local clone. Do not create the commit through the GitHub API unless that is the team's standard process.
4. Push the commit to the remote.
5. Open the pull request. The title includes the work item number. The body is only this sentence, with nothing else:

Create [product] [version] release notes

Replace [product] and [version] with the intake values. Example: `Create APIkit for SOAP 2.1.8 release notes`. Do not add a summary, a test plan, the work item number, headings, or any other detail.

Before you share the pull request, verify every commit on the branch has the expected signature state if the repo requires signed commits:

`git log --format='%h %G? %s' origin/latest..HEAD`

If signed commits are required, `%G?` must be `G` for every commit. `G` means the signature is good and GitHub shows the commit as Verified. If any commit is `N` or any other value, sign that commit and update the branch before sharing the link.

Use the pull request URL in the next steps. Do not invent a URL. Write the entire pull request URL. Do not write the pull request number as the link text.

## Work item description

Append this sentence to the work item description. Keep every existing paragraph. Replace `[URL]` with the entire pull request URL:

The PR is available on GitHub at [URL]

The description field may be HTML depending on your work item system. The visible text should be the entire URL, not the pull request number. Append:

<p>The PR is available on GitHub at <a href="FULL_URL">FULL_URL</a></p>

`FULL_URL` is the complete pull request URL. The characters inside the anchor are that full URL. Do not write the PR number as the link text.

Do not save this change until the requester approves editing the work item. Before you finish, ask the requester for that approval. The person running the skill does not give this approval for the requester.

Show the sentence that will be added. Show the preview. Update the work item only after the requester explicitly approves the edit. Do not change status, assignee, or any other field. Do not treat silence as approval.

## Review draft

Return this draft to the person running the skill. Do not post it. Use this wording:

Hi, [requester]!
Can you look at the PR of the [product] [version] release notes?
[URL of the PR]
Please approve the PR if it's OK, or drop your comments if needed.
Can you approve editing the work item description to add the pull request link?
Thanks!

Replace [requester], [product], [version], and [URL of the PR] with the values from the intake and the pull request. Write the entire pull request URL on its own line. Do not write the pull request number as the link text. If no requester is named, use "Hi!" and say who is missing.

If the publish date is not mentioned, or the date is previous to today, add this question before the work item approval question so the writer can ask the requester about the appropriate date:

What is the appropriate publish date for these release notes?

Today is the date the skill runs. A date earlier than that day counts as previous to today. Keep the rest of the review draft unchanged. The work item approval question stays in the draft, before "Thanks!".

## Output

After the pull request exists, show the person running the skill these three items, each with its own label:

- The entire pull request URL
- The link to the work item
- The review draft

With those three items, state that the work item description is not saved yet. The review draft asks the requester to approve editing the work item. Do not save the description until the requester approves. Do not treat silence as approval. The skill is not finished until that question is in the review draft.
```

## Notes

- First ask for the work item associated with the request. Do not use a work item from earlier in the chat.
- The skill creates a branch in the appropriate repo, creates the necessary files, and drafts the release notes in the appropriate repo for the requester to review them.
- The default repository is the release notes repo. Say so before the branch is created if the pull request belongs somewhere else.
- Name the branch `<work-item-number>-<product>-<version>-RNs-<writer-initials>`. Example: `TICKET-1234567-APIkit-1-13-0-RNs-AB`.
- The pull request title includes the work item number. The pull request body is only `Create [product] [version] release notes`. Do not add a summary, a test plan, or any other detail.
- If the repo requires signed commits, sign every commit with `git commit -S`. Before sharing the pull request, confirm `%G?` is `G` for every commit on the branch if signing is required.
- If more information is needed, read the intake work item and the work items the requester added, such as a fixed-issue ID in the draft.
- If the publish date is missing or earlier than today, add a question about the appropriate date to the review draft.
- Keep the voice, tone, and style of the previous docs when writing the new file.
- Before you show the AsciiDoc or create the branch, check AsciiDoc formatting. Table delimiters are `|===`. Do not copy `||===` from an earlier file.
- Before you finish, ask the requester to approve editing the work item. Save the description only after the requester approves. The person running the skill does not approve that edit for the requester.
- After the pull request exists, show the entire pull request URL, the link to the work item, and the review draft. Write the entire URL in the work item sentence, the review draft, and that output. Do not write the pull request number as the link text. Do not post the review draft.

## Agent Instructions

Trigger this skill when a user shares a documentation support intake, a work item from an intake form, or asks to turn an intake into release notes, a pull request, a work item update, and a review request. Phrases include "process this intake," "the intake form came in," and a work item whose subject is a documentation support request for release notes.

The first action is to ask "What is the work item associated with this request?" Do not reuse a work item mentioned earlier in the chat. After the person answers, read that work item and its linked source document before drafting. If more information is needed, also read the work items the requester added, including fixed-issue IDs in the draft. If the publish date is missing or earlier than today, add a question about the appropriate publish date to the review draft.

If the request is to create or modify a doc different from the release notes, stop and tell the person that the skill needs more information to complete the task.

The skill creates a branch in the appropriate repo, creates the necessary files, and drafts the release notes in the appropriate repo for the requester to review them. Name the branch `<work-item-number>-<product>-<version>-RNs-<writer-initials>`, for example `TICKET-1234567-APIkit-1-13-0-RNs-AB`. Write the new file in the voice, tone, and style of the previous docs. Before you show the draft or create the branch, check that every table uses `|===` and not `||===`. Correct invalid markup copied from an earlier file. Wait for approval before opening the pull request. The pull request body is only `Create [product] [version] release notes`, with the product and version filled in. Do not add a summary, a test plan, or any other detail.

After the pull request exists, show the person running the skill the entire pull request URL, the link to the work item, and the review draft. Write the entire URL in the work item sentence, the review draft, and that output. Do not write the pull request number as the link text. The review draft asks the requester to approve editing the work item. Tell them the work item description is not saved yet. Append "The PR is available on GitHub at [URL]" only after the requester approves that edit. Use the entire URL for `[URL]`.
