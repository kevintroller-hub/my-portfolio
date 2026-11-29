# Perform a Content Quality Audit

After you've identified the most important content and created a plan to fill any gaps (see `content-strategy-audit.md`), you can focus on the quality of that content.

## Before You Begin

Decide on the scope of your audit. For example:

- Focus on structure.
- Fix build errors using your build data spreadsheet.
- Improve SEO by focusing on titles and short descriptions.
- Revamp specific content, such as known problem or high-hit topics.

## Structure

Start your audit by examining the Table of Contents (TOC) in the left navigation pane.

### Big Buckets (Top-Level)

Review your product's doc structure framework to determine the right approach.

**For JTBD approach (most products):**

Does the TOC include these top-level items in the left nav?

- Overview (`index.adoc` as the first topic in `nav.adoc`)
- Release Notes
- Getting Started
- Setting Up/Installing (if applicable)
- Monitoring (if applicable)
- Troubleshooting (generally not applicable for brand-new product releases)
- Reference (if applicable)

Are all the top Jobs to be Done (JTBD) represented in the TOC?

**For Mini-Product approach:**

Does the TOC include these top-level items in the left nav?

- Overview (`index.adoc` as the first topic in `nav.adoc`)
- Release Notes
- Setting Up/Installing (if applicable to the product as a whole)
- Monitoring (if applicable to the product as a whole)
- Troubleshooting (if applicable to the product as a whole)
- Reference (if applicable to the product as a whole)

Within each mini-product group, are all the top JTBD represented in the TOC? If any top-level items apply only at the mini-product level, are they included there? Do all top-level items apply to all the mini-products? If not, move them from the top-level.

### Hierarchy

- Is the left-nav TOC content hierarchy a maximum of three levels deep (three clicks to a topic file)?
- Are there a reasonable number of topics at each hierarchical level?
  - Users can quickly scan and find topics in a section in the hierarchy.
  - For subheadings, avoid nesting a single subheading under a heading, if possible.
- Are the H-levels within a topic hierarchically nested and consecutive? (H3 below H2 with no levels skipped)
  - Local builds contain no out-of-sequence errors, such as: `section title out of sequence: expected level 1, got level 2`
- Does each heading include content?
  - If you have heading levels consecutively without content at each level, examine the structure for unnecessary heading levels.
  - Consider alternative ways to present information, such as a definition list or table.
- Does the heading grouping/nesting make sense?
  - Content is grouped into logical sections.
  - All content related to a single feature appears proximally.
  - Sections appear at the right level in the content hierarchy.

## Titles (H1 Headings), Short Descriptions, and Headings

Titles and short descriptions provide the context users need to decide whether to click the link in search results. Heading style guidelines also help guide users to the type of content (concept or task) they need.

### Search Engine Optimization (SEO)

- Does each topic title have enough information for SEO?
  - Tip: scan for one-word page titles.
  - [ ] Page titles are unique.
  - [ ] No page titles are simply "Reference" or "Limitations".
  - [ ] The first 55 characters of all titles include the relevant keywords.
  - [ ] If the TOC titles are shortened, the topic titles are expanded and complete.
- Do the short descriptions provide enough information for SEO?
  - [ ] The first 155 characters of the short description provide enough information for users to decide whether to click the link in the search results.
  - [ ] The short description provides the "why."

### Conformance to Style and Other Guidance

- Do headings conform to your team's Content Template guidance?
  - [ ] H1-level task headings are gerunds.
  - [ ] H2-level task headings are imperative.
- Are all headings user-task (outcome)-focused, or do they describe how to use the UI or feature?
  - For example: "Securing and Governing APIs" not "Configuring Policies".
- Are headings capitalized correctly and include no terminating punctuation?
  - [ ] Your linter reports no heading errors.
- Does every topic have a useful short description?
  - [ ] The short descriptions expand on the title and don't just duplicate the content in the title.
- Are features described in terms of what users can do with them?

## Overview Topics

Does the product overview conform to your team's Product Overview guidance?

