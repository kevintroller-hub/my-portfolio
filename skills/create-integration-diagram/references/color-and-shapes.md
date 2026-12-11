# Color and shape

Read this before choosing a node style.

Color identifies the kind of component. The layer cluster identifies where it sits. A platform product in the Data layer stays blue so it is not mistaken for a database. A third-party API in Business Logic stays green so it is not mistaken for a platform product.

## HEX colors

Use these strokes in the `.dot` file:

| Role | HEX |
| --- | --- |
| Platform products, tools, and UI | `#58A1F8` |
| Third-party software, APIs, and other non-platform logic | `#34A853` |
| Data stores | `#D4890E` |
| Arrows, dashed containers, dashed clouds, layer separators | `#A8A8A8` |
| All text | `#000000` |

Fills `#EEF4FF` and `#DCFDD0` come from the diagram kit. They keep black labels readable on a tint instead of on a saturated stroke color.

## Shapes

| Element | Graphviz | Fill | Stroke | Pen width |
| --- | --- | --- | --- | --- |
| Platform product, tool, or UI | `shape=box`, `style="filled,rounded"` | `#EEF4FF` | `#58A1F8` | `2.5` |
| Third-party software or API | `shape=box`, `style="filled,rounded"` | `#DCFDD0` | `#34A853` | `2.5` |
| Data store | `shape=cylinder`, `style=filled` | `#D4890E` | `#D4890E` | `2.5` |
| Container (platform, runtime, VPC, network boundary) | `shape=box`, `style="dashed,rounded"` | none | `#A8A8A8` | `1.5` |
| Cloud container (Runtime plane) | `shape=ellipse`, `style=dashed` | none | `#A8A8A8` | `1.5` |
| Primary flow | solid edge | — | `#A8A8A8` | `1.5` |
| Secondary flow or layer separator | `style=dashed` | — | `#A8A8A8` | `1.5` |

`style=rounded` stands in for the kit corner radius (about 10pt on nodes, about 22pt on containers). Do not add a shadow or a graph background.

Set container labels with `labelloc=b` and `labeljust=l`. Use `labelloc=t` only when the bottom label overlaps a node.

External cloud services and platforms the user names are systems in the story. Draw each as a rounded box. Use the blue treatment for platform-owned products. Use the green treatment for a cloud or app that is not a platform product. The edge label still carries Connector, API, or Pub/Sub.
