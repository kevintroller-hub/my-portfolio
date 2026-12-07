# Writing Guidelines

Voice, person, sentence construction, and style rules for technical documentation.

## Voice and person

- **Second person ("you")** — address the reader directly. "You can configure the timeout in the connector settings."
- **Active voice** — subject performs the action. "The connector sends the message" not "The message is sent by the connector."
- **Present tense** — describe current behavior. "The policy limits requests to 10 per second" not "The policy will limit requests."
- **Avoid first person ("we," "our")** in technical content. Use it only in marketing-adjacent intros ("We recommend...") — sparingly.

## Tone for FAQ content specifically

- **Direct** — lead with the answer. Don't warm up with "Great question" or "It depends."
- **Precise** — use exact numbers and values when available. "100 transactions per month" not "a large number of transactions."
- **Neutral** — don't editorialize. "[Product] stores up to 10 MB per value" not "[Product] conveniently stores up to 10 MB per value."
- **Helpful without being chatty** — FAQ readers are looking for quick answers, not a conversation.

## Modal verbs

| Use | Meaning | Example |
|---|---|---|
| can | Capability — something is possible | "You can deploy to multiple regions." |
| cannot / can't | Capability — something is not possible | "You cannot share queues between regions." |
| must | Requirement — the reader has no choice | "You must stop the application before changing the region." |
| should | Strong recommendation | "You should back up your configuration before upgrading." |
| might / may | Possibility or permission | "Requests might be queued if the rate limit is reached." |

Avoid:
- "will" for current behavior (use present tense instead)
- "would" unless describing a conditional outcome
- "shall" (too formal for docs)

## Sentence construction

- **Short sentences** — target 15–25 words. Split sentences joined by "and" or "but" when each clause could stand alone.
- **One idea per sentence** — don't pack multiple conditions into one sentence.
- **Avoid nominalizations** — use verbs, not nouns derived from verbs: "configure" not "perform configuration of."
- **Avoid weak verbs** — "The connector uses OAuth" not "The connector makes use of OAuth."

## Lists and parallel structure

- Parallel structure is required within a list. If the first item starts with a verb, all items start with a verb.
- Don't mix sentence fragments and full sentences in the same list.
- Lists of 2 items are usually better as prose: "X and Y" not a two-bullet list.
- Lists of 7+ items should be evaluated for grouping or table format.

## Numbers and measurements

- Spell out numbers 1–9; use numerals for 10 and above.
- Exception: always use numerals for measurements, versions, ports, limits: "8 MB," "version 4," "port 8081," "10 TPS."
- Use commas in numbers over 999: "1,000 transactions," "2,592,000 seconds."
- Express time periods consistently: "30 days" not "a month"; "24 hours" not "a day" (when precision matters).

## Capitalization

- **Sentence case** for headings: "What is the maximum TTL?" not "What Is the Maximum TTL?"
- **Product names** follow their own rules — see `product-names.md`.
- **UI elements** (button labels, field names, menu items): match the UI exactly, including its capitalization. Wrap in the appropriate inline formatting.
- **Technical terms** (protocols, formats, methods): `HTTP`, `JSON`, `XML`, `REST`, `OAuth` — all caps per convention.

## Inclusive language

- Avoid "whitelist/blacklist" → use "allowlist/denylist."
- Avoid "master/slave" → use "primary/replica," "leader/follower," or the product's own terminology.
- Avoid "sanity check" → use "validation check" or "quick check."
- Use singular "they" for generic references to a person.