- [ ] The page title is "[Product Name] Overview".
- [ ] The TOC title is simply "Overview".
- [ ] The intro includes a spotlight video, if available. See your team's guide for authoring and embedding doc videos.
- [ ] The overview describes the benefits, business needs, and use cases of the product.
- [ ] The overview addresses audience needs, problems, expectations, and goals.
- [ ] Any additional overview topics are located close to each other in the navigation and are linked from the main page.

## Supporting Content

Supporting content includes all the necessary add-ons that support the main text content.

### Tables and Lists

- Do tables conform to the style guidelines?
  - If a column has only one or two entries, consider an alternative presentation and reduce the number of columns.
  - [ ] Column headings use title capitalization.
  - [ ] Column cell entries are grammatically and structurally parallel.
  - [ ] All entries begin with a capital letter.
  - [ ] Text ends with periods unless all entries in any one column are a word or other fragment.
  - [ ] Tables do not include embedded tables or graphics.
- Do bullet lists conform to the style guidelines?
  - [ ] The list hierarchy is limited to three levels.
  - [ ] The first letter of each item is capitalized.
  - Avoid starting a list item with a term that is case-sensitive — rewrite if necessary.
  - [ ] All list items end with periods unless the list is composed entirely of fragments.
  - [ ] List items are parallel. For example, all list items are a noun or all list items are a phrase that starts with a verb.
  - [ ] All bullets are concise, not long or compound sentences.
  - [ ] All lists have at least two sub-entries (exception: See Also lists).
- Do numbered lists conform to the style guidelines?
  - [ ] Numbered lists are used when the order is important, such as steps.
  - [ ] In procedures, only user-action items are steps. Responses, such as output, are presented in an indented paragraph.
  - [ ] Is the line spacing correct for indented paragraphs in bullet and numbered lists? Use `+` on a line by itself to ensure proper spacing.

### Examples and Code Samples

- Do all top tasks include examples and code samples (if applicable)?
  - [ ] The examples and code samples have been tested and are verified to work.
  - [ ] The examples describe useful scenarios (verify with the PM, if necessary).
  - [ ] Overly long code samples are formatted using the `[%collapsible]` attribute.
  - [ ] Code samples with callouts use the `[%calloutlist]` attribute to describe the code.

### Screenshots, Diagrams, Flowcharts, and Video

- Are all graphics useful, accessible, accurate, and up-to-date?
- Are all screenshots necessary, or is the UI sufficiently intuitive or discoverable?
  - [ ] All screenshots provide useful context.
- Do all graphics conform to Accessibility standards?
  - [ ] All non-decorative images include alt text that accurately and usefully describes the image. Consider how the text would be read by a screen reader — the alt text is essential.
  - [ ] All decorative images include empty quotation marks to indicate blank alt text, such as: `image::example.png[""]`
  - [ ] Icon buttons have blank alt text but include descriptive text (preferably the hover text) about the icon's purpose. For example, use "Delete" rather than "Trash Can icon".
- Do all graphics conform to the Screenshots & Graphics guidelines?
  - [ ] All screenshots appear the same size and are crisp, not blurry.
  - [ ] Smaller-width screenshots include the blank padding rectangle to create consistently sized images.
  - [ ] If necessary, each screenshot uses an arrow (to call out a single item) or number callouts (for multiple items).
  - [ ] If a screenshot includes number callouts, the callouts are described in a `[%calloutlist]` below.
- Are all screenshots future-proof, if possible?
  - [ ] Screenshots don't include dates or version numbers unless necessary.
  - [ ] Screenshots are provided only for reasonably stable UIs.
  - [ ] Screenshots are limited to the smallest useful section of the UI possible.
- Are videos helpful and up-to-date?
- Does your overview include a product spotlight video?
- Are other videos included in context to support the content?

## Unnecessary Content

- Does your content include documentation for obvious tasks (such as standard search behavior)?
- Does the content include tasks for third-party procedures?
  - [ ] Content links to the third-party documentation and includes the external link icon.
- Do your topics include content that documents other products, such as permissions or access management?
  - [ ] Content links to the main content and calls out information specific to your product, as necessary.
  - [ ] Where applicable, content is reused. If the content doesn't work as-is, work with the other writer to improve the main content.
