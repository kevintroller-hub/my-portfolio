---
name: cx-content-ai-optimize
description: 'Optimize an existing CX doc for AI agent consumption (make it AI-ready). Use when asked to make a doc AI/agent-ready or improve it for retrieval by RAG, doc MCP servers, or web crawlers.'
---

# Optimize CX Content for AI Agent Consumption

Takes **existing CX doc file** and makes it AI-agent-ready — optimized for the systems that retrieve and cite documentation: RAG systems like the Help Agent, doc MCP servers that chunk and deliver content to agents, web-scale assistants like ChatGPT and Gemini, and LLM training pipelines. Retrieval is the primary optimization target, because small content choices there have the largest measurable effect on answer quality. The same changes also make the doc clearer for human readers.

The skill works section by section, because retrieval surfaces a section on its own — without the page title, breadcrumb, or surrounding content. A doc that reads perfectly top-to-bottom for a human can still fail every retrieval test if its sections don't stand alone.

Input formats: Antora **Asciidoc** (`.adoc`), **Markdown** (`.md`), or **DITA** (`.xml`/`.dita`). The skill preserves the source format — it doesn't convert between them.

**Section** here means a heading and its associated content — either a page (title/H1 and body) or part of a page (subheading/H2+ and body). This differs from the DITA `<section>` element.

## When to use

Trigger when the writer says any of:

- "Make this doc AI-ready / agent-ready."
- "Optimize this page for AI / for agents / for retrieval."
- "Run an AI-readiness pass on this file."
- "Improve this doc so the Help Agent / an MCP server / ChatGPT can use it."
- "Why isn't this page getting cited / retrieved well? Fix it."
- "Check whether this content is optimized for AI consumption."

## Workflow

### Phase 1 — Setup

1. **Get the file.** If the writer named a file or path, read it. If they pasted content, work from that. If neither, ask for the file path or pasted content before proceeding.

2. **Confirm review mode.** Use `AskUserQuestion`: "How should I deliver the changes?"
   - **Apply in place** *(Recommended when the file is under version control)* — edit the file directly; the writer reviews the diff in git.
   - **Suggestions file** — write the optimized version to `[filename]-ai-optimized.[ext]` alongside the original so the writer can diff and choose.
   - **Chat-first review** — present a before/after table of proposed changes in chat; apply only what the writer approves.

3. **Note the doc type and surface.** Determine whether this is Product Documentation (admin and concept content using **vector search**) or Developer Docs (API reference using **hybrid search**). This changes how sections are optimized — see [references/ai-content-optimization.md](references/ai-content-optimization.md), "Optimize for the Search Method." If it's unclear, ask.

Don't start editing until the file and review mode are settled.

### Phase 2 — Load references

Read these before analyzing. They're the authoritative sources for this skill.

**Always load:**

- [references/ai-content-optimization.md](references/ai-content-optimization.md) — the core practices: section sizing (150–380 words), self-contained sections, distinct sections, single canonical topic, descriptive headings and link text, factually dense leads, plain language, defined terms, intentional lists/tables, key info in text not only visuals. This file's checklist is the backbone of the readiness pass.
- [references/product-names.md](references/product-names.md) — canonical product names and capitalization. Consistent, correct names are a retrieval signal.
- [references/writing-guidelines.md](references/writing-guidelines.md) — voice, person, active voice, modal verbs, plain-language sentence construction.
- [references/product-disambiguation.md](references/product-disambiguation.md) — product naming and scoping rules for related products, and the "related things state their relationship" per-section pass. Load on every run — ambiguity between related products is one of the highest-impact AI defects.

**Load when the doc contains code, APIs, errors, or public-web structure:**

- [references/code-sample-completeness.md](references/code-sample-completeness.md) — pair every code transform, flow XML, and API call with concrete input/output. Load when the doc has any code sample.
- [references/error-reference-catalogs.md](references/error-reference-catalogs.md) — key error content by the exact type/message string, each mapped to cause and fix. Load for troubleshooting or error-handling content.
- [references/agent-actionability.md](references/agent-actionability.md) — optimize API/operation descriptions and schemas so an agent (e.g., an MCP server) can decide whether and how to call them. Load for API reference content, RAML/OpenAPI specs, or Exchange assets.
- [references/ai-discoverable-docs.md](references/ai-discoverable-docs.md) — JSON-LD (HowTo/FAQPage), `llms.txt`, and stable deep-link anchors for web-crawling assistants. Load for public docs pages; note that some items are platform-level, not single-file edits.

**Load when the doc's format needs mechanics guidance:**

- [references/asciidoc-conventions.md](references/asciidoc-conventions.md) — Antora Asciidoc heading levels, admonitions, xref, tables, code blocks (Asciidoc files only).
- [references/code-formatting.md](references/code-formatting.md) — source block language IDs and inline-code conventions (docs with code).

