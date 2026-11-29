# Adding Release Notes to the Latest Landing Page

## What does this page do?

Describes how you can add your release notes page to the landing page's Latest Releases section.

## Who is this page for?

Technical Writers who work with release notes.

## tl;dr

You can add a link to any release notes page to the landing page, so it can be more visible. See your team's example PRs for reference.

## Overview

In the landing page, there is a section named Latest Releases which lists links to important releases to improve their visibility, so customers can be informed with the latest changes and enhancements.

The list of releases is dynamically generated based on a page attribute. Continue reading for the steps.

## Add the Latest Releases Page Attribute

1. In any page in an onboarded repo, pick a release that is important enough to be listed in the Latest Releases list on the landing page.
   - In general, any release with a What's New section should be included in the Latest Releases list.
   - If you are unsure, review [How to Decide Whether to Add Your Release Notes to Latest Releases](#how-to-decide-whether-to-add-your-release-notes-to-latest-releases).

2. Add the page attribute in this format `:page-revdate: October 26, 2022` to the top of the page.

3. Submit this change as a pull request, and get it approved and merged.

4. Because your release has a What's New section, draft a doc announcement using your team's standard communications workflow.

5. At the next deployment, the page is eligible to be posted in the Latest Releases list on the landing page.

## How to Decide Whether to Add Your Release Notes to Latest Releases

Because there are a lot of release notes and you can only list a few links, choose the most important ones that customers should see. The use of the page attribute means that each page must be intentionally opted in to be eligible to be listed.

Use this guide to decide whether to add the page attribute to the release note page:

- **What's New**: If the Release Notes have this section, the release should probably appear in Latest Releases.

- **Brand New Products**: For example:
  - New platform services
  - New CLI versions
  - New deployment targets

- **Big version updates**: For example:
  - Major runtime version updates

- **Significant feature releases** (in particular if they originated as a customer idea)

- **Connector Releases**:
  - Only include connectors with a `.0` at the end of the version (only minor and major versions).

**When in doubt, ask your manager or team lead.**

> **Note**: Sometimes, due to deployment issues, a new version (2.2) release will look like a patch (2.2.5) because the version needed to be bumped in the deployment. Because those releases have What's New sections, they should be included in Latest Releases.

## How are the pages chosen?

To be eligible to be posted on the landing page, the pages must:

- have the page attribute `page-revdate` with the value in the `<month in long written format> <date>, <year>` format.
- have a valid date value (bad or misspelled values like `December 32, 2022` or `December 12, 2022` would deem the page ineligible)

The eligible pages are ranked by the `page-revdate` value from newest to oldest, and then in alphabetical order. The number of links shown on the page is configured in the docs site playbook using the `numberOfReleaseNotesItems` attribute. The `page-revdate` value is recaptured at every deployment, so if you make a mistake, correct it before the next build.

## How can I test my date value?

For best practice on consistency, stick with the `<month in long written format> <date>, <year>` format as much as possible. That being said, if you need to input a value that doesn't fit the format (for example, your release notes is for the entire month of Feb 2023), here's how you can test the date value in advance:

1. Open https://playcode.io/javascript, replace the content in the top editor (script.js) with:

   ```javascript
   console.log(new Date('December 32, 2022'))
   ```

2. Once you have done that, the console at the bottom will show "Invalid Date".

3. Now, you can replace `December 32, 2022` with another date and see how the console parses your text.
   - For example, if you test with the value `Feb 2023`, the console shows that it will be parsed as `Feb 01 2023`.

## How do I onboard my repo?

Most release notes files live in the main release notes repo and are already onboarded. If your release notes don't live in the standard repo, check with your team about onboarding your repo to the Latest Releases system.

## How do I troubleshoot if my page is not listed?

Here is a checklist to understand why your page is not listed, despite adding the `page-revdate` page attribute:

- Did you merge your changes?
- Did you spell everything correctly?
- Has a new deployment finished (note: not started — the deployment has to finish to reflect new changes) yet after you merged your changes?
- Is your repo onboarded to the system?
- Look at what is currently on the list. Is your page revdate older than the listed pages?
- If your page has the same revdate as other pages, it's possible that your page got pushed out because of alphabetical order.

In any case, if your page MUST be listed, coordinate with other writers to determine which pages should be listed, and adjust the revdate accordingly. Another consideration may be to increase the number of links listed by adjusting the configuration in the site playbook.
