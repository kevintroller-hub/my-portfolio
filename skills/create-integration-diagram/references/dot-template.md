# DOT template

Copy this skeleton. Replace the title, clusters, nodes, and edges. Delete a layer cluster that has no nodes.

```dot
digraph G {
  graph [
    rankdir=TB,
    splines=ortho,
    nodesep=0.6,
    ranksep=0.75,
    pad=0.4,
    fontname="Arial",
    fontcolor="#000000",
    labelloc=t,
    labeljust=l,
    label="Diagram title"
  ];
  node [
    fontname="Arial",
    fontcolor="#000000",
    penwidth=2.5
  ];
  edge [
    fontname="Open Sans",
    fontcolor="#000000",
    color="#A8A8A8",
    penwidth=1.5,
    arrowsize=0.8
  ];

  subgraph cluster_experience {
    label="Experience";
    labelloc=b;
    labeljust=l;
    style=dashed;
    color="#A8A8A8";
    fontname="Arial";
    fontcolor="#000000";
    penwidth=1.5;
  }

  subgraph cluster_integration {
    label="Integration";
    labelloc=b;
    labeljust=l;
    style=dashed;
    color="#A8A8A8";
    fontname="Arial";
    fontcolor="#000000";
    penwidth=1.5;

    subgraph cluster_runtime {
      label="Runtime plane";
      labelloc=b;
      labeljust=l;
      style=dashed;
      color="#A8A8A8";
      penwidth=1.5;
    }
  }
}
```

Node snippets:

```dot
platform_node [
  label="Integration application",
  shape=box,
  style="filled,rounded",
  fillcolor="#EEF4FF",
  color="#58A1F8"
];

third_party_node [
  label="Third-party API",
  shape=box,
  style="filled,rounded",
  fillcolor="#DCFDD0",
  color="#34A853"
];

data_store [
  label="PostgreSQL",
  shape=cylinder,
  style=filled,
  fillcolor="#D4890E",
  color="#D4890E"
];
```

Edge snippets:

```dot
source -> target [label="API"];
source -> target [label="Pub/Sub", style=dashed];
```

## Worked fragment

A developer calls an integration app through a shared load balancer. The app calls an external API. Business Logic and Data are unused, so those clusters are omitted.

```dot
digraph G {
  graph [
    rankdir=TB,
    splines=ortho,
    pad=0.4,
    fontname="Arial",
    fontcolor="#000000",
    label="Shared load balancer to an external API"
  ];
  node [fontname="Arial", fontcolor="#000000", penwidth=2.5];
  edge [fontname="Open Sans", fontcolor="#000000", color="#A8A8A8", penwidth=1.5];

  subgraph cluster_experience {
    label="Experience";
    labelloc=b;
    labeljust=l;
    style=dashed;
    color="#A8A8A8";
    fontcolor="#000000";
    developer [label="Developer/integrator", shape=box, style="filled,rounded", fillcolor="#EEF4FF", color="#58A1F8"];
  }

  subgraph cluster_integration {
    label="Integration";
    labelloc=b;
    labeljust=l;
    style=dashed;
    color="#A8A8A8";
    fontcolor="#000000";

    subgraph cluster_runtime {
      label="Runtime plane";
      labelloc=b;
      labeljust=l;
      style=dashed;
      color="#A8A8A8";

      subgraph cluster_vpc {
        label="Virtual network";
        labelloc=b;
        labeljust=l;
        style=dashed;
        color="#A8A8A8";
        lb [label="Load balancer", shape=box, style="filled,rounded", fillcolor="#EEF4FF", color="#58A1F8"];
        app [label="Integration application", shape=box, style="filled,rounded", fillcolor="#EEF4FF", color="#58A1F8"];
      }
    }
  }

  api [label="Third-party API", shape=box, style="filled,rounded", fillcolor="#DCFDD0", color="#34A853"];

  developer -> lb;
  lb -> app;
  app -> api [label="API"];
}
```
