---
name: check-resume-role
author: [your-name]
description: "Tailors your resume for a specific job description. Use when a new JD is dropped into Roles/ — produces a skill gap analysis, tailored resume, and updated comparison dashboard."
---

# Resume Tailoring

Compares a job description against your master resume and skills inventory, then produces three outputs: a skill gap analysis, a tailored resume, and an updated roles comparison dashboard.

## Inputs

- **Job description**: PDF or Markdown file in `Roles/` — read it in full before proceeding.
- **Master resume**: PDF at `source/your-resume.pdf`.
- **Skills inventory**: `skills-inventory.md` — cross-reference for proficiency levels and evidence.

## Instructions

### Step 1 — Read all source material

1. Read the job description file from `Roles/`. Extract:
   - Role title (exact text from the JD)
   - Required skills and experience (distinguish required vs. desired)
   - Responsibilities and deliverables
   - Soft skill and cultural signals (tone, environment type, collaboration style)
2. Read `source/your-resume.pdf` in full.
3. Read `skills-inventory.md` to cross-reference proficiency levels and evidence.

### Step 2 — Score the match

Calculate a match percentage based on required skills coverage:

- **80–100%**: Strong fit — recommend applying.
- **60–79%**: Partial fit — flag critical gaps explicitly.
- **Below 60%**: Significant mismatch — do not recommend.

### Step 3 — Generate skill gap analysis

Create `Workflow/Resume Skills/<Role-Title>-skills.md` using this structure:

```
# Skills Analysis: <Role Title>

## Candidate Fit Overview

**Match Score: <X>% — <Verdict>**

[2–3 sentence narrative: why it's a match, what makes the candidate uniquely qualified, what the risk factors are]

---

## Matched Skills and Experience

| Requirement | Candidate's Match |
|---|---|
| [each required skill] | [specific evidence from resume or skills inventory] |

---

## Gaps and Skills to Develop

| Gap | Priority | Recommended Action |
|---|---|---|
| [skill gap] | High / Medium / Low | [specific, actionable prep step] |

---

## Recommendation

[1–2 paragraphs: apply or don't, how to frame the application, what narrative to lead with]
```

### Step 4 — Generate tailored resume

Create `Workflow/Updated Resume/Resume-<Role-Title>.md`:

- Reorder and reframe bullet points to lead with skills the JD explicitly names.
- Adjust the Professional Summary to speak directly to the role's domain and environment.
- Emphasize the most relevant projects and tools; de-emphasize unrelated areas.
- Preserve factual accuracy — do not invent experience or credentials.
- Keep the established format: name header, contact info, Summary, Key Skills, Experience, Education.

### Step 5 — Update the comparison table

Open `Workflow/roles-comparison.md` and:

- Add the role to the Summary Verdict table with match score and recommendation.
- Add a column to each detailed comparison matrix for the new role.
- If `roles-comparison.md` does not exist yet, create it from scratch with the full structure.
- Check existing rows before adding — do not duplicate a role already in the table.

### Step 6 — Report outputs

After generating all files, report:
- Paths of all files created or updated
- Match score and verdict
- Top 2–3 gaps to address before applying

## Output Naming Convention

Derive the file basename from the JD role title. Capitalize each word and join with hyphens:

- Skills gap file: `Workflow/Resume Skills/<Role-Title>-skills.md`
  - Example: `Lead-Technical-Writer-skills.md`
- Tailored resume: `Workflow/Updated Resume/Resume-<Role-Title>.md`
  - Example: `Resume-Lead-Technical-Writer.md`

## Examples

**Example 1 — Strong fit:**
Input: `Roles/Lead-Technical-Writer.md`
Output:
- `Workflow/Resume Skills/Lead-Technical-Writer-skills.md` — 88% match, strong fit
- `Workflow/Updated Resume/Resume-Lead-Technical-Writer.md` — summary reframed for agentic workflow domain, Claude Code and Cursor leading the skills section
- `Workflow/roles-comparison.md` — new row added at the top of the Summary Verdict table

**Example 2 — Weak fit:**
Input: `Roles/Senior Solution Consultant.pdf`
Output:
- `Workflow/Resume Skills/Senior-Solution-Consultant-skills.md` — 35% match, critical gaps in [required technical skills]
- `Workflow/Updated Resume/Resume-Senior-Solution-Consultant.md` — tailored but with a clear note that fundamental required skills are absent
- `Workflow/roles-comparison.md` — new row added with "Do Not Apply" recommendation

## Do NOT

- Invent skills, certifications, or job titles not in the source resume.
- Remove or downgrade real experience to shorten the resume.
- Recommend applying to a role where a listed "required" skill is completely absent from the candidate's background — flag it clearly instead.
- Generate a tailored resume before completing the skill gap analysis.
- Add a role to `roles-comparison.md` that is already present — check first.
- Change the subfolder structure inside `Workflow/` — always write to the established paths.
- Use the `skills-inventory.md` filename for anything other than the personal skills reference — it is not a Claude Code skill file.
