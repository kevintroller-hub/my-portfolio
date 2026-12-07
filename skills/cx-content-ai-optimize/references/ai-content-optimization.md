# Best Practices for Optimizing Content for AI

These best practices help AI systems find, understand, and cite your content accurately. They also make your content clearer for human readers.

**Audience:** Technical Writers, Product Managers and Developers, and the agents they use to create, review, and improve content.

**Who reads your content:** Human readers, RAG systems like the Help Agent, doc Model Context Protocol (MCP) servers that chunk and deliver content to agents, assistants like ChatGPT and Gemini that retrieve from the public web, and LLM training pipelines. The practices serve all of these use cases, with retrieval (RAG, MCP, and web-scale assistants) as the primary optimization target. Retrieval is where small content choices have the largest measurable effect on answer quality.

**How to use this page:** Each practice is its own short section that an agent can retrieve and apply on its own. Use the checklist at the end to review a topic before publishing.

**Section** in this document means a heading and its associated content — either a page (title/H1 and body) or part of a page (subheading/H2+ and body). This definition of "section" differs from the DITA `<section>` element.

---

## Keep Content Up to Date, Relevant, and Accurate

Outdated or inaccurate content increases hallucination risk and reduces answer quality. Remove or update content that no longer reflects the product. Fix issues from bugs, feedback, and reviews.

## Identify Content Gaps and Fill Them

Gaps lead to incomplete or incorrect AI answers. Audit your content against what users are trying to do. Create content to fill known gaps for the content customers need. Don't duplicate what already exists. To find the gaps, use top use cases, review customer feedback, and talk to internal experts.

## Size Sections for Retrieval

Aim for 150–380 words per section. Too small and there isn't enough context to answer. Too large and retrieval gets fuzzy because the section tries to cover too much. 

- Structure content by information type (one per topic) and subject (one per section).
- Merge small sections so there's enough context to answer a question or complete a task.
- One clear topic or task per section, so AI can return the section that actually answers the question.


## Optimize for the Search Method

Product Documentation uses vector search, which matches content by meaning. Make each section semantically coherent and self-contained. Include enough natural-language context to explain the feature, task, audience, and use case. 

Developer Docs use hybrid search, which combines lexical and vector matching. Include the exact technical strings that developers search for—such as API names, methods, classes, commands, configuration keys, error codes, and field names—in descriptive headings, lead paragraphs, and the relevant body text. Surround those terms with natural-language explanations so the vector component can also match the developer's intent. Use canonical terms consistently; don't add repeated keywords solely to influence retrieval.

## Make Each Section Self-Contained

Assume that a section may be retrieved on its own, without the surrounding page. Don't use "see above," "as mentioned below," and "in the previous section." Inline the needed information or restate the key point briefly.

- When using inline links, include a short recap or the essential fact so the section stands alone. Don't rely on "See {topic}" alone.
- In steps, use exact names. Replace "Click it" with "Click Save." Replace "turn on this setting" with the setting name.
- Name UI elements, API names, and field names so the section doesn't depend on other context.
- Replace orphaned pronouns and demonstratives ("it", "this", "that", "these", "the above", "the following") with the specific noun. When a section is retrieved without its surrounding page, a pronoun whose antecedent lives elsewhere points to nothing — the reader and the AI have to guess. This matters most in the first sentence of a section, where retrieval often surfaces only the lead.
- Use templates to ensure that topics include consistent, required elements, such as short descriptions, prerequisites, and key context.

## Make Each Section Distinct

AI retrieves sections, not whole pages. If two sections cover similar ground with similar vocabulary, retrieval can't reliably tell them apart. Give every section its own vocabulary: specific feature names, UI labels, and settings that don't appear in neighboring sections.

