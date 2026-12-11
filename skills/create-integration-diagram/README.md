# create-integration-diagram

> Back to the [skills index](../README.md)

Drafts an integration architecture diagram as Graphviz DOT that a writer can import into OmniGraffle. Each diagram shows how an integration platform works and how it connects to external systems.

## What it does

1. Pins the story first: the systems, the direction of each flow, and the protocol (Connector, API, or Pub/Sub). If you don't name the systems, it asks and stops, because an invented platform map teaches the wrong architecture.
2. Gives each component a shape and color from the design kit (platform products are blue, third-party systems are green, data stores are orange cylinders) and places it in a layer: Experience, Business Logic, Integration, or Data.
3. Writes the DOT from a shared template, labels every cloud-to-cloud edge with its protocol, and keeps product names on their nodes so translators can replace them.
4. Checks the result against a checklist, then returns the DOT block followed by a plain-language explanation of the data flow.

One diagram answers one question, so the skill leaves out any component that doesn't help the reader follow that flow.

## How to use

```
Diagram this flow: a data platform publishes a customer event over Pub/Sub, and an integration app writes it to a PostgreSQL database. I need DOT I can import into OmniGraffle.
```

## What's in this folder

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Workflow, checklist, and examples |
| `references/color-and-shapes.md` | Which shape and color each component gets, and why |
| `references/stencil-and-lines.md` | Kit labels, flow types, type, and layers |
| `references/dot-template.md` | The graph skeleton to copy |
| `evals/evals.json` | Test prompts for the skill |