- Does your content include descriptions of industry-standard concepts?
  - [ ] Content links to a trusted source for standard industry content, if necessary.
- Does your content include admonitions (Notes, Warnings)?
  - [ ] Evaluate any linter report on admonitions and remove any unnecessary ones.
  - [ ] Preview the content in a local build to view the number and position of admonitions.
  - [ ] Admonitions don't appear consecutively.
- Does your content include unnecessary words? Scan for these phrases:
  - `you can`
  - `you want`
  - `have the option to`
  - `it is possible to`
  - `to which`
  - `it can`
- Do list items include redundant or unnecessary words?
  - [ ] Descriptions don't repeat the main bullet.
  - [ ] Descriptions don't repeat the list introduction.
- Remove unnecessary UI element types:
  - Click the **Delete** button → Click **Delete**
  - Select the **Rename** option from the **File** menu → Select **File** > **Rename**.

## Topic Chunking

- Does all the content on a page belong?
  - [ ] All the topics on the page are related (for example, a concept and reference supporting a task).
- Does each section within a topic cover a single content type (task, concept, or reference)?
- Are the pages too long? Too short?
  - If the pages are very short, can multiple pages of related content be combined?
  - If the pages are too long, consider breaking content out into separate pages or adding navigation lists to help guide users through the topic.

## Reuse

- Are there any opportunities for reuse, such as standard steps or information repeated in multiple topics?
- If your product has a CLI, does your content include the relevant partials from your CLI docs repo?
  - Local builds include no partials errors, such as: `tag 'tag::after-add-fragment' not found in include file`

## Links

- Where relevant, do topics include a See Also section?
  - [ ] All See Also lists include links that specifically support the topic.
  - [ ] See Also lists include no more than four links.
- Do xrefs use empty square brackets (`[]`) or do they include hard-coded link text?
  - Empty xrefs are preferable because they populate automatically so you don't need to maintain the link text when a page title changes.
  - Exception: Anchor links must include link text.
- Are all anchor links specifically defined, or do links to those sections use the auto-generated link?
  - [ ] All anchor links are specifically defined.
- Is the capitalization for inline link labels correct in context?
  - [ ] All custom link text and capitalization make sense in context.
- Do all links resolve?
  - [ ] Local builds include no xref errors, such as: `target of xref not found: index.adoc`
- If your product includes external platform training modules, does your content link to them from appropriate topics?

## Technical Accuracy

- Have you tested the procedures yourself?
  - Consider asking a fellow writer to test procedures if you are too close to the material.
- Has the SME reviewed for technical accuracy and approved the content?

## Spell Check and Vale

1. Open the source in VS Code on your local system.
2. Run the spell checker:
   - Install Code Spell Checker, if it isn't already installed.
   - Hover your cursor over a squiggly blue underline, select **Quick Fix**, and select an alternative word from the list.
3. Run Vale against specific topics or an entire directory:
   - Install Vale, if it isn't already installed.
   - Hover your cursor over a squiggly brown underline, select **Quick Fix**, and select an alternative word from the list.

## Common Style and Writing Errors

- Scan for passive voice and rewrite to be active, if possible. Benefits: content is easier to translate and is often more concise.
- Check procedures for these common style errors in procedures/steps:

| Element | Verb | Note |
|---|---|---|
| Keyboard Key | Press | No font change |
| **Button Name** | Click | |
| **Menu Name** | Select | Preferred: Select **Menu Name** > **Menu Option** |
| **Menu Option** | Select | |
| **Checkbox** | Select / Deselect | |
| **Tab Name** | Click | |
| Link Text | Click | No font change |

- Scan for bold text and ensure correct usage (text in bold is not translated):
  - [ ] Bold is used only for UI elements and CLI input.
  - [ ] Bold is not used for emphasis.
- Scan sentences for words with initial caps and evaluate whether they are correct.
- Look for opportunities to use contractions. Contractions make docs feel less formal and more conversational:
  - `they are` → `they're`
  - `it is` → `it's`
  - `cannot` → `can't`
- Scan for self-referential language and remove/rewrite:
  - `this section`
  - `this task`
  - `this topic`
