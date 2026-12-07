# Single Video Script Generator — Project Guidelines

## Project overview

This project generates a single video script from one AsciiDoc (`.adoc`) documentation file. It is the Claude Code equivalent of the Cursor `generate-video-script` skill — same content rules, adapted for Claude Code's tool access and markdown output format.

Use the `/write-single-script` skill to run the process.

---

## Folder structure

```
Single Video Script Process/               # This folder (self-contained)
  ├── CLAUDE.md                            # This file — project rules
  ├── .claude/
  │     └── skills/
  │           └── SKILL.md                 # Skill invoked with /write-single-script
  ├── Video Assets/                        # Local reference materials (self-contained copy)
  │     ├── video-guidelines.pdf
  │     ├── video-script-template.pdf
  │     ├── video-script-samples.pdf
  │     ├── cx-writing-guidelines.md
  │     ├── video-script-prompt.md
  │     ├── script-template.md
  │     └── script-sample.md
  └── Video Scripts/                       # Generated scripts (auto-created)
        └── [team-name] - [Product] - [topic]-video-script.md
```

**Output location:** `Video Scripts/` inside this folder (relative to the project root).

> All reference materials are stored locally in `Video Assets/` — this process folder is fully self-contained and does not depend on any external shared folder.

---

## How to use

1. Open Claude Code in this folder.
2. Run: `/write-single-script` and provide the path to an `.adoc` file when prompted.

   Or pass the path directly:
   ```
   /write-single-script /path/to/your-file.adoc
   ```

3. Claude reads the file, checks eligibility, generates the script, validates it, and saves it to `Video Scripts/`.

---

## Required script format

All scripts use the **3-column markdown table format**:

```markdown
# [Title]
[Short description]

| Section | Voice over | Action on screen |
|---------|------------|------------------|
| Introduction | [Greeting + topic + objectives] | Standard CX intro |
| 1 | [Step 1 narrator text] | [UI actions for step 1] |
| 2 | [Step 2 narrator text] | [UI actions for step 2] |
| Outro | Thank you for watching and see you in the next video. | Standard CX outro |
```

**File naming:** `[team-name] - [Product Name] - [adoc-file-name]-video-script.md`

---

## Important rules

- Always read all reference files from `Video Assets/` before writing the script.
- Never include PII (customer names, email addresses, account IDs).
- Target 300–400 words in the Voice over column (~2 minutes at 150 wpm).
- Total video run time must be 3 minutes or less.
- If the `.adoc` file is not eligible for a video, explain why and stop — do not create a file.
- If a single `.adoc` file contains multiple distinct UI procedures, ask the user whether to create one script per procedure.