### Phase 3 — Analyze the doc section by section

Walk the doc from the top. For each section (the H1+lead, then each H2/H3 and its body), evaluate against the practices and record specific, located findings. Don't fix yet — collect first, so the writer sees the whole picture and so overlapping fixes don't collide.

Apply these lenses to every section:

1. **Does it stand alone?** If this section were retrieved with nothing around it, would it still answer a question? Flag "see above/below," orphaned pronouns and demonstratives ("it," "this," "these," "the following") whose antecedent lives in another section, and steps that say "click it" instead of naming the control. Fix by inlining the key fact or naming the specific noun — especially in the first sentence, where retrieval often surfaces only the lead.

2. **Is the heading a retrieval fingerprint?** Does it name the feature, task, or product-specific term a reader would search for, and state the entity + action? Flag generic headings ("Overview," "Considerations") and vague titles. For Developer Docs, ensure exact technical strings (API names, methods, error codes, config keys) appear in headings and leads for hybrid search.

3. **Is the lead factually dense?** Do the first one or two sentences state the *what*, *who*, and *when to use it* in concrete terms, with the feature name and audience — and no filler opener ("In this article…")? The lead carries disproportionate weight; assistants often quote it verbatim.

4. **Is the section the right size and scope?** Roughly 150–380 words, one subject or user intent. Flag sections too thin to answer and sections that sprawl across multiple subjects. Merge or split accordingly.

5. **Is it distinct from its neighbors?** Two sections with similar vocabulary can't be told apart on retrieval. Keep canonical names identical across sections but vary the surrounding vocabulary, scope, and examples so each section is distinguishable.

6. **Is this the canonical topic, or a duplicate?** Flag content that restates a concept better owned by a single canonical topic; recommend linking to the canonical topic instead of duplicating.

7. **Are links, lists, tables, and visuals retrieval-safe?** Descriptive link text with the essential fact recapped inline; every list introduced by a lead-in sentence; table facts restated in prose nearby; every key fact in an image/diagram/video also stated in text with descriptive alt text.

8. **Product and relationship disambiguation** (per [references/product-disambiguation.md](references/product-disambiguation.md)):
   - Any section on deployment, scaling, networking, or configuration must name which product it applies to in its first sentence or an "Applies to" line.
   - Flag any single section that blends two related product versions' behavior, limits, or steps — separate them.
   - Where two related things are named (a language and its authoring interface, a product and a feature within it, a runtime and a deployment target), ensure the section states how they relate the first time both appear.

9. **Code, errors, and API actionability** (when present):
   - Every code transform, flow XML, and API example is a complete, runnable pair — input and output, request and response, full flow with the connectors/error handlers needed to reuse it.
   - Error content is keyed by the exact error string, each with cause and fix, individually addressable.
   - API/operation descriptions state what the operation does and when to call it, describe each input and the output including errors, state auth/prerequisites, and state side effects and retry safety.

10. **Web discoverability** (public docs): note missing HowTo/FAQPage JSON-LD, absent/uncurated `llms.txt`, and unstable anchors. Apply the single-file items (stable, descriptive anchors); flag platform-level items as recommendations.

11. **Page keywords metadata** (once per page, at the H1 — Asciidoc `.adoc` files): keywords are a retrieval and search signal, so every page needs them.
    - **If a `:keywords:` attribute exists**, check it against the doc: the terms should reflect what the page is actually about — the feature name, the primary task, and the product-specific terms a reader would search for. Remove keywords that no longer match the content, and add missing high-value terms. Keep them consistent with the canonical product names in [references/product-names.md](references/product-names.md).
    - **If no `:keywords:` attribute exists**, create one from the doc's own content: pull the feature name, primary task/intent, and the key product and technical terms from the title, headings, and leads. Use a short comma-separated list of the terms readers actually search for — not every noun on the page.
    - Place the attribute in the page header block, after the title and the standard includes, alongside other page attributes such as `:page-aliases:`. Match the file's existing header pattern. Example:

    ```asciidoc
    = Configuration Guide
    ifndef::env-site,env-github[]
    include::_attributes.adoc[]
    endif::[]
    :keywords: configuration, deploy, runtime
    :page-aliases: intro-configuration.adoc
    ```

    This lens is Asciidoc-specific. For Markdown or DITA, apply the equivalent front-matter/metadata field if the format and site template define one; otherwise flag it as a platform-level recommendation.

### Phase 4 — Apply changes

Apply findings according to the Phase 1 review mode. Priority order when changes interact:

