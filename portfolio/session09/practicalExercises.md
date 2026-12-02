---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../../lectures/css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 9: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## 1. Comparison of Network Visualization Approaches

| Visualization Type | Advantages | Disadvantages |
| --- | --- | --- |
| Node-link diagram | Intuitive representation of nodes and connections. It is effective for small networks and for identifying hubs, clusters and local paths. It can combine node and edge attributes through position, size and colour. | It becomes a tangled “hairball” as edge count grows. Node placement can strongly influence perceived structure, and many layouts are difficult to reproduce or compare. Crossing lines and overlapping symbols can hide details. |
| Matrix view | Scales better for dense networks because every edge is represented in a grid cell rather than as a line. It removes crossing and overlap problems and makes repeated or weighted links easy to compare. | Rows and columns are less intuitive than connected points. It is harder to follow a path or immediately recognise local subgraphs. Interpretation depends strongly on row and column ordering. |
| Sankey diagram | Clearly shows flows and magnitude between two or more states. Width represents value, while bifurcation shows how source groups distribute to destinations. It is useful for transitions and can support filtering and highlighting. | Often limited to an ordered set of states, and more than a few states can become visually dense. Flow direction and width can be difficult to compare exactly, and crossing or bundled flows may obscure detail. |
| OD Map (grid map of grid maps) | Preserves approximate spatial structure while displaying every origin-destination combination in a regular matrix. It avoids many overlapping flow lines and can reveal local, regional and within-area journeys at multiple scales. | It is less intuitive and requires learning the double-grid interpretation. Colour is less precise than line length or width, and homogenous or sparse cells can hide small differences. |

## 2. Co-authorship Insights

- **Insight 1 — The collaboration network is highly unequal:** the node-size and degree charts show that most authors have few papers and collaborators, while a relatively small group has very large values. The force-positioned node-link view and the degree/paper charts show that prominent authors occupy structurally central areas and connect to many collaborators, making uneven concentration of work visible.
- **Insight 2 — A small set of core researchers anchors the wider community:** the Gephi node-link layout and the distribution of co-author counts reveal dense groups around researchers such as the giCentre's most prolific and highly connected authors. The matrix makes this core-periphery structure more orderly by showing repeated, dark or large intersections in limited row and column regions.
- **Insight 3 — Dense historical collaboration is better described through summaries than a hairball:** the edge-width node-link view and matrix show that the most frequent partnerships are a small subset of all possible co-authorship pairs. This is easier to see after widening the edge scale or reading the matrix, whereas the default random-position network obscures nearly all structure. It suggests that aggregated repeated partnerships, rather than every author pair, should receive emphasis in a public-facing visualization.

## 3. Network choice for the Formula 1 project

For the Formula 1 project, a **node-link or matrix view** could support a network of drivers connected by shared teams or shared races. This would help identify coexisting teammates and groups of drivers connected through constructors. However, a node-link view would become a hairball across all seasons, and a matrix could become large and difficult to interpret.

A more appropriate design would use **faceted or filtered views**:

- show only a selected season or constructor;
- encode selected teammate pairs as weighted edges;
- use node size for number of races or qualifying appearances;
- use edge width or colour for a teammate-performance gap;
- provide a matrix view of the selected season as an alternative for exact comparison.

This avoids implying that every shared grid appearance represents close or repeated collaboration. The network must also distinguish teammate relationships from ordinary competitors, and should disclose whether qualifying or sprint results are included.
