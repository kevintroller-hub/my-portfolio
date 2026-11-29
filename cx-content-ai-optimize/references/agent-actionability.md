# Agent Actionability for APIs and Operations

When an API is exposed as an MCP server, an agent reads the operation's description and schema to decide whether to call it and how. Optimize API and operation content for that decision, not only for a human reading prose. Run this pass on API reference content and operation/parameter descriptions (including the descriptions in RAML/OpenAPI specs and Exchange assets).

## For each operation

1. Check that the description states **what the operation does and when an agent would call it** — the task it accomplishes, in one or two concrete sentences. Not just a restatement of the operation name.

2. Check that **every input is described**: name, type, whether it's required, what it means, and any allowed values or format. An agent can't supply a parameter it can't interpret from the description alone.

3. Check that the **output is described**: what's returned on success, its shape, and the meaningful fields — not only an HTTP status. State the error responses and what causes them.

4. Check that **auth and prerequisites are stated**: what credentials, scopes, or permissions the call needs, and any prior operation or state required before it will succeed.

5. Check that **side effects and idempotency are stated**: whether the operation changes data, whether it's safe to call more than once, and whether retrying is safe. An agent needs this to decide whether it can retry or must not repeat the call.

## Flag and give the fix

- An operation, parameter, or response with a missing, empty, or name-restating description.
- A data-changing operation that doesn't say so, or doesn't state whether it's safe to retry.
- An operation that omits its auth or prerequisite requirements.

For each flag, supply the corrected description text. Don't just describe the gap.

**Do not flag:** fields whose meaning is fully and unambiguously given by the schema (for example a described enum), so long as an agent could act on them.

**Checklist line:** Every operation describes what it does and when to call it, describes each input and the output including errors, states its auth and prerequisites, and states its side effects and whether it's safe to retry.
