# Creating Video Documentation

This process outlines the steps for docs writers to create standard SME-Demo videos, ensuring quality, consistency, and alignment with team priorities.

Docs writers play the primary role in content development by writing the video scripts (often with the help of AI tools). Then, they follow a two-path process for SME-Demo videos:

1. **Self-Service Production:** The writer/SME can create, record, and edit the video themselves using tools like Camtasia or Google Vids, provided they have the necessary experience.
2. **Assisted Production:** The writer/SME can request help from a dedicated QA Video Reviewer to record and edit the video.

Once the video is ready, the writer submits the asset to the QA Reviewer for quality validation and final publication. The writer then embeds the video into their documentation.

SME-Demo videos are UI screen captures only, without motion graphics. They are not for in-app use.

---

## Roles and Shared Responsibilities

| Role | Primary Responsibilities |
|---|---|
| **SME (Writer/PM)** | Owns planning, use case validation, and scripting. May also record and edit the video if they have the experience. |
| **QA Video Reviewer** | Reviews the video against all quality standards. May create the video if the SME lacks recording/editing experience. Submits the approved video for publication. |
| **Video Team** | Provides guidance and support for the program. Publishes approved videos to the hosting platform. Maintains the QA Reviewer checklist and enablement documentation. |

---

## Slack Channels

| Channel | Primary Users | Purpose | Important Notes |
|---|---|---|---|
| `#video-team` | Docs Writers | Submit videos for publication/review or request assistance with creating new video content. | Dedicated channel for docs writers. |
| `#video-review` | QA Video Reviewers | Central hub for the SME Demo Video Program. Submit self-created videos for review or request final video publication. | Primarily used by QA Reviewers for program coordination and publication requests. |
| `#video-help` | Other Writers | General hub for questions about demo video production, Camtasia editing, and the QA review process. | Do not post requests for video creation here. |

---

## Process Flow: Self-Service vs. Assisted Production

This process is divided into three key phases, with a clear choice for production based on the SME's experience level.

| Phase | Goal | Key Action Point |
|---|---|---|
| **Phase 1: Planning** | Validate the use case and finalize the script. | The SME confirms the video is needed and creates the approved storyboard (optional but very useful) and script. |
| **Phase 2: Production & Editing** | Create the final video asset meeting all quality standards. | **Option A (Self-Service):** SME records and edits the video using Camtasia or Google Vids. **Option B (Assisted):** SME submits the request to a QA Video Reviewer in `#video-team` to record and edit the video. |
| **Phase 3: Publication** | Final quality approval and deployment to the video hosting platform. | The QA Reviewer completes the final quality check, submits the video for upload, and the final link is provided for embedding. |

---

## Phase 1: Planning and Pre-Production

The initial phase focuses on justifying the video, ensuring stability, and preparing the script.

| Step | Action | Key Details & Requirements |
|---|---|---|
| **1. Justify the Video Need** | Confirm the content is a good candidate for a video. | Good candidates include complex, multi-step procedures or concepts hard to explain with text alone. Do not create a video for topics with extensive code, reference material, or features likely to change within 3–6 months. |
| **2. Check for Existing Assets** | Verify that a suitable video does not already exist. | Check your team's video library and YouTube channel before starting new production. |
| **3. Ensure Product Stability** | Confirm the product or feature is stable and ready for GA or already GA. | Recording should occur after GA to prevent the video from becoming outdated immediately upon release. |
| **4. Create Storyboard & Script** | Create a storyboard and write a script using the video script template. | Use `script-template.md` for the script structure. The script will be used to generate closed captions, so follow accessibility guidelines. The script/storyboard must be reviewed and approved by stakeholders and editors. |
| **5. Decide Production Method** | Decide whether you will produce the video yourself or request help. | **Option A (Self-Produce):** If you have Camtasia/Google Vids editing experience, record and edit yourself. **Option B (Assisted):** If you need help, submit a request to your QA Video Reviewer in `#video-team`. |
| **6. Prep Environment (Self-Produce)** | If producing yourself, acquire any necessary licenses and assets. | The demo environment must look realistic (no PII, no celebrity names, believable data). |

---

## Phase 2: Recording and Editing (SME or QA Reviewer)

If you are self-producing the video, follow these guidelines using Camtasia or Google Vids. The video must meet all quality standards listed below.

| Step | Action | Key Recording and Editing Requirements |
|---|---|---|
| **1. Set up Visuals & Data** | Record using Camtasia or Google Vids using the video-only setting. | **Data Integrity (PII):** Demo must contain no Personally Identifiable Information (PII) — no real names, emails, or phone numbers. If PII is unavoidable, it must be masked or blurred. **On-Screen Text:** All on-screen text must follow proper spelling, capitalization, and punctuation. **UI Clarity:** Use full-screen mode on a high-res screen. **Length:** Total run time must be 3 minutes or less. **Bumpers:** Include standard intro and outro bumpers approved by your team. **Playback:** Do not have videos repeat automatically. |
| **2. Set up Audio** | Record audio separately using an external microphone or use AI voiceover via Google Vids. | **Clarity:** Audio must be heard clearly without distracting noises. **Noise Removal:** Use AI noise removal if background noise is present. **Intelligibility:** If words are unintelligible, the narrator must re-record or use AI voiceover. **Music:** Do not include music during the voiceover part. |
| **3. Edit and Finalize** | Edit the visuals, arranging clips per the storyboard. | **Resolution & Style:** Exported video file must be 1920×1080 resolution. **Black Bars:** No black bars; replace empty space with the background color from your template. **Effects:** Zooms must be at a reasonable speed. Use fades to transition between cuts where necessary. **Callouts:** Use callout colors from your team's asset library. |
| **4. Export** | Export the final video as an `.mp4` file. | Check the video against all quality standards after exporting. |

