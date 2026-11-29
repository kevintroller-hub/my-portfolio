# create-comms — Slackbot version

> Part of the [create-comms](../README.md) skill · Back to the [skills index](../../README.md)

A Slackbot version of [create-comms](../README.md) that generates ready-to-post documentation release announcements from release notes or technical content. Paste in your release notes and a documentation link, and the bot returns a formatted Slack post you can copy and paste.

## What it does

The skill takes two inputs, release notes (or any technical description of a feature) and one or more documentation links, and returns a structured Slack post:

- A short, action-oriented heading with an emoji (for example, `📄 New Docs:` or `🚀 GA Release:`)
- A 2–3 sentence intro written from the documentation point of view
- 3–4 bullet highlights, each starting with a bold action verb
- A **Learn more** section with named links to the documentation

The skill checks every post against a quality checklist before it returns it, so the post stays within 75–125 words and is ready to paste into Slack.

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

## How to install

The skill works with any Slackbot that supports custom AI skills or workflows, such as a bot built on the Claude API, Slack AI, or a similar platform. Pick the option that matches your setup.

| Option | Best for | Steps |
| --- | --- | --- |
| **Claude-powered Slackbot** | Teams with a bot built on the Claude API | 1. Open your bot's skill configuration (usually a `.md` or `.txt` file).<br>2. Copy the contents of [`doc-announcement-skill.md`](doc-announcement-skill.md) into it, or add it as a new skill entry.<br>3. Give the skill a trigger name, such as `doc-announcement`.<br>4. Redeploy or reload the bot.<br>5. In Slack, mention the bot with the trigger name: `@YourBot doc-announcement` |
| **Slack Workflow Builder** | Teams with Slack AI | 1. Go to **Menu → Automations → Workflow Builder**.<br>2. Create a workflow and add a **Send a message to AI** step.<br>3. Paste the instructions from [`doc-announcement-skill.md`](doc-announcement-skill.md) into the instruction field.<br>4. Set a trigger, such as the `/doc-announcement` slash command or a shortcut.<br>5. Publish the workflow. |
| **Custom Slack app** | Teams that build their own bot | 1. Add the skill instructions as a system prompt or prompt template in the bot's backend.<br>2. Wire it to a slash command (such as `/doc-announcement`) or a mention handler.<br>3. Make sure users provide release notes and at least one documentation URL. |

## How to use

Trigger the skill and provide:

1. **Release notes or technical content**: raw release note text, a changelog entry, or a short summary of the feature
2. **Documentation links**: one or more URLs for the relevant docs pages

If you leave either one out, the skill asks for it.

```
Generate a doc announcement for the new rate limiting feature.
Release notes: "Added configurable rate limits per API key. Admins can set limits in the dashboard under Settings > API Keys."
Docs: https://docs.example.com/api/rate-limiting
```

## Customization

| Setting | Default | How to change it |
| --- | --- | --- |
| **Heading prefixes** | Chosen from context, such as "New Docs:" or "GA Release:" | Add your team's preferred prefixes to the skill file |
| **Tone** | Professional, helpful, and enthusiastic | Edit the tone instruction in the skill file |
| **Word count** | 75–125 words | Change the limits in the skill file |

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SLACK-INSTALL.md` | This guide |
| [`doc-announcement-skill.md`](doc-announcement-skill.md) | The skill instructions to paste into your Slackbot |
