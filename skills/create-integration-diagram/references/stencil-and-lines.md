# Stencil, lines, and type

Read this before naming a node or an edge.

The names come from the diagram design kit. Reusing them keeps diagrams consistent across the doc set and gives translators one string per concept. The kit stores shapes and arrows on a Shapes layer and text on a Labels layer. DOT cannot create those layers. Keep each visible string in a `label` so a writer can move text onto Labels after import.

## Type

| Use | fontname |
| --- | --- |
| Diagram title | `Arial` (bold weight) |
| Node and container labels | `Arial` |
| Edge labels and inline text | `Open Sans` |

Text color is `#000000`.

## Node labels

Use the kit name when the concept matches. Do not invent a synonym.

Actors: Partner; Mobile; Admin, developer, or integrator; Internet user; Work Station; Developer/integrator.

Places and boundaries: Public internet; Datacenter; On premises; Firewall.

Runtime: Integration runtime; Integration application; Workers; Replica; Flow ref; Message; Load balancer.

External: Enterprise application; Third-party application; Third-party API.

Platform product names always appear on the node. Other icons may omit a label only when the surrounding nodes already make the meaning obvious. Default to keeping the label.

## Lines

Solid `#A8A8A8` is the primary flow. Dashed `#A8A8A8` is a secondary flow. Prefer `splines=ortho`. Point the arrowhead in the direction data or control moves. A query/response is two edges or one edge with `dir=both`.

When the flow type matters, set the edge label to one of: Command, Event, Query, Multicast, Stream, Batch. Always spell multicast as Multicast.

Stream is a line with concentric arcs in OmniGraffle. Batch is a line with a cylinder on it. DOT cannot draw those marks. Put `Stream` or `Batch` on the edge label, and add one sentence after the data-flow explanation telling the writer which kit mark to add in OmniGraffle.

When the user names cloud services or platforms, label the connecting edge Connector, API, or Pub/Sub. Pick the protocol the product actually uses for that flow.

## Layers

Order the clusters top to bottom:

1. Experience — people and channels (Developer/integrator, Mobile, Partner)
2. Business Logic — apps and policies that decide what happens
3. Integration — integration runtime, VPC, load balancer, connectors, APIs
4. Data — stores and event streams the flow reads or writes

Skip a layer that has no component. Say in the explanation that the layer is unused.

A dashed cloud wraps a runtime plane. A dashed box inside it wraps a VPC, control plane, or network boundary. Product and third-party nodes sit inside the box that contains them.

Leave `pad=0.4` on the graph. The kit uses an invisible padding rectangle on the Base layer, aligned to the leftmost node, for the export crop.
