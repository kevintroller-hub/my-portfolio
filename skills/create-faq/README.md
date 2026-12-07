# create-faq

> Back to the [skills index](../README.md)

Creates FAQ content for a developer and admin audience in Antora AsciiDoc, either as a standalone FAQ page or as an embedded `== FAQ` section.

## Four modes

| Mode | What it does |
| --- | --- |
| **Create** | Writes new FAQ content from source material such as PRDs, support tickets, or notes |
| **Convert** | Converts an existing draft (Markdown, plain text, knowledge article) to compliant AsciiDoc, keeping the writer's answers |
| **Update** | Applies the writer's corrections to an existing AsciiDoc FAQ and leaves everything else untouched |
| **Extract** | Reads a non-FAQ doc, proposes the questions a reader would ask, and answers them only from that doc's content |

The skill asks its setup questions before it generates anything.

## How to use

```
Create an embedded FAQ section for this reference page from these support tickets: ...
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Modes, setup questions, and output rules |
| `references/` | AsciiDoc conventions, code formatting, FAQ patterns, product names, and writing guidelines |
