# Product and Relationship Disambiguation

Retrieval surfaces sections on their own, without the page title or breadcrumb. When a section names two related-but-distinct things — or names a product that has more than one version — an AI reader (and a human) has to know *which one* and *how they relate*. Ambiguity here is one of the highest-impact defects for AI answer quality, because the wrong product's limits, steps, or behavior get returned as if they were correct.

Apply this reference when a doc covers two versions of the same product, or any pair of related things (a language and the interface that produces it, a product and a feature within it, a runtime and a deployment target).

---

## Distinguish Two Versions of the Same Product

When your documentation covers multiple versions of a product (e.g., "[Product] 1.x" and "[Product] 2.0"), treat them as distinct products with potentially different architecture, configuration, and behavior. Never blend their features, limits, or steps in a single section.

### Naming rule (enforce exactly)

- Use the full, versioned name for each product on every reference when both appear in the same content.
- Never use an unqualified name to mean "either version." For example, don't use "[Product]" alone when you mean "[Product] 2.0" — be explicit.
- Establish version-naming conventions for your docs and apply them consistently throughout all pages.

### Scoping rule

- Any section that covers deployment, scaling, networking, configuration, or limits must state which product version it applies to in the first sentence or a stated "Applies to" line. Do not rely on a page title or breadcrumb, because sections are retrieved on their own.
- If a fact is true for only one version, say so. If it is true for both, state that explicitly rather than leaving it ambiguous.
- Keep steps, screenshots, and CLI/API examples for the two versions in separate sections. Do not interleave them.

### When reviewing, flag

- A section discussing product behavior that never names which version it applies to.
- A single section that mixes behaviors, limits, or steps from two different product versions.
- Version references that are inconsistent (e.g., using shorthand in some places and full names in others).

### Examples

- **Incorrect:** "[Product] 1.x uses workers, while 2.0 uses replicas."
- **Correct:** "[Product] uses workers to size an application. [Product] 2.0 uses replicas instead."
- **Incorrect (ambiguous):** "Deploy your app to [Product]." (Which version?)
- **Correct:** "Deploy your app to [Product] 2.0."

**Checklist line:** The correct versioned product name is used throughout, and every version-specific section names which version it applies to.

---

## Related Things State Their Relationship

Run this as a per-section pass. For each section:

1. Identify whether the section names two or more related things — for example a language and the interface that produces it, a product and a feature within it, or a runtime and a deployment target. If it names only one thing, or only unrelated peers, skip to the next section.

2. Check that the section states how they relate the first time both are named, and classifies the relationship as one of:
   - **producer/interface** — one is the UI or tool that creates the other
   - **whole/part** — one is a feature or capability within the other
   - **layer** — one runs on or sits beneath the other

3. Flag and report:
   - Two related things named with no sentence stating how they relate.
   - An "X or Y" construction where X and Y aren't actually alternatives (one produces or contains the other).
   - A section that switches between the two names as if they were the same thing.

4. For each flag, supply the corrected sentence that states the relationship. Don't just describe the problem.

**Reference example (relationship stated correctly):** "The [Component] UI is the [Application] interface for building [Transform Language], the transformation language. The graphical and code views are two views of one transformation."