- Balance common and distinct terms. Use standard terms where they're correct, but add section-specific terms, so this section is distinguishable from others.
- Keep canonical terms (feature names, UI labels, API and field names, acronyms) identical across sections. Vary the surrounding vocabulary, scope, and examples — not the names of things. This practice works with [Define acronyms and terms, and use them consistently](#define-acronyms-and-terms-and-use-them-consistently), not against it.
- When similarity spans whole topics (not just sections), step up: either differentiate the topics (narrow the scope, target a different audience or use case, use distinct titles and headings) or combine them into one canonical topic and link from the other.

## Maintain a Single Canonical Topic for Each Concept

Duplicate or near-duplicate content across pages is one of the largest causes of bad AI answers. Retrieval splits authority between the copies, AI systems surface inconsistent versions of the same fact, and updates drift apart over time. One concept, one canonical topic.

- For each concept, feature, or task, designate one canonical topic. Other pages link to it instead of restating it.
- When you find duplicate content, pick the strongest version, redirect or link the others to it, and delete the rest.
- If two topics genuinely must cover overlapping ground (for example, an admin guide and a developer guide), narrow each to its distinct audience and use case. Give them distinct titles and headings, and link between them.
- Update the canonical topic in one place. Don't sync edits across copies — the copies shouldn't exist.

## Write Descriptive Link Text and Recap What's Linked

Link text is a retrieval signal. AI systems and human readers both use it to predict what's on the other side. Generic link text ("click here," "this article," "learn more") tells neither audience anything. A section that depends on the linked page can't stand alone when retrieved.

- Make link text describe the destination: "the SAML SSO setup guide," not "click here."
- Inline the essential fact before or after the link, so the section answers the likely question without the reader following the link.
- Link to the canonical topic for a concept, not to a duplicate or a near-duplicate. See [Maintain a single canonical topic for each concept](#maintain-a-single-canonical-topic-for-each-concept).
- Use links sparingly in retrieved sections. Each link is a dependency that may not resolve when content is chunked, exported, or read offline.

## Write Titles and Headings That Describe What Users Are Looking For

Titles and headings are the retrieval fingerprint. Include the feature name, task, or product-specific term users search for. H1s (titles) summarize the whole page. H2s (headings) and below label each section. Both should answer the user's likely question, so AI can match content to intent.

- State the entity and the action: "Configure SAML SSO for a Connected App," "Delete Opportunities."
- Make each heading on a page unique and descriptive.
- Avoid generic labels like "Overview" and "Considerations" as standalone headings. However, a developer guide  may have repeated headings.
- Prefer specific, product-anchored terms ("OAuth scope," "Named Credential rotation," "deleting opportunities") over generic ones ("overview," "feature," "click"). Specific terms retrieve better.

## Write Factually Dense Short Descriptions and Lead Paragraphs

The short description under a title and the first paragraph under a heading carry disproportionate weight. Retrieval often surfaces only the lead, and assistants like ChatGPT and Gemini frequently quote it verbatim. A thin or generic lead reduces every downstream answer.

- State the *what*, *who*, and *when to use it* in the first one or two sentences. Concrete subjects and verbs, not "this feature lets you...".
- Include the feature name, the primary task, and the audience in the lead. Readers and AI systems match against these terms.
- Use section-specific vocabulary, so the lead distinguishes this topic from neighbors.
- Avoid filler openers ("In this article, we'll discuss...", "There are many ways to..."). Get to the fact.

## Write Parent Pages That Contain Meaningful Content

Parent pages need substantive content beyond a list of child links. Thin parent pages hurt the discoverability of their children and get deprioritized by AI systems. They also leave the reader without the context to choose where to go next.

A good parent page includes:

- An overview that explains what the area covers and why it matters, in concrete terms.
- A "when to use which child" section that helps the reader pick the right subtopic. Name each child and the use case it answers.
- At least one realistic use case or example that ties the children together.
- Prerequisites, key concepts, or cross-cutting context that applies to multiple children and doesn't fit cleanly on any single child page.
- Links to the canonical child topics, with descriptive link text.

## Use Plain Language

Write short sentences with common words. Use active voice. Cut jargon and filler. Plain language improves the quality of generated answers and helps human readers grasp ideas faster.

- Replace "users can" with a concrete subject: "Admins configure sharing in Setup."
- Replace vague verbs ("set it up", "configure the option") with specific ones ("assign the permission set", "enable multi-currency").
- Cut filler words like "simply," "easily," and "various" when they don't add meaning.

## Define Acronyms and Terms, and Use Them Consistently

Undefined, generic, or inconsistent terms create ambiguity that degrades answer accuracy. When the same concept is named the same way across content, AI is more likely to surface the right chunk.

- Define acronyms on first use under a heading or title.
- Prefer platform-specific terms over generic industry jargon when appropriate.
- Put important terms in the heading or lead paragraph.
- Use the same term for the same concept across the doc set.

## Provide Context and Examples Throughout the Page

Explain why a feature exists and when to use it. Include real-world examples that show how it applies to actual situations. Put context and examples close to the content that they support, not only in the short description. This grounding helps AI produce specific, useful answers instead of generic ones.

## Describe Code Samples

Write standalone code samples that can run without more context. AI systems retrieve and interpret natural language more reliably than code alone, so the prose around a sample is what makes it findable and reusable.

- Lead with a sentence that says what the sample does, what it demonstrates, and when to use it.
- Name the language and version assumed by the sample, plus any required dependencies, libraries, or configuration. Don't make the reader infer this information from the syntax.
- Show the expected output (return value, console output, side effect) near the sample, not on a separate page. Retrieval often surfaces the sample without its surrounding context.
- Use realistic identifier names and values, not `foo` and `bar`. Realistic samples retrieve better and transfer more cleanly to a reader's own code.
- If the sample is one step in a larger flow, state the step's prerequisites and what comes next.

## Use Lists and Tables Intentionally

Lists and tables shape how content chunks and how AI systems read it. A list without a lead-in sentence loses its meaning when retrieved on its own. A table is often flattened into an unreadable run of text by chunking and by assistants that can't render it.

- Introduce every list with a sentence that names what the list contains, so the list stands alone if retrieved without the surrounding paragraph. "The following permissions are required:" beats a bare list.
- Use lists for parallel items (steps, options, requirements). Use prose for explanation, reasoning, and connected ideas. Don't bullet a paragraph just to break it up.
- Prefer prose or lists for procedural content. Reserve tables for true matrix comparisons — when readers need to compare multiple attributes across multiple items.
- When you do use a table, name what the table shows in the surrounding prose, and state the key takeaway. Don't rely on the reader (or AI) to infer the pattern from the cells alone.
- Keep tables simple. Avoid merged cells, nested tables, and tables that span many columns — they degrade in chunking and in screen readers.
- Don't use images in tables.
- For any table that conveys a key fact, restate that fact in prose nearby. Many retrieval systems lose table structure entirely.

## Convey Key Information in Text, Not Only in Visuals

Many AI systems can't extract meaning from images, video, or complex tables. If a concept appears only in a screenshot, a diagram, or a video, retrieval misses it and assistants answer without it. Visuals should reinforce the prose, not replace it. The same practice also makes content accessible to readers using screen readers.

- Make sure every key fact, step, or decision shown in a visual is also stated in the surrounding text.
- Write descriptive alt text for screenshots, diagrams, and graphics. Describe what the visual conveys, not what it looks like ("the Permission Set Assignments page with the Edit button highlighted", not "screenshot of a page").
- Summarize the content of every video in prose. Include what the viewer will learn and the key steps or takeaways. Don't rely on the video alone.
- For diagrams and architecture illustrations, describe the components and their relationships in text.
- For tables, see [Use lists and tables intentionally](#use-lists-and-tables-intentionally).

## Use Approved Content Types, Templates, and Skills

Templates and skills incorporate these practices so you don't have to apply them from scratch. They enforce structural elements that retrieval depends on: short descriptions, prerequisites, related-information sections, consistent heading patterns, and the section sizes this doc recommends.

- Pick the content type that matches the information (task, concept, reference). Don't blend types in one topic.
- Use the template's required elements. They're the structural signals AI systems use to identify content and pick what to surface.
- Use skills for create, review, and improvement workflows. Skills apply this guidance consistently and surface gaps the checklist alone might miss.

---

## Checklist

Use this checklist when creating or reviewing a topic.

- Content is current, relevant, and accurate.
- Every section has a clear, task- or intent-shaped heading.
- The heading and first paragraph include the terms users would search for: feature, task, and setting names. The lead states the *what*, *who*, and *when to use it* in concrete terms, with no filler opener.
- Each section generally targets 150–380 words and covers one subject or user intent. 
- Product Documentation sections contain enough coherent, self-contained context for vector retrieval. Developer Docs headings and leads contain exact technical terms for hybrid retrieval, supported by natural-language context.
- Each section stands alone. No "see above" or "see below". Key facts are inlined. Explicit nouns replace "this" and "that".
- Links have descriptive text that names the destination, and the section recaps the essential fact so it stands alone without the link.
- This concept has one canonical topic. Other pages link to it instead of duplicating it.
- Language is plain, specific, and concrete. Minimal filler and repetition.
- Acronyms are defined. Canonical terms (feature, UI, API, field names) are identical across sections; surrounding vocabulary varies to keep sections distinct.
- Context and real-world examples appear close to the content they support.
- Code samples are standalone, name their language and dependencies, show expected output, and use realistic identifiers.
- Lists have lead-in sentences that name what they contain.
- Tables are reserved for matrix comparisons; key facts in tables are restated in prose nearby.
- Every key fact in an image, diagram, or video is also stated in surrounding text. Alt text describes what the visual conveys.
- Parent pages include an overview, a "when to use which child" section, a realistic use case, and any cross-cutting prerequisites or context.
- The topic uses an approved content type, template, or skill where one applies.
