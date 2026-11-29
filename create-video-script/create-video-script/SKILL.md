---
name: create-video-script
author: ktroller
description: Create a video script from a single AsciiDoc file. Use for 'video script', 'write narration', 'video voiceover', or any request to turn a doc page into a video.
---

# Create Video Script from AsciiDoc

Generate a video script in a 3-column markdown table from a single `.adoc` documentation file. The script follows the video script template and writing guidelines.

## Usage

Provide the path to an `.adoc` file:

```
Create a video script for /path/to/your-file.adoc
```

If no path is provided, ask the user for it before proceeding.

---

## Step 1: Read the Target `.adoc` File

Read the full contents of the `.adoc` file. Identify:

- The topic and product area
- Whether it describes a concept, procedure, or both
- Key sections, steps, and UI interactions

---

## Step 2: Check Video Eligibility

Evaluate the content against these criteria. At least one must apply:

| Criteria | Description |
|----------|-------------|
| **Complexity** | A concept or procedure is hard to explain or visualize using text alone |
| **Procedure Flow** | A complex procedure has multiple steps or crosses different products and UIs |
| **Length** | A topic takes many pages of text to explain but is not difficult to grasp |

**Not eligible** if the content is primarily:
- Extensive code or reference material
- A feature likely to change within 3–6 months
- Better suited as a training or marketing video

If the content is **not eligible**, tell the user which criteria the content fails and stop. Do not create a script file.

---

## Step 3: Read Reference Files

Read these files from the `references/` folder before writing anything:

1. **Video script prompt** — style and structural rules:
   `references/video-script-prompt.md`

2. **Script template** — the output structure:
   `references/script-template.md`

3. **Script sample** — a completed example:
   `references/script-sample.md`

4. **CX writing guidelines** — tone, terminology, and style rules:
   `references/cx-writing-guidelines.md`

---

## Step 4: Generate the Video Script

### Length and Pacing
- Target **300–400 words** of narration in the Voice over column (about 2 minutes at 150 wpm)
- Total video run time must be **3 minutes or less**

### Voice and Tone
- Write for an off-screen narrator — a friend explaining the topic
- Use a friendly, slightly casual, helpful tone without being chatty
- Write mainly in **second person** ("you") for user actions
- Use **first person plural** ("we") sparingly, only to refer to the product
- Limit tech jargon to what is necessary; prefer clear, conversational language

### Style Rules
- Write simple, declarative sentences (subject, verb, object)
- Avoid long introductory phrases
- Avoid the verbs "enabling" and "ensuring" — use stronger alternatives
- Do not use permissive language ("lets the user" or "allows the user to")
- Remove participle phrases and dangling modifiers at sentence ends
- Use adverbs and adjectives very sparingly
- Do not name the video or reference a video's name
- Avoid repetition of words, phrases, and information

### Script Structure

Use this **exact 3-column markdown table** — no variations:

```markdown
| Section | Voice over | Action on screen |
|---------|------------|------------------|
| Introduction | [Greeting + topic introduction + 2–3 learning objectives] | Standard CX intro |
| 1 | [Narrator text for first segment] | [UI instructions for video team] |
| 2 | [Narrator text for second segment] | [UI instructions for video team] |
| ... | ... | ... |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |
```

**Column specifications:**

- **Section:** `Introduction` → sequential numbers (`1`, `2`, `3`...) → `Outro`
- **Voice over:** Complete narrator script. Introduction = greeting + topic + objectives. Numbered rows = procedure guidance. Outro = exact closing phrase shown above.
- **Action on screen:** `Standard CX intro` (first row) → specific UI instructions for the production team (e.g., "Sign in to [Your Platform]", "Click the Applications tab") → `Standard CX outro` (last row)

---

## Step 5: CX Style Validation

Before saving, check every item below. Fix any violations found.

- [ ] No use of "allow", "let", or "enable" when referencing users
- [ ] No permissive language
- [ ] "Agent" used only in AI agent context; human agents called "rep", "executive", or "supervisor"
- [ ] Common acronyms (API, UI, URL) not spelled out
- [ ] Domain-specific acronyms spelled out at first mention
- [ ] No ampersands — spell out "and"
- [ ] "Checkbox" (one word), not "check box"
- [ ] "Issue" or "problem", not "bug" or "defect"
- [ ] "Make sure" preferred over "ensure"; imperative verb even better
- [ ] No "above" or "below" for location references — use "preceding", "following", or "next"
- [ ] Voice over is 300–400 words
- [ ] Outro Voice over is exactly: "Thank you for watching and see you in the next video."
- [ ] Action on screen first row: `Standard CX intro`
- [ ] Action on screen last row: `Standard CX outro`

---

## Step 6: Publish the Script to Google Docs

Create a Google Doc using the `mcp__plugin_google_google__docs_create` tool.

**Title format:** `[Team Name] - [Product Name] - [adoc-file-name] Video Script`

Examples:
- `[your team] - [Product Admin Console] - deploy-application Video Script`
- `[your team] - [API Manager] - create-api-proxy Video Script`

Derive the product name from the `.adoc` file's topic or repository context.
Use the `.adoc` filename (without the `.adoc` extension) as the topic slug.

Pass the full markdown script (the 3-column table, including the title heading) as the `content` parameter. The tool will return a shareable URL for the created document.

---

## Step 7: Report Results

After publishing, display a brief summary:

- **Google Doc:** URL returned by `docs_create`
- **Word count:** Total words in the Voice over column
- **Estimated run time:** Word count ÷ 150 wpm
- **Eligibility criteria met:** Which of the three criteria applied

---

## Examples

**Example 1 — procedure page:**
Input: `Create a video script for modules/ROOT/pages/deploy-application.adoc`
Output: Reads the file, confirms it meets the Procedure Flow criterion, reads all 4 reference files, generates a 6-section script (~350 words of narration), runs CX style validation, publishes to Google Docs, and returns the URL with word count and estimated run time.

**Example 2 — ineligible content:**
Input: `Create a video script for modules/ROOT/pages/release-notes.adoc`
Output: Evaluates the content, determines it fails all three eligibility criteria (primarily reference/changelog material), explains which criteria were not met, and stops without creating a script.

**Example 3 — no path provided:**
Input: `Write a video script for the [product name] monitoring page`
Output: Asks the user for the full path to the `.adoc` file before proceeding.

---

## Do NOT

- Skip reading all four reference files in `references/` before writing — the style rules, template, and sample are required inputs, not optional.
- Modify the outro Voice over text — it must be exactly: "Thank you for watching and see you in the next video."
- Create a script for content that fails all three eligibility criteria — explain why and stop.
- Save the script as a local file — always publish to Google Docs via `mcp__plugin_google_google__docs_create`.
- Create one script for multiple distinct UI procedures in a single `.adoc` file without first asking the user whether they want one script per procedure.

## Reference

- [video-script-prompt.md](references/video-script-prompt.md) — style and structural rules for video scripts
- [script-template.md](references/script-template.md) — the 3-column markdown table template
- [script-sample.md](references/script-sample.md) — a completed script example
- [cx-writing-guidelines.md](references/cx-writing-guidelines.md) — tone, terminology, and style rules
- [video-guidelines.md](references/video-guidelines.md) — full video production process: roles, phases, eligibility criteria, and embedding instructions
- [video-script-template.md](references/video-script-template.md) — comprehensive script template including metadata fields and production checklist
- [video-script-samples.md](references/video-script-samples.md) — complete annotated sample script with metadata and production checklist
