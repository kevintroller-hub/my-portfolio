# create-comms

> Back to the [skills index](../README.md)

Drafts a ready-to-post Slack announcement for a documentation release.

## What it does

The post follows a consistent comms format and stays within 75–125 words:

- A short, action-oriented heading with an emoji (for example, `📄 New Docs:`)
- A 2–3 sentence intro written from the documentation point of view
- 3–4 bullet highlights, each starting with a bold action verb
- A **Learn more** section with named links to the docs, never raw URLs

The skill checks each post against a quality checklist before it returns it.

## How to use

```
/create-comms [release notes or technical content] [documentation link(s)]
```

If you leave out the release notes or the doc links, the skill asks for them.

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Skill instructions for Claude Code and similar agents |
| `references/comms-prompt.md` | Formatting, structure, and tone rules |
| `references/comms-samples.md` | Example posts used to calibrate style |
| `evals/evals.json` | Test prompts for the skill |
| [`slack/SLACK-INSTALL.md`](slack/SLACK-INSTALL.md) | How to install the Slackbot version, with an example output |
| [`slack/doc-announcement-skill.md`](slack/doc-announcement-skill.md) | The Slackbot version of the skill |