1. Structural fixes first — split/merge sections, fix heading levels, separate blended products.
2. Then per-section rewrites — leads, self-containment, disambiguation, distinctness.
3. Then mechanics — link text, list lead-ins, code sample completeness, product names, page `:keywords:` metadata, format conventions.

Rules while editing:

- **Preserve facts.** Optimize structure and phrasing; never invent behavior, limits, or steps the source doesn't contain. If a fix requires information the doc lacks (e.g., which product a section applies to, or a missing sample output), flag it as a gap rather than guessing.
- **Preserve the source format.** Edit Asciidoc as Asciidoc, DITA as DITA. Don't convert.
- **Preserve the writer's voice and intent.** This is an optimization pass, not a rewrite-from-scratch.
- **Don't touch infrastructure you weren't given** — nav files, `site.yml`, redirect rules, site templates. Recommend platform-level changes; don't make them.

Run a supporting **style-guide-check** pass on the edited sections if that skill is available, so word- and sentence-level style stays consistent. Note it as a supporting pass, not the main deliverable.

### Phase 5 — Report

After applying (or proposing) changes, report in chat:

- **What changed** — a short tally by category (e.g., "3 sections made self-contained, 1 lead rewritten, 2 product-scoping lines added, 1 section split, 4 product-name fixes").
- **Gaps that need the writer or an SME** — sections where optimization is blocked on missing information (which product a section applies to, a missing sample output, an undocumented error's cause/fix).
- **Platform-level recommendations** — items outside a single-file edit (JSON-LD via template, `llms.txt`, anchor redirects, nav registration).
- **Readiness checklist result** — run the checklist from [references/ai-content-optimization.md](references/ai-content-optimization.md) and note which items now pass and which still don't.

## Examples

**Example 1 — A product deployment page.**

> "Make this deployment doc AI-ready: deploy-guide.adoc"

Input has a section: "Deployment uses workers. In 2.0, you use replicas instead. Deploy your app and monitor it."

The skill flags: the section blends two product versions (split them), "your app" section never says which product it applies to (add an "Applies to" line), and "monitor it" has an orphaned pronoun. Output separates the two products into scoped sections, each naming its product in the first sentence, with version-specific behavior kept apart.

---

**Example 2 — A scripting language concept page.**

> "Optimize this page for retrieval." *(page shows a transform script with no input or output)*

The skill flags the code sample as incomplete, adds a realistic sample input payload and the resulting output payload, leads the sample with a sentence saying what it does and when to use it, and gives the section a task-shaped heading. Reports that the transform now stands alone as a runnable pair.

---

**Example 3 — An API reference exposed via an MCP server.**

> "This API is going to be an MCP server. Make the reference agent-ready."

The skill runs the agent-actionability pass: rewrites name-restating operation descriptions to say what each operation does and when to call it, documents each input and the success/error output, adds auth and prerequisite lines, and states side effects and retry safety. Flags operations where retry safety isn't determinable from the source as gaps for the API owner.

## Do NOT

- **Don't fabricate facts to satisfy a rule.** A visible gap ("this section doesn't say which product it applies to — needs writer input") is better than a confident guess.
- **Don't convert the file's format.** Optimize Asciidoc as Asciidoc, DITA as DITA, Markdown as Markdown.
- **Don't rewrite the whole doc from scratch.** This is a targeted optimization pass; preserve the writer's content and voice.
- **Don't add repeated keywords to game retrieval.** Use canonical terms consistently and vary surrounding vocabulary — keyword stuffing degrades quality.
- **Don't edit infrastructure** (nav, `site.yml`, templates, redirects). Recommend platform-level changes instead.

## References

- [references/ai-content-optimization.md](references/ai-content-optimization.md) — core AI-optimization practices and the readiness checklist.
- [references/product-disambiguation.md](references/product-disambiguation.md) — product naming and scoping rules for related products.
- [references/code-sample-completeness.md](references/code-sample-completeness.md) — pairing code/flow/API samples with concrete input and output.
- [references/error-reference-catalogs.md](references/error-reference-catalogs.md) — keying error content by the exact string, with cause and fix.
- [references/agent-actionability.md](references/agent-actionability.md) — making API/operation content actionable for agents.
- [references/ai-discoverable-docs.md](references/ai-discoverable-docs.md) — JSON-LD, `llms.txt`, and stable anchors for web crawlers.
- [references/product-names.md](references/product-names.md) — canonical product names and capitalization.
- [references/writing-guidelines.md](references/writing-guidelines.md) — voice, person, modal verbs, plain-language construction.
- [references/asciidoc-conventions.md](references/asciidoc-conventions.md) — Antora Asciidoc mechanics (Asciidoc files).
- [references/code-formatting.md](references/code-formatting.md) — source block language IDs and inline-code rules (docs with code).
