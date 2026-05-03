# Docs Release Announcement — Slack Skill

*This repository contains skills I created.*

A Slackbot skill that generates ready-to-post documentation release announcements from release notes or technical content. Paste in your release notes and a documentation link, and the skill produces a formatted, copy-pasteable Slack post in seconds.

## What it does

The skill takes two inputs — release notes (or any technical description of a feature) and one or more documentation links — and outputs a structured Slack post that follows a consistent format:

- A short, action-oriented heading with a relevant emoji (e.g., `📄 New Docs:`, `🚀 GA Release:`)
- A 2–3 sentence intro written from the documentation perspective
- 3–4 bullet highlights, each starting with a bolded action verb
- A "Learn more" section with named hyperlinks to the documentation

Every post is self-reviewed against a quality checklist before output, so the result is always within the 75–125 word limit and immediately ready to paste into Slack.

## Example output

```
📄 New Docs: Configuring OAuth 2.0 Authentication

---

Documentation for OAuth 2.0 authentication is now available. The new docs walk through setup, token management, and common troubleshooting scenarios so your team can get up and running quickly.

Key Documentation Highlights:

• **Configure** OAuth 2.0 client credentials in the admin console
• **Generate** and rotate access tokens without redeploying your app
• **Troubleshoot** common authentication errors with the new diagnostics guide

➡️ Learn more: OAuth 2.0 Authentication Guide
```

## How to install in Slack

This skill is designed for use with a Slackbot that supports custom AI skills or workflows (such as a bot built on the Claude API, Slack AI, or a similar platform). Installation steps vary by platform:

### Option 1: Claude-powered Slackbot

If your team uses a Slackbot built on the Claude API:

1. Open your bot's skill configuration (usually a `.md` or `.txt` file that defines the bot's behavior).
2. Copy the contents of `Doc Announcement Skill.md` into your skill definition, or add it as a new skill entry.
3. Give the skill a trigger name, for example: `doc-announcement` or `release-post`.
4. Redeploy or reload your bot so the new skill is active.
5. In Slack, invoke the skill by mentioning your bot and using the trigger name:
   ```
   @YourBot doc-announcement
   ```

### Option 2: Slack Workflow Builder

If your team uses Slack's built-in Workflow Builder:

1. Go to **Menu → Automations → Workflow Builder** in Slack.
2. Create a new workflow and add a **Send a message to AI** step (requires Slack AI).
3. Paste the skill instructions from `Doc Announcement Skill.md` into the system prompt or instruction field.
4. Set the workflow trigger (e.g., a slash command like `/doc-announcement` or a shortcut).
5. Publish the workflow.

### Option 3: Custom bot integration

If you are building or managing a custom Slack app:

1. Add the skill instructions as a system prompt or prompt template in your bot's backend.
2. Wire it to a slash command (e.g., `/doc-announcement`) or a bot mention handler.
3. The skill expects the user to provide release notes and at least one documentation URL as input.

## Usage

Once installed, trigger the skill and provide:

1. **Release notes or technical content** — a description of the feature or update (can be raw release note text, a changelog entry, or a brief summary)
2. **Documentation link(s)** — one or more URLs pointing to the relevant documentation pages

The skill will ask for these if you don't provide them upfront.

**Example prompt:**
```
Generate a doc announcement for the new rate limiting feature.
Release notes: "Added configurable rate limits per API key. Admins can set limits in the dashboard under Settings > API Keys."
Docs: https://docs.example.com/api/rate-limiting
```

## Customization

The skill works out of the box, but you can adjust it for your team:

- **Heading prefixes** — The skill chooses context-appropriate prefixes (e.g., "New Docs:", "GA Release:"). You can add preferred prefixes to the skill file if your team uses specific conventions.
- **Tone** — The default tone is professional, helpful, and enthusiastic. Edit the tone instruction in the skill file to match your team's voice.
- **Word count** — The default range is 75–125 words. Adjust the limits in the skill file if your channel has different expectations.
