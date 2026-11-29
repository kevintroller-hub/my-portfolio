# Documentation Code Sample Completeness

Code samples in technical documentation must show **both** what goes in and what comes out. Showing only one side — just the transform, just the request, just an isolated snippet — is a common gap that breaks reuse: readers can't copy-paste-adapt an example if they can't see the concrete data on each side.

Apply this whenever you author or review docs containing code samples.

## The rule: always pair examples with concrete, realistic data

### Data transformation transformation scripts

Don't show only the transform script. Include:

1. A realistic **sample input payload** the script consumes.
2. The **resulting output payload** the script produces.

This lets readers verify the transformation actually behaves as described.

### Flow XML

Don't show an isolated fragment. Include the **complete flow configuration** — not just the one processor being discussed. A fragment often lacks the context a reader needs to reuse it: connector configs, error handlers, referenced global elements, and surrounding scopes.

### API examples

Don't show only one half of the exchange. Include:

1. A **full request** with real headers and a realistic body (for example, a complete `curl` command).
2. The **corresponding response body** the request returns.

## Review checklist

- [ ] Data transformation script shown without a sample input payload.
- [ ] Data transformation script shown without its resulting output payload.
- [ ] Flow XML shown as an isolated snippet missing connectors, error handlers, or referenced global elements needed to reuse it.
- [ ] API request shown without the corresponding response body.
- [ ] API response shown without the request that produced it.
- [ ] API request missing real headers or a realistic body.
- [ ] Placeholder/unrealistic data a reader couldn't actually run.

## Why this matters

The value of a doc code sample is that a reader can copy it, adapt it to their own data, and confirm it works. That only happens when the example is a complete, runnable pair — input and output, request and response, full flow. Pair every transformation or call with concrete, realistic sample data on both sides.
