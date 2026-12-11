---
name: create-integration-diagram
description: "Drafts integration architecture diagrams as Graphviz DOT for OmniGraffle. Use when the user asks for a .dot diagram, architecture diagram, or integration flow diagram."
metadata:
  author: Kevin Troller
  category: create
---

# Create Integration Diagrams

Draft one Graphviz diagram a writer can import into OmniGraffle. The diagram shows how an integration platform works and how it connects to external systems. Keep it reliable, adaptive, and simple. One diagram answers one question. Extra products make the picture harder to trust.

Before writing DOT, read:

- [references/color-and-shapes.md](references/color-and-shapes.md) — which shape and HEX color each component gets, and why
- [references/stencil-and-lines.md](references/stencil-and-lines.md) — kit labels, flow types, type, and layers
- [references/dot-template.md](references/dot-template.md) — the graph skeleton to copy

## Instructions

### 1. Pin the story

Name the systems, the direction of each flow, and the protocol (Connector, API, or Pub/Sub) before drawing. If the user did not name the systems, ask what the diagram must show and stop. Inventing a platform map teaches the wrong architecture.

Omit any component that does not help the reader follow that one flow.

### 2. Assign shape, then layer

Color and shape say what a thing is. The cluster says which layer it sits in. Read the tables in the reference files and apply them.

Use these layers, top to bottom: Experience, Business Logic, Integration, Data. Include a layer only when it contains a component. An empty cluster looks like a missing system. In the prose, name any layer the story does not use.

Nest containers the way the kit does. A runtime plane is a dashed cloud. A VPC or network boundary inside it is a dashed box. Put the container label at the bottom left. Move it to the top left only when the bottom left collides with a node.

### 3. Write the DOT

Copy the skeleton in [references/dot-template.md](references/dot-template.md). Keep `rankdir=TB` unless left-to-right is the only way the layers stay readable.

Use the kit name when a component matches the stencil. Platform product names stay on the node. A product icon without its name fails translation, because the Labels layer is a separate string the localization team can replace.

Label an edge with Command, Event, Query, Multicast, Stream, or Batch when the flow type matters. Spell multicast as Multicast. Between named clouds, label the edge Connector, API, or Pub/Sub. An unlabeled line hides which protocol the reader must configure.

### 4. Check, then deliver

Confirm all of these, then revise before output:

- [ ] One fenced `dot` block, valid Graphviz, no prose inside the fence
- [ ] Strokes use `#58A1F8`, `#34A853`, `#D4890E`, or `#A8A8A8`. Text is `#000000`
- [ ] Platform nodes are blue rounded boxes. Third-party nodes are green rounded boxes. Data stores are orange cylinders. Containers are unfilled and dashed
- [ ] Primary flows are solid grey. Secondary flows are dashed grey
- [ ] Every platform product has its name. Cloud-to-cloud edges name Connector, API, or Pub/Sub
- [ ] Prose after the block says who calls whom, over which protocol, what comes back, and which layers the flow crosses

Deliver in this order:

1. The fenced `dot` block.
2. The data-flow explanation.
3. One sentence naming kit marks DOT cannot draw (Stream arcs, Batch cylinder) when those flow types appear. Skip this sentence otherwise.

## Examples

**Example 1:**

Input: Show a developer calling an integration app through a shared load balancer, then the app calling an external API.

Output: Experience holds Developer/integrator. A dashed runtime plane ellipse contains a dashed virtual network box. Inside it, a blue "Shared load balancer" node and a blue "Integration application" node. A green "Third-party API" node sits outside. Edges are solid `#A8A8A8` and the external call is labeled `API`. Prose walks Experience → Integration → the third-party call.

**Example 2:**

Input: A data platform publishes a customer event that an integration app writes into a PostgreSQL database. A marketing platform is not in this flow.

Output: The data platform is a blue platform node. The publish edge is labeled `Pub/Sub`. PostgreSQL is an orange cylinder in Data. The marketing platform is absent. The explanation says Experience is unused.

## Do NOT

- Draw products the user did not name. A complete platform picture is a different diagram.
- Color a platform product green, or a database blue. Readers use color to tell products from data stores.
- Leave a line between cloud services unlabeled. The protocol is the point of that edge.
- Put explanation, comments, or a background fill inside the DOT block. OmniGraffle import keeps the graph readable when the block is only DOT.
- Misspell "Multicast" as "Mulicast".
- Drop a platform product label because the icon seems familiar.
