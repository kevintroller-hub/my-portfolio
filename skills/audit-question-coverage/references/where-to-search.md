# Where to search: verified queries and access notes

Everything below was verified working on Sep 3, 2026 unless marked otherwise.

---

## 1. Internal Work Tracker

Search your team's work tracker (GitHub Issues, Jira, etc.) for:
- Open issues or tickets mentioning documentation gaps
- User feedback and bug reports referencing the docs
- Feature requests that have landed but lack documentation

Adapt the query to your specific tool.

### Coverage note

Expect thin coverage for most scopes. Count what exists for your scope and say so in *Sources searched*.

Read a low count as an argument for doing the work, not as evidence that no gap exists — an absent product is usually one nobody has audited yet.

---

## 2. Calibration baseline (context only — not a data dependency)

**This skill does not use, request, or depend on any internal utterance dataset or another team's pipeline.** Separate teams run their own utterance and URL-gap analyses; treat those as parallel work, not as an input. Everything this skill produces must stand on the independently gathered sources documented in this file.

What is worth carrying over is one **published finding**, used as context for interpreting your own results:

> A review of utterances found only **~1.7%** showed a clear need for doc improvement, ~15% were unclear, and the rest needed human intervention. Retrieval scores for cited chunks clustered around **0.7**.

Use it to calibrate claims, not to source findings. It means: most docs are retrieved fine, so **missing content is the strong signal and awkward wording is the weak one**. Do not extrapolate a broad documentation failure from a handful of loud forum threads.

**Retrieval scoring bands** (useful if you ever see scores):

| Range | Interpretation |
| --- | --- |
| 0.7–1.0 | High — strong relevance, chunk likely well-grounded |
| 0.4–0.69 | Medium — partial match, may contribute to grounding |
| below 0.4 | Low |

---

## 3. Slack (internal)

Use `slack_search_public_and_private`, then `slack_read_thread` for context. Inspect schemas with `GetDynamicTools` first.

**Read-only. Never post, reply, or react.**

Useful search patterns — combine the scope's name (product, page, or term) with:
`docs`, `documentation`, `doc gap`, `unclear`, `outdated`, `can't find`, plus the product's distinctive config filenames and CLI commands.

Discover relevant channels with `slack_search_channels`: docs channels (`#docs-*`), support/CSE channels, engineering channels.

Report negative results explicitly — "no hits for X" is useful.

---

## 4. Support KB (external, best public proxy)

Support KB article **titles** are written in customer symptom language. Search with `site:help.example.com` plus symptom words rather than docs terms.

Query shapes that work well:
- `site:help.example.com <product> not starting`
- `site:help.example.com <config-file-name>`
- `site:help.example.com <exception class name>`
- `site:help.example.com how to troubleshoot <feature>`

Harvest the exact error strings and log lines from article bodies — they are the literal text agents match on.

---

## 5. Stack Overflow (external)

Direct `stackoverflow.com/search?q=` fetches are **blocked by Cloudflare**. Use web search with `site:stackoverflow.com` scoping instead; it returns full titles, tags, dates, and view counts.

Scope to the tags that match what you are auditing. Add the tags for your own scope and check which ones actually carry questions before trusting a zero result.

Question *dates* matter — a problem recurring across many years signals a durable docs gap rather than a one-off.

---

## 6. Community forums (external)

- Your product's community forums and groups
- Support site question posts, distinct from KB articles
- Any archived forum collections

Prioritize posts where the customer explicitly says the documentation is missing, unclear, wrong, or contradictory. Quote those exactly.

---

## 7. Search autocomplete (external)

Real query strings ordered by popularity. Google and DuckDuckGo autocomplete endpoints work; Bing, DuckDuckGo HTML, Mojeek, and SearxNG serve captchas.

**Watch for brand collisions.** Product names shared with common words can return unrelated results. Check for disambiguation issues for any product with an ambiguous name before recommending title wording.

---

## 8. Reddit (external, partial)

`reddit.com` and `old.reddit.com` return **403 to all scraping**, including reader proxies. The Pushshift-successor API (`api.pullpush.io`) works but rate-limits quickly. Expect partial coverage and say so.

Subreddits: use your product's official subreddit if one exists.

---

## 9. The LLM retrieval surface (external, verified)

```bash
curl -sSL https://docs.example.com/llms.txt              # root index
curl -sSL https://docs.example.com/<product>/llms.txt    # per-product page index
curl -sSL https://docs.example.com/<product>/llms-full.txt  # all content concatenated
curl -sSL https://docs.example.com/<product>/<version>/<page>.md  # agent-readable page
```

Verified properties as of Sep 3, 2026:

| Property | Finding |
| --- | --- |
| Root index | One description sentence **per product**. Products without one are invisible in context. |
| Per-product index | Flat list of bare `[Title](url.md)` links, **no descriptions**. Titles are the only index-level signal. |
| Versioning | Per-product index covers **`latest` only**. `<product>/<older-version>/llms.txt` returns **404**. |
| Versioned pages | `<product>/<version>/<page>.md` returns **200** for older versions — fetchable but not indexed. |
| Page footer | Every page carries `> For the full documentation index, see: https://docs.example.com/llms.txt` |

**Implication to carry into every audit:** an agent following the published index only ever sees `latest`. A version dropdown does nothing for agents. Every version-dependent fact must name its version in the same sentence or paragraph.
