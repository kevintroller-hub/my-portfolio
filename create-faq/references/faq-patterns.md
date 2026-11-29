# FAQ Patterns

Rules for question phrasing, answer structure, and FAQ-specific formatting derived from published documentation.

## Question phrasing

### Required form
Every question heading must be:
- A **full interrogative sentence** ending with `?`
- Starting with: `What`, `Where`, `How`, `Why`, `Can I`, `Does`, `Is`, `When`, `Which`, or `Are`

### Disallowed forms
- Verb-first phrases: "Configure X" → rewrite as "How do I configure X?"
- Noun phrases without a verb: "Object storage limits" → rewrite as "What are the object storage limits?"
- Implicit questions: "Pricing" → rewrite as "How much does X cost?"

### Yes/no questions
Avoid pure yes/no questions. Expand them:
- Weak: "Is X supported on [Platform]?"
- Better: "Does X work on [Platform], and are there any deployment limitations?"

### Product name in questions
Include the product name in the question when:
- The page is a standalone FAQ and the question would be ambiguous without it
- The question is about a specific product feature that could be confused with a different product

Omit the product name when:
- The context is already established (e.g., an embedded FAQ section where the H1/H2 heading already scopes the product)
- Repeating it makes the question awkward

### Parallel structure
Within a category grouping, prefer parallel question forms:
- Good: "What is the maximum TTL?", "What is the maximum key size?", "What is the transaction limit?"
- Avoid: "What is the maximum TTL?", "How many keys can I store?", "Are there transaction limits?"

## Answer structure

### Length targets
| Question type | Target length |
|---|---|
| Capability confirmation (does X support Y?) | 1–3 sentences |
| Limit or specification (what is the max X?) | 1–2 sentences + optional table |
| How-to (how do I do X?) | 2–5 sentences or short numbered list (≤5 steps) |
| Conceptual (what is X?) | 2–4 sentences |
| Troubleshooting (why isn't X working?) | 3–6 sentences, may include a list of causes |

If a "how-to" answer needs more than 5 ordered steps, the question probably belongs in a task topic. Flag it for the writer rather than writing a long procedure as an FAQ answer.

### Answer opening
Lead with the direct answer, not throat-clearing:
- Good: "[Product] is available in all regions, including US, EU, Canada, Japan, India, Australia, and GovCloud."
- Avoid: "When it comes to regional availability, [Product] can be used in..."

### Lists in answers
Use an unordered list (`*` bullets) when:
- The answer has 3+ parallel items
- A table would be overkill for a simple enumeration

Use an ordered list (`. `) only for sequential steps — and keep them short (≤5 steps).

Use a table when comparing values across two dimensions (regions × availability, plan × limit, version × feature).

### Admonitions in answers
Admonitions supplement the answer — they never replace it. The answer stands as prose first.

```asciidoc
The default TTL for [product] is 30 days and cannot exceed 2,592,000 seconds.

NOTE: TTL is set per key, not per store. Keys with different TTLs can coexist in the same store.
```

Not:
```asciidoc
NOTE: The default TTL for [product] is 30 days.
```

### Code in answers
Use fenced source blocks with a language ID for any configuration snippet, even short ones:

```asciidoc
[source,xml]
----
<store key="myKey" objectStore="MyObjectStore">
    <value>#[payload]</value>
</store>
----
```

Never inline multi-line config in prose with backticks.

## See Also conventions

### Standalone pages
A single `== See Also` section at the bottom of the page, after all Q&A entries. Use xref links with descriptive text:

```asciidoc
== See Also

* xref:product-apis.adoc[Product REST API]
* xref:product-tutorial.adoc[Tutorial: Getting Started]
* xref:product-overview.adoc[Product Overview]
```

Aim for 4–10 links. Don't link to every page in the product set — only the most relevant next destinations for a reader who just finished the FAQ.

### Embedded sections
No `See Also` in embedded FAQ sections. The parent page's own `== See Also` section handles navigation. Adding a second See Also within the page creates confusion.

### Inline cross-references
Within an answer, use `xref:` for internal links and wrap external links with descriptive text:

```asciidoc
See xref:product-apis.adoc[Product REST API] for endpoint details.
See link:https://example.com/exchange/[Exchange] to browse available assets.
```

Never use bare URLs as prose.
