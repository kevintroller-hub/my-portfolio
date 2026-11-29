# cx-content-ai-optimize

> Back to the [skills index](../README.md)

Makes an existing doc AI-agent-ready, so the systems that retrieve and cite documentation can use it well: RAG assistants, doc MCP servers, web-scale assistants, and LLM training pipelines.

## What it does

- Works section by section, because retrieval returns a section on its own, without the page title or surrounding content.
- Makes each section stand alone, with clear headings, explicit product names, and complete code samples.
- Preserves the source format: AsciiDoc, Markdown, or DITA.
- Improves clarity for human readers at the same time.

## How to use

```
Make this doc AI-ready: modules/ROOT/pages/my-page.adoc
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Optimization workflow |
| `references/` | AI content optimization, agent actionability, product disambiguation, error catalogs, code samples, FAQ patterns, and writing guidelines |
| `evals/evals.json` | Test prompts for the skill |