---

## Phase 3: Review and Publication

The QA Reviewer is responsible for final quality validation and managing the publication process.

| Step | Action | Details |
|---|---|---|
| **1. Review & Feedback** | Submit the video to your QA Video Reviewer. | The QA Reviewer uses the QA Reviewer Checklist to validate style, data, audio clarity, and effects. The video must meet all quality standards before it can be uploaded. |
| **2. Submit for Upload** | The QA Video Reviewer submits the final approved video for upload to your hosting platform. | Done via the QA Reviewer Upload Request workflow in your team's Slack channel. The reviewer also requests closed captions. |
| **3. Upload & Caption** | The video team uploads the video and tags the QA Reviewer, writer, and PM with the caption file. | The writer/PM reviews the caption file for accuracy and notifies the video team when ready. |
| **4. Final Embedding** | The video team provides the hosted link to the QA Reviewer. | Embed the video in your AsciiDoc document. To embed a Vidyard video in AsciiDoc, use a separate partial `.html` file (see embedding instructions below). |
| **5. Tracking** | Add a link to the video in your team's Video Needs Audit sheet. | Analytics on video usage can be viewed on your team's stats dashboard. |

---

## Determining Video Content and Priority

When deciding if a topic requires a video, ask yourself: **"Would a brief demo video make this content easier to understand?"**

### Video Content Eligibility

| Category | Criteria | Eligible? |
|---|---|---|
| **Complexity** | A concept or procedure is hard to explain or visualize using text alone. | ✅ Yes |
| **Procedure Flow** | A complex procedure has multiple steps or crosses different products and UIs. | ✅ Yes |
| **Length** | A topic takes many pages of text to explain, but isn't difficult to grasp. | ✅ Yes |
| **Material Type** | The topic contains extensive code or reference material. | ❌ No |
| **Ownership** | The content is better suited as a training video. | ❌ No (request from Training) |
| **Ownership** | The content is intended as a marketing video to highlight capabilities. | ❌ No (request from Marketing) |

### Video Prioritization

| Category | Criteria |
|---|---|
| **Adoption** | The concept or task is in a new product or one for which the team is actively trying to increase adoption. |
| **Stability** | The feature is stable and not likely to change enough to render the video useless within 3–6 months. |
| **Usage** | The documentation set has high customer usage (measured using your analytics platform). |

---

## Embedding Videos Hosted on Vidyard

To embed Vidyard videos, use a separate partial HTML file because Vidyard provides an HTML embed code.

### Option 1: Obtaining the Code Directly from Vidyard

1. Find the video on your team's video hosting website.
2. Click the **Embed** button below the video.
3. In the popup, choose the **Inline Embed** tab and copy the provided embed code.
4. Paste the embed code HTML into a new partial file with an `.html` extension. For example: `feature-name-video.html`.

```html
<script type="text/javascript" async src="https://play.vidyard.com/embed/v4.js"></script>
<img
  style="width: 100%; margin: auto; display: block;"
  class="vidyard-player-embed"
  src="https://play.vidyard.com/[your-video-id].jpg"
  data-uuid="[your-video-id]"
  data-v="4"
  data-type="inline"
/>
```

5. Include the partial in your AsciiDoc page. Use `++++` above and below the include because the partial is HTML, not AsciiDoc:

```
++++
include::_partials/feature-name-video.html[]
++++
```

### Option 2: Obtaining the Code using an AI Coding Tool

1. Copy the direct Vidyard video link (URL).
2. Open your AI coding tool (e.g., Cursor, Claude Code).
3. Use a prompt like: "Generate the AsciiDoc embed code using the HTML for this Vidyard link: [paste link here]."
4. The tool will provide the necessary HTML and the correct `include::` format for your `.adoc` page.

---

## Embedding Videos Hosted on YouTube or Vimeo

Unlike Vidyard, videos on YouTube or Vimeo can be embedded directly using the built-in `video` macro in AsciiDoc — no separate partial file needed.

| Platform | Video URL Format | AsciiDoc Macro Format |
|---|---|---|
| YouTube | `https://www.youtube.com/watch?v=VIDEO_ID` | `video::VIDEO_ID[youtube]` |
| Vimeo | `https://vimeo.com/VIDEO_ID` | `video::VIDEO_ID[vimeo]` |

> **Note:** Always replace `VIDEO_ID` with the unique ID found in your video's URL.
