# Error Reference Catalogs

Document errors and troubleshooting as a canonical reference keyed by the exact error type or message string, mapping each to its cause and fix — not as advice buried in prose. Apply when writing or reviewing troubleshooting, error-handling, or "what does <ERROR> mean" content. Use when documenting error codes/messages (e.g. `HTTP:CONNECTIVITY`) or when checking that error content is retrievable and citable.

"What does `HTTP:CONNECTIVITY` mean?"-style questions are extremely common. A canonical error reference that keys the **exact error type or message** to its **cause** and **fix** retrieves and cites far better than troubleshooting advice buried in prose. The dev-docs hybrid-search practice implies this, but doesn't call out error catalogs as a distinct pattern — so make it one.

Apply this whenever you author or review troubleshooting or error-handling docs.

## The rule: key content by the exact string

For each documented error, capture:

1. The **exact error type or message** as it appears to the reader (verbatim — same casing, punctuation, and namespace, e.g. `HTTP:CONNECTIVITY`).
2. The **cause** — what condition produces it.
3. The **fix** — concrete steps to resolve it.

Structure these as scannable, individually-addressable entries (a table row, a definition list item, or a short subsection headed by the error string) so each error is its own retrievable, citable unit — not a sentence inside a paragraph.

## Why key on the exact string

Readers arrive already holding the error text they saw. When the doc repeats that exact string as the entry's key/heading, both the reader and search retrieve straight to the answer. Paraphrased or prose-embedded errors ("if the connection fails…") don't match what the reader searched for, so the fix goes unfound.

## Review checklist

- [ ] Each error is keyed by its exact type/message string, verbatim.
- [ ] Each entry pairs the error with both a cause and a fix.
- [ ] Errors are individually addressable (table row, heading, or list item) — not buried in prose.
- [ ] The catalog is grouped/discoverable (a dedicated error reference section or page), not scattered across unrelated topics.
- [ ] Error strings match the product's actual output exactly (no paraphrasing).
