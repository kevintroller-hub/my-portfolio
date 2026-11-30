---
name: write-script
author: [your-name]
description: >
  Generate a video script for one .adoc file and save it locally for peer review.
  Use for a single file; use batch-generate for many. Invoke when the user asks to
  write or redo a video script.
---

# Write Script Skill

Generate a complete video script from an AsciiDoc (.adoc) source file and save it as a local `.md`. These are the permanent deliverables.

## Usage

```
/write-script [adoc-file-path] [output-path] [repo-name]
```

**Parameters:**
- `adoc-file-path`: Full path to source .adoc file
- `output-path`: Full path where script .md file should be saved (inside `Video Scripts/[repo-name]/`)
- `repo-name`: Repository name for context (e.g., "docs-product-a")

**Returns:** Confirmation message with script file path and word count

---

## Required Script Format

All video scripts use a specific 3-column table format. The video production team depends on this exact structure to record and edit videos — deviating from it breaks their process downstream, so follow it precisely.

### Mandatory Format Structure

Every script file must be a **markdown document** with this exact structure:

#### 1. Header Metadata (Optional for Automation Workflow)

While the full template includes metadata fields (Title, Short Description, Org ID, etc.), the automation workflow can omit these as they will be added later by the video team. However, scripts should include:
- Title as a markdown heading at the top
- Short description as a subtitle

#### 2. Script Body (MANDATORY - 3-Column Table Format)

All scripts must use this **exact markdown table structure**:

```markdown
| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | [Narrator script text: "Hi there! Today we're going to..."] | Standard CX intro |
| 1 | [Narrator script for step 1] | [UI instructions: "Sign in to [Your Platform]..."] |
| 2 | [Narrator script for step 2] | [UI instructions: "Click Applications..."] |
| 3 | [Narrator script for step 3] | [UI instructions: "Select Manage Application..."] |
| 4 | [Narrator script for step 4] | [UI instructions: "Click the Properties tab..."] |
| 5 | [Narrator script for step 5] | [UI instructions: "Click Protect..."] |
| 6 | [Narrator script for step 6] | [UI instructions: "Click Apply Changes..."] |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |
```

### Column Specifications

**Column 1: Section**
- First row: `Introduction`
- Middle rows: Numbered sequentially (`1`, `2`, `3`, `4`, `5`, `6`, etc.)
- Last row: `Outro`
- Keep section numbers simple (just the number, no additional text)

**Column 2: Voice Over**
- Contains the complete narrator script text
- Written in friendly, conversational tone
- Uses second person ("you") for user actions
- Uses first person plural ("we") sparingly for product references
- 300-400 words total across all rows
- Introduction row: greeting + topic + learning objectives
- Numbered rows: step-by-step procedure guidance
- Outro row: exactly "Thank you for watching and see you in the next video."

**Column 3: Action on Screen**
- First row: `Standard CX intro`
- Middle rows: Specific UI instructions for video production team
  - Clear, action-oriented instructions (e.g., "Click Applications", "Select the Properties tab")
  - References to specific UI elements (buttons, menus, fields)
  - Brief descriptions of what to show on screen
- Last row: `Standard CX outro`

**Example Structure:**
```markdown
# [Title]
[Short description]

| Section | Voice over | Action on screen |
|---------|-----------|------------------|
| Introduction | [Greeting + topic + objectives] | Standard CX intro |
| 1 | [Step 1 narrator text] | [UI actions for step 1] |
| 2 | [Step 2 narrator text] | [UI actions for step 2] |
| ... | ... | ... |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |
```

### Format Validation Checklist

Before considering a script complete, verify:
- ✅ Uses markdown table format with 3 columns
- ✅ Column headers are: `Section | Voice over | Action on screen`
- ✅ First row Section value: `Introduction`
- ✅ Middle row Section values: Sequential numbers (`1`, `2`, `3`...)
- ✅ Last row Section value: `Outro`
- ✅ Introduction Action on screen: `Standard CX intro`
- ✅ Outro Action on screen: `Standard CX outro`
- ✅ Voice over column contains complete narrator script (300-400 words total)
- ✅ Action on screen column contains specific UI instructions for numbered sections
- ✅ Outro Voice over is exactly: "Thank you for watching and see you in the next video."

### Format notes

Use markdown table syntax with pipe separators. Number the middle sections simply (1, 2, 3) — not "Step 1" or "Section 1". The Introduction and Outro rows are always present; the numbered rows in between vary with the source content.

---

## Script Generation Process

1. **Read source .adoc file** - Extract UI procedure steps
2. **Load reference materials** from the `references/` folder inside this workflow folder:
   - `references/video-guidelines.md`
   - `references/video-script-template.md`
   - `references/video-script-samples.md`
   - `references/cx-writing-guidelines.md`
   - `references/video-script-prompt.md`
3. **Generate script** following exact 3-column table format
4. **Validate format** against checklist above
5. **Save to output path** as .md file (local, for peer review)
6. **Return confirmation** with file path and word count

---

## File Naming Convention

**Format:** `[team-name] - [PRODUCT] - [topic]-video-script.md`

**Examples:**
- `[team-name] - Product A - deploy-application-video-script.md`
- `[team-name] - Product B - create-api-proxy-video-script.md`

---

## Output Location

Scripts are saved to `Video Scripts/[repo-name]/` inside this workflow folder. These are the permanent deliverables — the CSV tracker logs the local file path for each approved script. Users can optionally upload scripts to Google Docs manually.

---

## Quality Requirements

- Must follow video length guidelines (300-400 words in Voice over column)
- Must follow CX writing guidelines (tone, clarity, active voice)
- Must not include PII or sensitive product data
- Must use second person ("you") for user actions
- Must be clear, concise, and conversational
- Must match the learning objective from the source .adoc file

---

## Error Handling

If generation fails, log the file path and reason and report it in the completion report. Don't halt the workflow — move on to the next file.

---

## Do NOT

- Vary the script format: every script must use the exact 3-column table (`Section | Voice over | Action on screen`) because the video production team's process depends on it
- Change the Outro Voice over — it must be exactly "Thank you for watching and see you in the next video."
- Include real customer names, email addresses, account IDs, or any PII — use clearly fictional placeholders if the source content has them
