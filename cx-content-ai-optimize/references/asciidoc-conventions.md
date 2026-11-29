# Asciidoc Conventions

Rules for Antora-flavored Asciidoc used in your documentation site.

## Heading levels

| Level | Syntax | Use |
|---|---|---|
| H1 (page title) | `= Title` | One per file; the page title |
| H2 | `== Section` | Major sections; FAQ questions on standalone pages |
| H3 | `=== Subsection` | FAQ questions under H2 categories; sub-sections |
| H4 | `==== Sub-subsection` | Use sparingly; avoid for FAQ content |

Rules:
- Never skip a level (e.g., don't go H1 → H3)
- Don't use `#` Markdown heading syntax in Asciidoc files
- Heading text is sentence case: "What is the maximum TTL?" not "What Is the Maximum TTL?"

## Admonitions

```asciidoc
NOTE: Informational caveat the reader should know.

IMPORTANT: Something that will break behavior if missed.

WARNING: Irreversible or destructive consequence.

TIP: Optional shortcut or optimization. Use sparingly.
```

Single-paragraph admonitions use the inline form above. Multi-paragraph admonitions use delimited blocks:

```asciidoc
[NOTE]
====
First paragraph.

Second paragraph.
====
```

## Source code blocks

Always include a language identifier:

```asciidoc
[source,xml]
----
<http:listener-config name="HTTP_Listener_config" doc:name="HTTP Listener config">
    <http:listener-connection host="0.0.0.0" port="8081" />
</http:listener-config>
----
```

Common language IDs: `xml`, `json`, `yaml`, `java`, `groovy`, `text`, `bash`, `sql`.

Use `text` when the content doesn't fit a specific language (e.g., log output, error messages).

## Links and cross-references

### Internal (same Antora module)
```asciidoc
xref:product-apis.adoc[Product REST API]
xref:product-apis.adoc#rate-limits[Rate Limits]
```

### Internal (different Antora module or component)
```asciidoc
xref:messaging::mq-faq.adoc[Messaging FAQ]
xref:2.x@sdk::index.adoc[SDK documentation]
```

### External
```asciidoc
link:https://example.com/exchange/[Product Exchange]
```

Never use bare URLs as prose. Always wrap in a descriptive link.

## Tables

```asciidoc
[%header,cols="1,2,1"]
|===
|Region |Endpoint |Available

|US East
|`us-east-1.example.com`
|Yes

|EU West
|`eu-west-1.example.com`
|Yes
|===
```

- `%header` makes the first row the header row
- `cols=` sets relative column widths
- Use tables for comparisons; don't use tables for simple lists

## Lists

Unordered (bullets):
```asciidoc
* First item
* Second item
** Nested item (use sparingly)
```

Ordered:
```asciidoc
. First step
. Second step
.. Nested step (use sparingly)
```

## Inline formatting

- `backtick` for inline code, file names, parameter names, UI values: `` `myKey` ``, `` `8081` ``
- `*bold*` for emphasis (use sparingly — not for every technical term)
- `_italic_` for titles of external works, introducing new terms on first use
- `+literal+` for content that should be rendered exactly as typed

## Page attributes

Commonly used in Antora documentation:

```asciidoc
:keywords: configuration, deploy, feature
:page-aliases: old-filename.adoc
:page-tags: feature-name, faq
```

Place attributes after the page title (`= Title`) and its standard includes, and before the first body paragraph:

```asciidoc
= Configuration File
ifndef::env-site,env-github[]
include::_attributes.adoc[]
endif::[]
:keywords: configuration, deploy, feature
:page-aliases: intro-configuration.adoc
```

`:keywords:` is a retrieval and search signal — a short, comma-separated list of the feature name, primary task, and product-specific terms a reader would search for. Every page should have one. Keep the terms consistent with the canonical product names in `product-names.md`, and reflect what the page is actually about rather than every noun on it.

## Callout annotations in code blocks

```asciidoc
[source,xml]
----
<store key="myKey" objectStore="MyObjectStore"> // <1>
    <value>#[payload]</value> // <2>
</store>
----
<1> The key that identifies this entry.
<2> The value to store, taken from the message payload.
```

Use callouts when explaining specific lines in a code block. Don't use inline comments for explanations that belong in the surrounding prose.
