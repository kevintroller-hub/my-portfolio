# Perform a Content Strategy Audit

Follow these steps to perform a high-level content strategy audit of your content. Not all of the steps and items will apply to all situations.

The goal of this audit is to identify:

- Any gaps in the content
- Problematic content that can be improved
- Opportunities to provide alternative content, such as videos, tutorials, in-app help
- Any content that can be removed (duplicated, unnecessary)

## Ideas for How to Focus Your Audit When Time Is Tight

You don't need to audit your entire doc set at once. If you don't have time for a dedicated get-well project, you can perform incremental audits. Here are some ideas:

- Focus on a particular JTBD (Job to be Done). For example, if you know customers have been having issues with onboarding, focus your audit on the overview and onboarding content.
- Focus on higher-priority content or problematic content. For example:
  - Review unique page-view data to find the most-used content.
  - Review the thumbs-up/down data to find content with problems.
  - Consult with PMs for input on areas where customers are struggling.
  - Ask Support about areas where they've created KB articles to clarify or solve customer problems.
- Focus on content that has received comments/complaints in your team's feedback channel.
- Focus on topics that you have a hard time finding places to fit new content.
- Request help from other writers, content strategists, and editors.

## Before You Begin

1. Identify your SMEs:
   - PM
   - Key development and QA engineers
   - Support Engineers
   - Technical Architect
   - UX Researcher
   - UX Designer
   - Other writers on the product

2. Connect with PMs and UX/Research to understand the audience(s), including:
   - Jobs to be Done (JTBD) as defined by the team
   - User needs, problems, motivations, expectations, and goals
   - Solution benefits, pain points, best practices, and common use cases
   - Problem being solved and business goals ("why is this feature/product being prioritized?")

3. If the audit is associated with a get-well plan or hardening initiative, create a tracking issue for the work if one doesn't already exist.

## Audit Content for User Journeys and JTBD

Audit your content to ensure that the user journey, JTBD, and top use cases are covered.

1. Make a copy of your team's audit template.
2. Copy the topic names/links:
   - Expand the left nav for your product in your docs site.
   - Select and copy the topic names.
   - Paste the topic names in column A.
3. Copy the filenames:
   - Copy the contents of the `nav.adoc` file to a sheet.
   - Select the column, select **Data** > **Split text to columns**, and select colon (`:`) for the separator.
   - Select the second column, select **Data** > **Split text to columns**, and select the left bracket (`[`) for the separator.
   - Paste the new second column (with the filenames) to column B in your audit sheet.
4. For each topic, identify the phase of the user journey the content applies to in column B:
   - Overview
   - Onboarding/Getting Started
   - Install/Setup
   - Top JTBD/Use Case
   - Troubleshoot
   - Other
5. For each topic, identify the persona (if you have it) or role, and skill level. If you are unsure, ask your PM or UX designer/researcher.
6. For each topic, add the page views from a span of the previous 3–6 months using your analytics platform. This helps determine whether to keep or improve the topic, and which topics to prioritize.
7. Check your team's Feedback Dashboard for Thumbs Down and relevant/actionable comments and add those to the spreadsheet.
8. If you know that your backlog already includes work items or open PRs for the topic, add those to the spreadsheet.

## Inventory the Related Content Sources

Inventory the existing (non-product doc) information related to your product to familiarize yourself with the other content that your customers might encounter. If something (such as information in a KB article) makes sense to include in the docs, make a note of that in your spreadsheet.

- Support resources
  - KB articles
  - Forums
  - Discussion groups
- API Reference content
- Blogs
  - Dev guides
  - Developer site
    - Tutorials and how-tos
- Videos
- Marketing materials
  - Whitepapers
  - Webinars
  - Demos
  - Quick Start guides
  - Case studies
- Training curriculum
- Platform training modules
- Podcasts

> Keep in mind that some of this content might be out of date or otherwise inaccurate. To report issues, contact the owners of that content.

## Review Audit Results with SMEs

Once you complete the user journey audit, schedule a workshop with your SMEs to review the results and determine:

- **Overview:** Does the overview cover the value and benefits of the product? Does it address the business needs? Does the overview include where the product fits into the larger docset? Identify any intersections and overlaps.
- **Onboarding:** Is the onboarding content complete and accurate? Can you leverage in-app help or videos to improve or simplify the onboarding experience? After following the onboarding instructions, is the user up and running? Is it clear what the next steps are after onboarding?
- **JTBD:** Are all the top use cases and JTBD covered? Does the content focus on the customers' objectives and desired outcomes rather than on the product/technology/UI?
- **Other Content Types:** Are there areas that could benefit from other content types?
  - Video tutorial to describe a complex task
  - Product spotlight video to add context to an overview
  - Better UI text (field names, headings, button and menu labels, etc.)
  - A landing/welcome page in the UI
  - More in-app guidance in the UI
  - Context-sensitive help links to relevant content
  - Tooltips
  - Error and status messages
  - Platform training modules
- **Known Problems:** Is any of the content known to be problematic?
  - Support calls?
  - Customer complaints?
  - KB articles covering gaps?
  - Third-party content covering gaps?
- **Troubleshooting:** Can the user solve problems and fix issues with the information provided? Are the top troubleshooting scenarios covered? Are the common error messages documented? Have you reviewed the text of the error messages?
- **Content Reduction:** Is there any content (including screenshots) that can/should be removed?
  - Too basic
  - Not relevant or no longer applicable
  - Covered elsewhere
  - Out of date
  - Hard to maintain (screenshots of a fluctuating UI, screenshots with dates)
  - Low pageviews
  - Use case too specific (covered in a KB article?)
- **Findability:** Is the content there, but hard to find?

## Map Content to the User Journey and Persona

Once you have an idea about any gaps in the content, it can be helpful to create a visual representation of the journey and gaps. Use a whiteboarding tool or presentation to map content to the user journey phases and identify where gaps exist.

Templates to consider:
- Google Drawing or Slides
- FigJam

## Develop a Plan to Address Gaps

After working with your SMEs to identify gaps and opportunities for improvement:

1. Create a content plan.
2. Identify the content types that will deliver the right content in the right place at the right time.
3. Create tracking issues for each task. If you have an epic or milestone for a larger initiative, add the issues there.
4. Prioritize the work with input from the PMs and your manager. Content strategy prioritization:
   - UI Text and in-app help, API Reference, Release Notes
   - Any content type that aligns with the Jobs to be Done, use cases, or pain points based on the customer journey
   - Corner cases, troubleshooting, subtasks
